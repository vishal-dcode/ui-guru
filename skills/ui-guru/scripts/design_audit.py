#!/usr/bin/env python3
"""UI Guru design audit: the numbers a designer counts on a second look. Standard library only.

It reads every stylesheet and <style> block in the pages you give it and reports how many
colours, hues, font families, font sizes, weights, radius values and off-grid spacing values the
page really uses, and how often a raw value bypasses the tokens. Each WARN is a place where the
system leaks (references/refine.md).

Usage:
  python design_audit.py index.html            one page (and the local CSS it links)
  python design_audit.py site/                 every .html and .css under a folder
  python design_audit.py site/ --json          machine-readable
  python design_audit.py site/ --strict        exit 1 when there is any WARN

Exit: 0 (report only), 1 with --strict and a WARN, 2 on bad input.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contrast import parse  # noqa: E402

SKIP_DIRS = {"node_modules", ".git", ".ui-guru", "dist", "build", ".next", "vendor"}
COLOUR_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b|(?:rgba?|hsla?|oklch)\([^()]*\)")
GENERIC_FAMILIES = {"serif", "sans-serif", "monospace", "system-ui", "cursive", "ui-sans-serif",
                    "ui-serif", "ui-monospace", "emoji", "inherit", "initial", "unset", "-apple-system",
                    "blinkmacsystemfont", "apple color emoji", "segoe ui emoji", "segoe ui symbol"}

# thresholds: above these the page reads as unsure (references/refine.md)
# references/layout.md section 2; small controls may also use any even step up to 24px
SCALE = {2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128, 160, 200}

LIMITS = {"hues": 4, "families": 3, "sizes": 8, "weights": 4, "radii": 5, "raw_colours": 6, "off_grid": 0}


def is_palette_colour(key: str) -> bool:
    """Opaque colours other than pure white and black: overlays and veils are not palette."""
    if key in ("#fff", "#ffffff", "#000", "#000000", "#0000", "#fff0"):
        return False
    try:
        return parse(key)[3] >= 0.99
    except (ValueError, IndexError):
        return False


def srgb_to_oklch(r: float, g: float, b: float) -> tuple[float, float, float]:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = lin(r), lin(g), lin(b)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    B = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(A, B), math.degrees(math.atan2(B, A)) % 360


def collect(target: Path) -> list[tuple[Path, str]]:
    """(file, css text) pairs: .css files, <style> blocks and style="" attributes."""
    files: list[Path] = []
    if target.is_dir():
        for f in sorted(target.rglob("*")):
            if f.suffix.lower() in (".css", ".html", ".htm") and not SKIP_DIRS & set(f.parts):
                files.append(f)
    else:
        files.append(target)
        if target.suffix.lower() in (".html", ".htm"):
            src = target.read_text(encoding="utf-8", errors="replace")
            for href in re.findall(r'<link[^>]+href="([^"]+\.css)[^"]*"', src):
                if not href.startswith(("http:", "https:", "//")):
                    f = (target.parent / href).resolve()
                    if f.is_file():
                        files.append(f)
    out = []
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        if f.suffix.lower() == ".css":
            out.append((f, text))
        else:
            css = "\n".join(re.findall(r"<style\b[^>]*>(.*?)</style>", text, re.S | re.I))
            css += "\n" + "\n".join(f"x{{{s}}}" for s in re.findall(r'\sstyle="([^"]*)"', text))
            out.append((f, css))
    # foundation.css holds the kit's default tokens: read it last so the page's own tokens win
    out.sort(key=lambda fc: fc[0].name == "foundation.css")
    return out


def declarations(css: str):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for m in re.finditer(r"(?<![\w-])(--[\w-]+|[a-zA-Z][\w-]*)\s*:\s*([^;{}]+)", css):
        yield m.group(1).strip().lower(), m.group(2).strip()


def audit(target: Path, hue_limit: int = LIMITS["hues"]) -> dict:
    colours: dict[str, int] = {}
    raw_colour_uses: dict[str, int] = {}
    families: set[str] = set()
    font_tokens_seen: set[str] = set()
    sizes: set[str] = set()
    weights: set[str] = set()
    radii: set[str] = set()
    off_grid: list[str] = []
    for f, css in collect(target):
        for prop, val in declarations(css):
            is_token = prop.startswith("--")
            for c in COLOUR_RE.findall(val):
                key = re.sub(r"\s+", " ", c.lower())
                colours[key] = colours.get(key, 0) + 1
                if not is_token and prop not in ("box-shadow", "text-shadow", "filter", "mask", "mask-image")                         and is_palette_colour(key):
                    raw_colour_uses[key] = raw_colour_uses.get(key, 0) + 1
            if prop == "font-family" or re.fullmatch(r"--font[\w-]*", prop):
                if is_token and prop in font_tokens_seen:
                    continue  # a default token the page already redefined (kit default stacks)
                if is_token:
                    font_tokens_seen.add(prop)
                first = val.split(",")[0].strip().strip("'\"").lower()
                if first and "var(" not in first and first not in GENERIC_FAMILIES:
                    families.add(first)
            elif prop == "font-size" and "var(" not in val and re.fullmatch(r"[\d.]+(px|rem)", val.lower()):
                sizes.add(val.lower())  # cqw/em sizes scale with a container or parent: their own system
            elif prop == "font-weight" and "var(" not in val:
                weights.add(val.lower())
            elif prop == "font" and "var(" not in val:
                m = re.search(r"\b([1-9]00)\b", val)
                if m:
                    weights.add(m.group(1))
            elif re.fullmatch(r"--w-[\w-]+", prop) and re.fullmatch(r"[1-9]00", val):
                weights.add(val)
            if (prop.startswith("border") and prop.endswith("radius")) and "var(" not in val:
                v = val.lower()
                if v not in ("0", "0px", "50%", "999px", "9999px", "100vmax", "inherit", "100%")                         and not re.search(r"%|/|cqw|em\b|vw", v):  # blob shapes and container-scaled radii
                    radii.add(v)
            if re.fullmatch(r"(margin|padding|gap|row-gap|column-gap)(-[a-z-]+)?", prop):
                fixed = re.sub(r"(clamp|calc|min|max)\([^()]*(\([^()]*\)[^()]*)*\)", "", val)  # fluid values are ranges
                for n in re.findall(r"(?<![\w.-])(\d+(?:\.\d+)?)px", fixed):
                    x = float(n)
                    if (x <= 24 and x % 2) or (x > 24 and x not in SCALE):
                        off_grid.append(f"{f.name}: {prop}: {val}")
                        break

    hue_groups: set[int] = set()
    max_chroma = 0.0
    for c in colours:
        try:
            r, g, b, a = parse(c)
        except (ValueError, IndexError):
            continue
        if a < 0.5:
            continue
        L, C, H = srgb_to_oklch(r, g, b)
        if C >= 0.1 and 0.2 < L < 0.97:
            hue_groups.add(int(H // 30))
        max_chroma = max(max_chroma, C)

    checks = [
        ("hues", len(hue_groups), "hue groups (30 deg) among saturated colours: an accent, one partner, red and green"),
        ("families", len(families), "font families: two, three with a mono"),
        ("sizes", len(sizes), "raw font sizes outside the type scale tokens"),
        ("weights", len(weights), "font weights in use"),
        ("radii", len(radii), "raw radius values outside the --r-* tokens"),
        ("raw_colours", len(raw_colour_uses), "distinct colours written raw instead of as tokens"),
        ("off_grid", len(off_grid), "spacing values off the 4px grid"),
    ]
    rows = [{"metric": k, "value": v, "limit": lim, "status": "WARN" if v > lim else "OK", "note": n}
            for k, v, n in checks for lim in [hue_limit if k == "hues" else LIMITS[k]]]
    bold = max_chroma >= 0.14
    rows.append({"metric": "accent_chroma", "value": round(max_chroma, 3), "limit": 0.14,
                 "status": "OK" if bold or not colours else "WARN",
                 "note": "strongest OKLCH chroma: under 0.14 the palette reads timid; one bold accent"})
    return {"target": str(target), "rows": rows,
            "detail": {"families": sorted(families), "sizes": sorted(sizes), "weights": sorted(weights),
                       "radii": sorted(radii), "raw_colours": sorted(raw_colour_uses, key=lambda k: -raw_colour_uses[k])[:12],
                       "off_grid": off_grid[:12]}}


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--hues", type=int, default=LIMITS["hues"],
                    help="hue groups allowed (raise it only for a multi-colour style named in the plan)")
    a = ap.parse_args(argv)
    t = Path(a.target)
    if not t.exists():
        print(f"not found: {t}", file=sys.stderr)
        return 2
    res = audit(t, a.hues)
    warns = [r for r in res["rows"] if r["status"] == "WARN"]
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"UI GURU DESIGN AUDIT: {t}")
        for r in res["rows"]:
            print(f"{r['status']:<5} {r['metric']:<14} {str(r['value']):>6} (limit {r['limit']})  {r['note']}")
        d = res["detail"]
        for key in ("families", "weights", "radii", "sizes", "raw_colours", "off_grid"):
            row = next((r for r in res["rows"] if r["metric"] == key), None)
            if row and row["status"] == "WARN" and d[key]:
                print(f"  {key}: " + "; ".join(d[key]))
        print(f"{len(warns)} warnings")
    return 1 if (a.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
