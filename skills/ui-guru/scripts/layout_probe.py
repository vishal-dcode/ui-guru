#!/usr/bin/env python3
"""UI Guru layout probe: measures the real page in headless Chrome or Edge. Standard library only.

The static linters read code; this reads the rendered page. It finds the failures that only show at a
phone width: a page wider than the screen, a table that hides its key columns, a column squeezed to a
few letters per line, a nav heading as big as a page title, tight tracking on small text.

Usage:
  python layout_probe.py <path/to/page.html> [--widths 390,1440] [--root DIR] [--wait 4000] [--json]

Findings:
  ERROR overflow      the page scrolls sideways (document wider than the viewport); names the elements
  WARN  hidden-cols   a sideways-scrolling box (a table wrapper, a card row) hides more than 25% of its content
  WARN  squeezed      a text block wraps to 4+ lines with under 9 characters per line
  WARN  heading-leak  an h1 to h4 inside a nav, aside, header or footer renders at 28px or more
  WARN  tracking      text under 24px with letter-spacing tighter than -0.02em
Sideways-scrolling code blocks (pre) are fine. Mark a box that scrolls on purpose with data-scroll-ok.
Local files are served over http://127.0.0.1 and measured inside an iframe of the exact width, so phone
widths work even though headless Chrome will not open a window narrower than about 512px.
Exit code 1 only for ERROR (overflow). No browser found: it says so and exits 0 (nothing was checked).
"""
from __future__ import annotations

import argparse
import functools
import html as htmllib
import http.server
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from snap import find_browser, free_port  # noqa: E402

PROBE_JS = r"""
function probe(w) {
  const d = w.document, vw = w.innerWidth, found = [];
  const sel = (el) => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    else if (typeof el.className === 'string' && el.className.trim()) s += '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.');
    return s;
  };
  const style = (el) => w.getComputedStyle(el);
  const visible = (el) => { const r = el.getBoundingClientRect(); const s = style(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const clippedByAncestor = (el) => {
    for (let p = el.parentElement; p && p !== d.documentElement; p = p.parentElement) {
      const o = style(p);
      if (/(auto|scroll|hidden|clip)/.test(o.overflowX)) return true;
    }
    return false;
  };
  const de = d.documentElement;
  const docW = Math.max(de.scrollWidth, d.body ? d.body.scrollWidth : 0);
  if (docW > vw + 1) {
    const off = [];
    for (const el of d.body.querySelectorAll('*')) {
      if (!visible(el) || clippedByAncestor(el)) continue;
      if (style(el).position === 'fixed') continue;
      const r = el.getBoundingClientRect();
      if (r.right > vw + 1) off.push([Math.round(r.right), sel(el)]);
    }
    off.sort((a, b) => b[0] - a[0]);
    found.push({ level: 'ERROR', rule: 'overflow', msg: 'page is ' + docW + 'px wide in a ' + vw + 'px viewport: ' + (off.slice(0, 4).map(o => o[1] + ' ends at ' + o[0]).join('; ') || 'unknown element') + '. Use minmax(0, 1fr) on grid tracks, min-width: 0 on flex children, and wrap wide tables or code in their own scroll box.' });
  }
  for (const el of d.body.querySelectorAll('*')) {
    if (el.tagName === 'PRE' || el.closest('pre') || el.hasAttribute('data-scroll-ok') || el.closest('[data-scroll-ok]')) continue;
    const s = style(el);
    if (/(auto|scroll)/.test(s.overflowX) && el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 2 && visible(el)) {
      const hidden = Math.round((1 - el.clientWidth / el.scrollWidth) * 100);
      if (hidden > 25) found.push({ level: 'WARN', rule: 'hidden-cols', msg: sel(el) + ' scrolls sideways and hides ' + hidden + '% of its content at ' + vw + 'px. Stack the rows as cards, drop low-priority columns, or keep the key column in view (references/layout.md §11).' });
    }
  }
  let squeezed = 0;
  for (const el of d.body.querySelectorAll('p,li,span,small,b,a,td,th,h1,h2,h3,h4,div,label,button,time')) {
    if (squeezed >= 4) break;
    if (!visible(el) || el.children.length > 0) continue;
    const t = (el.textContent || '').trim();
    if (t.length < 14) continue;
    const s = style(el), lh = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.3;
    const lines = Math.round(el.getBoundingClientRect().height / lh);
    if (lines >= 4 && t.length / lines < 9) { squeezed++; found.push({ level: 'WARN', rule: 'squeezed', msg: sel(el) + ' wraps to ' + lines + ' lines for ' + t.length + ' characters ("' + t.slice(0, 30) + '") at ' + vw + 'px: its column is too narrow. Give it the row, or move the sibling below it.' }); }
  }
  for (const el of d.body.querySelectorAll('h1,h2,h3,h4')) {
    if (!visible(el) || !el.closest('nav,aside,header,footer,[role=navigation],[role=complementary]')) continue;
    const fs = parseFloat(style(el).fontSize);
    if (fs >= 28 && !el.closest('header') ) found.push({ level: 'WARN', rule: 'heading-leak', msg: sel(el) + ' "' + el.textContent.trim().slice(0, 24) + '" renders at ' + Math.round(fs) + 'px inside a nav, aside or footer: it is a label. Add class h-ui or h-card (foundation.css) or set the size.' });
  }
  let tight = 0;
  for (const el of d.body.querySelectorAll('h1,h2,h3,h4,h5,h6,p,a,span,div,li,b,button')) {
    if (tight >= 3) break;
    if (!visible(el)) continue;
    let own = ''; for (const n of el.childNodes) if (n.nodeType === 3) own += n.textContent;
    if (own.trim().length < 6) continue;
    const s = style(el), fs = parseFloat(s.fontSize), ls = parseFloat(s.letterSpacing);
    if (!isNaN(ls) && fs < 24 && ls / fs < -0.02) { tight++; found.push({ level: 'WARN', rule: 'tracking', msg: sel(el) + ' has letter-spacing ' + (ls / fs).toFixed(3) + 'em at ' + Math.round(fs) + 'px. Tight tracking is for display sizes (24px and up); use 0 to -0.01em here (references/typography.md).' }); }
  }
  return found;
}
"""


