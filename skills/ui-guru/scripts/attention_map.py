#!/usr/bin/env python3
"""UI Guru attention map: an estimate of what a visitor looks at first. Standard library only.

It renders the page in headless Chrome or Edge, reads the pixels (contrast, colour, detail) and the
elements (type size, kind, position), gives every element a share of the screen's attention, lists the
likely first looks, and draws a heatmap. Change one thing, run it again, keep what helps.

This is a design estimate, not eye tracking, and it was not trained on real visitors. Trust it to compare
two versions of the same screen; do not quote a share as a fact about people.

Usage:
  python attention_map.py index.html                              one page at 1440 and 390
  python attention_map.py http://localhost:3000/pricing           a running dev server
  python attention_map.py index.html --target ".hero .btn"        the thing that should win (repeatable)
  python attention_map.py index.html --save before                remember these numbers
  python attention_map.py index.html --against before             what the change did
  python attention_map.py a.html b.html c.html --target .cta      several versions, best one named
  Options: --widths 1440,390  --screen 2 (second screenful)  --root DIR  --out .ui-guru/attention  --json  --wait 4000

Without --target it uses [data-attention="main"], else the strongest filled button outside the navigation.

Findings (references/attention.md), report only:
  WARN no-action    no main action on the first screen
  WARN late         the main action is not among the first five looks
  WARN rival        another action pulls about as hard as the main one
  WARN headline     the h1 is missing from the first three looks
  WARN loud-side    a navigation link, badge or small text beats the main action
  NOTE scattered    no element leads: attention is spread thin

Exit: 0; 2 on bad input. No browser found: it says so and exits 0 (nothing was measured).
"""
from __future__ import annotations

import argparse
import base64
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
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import quote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from snap import MIN_WINDOW, find_browser, free_port  # noqa: E402

FOLD = {True: 844, False: 900}  # phone, desktop

