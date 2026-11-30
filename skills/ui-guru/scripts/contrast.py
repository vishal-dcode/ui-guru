#!/usr/bin/env python3
"""UI Guru contrast checker (WCAG 2.x contrast ratio). Standard library only.

Reads hex (#rgb, #rgba, #rrggbb, #rrggbbaa), rgb()/rgba(), hsl()/hsla() and oklch() colours.
Transparent foregrounds are composited over the background (and transparent backgrounds over
--base, default white) before measuring, the way a browser paints them.
Not parsed: var(), color-mix(), named colours other than black/white/transparent. Resolve those
first (the computed value in DevTools, or the literal token value).

Usage:
  python contrast.py --pairs "oklch(0.45 0.01 260):oklch(0.985 0.002 90)" "#767676:#fff"
  python contrast.py --tokens styles.css          # checks ink/ink-2/ink-3/accent pairs it finds
  python contrast.py --tokens references/styles/swiss-minimal.md
  python contrast.py --selftest

Pair targets: ink 4.5, ink-2 4.5, ink-3 4.5 (it is still text: dates, captions, footer links), accent-ink on accent 4.5, accent on
ground 3.0 (UI boundaries) and 4.5 if used as link text.
Exit code 1 when any pair fails its target.
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path

Color = tuple[float, float, float, float]  # sRGB gamma-encoded 0..1 + alpha


def _clamp(x: float) -> float:
    return 0.0 if x < 0 else 1.0 if x > 1 else x


# sRGB transfer curve (IEC 61966-2-1): a short linear toe, then a 2.4 power segment.
_TOE_ENC, _TOE_LIN, _SLOPE, _OFF, _EXP = 0.04045, 0.0031308, 12.92, 0.055, 2.4


def _lin(c: float) -> float:
    """Gamma-encoded sRGB channel -> linear light."""
    if c <= _TOE_ENC:
        return c / _SLOPE
    return ((c + _OFF) / (1 + _OFF)) ** _EXP


def _gam(c: float) -> float:
    """Linear light -> gamma-encoded sRGB channel, clamped into gamut."""
    c = _clamp(c)
    if c <= _TOE_LIN:
        return c * _SLOPE
    return (1 + _OFF) * c ** (1 / _EXP) - _OFF


def _num(tok: str, scale_pct: float = 1.0) -> float:
    tok = tok.strip()
    if tok.endswith("%"):
        return float(tok[:-1]) / 100.0 * scale_pct
    if tok.lower() == "none":
        return 0.0
    return float(tok)


def _split_args(inner: str) -> tuple[list[str], str | None]:
    inner = inner.replace(",", " ")
    alpha = None
    if "/" in inner:
        inner, alpha = inner.split("/", 1)
        alpha = alpha.strip()
    return inner.split(), alpha


# OKLab (Björn Ottosson, 2020): published matrices, rows applied to column vectors.
_LAB_TO_LMS = ((1.0, 0.3963377774, 0.2158037573),
               (1.0, -0.1055613458, -0.0638541728),
               (1.0, -0.0894841775, -1.2914855480))
_LMS_TO_RGB = ((4.0767416621, -3.3077115913, 0.2309699292),
               (-1.2684380046, 2.6097574011, -0.3413193965),
               (-0.0041960863, -0.7034186147, 1.7076147010))


def _apply(matrix, vec):
    return tuple(sum(w * v for w, v in zip(row, vec)) for row in matrix)


def oklch_to_srgb(L: float, C: float, H: float) -> tuple[float, float, float]:
    """OKLCH -> gamma-encoded sRGB; out-of-gamut channels are clamped."""
    hue = math.radians(H)
    lab = (L, C * math.cos(hue), C * math.sin(hue))
    lms = tuple(x ** 3 for x in _apply(_LAB_TO_LMS, lab))
    return tuple(_gam(x) for x in _apply(_LMS_TO_RGB, lms))


def hsl_to_srgb(h: float, s: float, l: float) -> tuple[float, float, float]:
    h = (h % 360) / 360
    def f(n: float) -> float:
        k = (n + h * 12) % 12
        a = s * min(l, 1 - l)
        return l - a * max(-1, min(k - 3, 9 - k, 1))
    return f(0), f(8), f(4)


def parse(value: str) -> Color:
    v = value.strip().lower().rstrip(";")
    if v in ("white", "#fff"):
        return (1, 1, 1, 1)
    if v == "black":
        return (0, 0, 0, 1)
    if v == "transparent":
        return (0, 0, 0, 0)
    if v.startswith("#"):
        hx = v[1:]
        if len(hx) in (3, 4):
            hx = "".join(ch * 2 for ch in hx)
        if len(hx) not in (6, 8):
            raise ValueError(f"bad hex colour: {value}")
        channels = [byte / 255 for byte in bytes.fromhex(hx)]
        return (*channels[:3], channels[3] if len(channels) == 4 else 1.0)
    m = re.fullmatch(r"(rgba?|hsla?|oklch)\((.*)\)", v)
    if not m:
        raise ValueError(f"cannot parse colour: {value} (resolve var()/color-mix() first)")
    fn, inner = m.group(1), m.group(2)
    if "var(" in inner or "calc(" in inner:
        raise ValueError(f"cannot parse colour with var()/calc(): {value}")
    parts, alpha = _split_args(inner)
    a = _num(alpha) if alpha is not None else (_num(parts[3]) if len(parts) > 3 else 1.0)
    if fn.startswith("rgb"):
        r, g, b = (_num(p, 255.0) / 255.0 if p.endswith("%") else float(p) / 255.0 for p in parts[:3])
        return (_clamp(r), _clamp(g), _clamp(b), _clamp(a))
    if fn.startswith("hsl"):
        h = float(parts[0].replace("deg", ""))
        s, l = _num(parts[1]), _num(parts[2])
        return (*hsl_to_srgb(h, s, l), _clamp(a))
    # oklch(L C H): L as 0..1 or %, C as number or % of 0.4, H in degrees
    L = _num(parts[0])
    C = _num(parts[1], 0.4) if parts[1].endswith("%") else _num(parts[1])
    H = float(parts[2].replace("deg", "")) if parts[2] != "none" else 0.0
    return (*oklch_to_srgb(L, C, H), _clamp(a))


def over(fg: Color, bg: Color) -> Color:
    a = fg[3]
    return (fg[0] * a + bg[0] * (1 - a), fg[1] * a + bg[1] * (1 - a), fg[2] * a + bg[2] * (1 - a), 1.0)


_LUMA = (0.2126, 0.7152, 0.0722)  # WCAG 2 relative luminance weights for R, G, B


def luminance(c: Color) -> float:
    return sum(w * _lin(x) for w, x in zip(_LUMA, c[:3]))


def ratio(fg_s: str, bg_s: str, base_s: str = "#ffffff") -> float:
    base = parse(base_s)
    bg = parse(bg_s)
    if bg[3] < 1:
        bg = over(bg, base)
    fg = parse(fg_s)
    if fg[3] < 1:
        fg = over(fg, bg)
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def split_pair(pair: str) -> tuple[str, str]:
    # split on the ':' that is outside parentheses
    depth = 0
    for i, ch in enumerate(pair):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == ":" and depth == 0:
            return pair[:i].strip(), pair[i + 1:].strip()
    raise ValueError(f'pair must be "fg:bg": {pair}')


COLOR_RE = r"(#[0-9a-fA-F]{3,8}\b|oklch\([^)]*\)|rgba?\([^)]*\)|hsla?\([^)]*\))"


def read_tokens(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    tokens: dict[str, str] = {}
    for m in re.finditer(r"--([a-z0-9-]+)\s*:\s*([^;\n]+)", text):
        name, val = m.group(1), m.group(2)
        c = re.search(COLOR_RE, val)
        if c and name not in tokens:  # first definition wins (the light/default palette)
            tokens[name] = c.group(1)
    return tokens


def token_pairs(tokens: dict[str, str]) -> list[tuple[str, str, str, str, float]]:
    ground = tokens.get("ground") or tokens.get("paper") or tokens.get("background")
    out = []
    if not ground:
        return out
    for name, target in (("ink", 4.5), ("ink-2", 4.5), ("ink-3", 4.5)):
        if name in tokens:
            out.append((f"{name} on ground", tokens[name], ground, ground, target))
    if "ground-2" in tokens:
        for name, target in (("ink", 4.5), ("ink-2", 4.5)):
            if name in tokens:
                out.append((f"{name} on ground-2", tokens[name], tokens["ground-2"], ground, target))
    if "accent" in tokens:
        out.append(("accent on ground (UI 3:1)", tokens["accent"], ground, ground, 3.0))
        if "accent-ink" in tokens:
            out.append(("accent-ink on accent", tokens["accent-ink"], tokens["accent"], ground, 4.5))
    return out


def report(rows: list[tuple[str, str, str, str, float]]) -> int:
    fails = 0
    for label, fg, bg, base, target in rows:
        try:
            r = ratio(fg, bg, base)
        except ValueError as e:
            print(f"SKIP  {label}: {e}")
            continue
        ok = r + 1e-9 >= target
        fails += 0 if ok else 1
        print(f"{'PASS' if ok else 'FAIL'}  {r:5.2f}:1  (needs {target}:1)  {label}  [{fg} on {bg}]")
    print(f"\n{len(rows) - fails} pass, {fails} fail")
    return 1 if fails else 0


def selftest() -> int:
    cases = [
        ("#000", "#fff", 21.0),
        ("#767676", "#fff", 4.54),
        ("#777", "#fff", 4.48),
        ("oklch(0 0 0)", "oklch(1 0 0)", 21.0),
        ("rgb(0 0 0 / 0.5)", "#fff", 3.98),
    ]
    bad = 0
    for fg, bg, want in cases:
        got = ratio(fg, bg)
        ok = abs(got - want) < 0.03
        bad += 0 if ok else 1
        print(f"{'ok ' if ok else 'BAD'} {fg} on {bg}: {got:.2f} (expected {want})")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pairs", nargs="*", help='"fg:bg" pairs (target 4.5 unless --min)')
    ap.add_argument("--tokens", nargs="*", help="CSS or Markdown files with --ground/--ink/... tokens")
    ap.add_argument("--min", type=float, default=4.5, help="target for --pairs (default 4.5)")
    ap.add_argument("--base", default="#ffffff", help="colour under transparent backgrounds")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    rows: list[tuple[str, str, str, str, float]] = []
    for p in a.pairs or []:
        fg, bg = split_pair(p)
        rows.append((p, fg, bg, a.base, a.min))
    status = 0
    if rows:
        status |= report(rows)
    for f in a.tokens or []:
        path = Path(f)
        print(f"\n== {path}")
        tr = token_pairs(read_tokens(path))
        if not tr:
            print("no --ground/--ink tokens found")
            continue
        status |= report(tr)
    if not rows and not a.tokens:
        ap.print_help()
    return status


if __name__ == "__main__":
    sys.exit(main())