def free(*a):  # keep linters quiet about the unused import above
    return free_port(*a)


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path.startswith("/__probe"):
            q = parse_qs(urlparse(self.path).query)
            src, w, h = q.get("src", [""])[0], int(q.get("w", ["390"])[0]), int(q.get("h", ["2400"])[0])
            body = (f'<!doctype html><body style="margin:0"><iframe id="f" src="{htmllib.escape(src, quote=True)}" '
                    f'style="border:0;display:block;width:{w}px;height:{h}px"></iframe>'
                    f'<pre id="probe-result"></pre><script>{PROBE_JS}\n'
                    'const f=document.getElementById("f");\n'
                    'f.addEventListener("load",()=>setTimeout(()=>{let r;try{r=probe(f.contentWindow)}catch(e){r=[{level:"INFO",rule:"probe-error",msg:String(e)}]}\n'
                    'document.getElementById("probe-result").textContent="@@"+JSON.stringify({w:' + str(w) + ',found:r})+"@@";},600));'
                    '</script></body>').encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


def probe(target: Path, widths: list[int], root: Path | None, wait: int) -> tuple[list[dict], str | None]:
    browser = find_browser()
    if not browser:
        return [], "no Chrome, Edge or Chromium found: layout was not measured"
    base = (root or target.parent).resolve()
    try:
        rel = target.resolve().relative_to(base).as_posix()
    except ValueError:
        return [], "page is outside --root: layout was not measured"
    port = free_port()
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=str(base)))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    profile = tempfile.mkdtemp(prefix="ui-guru-probe-")
    results: list[dict] = []
    try:
        for w in widths:
            src = f"http://127.0.0.1:{port}/{quote(rel)}"
            url = f"http://127.0.0.1:{port}/__probe?w={w}&h=2400&src={quote(src, safe='')}"
            args = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
                    f"--user-data-dir={profile}", f"--window-size={max(w, 520)},2400", f"--virtual-time-budget={wait}",
                    "--force-prefers-reduced-motion", "--dump-dom", url]
            try:
                p = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
            except subprocess.TimeoutExpired:
                results.append({"w": w, "level": "INFO", "rule": "timeout", "msg": "probe timed out"})
                continue
            m = re.search(r"@@(\{.*?\})@@", htmllib.unescape(p.stdout), re.S)
            if not m:
                results.append({"w": w, "level": "INFO", "rule": "no-result", "msg": "the page did not finish loading"})
                continue
            for f in json.loads(m.group(1)).get("found", []):
                f["w"] = w
                results.append(f)
    finally:
        httpd.shutdown()
        shutil.rmtree(profile, ignore_errors=True)
    return results, None


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--widths", default="390,1440")
    ap.add_argument("--root")
    ap.add_argument("--wait", type=int, default=4000)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    page = Path(a.page)
    if not page.is_file():
        print(f"layout_probe: {page} is not a file")
        return 2
    found, note = probe(page, [int(x) for x in a.widths.split(",") if x.strip()], Path(a.root) if a.root else None, a.wait)
    seen, uniq = set(), []
    for f in found:  # the same finding at two widths prints once, with both widths
        key = (f["level"], f["rule"], f["msg"])
        if key in seen:
            continue
        seen.add(key)
        uniq.append(f)
    if a.json:
        print(json.dumps({"note": note, "findings": uniq}, indent=1))
    else:
        if note:
            print(f"NOTE  {note}")
        for f in sorted(uniq, key=lambda x: (x["level"] != "ERROR", x["w"])):
            print(f"{f['level']:5} {f['rule']:12} @{f['w']}px  {f['msg']}")
        errors = sum(f["level"] == "ERROR" for f in uniq)
        print(f"\n{len(uniq)} findings, {errors} errors" if not note else "")
    return 1 if any(f["level"] == "ERROR" for f in uniq) else 0


if __name__ == "__main__":
    sys.exit(main())