COLLECT_JS = r"""
function collect(w, targets) {
  const d = w.document, W = w.innerWidth, H = w.innerHeight, out = [], done = new Set();
  const css = (el) => w.getComputedStyle(el);
  const sel = (el) => {
    let s = el.tagName.toLowerCase();
    if (el.id) return s + '#' + el.id;
    const c = (el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2);
    return c.length ? s + '.' + c.join('.') : s;
  };
  const seen = (el) => {
    if (el.checkVisibility && !el.checkVisibility()) return false;  // inside a closed details
    for (let p = el; p && p.nodeType === 1; p = p.parentElement) {
      const s = css(p);
      if (s.display === 'none' || s.visibility === 'hidden' || parseFloat(s.opacity) < 0.15) return false;
    }
    return true;
  };
  const solid = (p) => {  // paints over what is behind it
    const s = css(p), m = s.backgroundColor.match(/[\d.]+/g) || [];
    const alpha = s.backgroundColor === 'transparent' ? 0 : /^rgba|\//.test(s.backgroundColor) ? +m[m.length - 1] : 1;
    return parseFloat(s.opacity) > 0.4 && (alpha > 0.9 || /^(IMG|VIDEO|CANVAS)$/.test(p.tagName));
  };
  const covered = (el, r) => {  // something solid lies on top of all of it (a swipe action under its row)
    if (css(el).pointerEvents === 'none') return false;
    return [[0.5, 0.5], [0.1, 0.2], [0.9, 0.2], [0.1, 0.8], [0.9, 0.8]].every(([fx, fy]) => {
      for (const p of d.elementsFromPoint(r[0] + fx * (r[2] - r[0]), r[1] + fy * (r[3] - r[1]))) {
        if (el.contains(p) || p.contains(el)) return false;
        if (solid(p)) return true;
      }
      return false;
    });
  };
  const clip = (r, el) => {
    let x0 = Math.max(0, r.left), y0 = Math.max(0, r.top), x1 = Math.min(W, r.right), y1 = Math.min(H, r.bottom);
    for (let p = el; p && p !== d.body; p = p.parentElement) {
      if (!/(auto|scroll|hidden|clip)/.test(css(p).overflowX + css(p).overflowY)) continue;
      const q = p.getBoundingClientRect();
      x0 = Math.max(x0, q.left); y0 = Math.max(y0, q.top); x1 = Math.min(x1, q.right); y1 = Math.min(y1, q.bottom);
    }
    return x1 - x0 > 3 && y1 - y0 > 3 ? [x0, y0, x1, y1].map(Math.round) : null;
  };
  const lines = (el) => {
    const range = d.createRange(), rows = [], rects = [];  // the letters, not the boxes around them
    const tw = d.createTreeWalker(el, 4);
    for (let t = tw.nextNode(); t; t = tw.nextNode()) if (t.textContent.trim()) { range.selectNodeContents(t); for (const r of range.getClientRects()) rects.push([r, t.parentElement]); }
    for (const [r, p] of rects) {
      const c = clip(r, p);
      if (!c) continue;
      const row = rows.find((q) => Math.min(q[3], c[3]) - Math.max(q[1], c[1]) > 0.5 * Math.min(q[3] - q[1], c[3] - c[1]));
      if (row) { row[0] = Math.min(row[0], c[0]); row[1] = Math.min(row[1], c[1]); row[2] = Math.max(row[2], c[2]); row[3] = Math.max(row[3], c[3]); }
      else rows.push(c);
    }
    return rows.slice(0, 16);
  };
  const home = new Map();  // picture entry -> its container
  const together = () => {  // tiles that touch inside one container (a photo collage) are looked at as one picture
    const groups = new Map();
    for (const [it, p] of home) groups.set(p, [...(groups.get(p) || []), it]);
    for (const [p, list] of groups) {
      const near = (a, b) => Math.max(a[0] - b[2], b[0] - a[2], a[1] - b[3], b[1] - a[3]) <= 12;
      const left = [...list];
      while (left.length) {
        const set = [left.shift()];
        for (let i = 0; i < set.length; i++)
          for (let j = left.length - 1; j >= 0; j--) if (near(set[i].rects[0], left[j].rects[0])) set.push(...left.splice(j, 1));
        if (set.length < 2) continue;
        const r = set.map((it) => it.rects[0]), first = set[0];
        first.rects = [[0, 1, 2, 3].map((k) => (k < 2 ? Math.min : Math.max)(...r.map((q) => q[k])))];
        first.text = (p.getAttribute('aria-label') || (first.text && set.length + ' pictures: ' + first.text)).slice(0, 60);
        first.sel = sel(p); first.target = set.some((it) => it.target); first.main = set.some((it) => it.main);
        for (const it of set.slice(1)) out.splice(out.indexOf(it), 1);
      }
    }
  };
  const isTarget = (el) => targets.some((t) => { try { return el.matches(t); } catch (e) { return false; } });
  const add = (el, kind, rects, filled) => {
    rects = rects.filter((r) => !covered(el, r));
    if (!rects.length) return;
    const img = el.getAttribute('alt') || el.getAttribute('aria-label') || '';
    out.push({ sel: sel(el), tag: el.tagName, kind, rects, filled: !!filled, size: parseFloat(css(el).fontSize) || 16,
      side: !!el.closest('nav,header,footer,aside,[role=navigation]') && !el.closest('main'),
      target: isTarget(el), main: el.getAttribute('data-attention') === 'main',
      text: (kind === 'picture' ? img : (el.innerText || el.value || el.placeholder || img || '')).replace(/\s+/g, ' ').trim().slice(0, 60) });
  };
  const walk = (el) => {
    if (done.has(el) || /^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE|HEAD|BR|HR)$/.test(el.tagName)) return;
    const s = css(el), box = el.getBoundingClientRect(), area = box.width * box.height;
    if (s.display === 'none' || s.visibility === 'hidden') return;
    const action = el.matches('a[href],button,[role=button],input[type=submit],input[type=button],summary');
    const field = el.matches('input,select,textarea') && !action;
    const media = /^(IMG|SVG|VIDEO|CANVAS|IFRAME|PICTURE)$/i.test(el.tagName) || el.getAttribute('role') === 'img'
      || (el.getAttribute('aria-hidden') === 'true' && area > 20000 && area < 0.35 * W * H)
      || (area > 6000 && /url|gradient/.test(s.backgroundImage) && !(el.innerText || '').trim())
      || /(^|\s)(img-ph|frame)(\s|$)/.test(el.getAttribute('class') || '');
    const bg = s.backgroundColor, painted = !/^(transparent|rgba\(0, 0, 0, 0\))$/.test(bg) || /gradient|url/.test(s.backgroundImage);
    if (media) {
      const c = clip(box, el);
      if (c && area > 900 && area < 0.75 * W * H && box.width < 12 * box.height && seen(el)) {
        const n = out.length;
        add(el, 'picture', [c]);
        if (out.length > n) home.set(out[n], el.parentElement);
      }
      return;
    }
    const own = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim().length > 1);
    const whole = /^H[1-6]$/.test(el.tagName) || own || isTarget(el);
    if (action || field) {
      const c = clip(box, el);
      const big = area > 60000 && el.children.length > 1;  // a card that is a link: look inside it
      if (!big) {
        if (c && seen(el)) add(el, field ? 'field' : 'action', painted || field ? [c] : (lines(el).length ? lines(el) : [c]), painted);
        return;
      }
    }
    if (whole && (el.innerText || '').trim()) {
      if (seen(el)) add(el, /^H[1-6]$/.test(el.tagName) ? 'heading' : 'text', lines(el));
      for (const a of el.querySelectorAll('a[href],button,img,svg')) if (a.getBoundingClientRect().width > 30 && !/^H[1-6]$/.test(el.tagName)) walk(a);
      return;
    }
    for (const c of el.children) walk(c);
  };
  walk(d.body);
  together();
  return { w: W, h: H, items: out.slice(0, 400), hasH1: !!d.querySelector('h1') };
}
"""

