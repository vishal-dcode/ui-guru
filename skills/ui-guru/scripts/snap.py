#!/usr/bin/env python3
"""UI Guru screenshots: headless Chrome or Edge at several widths. Standard library only.

Usage:
  python snap.py <url | path/to/page.html> [--widths 1440,1024,768,390] [--height 2400]
                 [--out .ui-guru/shots] [--root DIR] [--motion] [--dark] [--wait 4000]

- Local files are served over a temporary http://127.0.0.1 server (ES modules do not load from
  file://). The server root is the page's folder unless --root is given (use --root when the page
  links to ../ files).
- Uses a throwaway browser profile, so it works while your own browser is open.
- Forces prefers-reduced-motion by default so scroll reveals are captured visible; pass --motion
  to capture with motion enabled. Reduced motion shows every reveal, so it cannot prove a reveal
  fires: scroll the page once with motion on in a real browser to check that.
- Scrollbars are hidden, but `scrollbar-gutter: stable` (foundation.css) still reserves about 15px
  on the right, so full-width bands stop short of the edge in shots of 1024px and wider. That strip
  is the reserved gutter, not a layout bug.
- Chrome's CLI captures the window, not the full page: --height sets the window height (tall enough
  for most pages; raise it for long pages).
- Browser: $CHROME_PATH, else Chrome, Edge, Chromium in their usual install locations.
Prints the PNG paths. Look at every one.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from urllib.parse import quote

CANDIDATES = [
    os.environ.get("CHROME_PATH", ""),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]
MIN_WINDOW = 520  # headless Chrome's smallest window is about 512px wide
NAMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome"]


def find_browser() -> str | None:
    for c in CANDIDATES:
        if c and Path(c).is_file():
            return c
    for n in NAMES:
        p = shutil.which(n)
        if p:
            return p
    return None


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Static files, plus a virtual /__snap_frame page that holds the target in an exact-width iframe."""

    def log_message(self, *args):  # silence
        pass

    def do_GET(self):
        if self.path.startswith("/__snap_frame"):
            from urllib.parse import parse_qs, urlparse
            q = parse_qs(urlparse(self.path).query)
            src, w, h = q.get("src", [""])[0], q.get("w", ["390"])[0], q.get("h", ["2400"])[0]
            from html import escape
            # onload hides the frame's own scrollbar (same-origin pages only) so the shot is the full width
            hide = ("try{this.contentDocument.documentElement.style.scrollbarWidth='none'}catch(e){}")
            body = (f'<!doctype html><body style="margin:0;background:#202020">'
                    f'<iframe src="{escape(src, quote=True)}" onload="{hide}" '
                    f'style="border:0;display:block;width:{int(w)}px;height:{int(h)}px">'
                    f'</iframe></body>').encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


def serve(root: Path) -> tuple[http.server.ThreadingHTTPServer, int]:
    port = free_port()
    handler = functools.partial(QuietHandler, directory=str(root))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target")
    ap.add_argument("--widths", default="1440,1024,768,390")
    ap.add_argument("--height", type=int, default=2400)
    ap.add_argument("--out", default=".ui-guru/shots")
    ap.add_argument("--root", default=None)
    ap.add_argument("--motion", action="store_true", help="do not force reduced motion")
    ap.add_argument("--dark", action="store_true", help="emulate prefers-color-scheme: dark")
    ap.add_argument("--wait", type=int, default=4000, help="virtual time budget in ms")
    a = ap.parse_args()

    browser = find_browser()
    if not browser:
        print("No Chrome, Edge or Chromium found. Set CHROME_PATH, or skip screenshots and say so in the report.")
        return 2

    httpd = None
    target = a.target
    if not target.startswith(("http://", "https://")):
        page = Path(target).resolve()
        if not page.is_file():
            print(f"Not found: {page}")
            return 2
        root = Path(a.root).resolve() if a.root else page.parent
        try:
            rel = page.relative_to(root)
        except ValueError:
            print(f"--root {root} does not contain {page}")
            return 2
        httpd, port = serve(root)
        target = f"http://127.0.0.1:{port}/" + quote(rel.as_posix())
        name = page.stem if page.stem != "index" else page.parent.name
    else:
        httpd, port = serve(Path(tempfile.gettempdir()))  # only for the narrow-width frame page
        name = target.split("//", 1)[1].strip("/").replace("/", "_").replace(":", "_")[:60] or "page"

    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    profile = tempfile.mkdtemp(prefix="ui-guru-snap-")
    shots = []
    try:
        for w in [int(x) for x in a.widths.split(",") if x.strip()]:
            png = out / f"{name}-{w}.png"
            url = target
            win_w = w
            if w < MIN_WINDOW:
                # Headless Chrome will not make a window narrower than about 512px, so a phone width
                # is rendered in an iframe of the exact width (the PNG has a dark margin on the right).
                url = f"http://127.0.0.1:{port}/__snap_frame?w={w}&h={a.height}&src={quote(target, safe='')}"
                win_w = MIN_WINDOW
            args = [
                browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                "--no-default-browser-check", f"--user-data-dir={profile}", "--force-device-scale-factor=1",
                f"--window-size={win_w},{a.height}", f"--virtual-time-budget={a.wait}", f"--screenshot={png}",
            ]
            if not a.motion:
                args.append("--force-prefers-reduced-motion")
            if a.dark:
                args.append("--blink-settings=preferredColorScheme=0")
            args.append(url)
            try:
                subprocess.run(args, check=False, timeout=120, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except subprocess.TimeoutExpired:
                print(f"timeout at {w}px")
                continue
            if png.is_file():
                shots.append(png)
                print(png)
            else:
                print(f"failed at {w}px")
    finally:
        if httpd:
            httpd.shutdown()
        shutil.rmtree(profile, ignore_errors=True)
    return 0 if shots else 1


if __name__ == "__main__":
    sys.exit(main())