SCORE_JS = r"""
function score(img, data) {
  const C = 8, w = data.w, h = data.h, gw = Math.ceil(w / C), gh = Math.ceil(h / C), n = gw * gh;
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const g = cv.getContext('2d', { willReadFrequently: true });
  g.drawImage(img, 0, 0);
  const px = g.getImageData(0, 0, w, h).data;
  const L = new Float32Array(n), A = new Float32Array(n), B = new Float32Array(n), D = new Float32Array(n);
  for (let y = 0; y < gh; y++) for (let x = 0; x < gw; x++) {
    let l = 0, l2 = 0, a = 0, b = 0, k = 0;
    for (let j = y * C; j < Math.min(h, y * C + C); j += 2) for (let i = x * C; i < Math.min(w, x * C + C); i += 2) {
      const o = (j * w + i) * 4, R = px[o] / 255, G = px[o + 1] / 255, U = px[o + 2] / 255, v = 0.3 * R + 0.59 * G + 0.11 * U;
      l += v; l2 += v * v; a += R - G; b += U - (R + G) / 2; k++;
    }
    const q = y * gw + x; L[q] = l / k; A[q] = a / k; B[q] = b / k; D[q] = Math.sqrt(Math.max(0, l2 / k - (l / k) ** 2));
  }
  const pass = (src, r) => {  // box blur, edges clamped
    const t = new Float32Array(n), o = new Float32Array(n);
    for (let y = 0; y < gh; y++) { let s = 0; for (let x = -r; x <= r; x++) s += src[y * gw + Math.min(gw - 1, Math.max(0, x))];
      for (let x = 0; x < gw; x++) { t[y * gw + x] = s / (2 * r + 1); s += src[y * gw + Math.min(gw - 1, x + r + 1)] - src[y * gw + Math.max(0, x - r)]; } }
    for (let x = 0; x < gw; x++) { let s = 0; for (let y = -r; y <= r; y++) s += t[Math.min(gh - 1, Math.max(0, y)) * gw + x];
      for (let y = 0; y < gh; y++) { o[y * gw + x] = s / (2 * r + 1); s += t[Math.min(gh - 1, y + r + 1) * gw + x] - t[Math.max(0, y - r) * gw + x]; } }
    return o;
  };
  const blur = (s, r) => pass(pass(s, r), r);
  // 1. what stands out from its surroundings: light, colour and detail, at two scales
  const S = new Float32Array(n);
  for (const [m, k] of [[L, 1], [A, 1.6], [B, 1.6], [D, 1.4]]) for (const r of [1, 3]) {
    const near = blur(m, r), far = blur(m, r * 5);
    for (let q = 0; q < n; q++) S[q] += k * Math.abs(near[q] - far[q]);
  }
  for (let q = 0; q < n; q++) S[q] = Math.min(1, S[q] / 0.9);  // absolute scale, so two versions compare
  // 2. what the element is
  const inside = (r, fn) => { for (let y = Math.floor(r[1] / C); y < Math.min(gh, Math.ceil(r[3] / C)); y++) for (let x = Math.floor(r[0] / C); x < Math.min(gw, Math.ceil(r[2] / C)); x++) fn(y * gw + x, x, y); };
  const mean = (r) => { let l = 0, a = 0, b = 0, k = 0; inside(r, (q) => { l += L[q]; a += A[q]; b += B[q]; k++; }); return k ? [l / k, a / k, b / k] : [0, 0, 0]; };
  const ink = (r) => {  // light to dark span inside the box: pale text scores low
    const v = []; const sx = Math.max(1, Math.floor((r[2] - r[0]) / 120)), sy = Math.max(1, Math.floor((r[3] - r[1]) / 24));
    for (let y = r[1]; y < Math.min(h, r[3]); y += sy) for (let x = r[0]; x < Math.min(w, r[2]); x += sx) { const o = (y * w + x) * 4; v.push(0.3 * px[o] + 0.59 * px[o + 1] + 0.11 * px[o + 2]); }
    v.sort((a, b) => a - b); return v.length ? (v[Math.floor(v.length * 0.98)] - v[Math.floor(v.length * 0.02)]) / 255 : 0;
  };
  const T = new Float32Array(n);
  for (const it of data.items) {
    const r0 = it.rects[0], area = it.rects.reduce((s, r) => s + (r[2] - r[0]) * (r[3] - r[1]), 0);
    let k;
    if (it.kind === 'picture') k = 1.0 / Math.max(1, Math.sqrt(area / 50000));
    else {
      const clear = Math.min(1, ink(r0) / 0.6);
      k = 0.34 * Math.min(2, Math.max(0.6, (it.size / 16) ** 0.4)) * clear;  // area already grows with size
      if (it.kind === 'heading') k *= 1.25;
      if (it.filled || it.kind === 'field') {
        const p = 16, a = mean(r0), b = mean([Math.max(0, r0[0] - p), Math.max(0, r0[1] - p), Math.min(w, r0[2] + p), Math.min(h, r0[3] + p)]);
        const grow = ((r0[2] - r0[0] + 2 * p) * (r0[3] - r0[1] + 2 * p)) / Math.max(1, (r0[2] - r0[0]) * (r0[3] - r0[1]));
        const pop = Math.min(1, (Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2])) * grow / Math.max(0.5, grow - 1));
        k += (it.kind === 'field' ? 0.3 : 1.3) * pop;
      }
      if (it.side) k *= 0.6;
    }
    it.rects.forEach((r, i) => { const f = it.kind === 'text' ? 1 / (1 + 0.35 * i) : 1; inside(r, (q) => { T[q] = Math.max(T[q], k * f); }); });
  }
  // 3. where it sits: higher and slightly left of centre is seen earlier
  let V = new Float32Array(n), total = 0;
  for (let y = 0; y < gh; y++) for (let x = 0; x < gw; x++) {
    const q = y * gw + x, dx = (x / gw - 0.42) / (w < 600 ? 1.2 : 0.62);
    V[q] = Math.exp(-dx * dx) * Math.exp(-0.75 * y / gh) * (0.12 * S[q] + T[q] * (0.45 + 0.55 * S[q]));
  }
  V = blur(V, 1);
  let top = 0; for (let q = 0; q < n; q++) { total += V[q]; top = Math.max(top, V[q]); }
  const items = data.items.map((it) => {
    let m = 0, peak = 0; const used = new Set();
    for (const r of it.rects) inside(r, (q) => { if (!used.has(q)) { used.add(q); m += V[q]; peak = Math.max(peak, V[q]); } });
    const xs = it.rects[0];
    return { ...it, share: 100 * m / (total || 1), peak, mass: m, cx: (xs[0] + xs[2]) / 2, cy: (xs[1] + xs[3]) / 2 };
  });
  // 4. first looks: strongest pull from where the eye is now, then that spot is spent
  const looks = [], left = items.filter((i) => i.mass > 0);
  let ex = w * 0.4, ey = h * 0.25;
  while (looks.length < 8 && left.length) {
    let best = 0, bv = -1;
    left.forEach((it, i) => { const dist = Math.hypot(it.cx - ex, it.cy - ey) / Math.hypot(w, h), v = Math.sqrt(it.mass) * it.peak * Math.exp(-1.2 * dist); if (v > bv) { bv = v; best = i; } });
    const it = left.splice(best, 1)[0]; looks.push(items.indexOf(it)); ex = it.cx; ey = it.cy;
  }
  // 5. the picture
  const small = document.createElement('canvas'); small.width = gw; small.height = gh;
  const sg = small.getContext('2d'), im = sg.createImageData(gw, gh), F = blur(V, 2);
  let ft = 0; for (let q = 0; q < n; q++) ft = Math.max(ft, F[q]);
  for (let q = 0; q < n; q++) { const t = Math.sqrt(F[q] / (ft || 1)); im.data.set([255, Math.round(225 * Math.max(0, 1.5 * t - 0.5)), 30, Math.round(205 * Math.max(0, t - 0.18) / 0.82)], q * 4); }
  sg.putImageData(im, 0, 0);
  g.fillStyle = 'rgba(12,12,16,.45)'; g.fillRect(0, 0, w, h);
  g.imageSmoothingQuality = 'high'; g.drawImage(small, 0, 0, gw, gh, 0, 0, gw * C, gh * C);
  g.font = '600 15px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  looks.slice(0, 5).forEach((i, k) => { const r = items[i].rects[0], x = Math.max(14, r[0]), y = Math.max(14, r[1]);
    g.beginPath(); g.arc(x, y, 13, 0, 7); g.fillStyle = '#fff'; g.fill(); g.fillStyle = '#111'; g.fillText(k + 1, x, y + 1); });
  return { w, h, hasH1: data.hasH1, looks, png: cv.toDataURL('image/jpeg', 0.82),
    items: items.map(({ mass, cx, cy, ...it }) => ({ ...it, share: +it.share.toFixed(2), peak: +it.peak.toFixed(4) })) };
}
"""

FRAME = """<!doctype html><meta charset="utf-8"><body style="margin:0;background:#202020">
<iframe id="f" src="{src}" style="border:0;display:block;width:{w}px;height:{h}px"></iframe><pre id="r"></pre>
<script>{js}
const f = document.getElementById('f');
f.addEventListener('load', () => setTimeout(async () => {{
  let r;
  try {{ await f.contentDocument.fonts.ready; }} catch (x) {{}}
  try {{
    const e = f.contentDocument.documentElement; e.style.scrollbarWidth = 'none'; e.style.scrollBehavior = 'auto';
    f.contentWindow.scrollTo(0, {top});
    r = collect(f.contentWindow, {targets});
  }} catch (x) {{ r = {{ error: String(x) }}; }}
  document.getElementById('r').textContent = '@@' + JSON.stringify(r) + '@@';
}}, 700));</script></body>"""

HEAT = """<!doctype html><meta charset="utf-8"><body><pre id="r"></pre><script>{js}
const i = new Image();
i.onload = () => {{ let r; try {{ r = score(i, {data}); }} catch (x) {{ r = {{ error: String(x) }}; }}
  document.getElementById('r').textContent = '@@' + JSON.stringify(r) + '@@'; }};
i.src = '/__attention/shot.png';</script></body>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    """Serves the page's folder, or passes requests on to a running site, plus the two measuring pages."""

    def __init__(self, *args, pages: dict, origin: str = "", **kw):
        self.pages, self.origin = pages, origin
        super().__init__(*args, **kw)

    def log_message(self, *args):
        pass

    def reply(self, code: int, kind: str, body: bytes) -> None:
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        try:
            if path in self.pages:
                kind, body = self.pages[path]
                self.reply(200, kind, body)
            elif self.origin:
                req = urllib.request.Request(self.origin + self.path, headers={
                    "User-Agent": "Mozilla/5.0 (ui-guru attention map)", "Accept": self.headers.get("Accept", "*/*")})
                try:
                    with urllib.request.urlopen(req, timeout=20) as r:
                        self.reply(r.status, r.headers.get("Content-Type", "application/octet-stream"), r.read())
                except urllib.error.HTTPError as e:
                    self.reply(e.code, e.headers.get("Content-Type", "text/plain"), e.read())
                except OSError:
                    self.reply(502, "text/plain", b"no answer from the site")
            else:
                super().do_GET()
        except (ConnectionError, BrokenPipeError):
            pass


def script_json(value) -> str:
    return json.dumps(value).replace("</", "<\\/")


def measure(target: str, widths: list[int], targets: list[str], root: Path | None, screen: int, wait: int) -> list[dict]:
    browser = find_browser()
    if not browser:
        raise RuntimeError("no Chrome, Edge or Chromium found: attention was not measured")
    origin, pages = "", {}
    if target.startswith(("http://", "https://")):
        u = urlsplit(target)
        origin, rel = f"{u.scheme}://{u.netloc}", (u.path or "/") + (f"?{u.query}" if u.query else "")
        base = Path(tempfile.gettempdir())
    else:
        page = Path(target).resolve()
        base = (root or page.parent).resolve()
        try:
            rel = "/" + quote(page.relative_to(base).as_posix())
        except ValueError:
            raise RuntimeError("page is outside --root: attention was not measured")
    port = free_port()
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=str(base), pages=pages, origin=origin))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    tmp = Path(tempfile.mkdtemp(prefix="ui-guru-attention-"))
    results = []

    def chrome(page: str, w: int, h: int, *extra: str) -> str:
        args = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--no-default-browser-check",
                f"--user-data-dir={tmp / 'profile'}", "--force-device-scale-factor=1", f"--window-size={max(w, MIN_WINDOW)},{h + 160}",
                f"--virtual-time-budget={wait}", "--force-prefers-reduced-motion", *extra, f"http://127.0.0.1:{port}{page}"]
        try:
            return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120).stdout
        except subprocess.TimeoutExpired:
            return ""

    def result(dom: str, what: str) -> dict:
        m = re.search(r"@@(\{.*\})@@", dom, re.S)
        d = json.loads(htmllib.unescape(m.group(1))) if m else {"error": "the page did not finish loading"}
        if d.get("error"):
            raise RuntimeError(f"{what}: {d['error']}")
        return d

    try:
        for w in widths:
            h = FOLD[w < 600]
            frame = FRAME.format(src=htmllib.escape(rel, quote=True), w=w, h=h, js=COLLECT_JS, top=(screen - 1) * h, targets=script_json(targets))
            pages["/__attention/frame"] = ("text/html; charset=utf-8", frame.encode("utf-8"))
            shot = tmp / f"{w}.png"
            chrome("/__attention/frame", w, h, "--dump-dom")  # fill the cache, so fonts are the same in both runs below
            data = result(chrome("/__attention/frame", w, h, "--dump-dom"), "reading the page")
            chrome("/__attention/frame", w, h, f"--screenshot={shot}")
            if not shot.is_file():
                raise RuntimeError("the screenshot failed: attention was not measured")
            pages["/__attention/shot.png"] = ("image/png", shot.read_bytes())
            pages["/__attention/heat"] = ("text/html; charset=utf-8", HEAT.format(js=SCORE_JS, data=script_json(data)).encode("utf-8"))
            results.append(result(chrome("/__attention/heat", w, h, "--dump-dom"), "scoring the page"))
    finally:
        httpd.shutdown()
        httpd.server_close()
        shutil.rmtree(tmp, ignore_errors=True)
    return results


def label(it: dict) -> str:
    return f'{it["kind"]} "{it["text"][:40]}"' if it["text"] else f'{it["kind"]} {it["sel"]}'


def judge(r: dict, asked: bool, screen: int) -> dict:
    """Pick the main thing and say what competes with it."""
    items, first = r["items"], r["looks"]
    wins = [i for i, it in enumerate(items) if it["target"]] if asked else [i for i, it in enumerate(items) if it["main"]]
    if not wins and not asked:
        filled = [i for i, it in enumerate(items) if it["kind"] == "action" and it["filled"] and not it["side"]]
        wins = [max(filled, key=lambda i: items[i]["share"])] if filled else []
    found = []

    def warn(kind: str, msg: str, level: str = "WARN") -> None:
        found.append({"level": level, "kind": kind, "message": msg})

    main = max(wins, key=lambda i: items[i]["share"]) if wins else None
    if main is None:
        if asked or screen == 1:
            warn("no-action", "the target is not on this screen" if asked else "no filled main action on the first screen")
    else:
        m = items[main]
        if main not in first[:5]:
            before = [label(items[i]) for i in first[:3]]
            warn("late", f"{label(m)} is not among the first five looks; these come first: {'; '.join(before)}")
        word = m["text"].split()[0].lower() if m["text"] else "-"

        def twin(it: dict) -> bool:  # the same call to action repeated in the header
            return it["side"] and it["text"].lower().startswith(word)

        rivals = [it for i, it in enumerate(items) if i not in wins and it["kind"] == "action" and it["filled"] and it["peak"] >= 0.85 * m["peak"] and not twin(it)]
        if m["kind"] == "action" and rivals:
            warn("rival", f"{label(max(rivals, key=lambda it: it['peak']))} pulls about as hard as {label(m)}: make one of them quiet")
        louder = [it for i, it in enumerate(items) if i not in wins and it["side"] and it["share"] > m["share"] and not twin(it)]
        if louder:
            warn("loud-side", f"{label(louder[0])} in the header, footer or sidebar gets more than {label(m)}")
    h1 = [i for i, it in enumerate(items) if it["tag"] == "H1"]
    if screen == 1 and r["hasH1"] and not set(h1) & set(first[:3]):
        warn("headline", "the h1 is not among the first three looks" if h1 else "the h1 is not on the first screen")
    if items and max(it["share"] for it in items) < 6:
        warn("scattered", "no element gets more than 6%: nothing leads", "NOTE")
    return {"main": main, "main_share": round(sum(items[i]["share"] for i in wins), 2), "found": found}


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pages", nargs="+")
    ap.add_argument("--target", action="append", default=[], metavar="SELECTOR")
    ap.add_argument("--widths", default="1440,390")
    ap.add_argument("--screen", type=int, default=1)
    ap.add_argument("--root")
    ap.add_argument("--out", default=".ui-guru/attention")
    ap.add_argument("--save", metavar="NAME")
    ap.add_argument("--against", metavar="NAME")
    ap.add_argument("--no-image", action="store_true")
    ap.add_argument("--wait", type=int, default=4000)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    for p in a.pages:
        if not p.startswith(("http://", "https://")) and not Path(p).is_file():
            print(f"attention_map: {p} is not a file or a URL")
            return 2
    if any(n and not re.fullmatch(r"[\w-]+", n) for n in (a.save, a.against)):
        print("attention_map: --save and --against take a plain name (letters, digits, - and _)")
        return 2
    out, old = Path(a.out), {}
    if a.against:
        f = out / f"{a.against}.json"
        if not f.is_file():
            print(f"attention_map: nothing saved as {a.against} (run with --save {a.against} first)")
            return 2
        old = json.loads(f.read_text(encoding="utf-8"))
    widths = [int(x) for x in a.widths.split(",") if x.strip()]
    report, saved = [], {}
    for n, page in enumerate(a.pages):
        try:
            results = measure(page, widths, a.target, Path(a.root) if a.root else None, max(1, a.screen), a.wait)
        except RuntimeError as e:
            print(f"NOTE  {page}: {e}")
            continue
        for r in results:
            r.update(judge(r, bool(a.target), a.screen), page=page)
            png = base64.b64decode(r.pop("png").split(",", 1)[1])
            if not a.no_image:
                name = re.sub(r"[^\w-]+", "-", Path(urlsplit(page).path).stem or "home").strip("-") or "home"
                img = out / f"{a.save or name}{f'-{n + 1}' if len(a.pages) > 1 else ''}-{r['w']}{f'-screen{a.screen}' if a.screen > 1 else ''}.jpg"
                out.mkdir(parents=True, exist_ok=True)
                img.write_bytes(png)
                r["image"] = str(img)
            report.append(r)
            if n == 0:
                saved[str(r["w"])] = {"main": r["main_share"], "items": {f"{it['sel']}|{it['text']}": it["share"] for it in r["items"]}}
    if a.save and saved:
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{a.save}.json").write_text(json.dumps(saved, indent=1), encoding="utf-8")
    if a.json:
        print(json.dumps(report, indent=1))
        return 0
    for r in report:
        items, was = r["items"], old.get(str(r["w"]), {})
        print(f"UI GURU ATTENTION (estimate): {r['page']} at {r['w']}px")
        print("  first looks: " + "  >  ".join(f"{k + 1} {label(items[i])}" for k, i in enumerate(r["looks"][:5])))
        if r["main"] is not None:
            change = f", was {was['main']:.1f}% ({r['main_share'] - was['main']:+.1f})" if was else ""
            print(f"  main thing:  {label(items[r['main']])}: {r['main_share']:.1f}% of this screen{change}")
        for it in sorted(items, key=lambda it: -it["share"])[:8]:
            prev = was.get("items", {}).get(f"{it['sel']}|{it['text']}")
            print(f"  {it['share']:5.1f}%  {label(it)}  ({it['sel']})" + (f"  {it['share'] - prev:+.1f}" if prev is not None else ""))
        for f in r["found"]:
            print(f"{f['level']:5} {f['kind']:10} @{r['w']}px  {f['message']}")
        if r.get("image"):
            print(f"  heatmap: {r['image']}")
        print()
    if len(a.pages) > 1:
        for w in widths:
            rows = sorted((r for r in report if r["w"] == w), key=lambda r: -r["main_share"])
            if rows:
                print(f"{w}px, share on the main thing: " + "; ".join(f"{r['page']} {r['main_share']:.1f}%" for r in rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
