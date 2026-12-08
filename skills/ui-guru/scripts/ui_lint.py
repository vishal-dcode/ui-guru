#!/usr/bin/env python3
"""UI Guru lint: catches the AI-slop and craft errors that can be found in code.
Standard library only. Scans .html .htm .css .scss .js .jsx .ts .tsx .mjs .vue .svelte .astro.

Usage:
  python ui_lint.py <file or folder> [more paths] [--strict] [--quiet] [--json]

Levels:
  ERROR  breaks a house rule; fix it.
  WARN   likely wrong; fix it or justify it in the report.
--strict turns WARN into a failing exit code too.

Skips node_modules, dist, build, .next, .nuxt, .svelte-kit, .astro, out, coverage, vendor, .git,
*.min.* files and vendored library CSS (lenis.css). A line containing "ui-lint-ignore" is skipped
(say why in the report).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contrast import parse as parse_colour  # noqa: E402

EXTS = {".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".vue", ".svelte", ".astro"}
MARKUP = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
STYLE = {".css", ".scss"}
SKIP_DIRS = {"node_modules", "dist", "build", ".next", ".nuxt", ".svelte-kit", ".astro", "out", "coverage",
             "vendor", ".git", ".turbo", ".vercel", ".output", "__pycache__"}
SKIP_FILES = {"lenis.css"}

# Cream page grounds (house rule 14). Named colours that are cream by definition:
CREAM_NAMES = {"antiquewhite", "beige", "bisque", "blanchedalmond", "cornsilk", "floralwhite", "ivory", "lemonchiffon",
               "linen", "moccasin", "navajowhite", "oldlace", "papayawhip", "seashell", "wheat"}
# Custom properties that paint the page or its panels.
GROUND_TOKEN = re.compile(r"(?<![\w-])(--(?:ground|bg|background|surface|paper|cream|canvas|page)[\w-]*)\s*:\s*([^;]+)")
COLOUR = re.compile(r"#[0-9a-f]{3,8}\b|(?:oklch|rgba?|hsla?)\([^()]*\)|(?<![\w-])(?:%s)(?![\w-])" % "|".join(sorted(CREAM_NAMES)))


def is_cream(value: str) -> bool:
    """A light, warm, low-to-mid chroma colour: cream, beige, ivory, parchment, peach paper."""
    if value in CREAM_NAMES:
        return True
    try:
        red, green, blue, alpha = parse_colour(value)
    except (ValueError, IndexError):
        return False
    if alpha < 0.5:
        return False
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (red, green, blue))
    l, m, n = ((0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3),
               (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3),
               (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3))
    light = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * n
    a_ = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * n
    b_ = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * n
    chroma, hue = math.hypot(a_, b_), math.degrees(math.atan2(b_, a_)) % 360
    return light >= 0.88 and 0.0055 <= chroma <= 0.09 and 35 <= hue <= 115

BANNED_FONTS = {"inter", "inter tight", "inter variable", "roboto", "open sans", "poppins", "montserrat", "lato",
                "arial", "helvetica", "helvetica neue", "system-ui", "-apple-system", "blinkmacsystemfont",
                "segoe ui", "space grotesk", "playfair display", "sans-serif", "ui-sans-serif"}
# Words that stand in for a missing fact, grouped by what to write instead (references/copy.md section 5).
FILLER_WORDS = {
    "say what it actually does": [
        "elevate", "elevates", "unlock", "unlocks", "unleash", "empower", "empowers", "supercharge",
        "turbocharge", "streamline", "streamlines", "revolutionize", "revolutionise", "reimagine",
        "reimagined", "leverage", "harness", "spearhead", "foster", "embark", "delve"],
    "name the quality you can measure": [
        "seamless", "seamlessly", "effortless", "effortlessly", "powerful", "robust", "cutting-edge",
        "state-of-the-art", "world-class", "best-in-class", "next-level", "next-generation",
        "game-changing", "revolutionary", "transformative", "unparalleled", "unrivalled", "unmatched",
        "innovative", "holistic"],
    "use the plain noun": [
        "tapestry", "testament to", "realm", "beacon", "paradigm", "synergy", "myriad", "plethora",
        "interplay", "game-changer", "multifaceted"],
    "show the detail instead of praising it": [
        "meticulous", "meticulously", "intricate", "bespoke", "nestled", "boasts", "garner"],
}
# Stock lines as patterns, so their common variants are caught too.
STOCK_PATTERNS = [
    r"in today's (?:fast-paced|digital|ever-changing|modern) world",
    r"meet \w+, your (?:ai-powered|all-in-one|new) ",
    r"take your [\w\s]{1,30} to the next level",
    r"\byour [\w-]+(?: [\w-]+)?, reimagined",
    r"get started in (?:minutes|seconds)",
    r"in (?:just )?a few (?:clicks|taps)",
    r"unlock (?:the|your) (?:power|potential|full potential) of",
    r"trusted by (?:teams|companies|brands|thousands|[\d,]+\+?) ",
    r"loved by (?:thousands|millions|teams|[\d,]+\+?)",
    r"join (?:thousands|millions|over [\d,]+) of",
    r"all-in-one (?:platform|solution|tool|workspace)",
    r"(?:built|designed) for teams of all sizes",
    r"integrates with the tools you already use",
    r"the future of [\w\s-]{1,40} is here",
    r"ready to get started\?",
    r"what are you waiting for\?",
]
FLOAT_HINTS = ("menu", "popover", "dialog", "modal", "toast", "tooltip", "dropdown", "mk", "sheet", "drawer",
               "float", "pop", "overlay", "dragging", "lightbox", "command", "cmdk", "sonner", "select-content",
               "switch", "thumb", "segment", "active", "chip", "sticker", "device", "frame", "window", "phone")
ICON_LIBS = {
    "phosphor": r"@phosphor-icons/|phosphor-svelte|class=\"ph[ -]",
    "lucide": r"lucide-react|lucide-vue|lucide-svelte|@lucide/|data-lucide",
    "hugeicons": r"@hugeicons/",
    "tabler": r"@tabler/icons",
    "iconoir": r"iconoir",
    "material-symbols": r"material-symbols|Material\+Symbols",
    "radix-icons": r"@radix-ui/react-icons",
    "remix": r"remixicon|class=\"ri-",
    "heroicons": r"@heroicons/",
    "font-awesome": r"font-awesome|fontawesome|class=\"fa[srb]? fa-",
}


@dataclass
class Finding:
    level: str
    rule: str
    file: str
    line: int
    message: str


class Linter:
    def __init__(self) -> None:
        self.findings: list[Finding] = []
        self.has_motion = False
        self.has_reduced_motion = False
        self.icon_libs: dict[str, str] = {}
        self.uses_motion_lib = False
        self.has_js_reduced = False
        self.board_hint: tuple[str, int, str] | None = None
        self.has_drag = False
        self.files = 0

    def add(self, level: str, rule: str, path: Path, line: int, msg: str) -> None:
        self.findings.append(Finding(level, rule, str(path), line, msg))

    # ---------- helpers ----------
    @staticmethod
    def line_of(text: str, idx: int) -> int:
        return text.count("\n", 0, idx) + 1

    def each(self, pattern: str, text: str, flags: int = 0):
        for m in re.finditer(pattern, text, flags):
            yield m, self.line_of(text, m.start())

    @staticmethod
    def ignored(text: str, line: int) -> bool:
        lines = text.splitlines()
        return 0 < line <= len(lines) and "ui-lint-ignore" in lines[line - 1]

    # ---------- CSS context walk ----------
    def css_rules(self, css: str):
        """Yield (selector, body, block_stack, offset) for innermost rules, tracking @media context."""
        stack: list[str] = []
        i, n = 0, len(css)
        css_nc = re.sub(r"/\*.*?\*/", lambda m: " " * len(m.group(0)), css, flags=re.S)
        start = 0
        while i < n:
            ch = css_nc[i]
            if ch == "{":
                prelude = css_nc[start:i].strip()
                # find matching close if this block has no nested braces
                j = css_nc.find("}", i)
                k = css_nc.find("{", i + 1)
                if j != -1 and (k == -1 or j < k) and not prelude.startswith("@"):
                    yield prelude, css_nc[i + 1:j], list(stack), i + 1
                    i = j + 1
                    start = i
                    continue
                stack.append(prelude)
                i += 1
                start = i
                continue
            if ch == "}":
                if stack:
                    stack.pop()
                i += 1
                start = i
                continue
            if ch == ";" and not stack:
                start = i + 1
            i += 1

    def lint_css(self, path: Path, css: str, base_offset: int = 0, full: str | None = None) -> None:
        full = full if full is not None else css
        if re.search(r"@keyframes|animation\s*:|transition\s*:", css):
            self.has_motion = True
        if "prefers-reduced-motion" in css:
            self.has_reduced_motion = True
        shadow_count = 0
        menu_scale_line = 0
        for sel, body, stack, off in self.css_rules(css):
            line = self.line_of(full, base_offset + off)
            sel_l = sel.lower()
            ctx = " ".join(stack).lower()
            body_l = body.lower()
            if self.ignored(full, line):
                continue
            # cream / beige page ground
            grounds = [(gm.group(1), gm.group(2)) for gm in GROUND_TOKEN.finditer(body_l)]
            if re.search(r"(?:^|,)\s*(?::root|html|body)(?![\w-])[^,\s>]*\s*(?:,|$)", sel_l):
                grounds += [("background", gm.group(1)) for gm in
                            re.finditer(r"(?<![-\w])background(?:-color)?\s*:\s*([^;]+)", body_l)]
            for name, value in grounds:
                hit = next((c for c in COLOUR.findall(value) if is_cream(c)), None)
                if hit:
                    self.add("WARN", "cream-ground", path, line,
                             f"cream ground {hit} ({name}) in `{sel[:60]}`: use a near-white (chroma under 0.005), a deep "
                             "colour or a saturated field, unless the user asked for cream (house rule 14)")
                    break
            # transition: all
            if re.search(r"transition(-property)?\s*:\s*all\b", body_l):
                self.add("ERROR", "transition-all", path, line, f"`transition: all` in `{sel[:60]}`: list the properties")
            # ease-in on UI (not ease-in-out)
            if re.search(r"(transition|animation)(-timing-function)?\s*:[^;]*(?<![-\w])ease-in(?![-\w])", body_l):
                self.add("ERROR", "ease-in", path, line, f"ease-in in `{sel[:60]}`: enter with ease-out, move with ease-in-out")
            # weak keyword easing
            elif re.search(r"(transition|animation)(-timing-function)?\s*:[^;]*(?<![-\w])ease(?![-\w])", body_l):
                self.add("WARN", "keyword-ease", path, line, f"CSS `ease` keyword in `{sel[:60]}`: use a token curve (--ease-out)")
            # scale(0)
            if re.search(r"scale\(\s*0\s*\)|scale\s*:\s*0(?![.\d])", body_l):
                self.add("ERROR", "scale-0", path, line, f"scale(0) in `{sel[:60]}`: start from 0.9 to 0.97 with opacity 0")
            # ellipsis that can never show
            if re.search(r"text-overflow\s*:\s*ellipsis", body_l):
                clipped = re.search(r"overflow(-x)?\s*:\s*(hidden|clip)", body_l)
                one_line = re.search(r"white-space\s*:\s*nowrap|line-clamp\s*:", body_l)
                if not (clipped and one_line):
                    self.add("WARN", "ellipsis-incomplete", path, line,
                             f"text-overflow in `{sel[:60]}` needs overflow: hidden + white-space: nowrap "
                             "(and min-width: 0 on flex children): use .truncate (references/layout.md §11)")
            # a bare `1fr` track can grow past the viewport (min-width: auto): the grid blow-out
            for gm in re.finditer(r"grid-template-columns\s*:\s*([^;]+)", body_l):
                val = re.sub(r"minmax\([^()]*\)", "", gm.group(1))
                if re.search(r"(?<![\w.-])\d*\.?\d+fr\b", val):
                    self.add("WARN", "grid-1fr", path, line,
                             f"bare `fr` track in `{sel[:60]}`: write minmax(0, 1fr) so long text, code or a wide "
                             "table cannot push the page wider than the screen (references/layout.md §11)")
            # an opaque grey hex border goes muddy on any other ground: borders are alpha (references/ux-details.md)
            for bm in re.finditer(r"(?<![-\w])border(?:-(?:top|right|bottom|left))?(?:-color)?\s*:\s*([^;]+)", body_l):
                for hx in re.findall(r"#([0-9a-f]{6}|[0-9a-f]{3})(?![0-9a-f])", bm.group(1)):
                    h = hx if len(hx) == 6 else "".join(c * 2 for c in hx)
                    r_, g_, b_ = (int(h[i:i + 2], 16) for i in (0, 2, 4))
                    if max(r_, g_, b_) - min(r_, g_, b_) <= 12 and 150 <= (r_ + g_ + b_) / 3 <= 245:
                        self.add("WARN", "border-grey-hex", path, line,
                                 f"grey hex border #{hx} in `{sel[:60]}`: use var(--line) or an alpha colour "
                                 "(oklch(0 0 0 / 0.12)) so it holds on any ground")
                        break
            # a menu or popover that scales needs transform-origin at its trigger
            if not menu_scale_line and re.search(r"menu|popover|dropdown|tooltip|listbox", sel_l) and re.search(r"scale\(", body_l):
                menu_scale_line = line
            # rings used as edges
            for sm in re.finditer(r"box-shadow\s*:\s*([^;]+)", body_l):
                val = sm.group(1)
                layers = re.split(r",(?![^(]*\))", val)
                is_focus = "focus" in sel_l
                is_autofill = "autofill" in sel_l
                for layer in layers:
                    lay = layer.strip()
                    if lay in ("none", "", "inherit", "initial", "unset") or lay.startswith("var("):
                        continue
                    if "inset" in lay:
                        # an inset 0 0 0 Npx ring draws an edge or a selected outline: still a ring
                        rest = re.sub(r"\binset\b", "", lay).strip()
                        if re.match(r"0(px)?\s+0(px)?\s+0(px)?\s+(?:[\d.]+px|var\()", rest) and not is_focus and not is_autofill:
                            self.add("ERROR", "ring-edge", path, line, f"inset ring in `{sel[:60]}`: use a border colour or width change")
                        continue
                    if re.match(r"0(px)?\s+0(px)?\s+0(px)?\s+(?:[\d.]+px|var\()", lay) and not is_focus and not is_autofill:
                        self.add("ERROR", "ring-edge", path, line, f"spread-shadow ring in `{sel[:60]}`: use `border: 1px solid var(--line)`")
                    elif re.match(r"0(px)?\s+0(px)?\s+[1-9][\d.]*px", lay) and not is_focus:
                        self.add("WARN", "glow", path, line, f"centred glow shadow in `{sel[:60]}`: no glows")
                    elif re.match(r"-?[\d.]+(px)?\s+-?[\d.]+(px)?\s+0(px)?(\s|$)", lay):
                        continue  # hard offset shadow (blur 0): a graphic device in playful styles
                    else:
                        if not any(h in sel_l for h in FLOAT_HINTS) and not is_focus:
                            shadow_count += 1
            # outline drawn as an edge
            if re.search(r"(?<![-\w])outline\s*:\s*(?!none|0\b)[^;]*\bsolid\b", body_l) and "focus" not in sel_l and "forced-colors" not in ctx:
                self.add("ERROR", "outline-edge", path, line, f"outline used as an edge in `{sel[:60]}`: only the focus ring may be an outline")
            # focus removed
            if re.search(r"outline\s*:\s*(none|0)\b", body_l) and re.search(r":focus(?!-visible)(?!:not)", sel_l) and ":not(:focus-visible)" not in sel_l:
                self.add("WARN", "focus-removed", path, line, f"outline removed on :focus in `{sel[:60]}`: keep a :focus-visible ring")
            # ungated hover
            if ":hover" in sel_l and "hover: hover" not in ctx.replace("hover:hover", "hover: hover"):
                if re.search(r"transform|translate|scale|box-shadow|background|color|border|opacity", body_l):
                    self.add("WARN", "hover-ungated", path, line, f"`{sel[:60]}` hover not inside @media (hover: hover) and (pointer: fine)")
            # fonts
            for fm in re.finditer(r"(?:^|;|\s)(?:font-family|--font-[a-z-]*stack|--font-(?:display|text|sans|serif|body|heading))\s*:\s*([^;]+)", body, re.I):
                self.check_font_stack(path, line, fm.group(1), sel)
            # z-index chaos
            if re.search(r"z-index\s*:\s*\d{4,}", body_l):
                self.add("WARN", "z-index", path, line, f"z-index 1000+ in `{sel[:60]}`: use the --z-* scale")
            # gradient text
            if re.search(r"background-clip\s*:\s*text", body_l) and "gradient" in body_l:
                self.add("ERROR", "gradient-text", path, line, f"gradient text in `{sel[:60]}`")
            # generic purple-blue gradient
            for gm in re.finditer(r"(linear|radial|conic)-gradient\(([^;]+)", body_l):
                if self.generic_gradient(gm.group(2)):
                    self.add("WARN", "generic-gradient", path, line, f"purple/blue/pink gradient in `{sel[:60]}`: house rule 5")
        if menu_scale_line and "transform-origin" not in css.lower() and not self.ignored(full, menu_scale_line):
            self.add("WARN", "popover-origin", path, menu_scale_line,
                     "a menu or popover scales in but no transform-origin is set: grow it from the trigger "
                     "(transform-origin: top left, or the side the trigger is on)")
        if shadow_count > 3:
            self.add("WARN", "shadow-overuse", path, 1, f"{shadow_count} resting elements have drop shadows: shadows only on floating layers")

    def check_font_stack(self, path: Path, line: int, stack: str, where: str) -> None:
        s = stack.strip()
        if s.startswith("var(") or s in ("inherit", "initial", "unset") or s.startswith("$"):
            return
        first = s.split(",")[0].strip().strip("'\"").lower()
        if first in BANNED_FONTS:
            self.add("ERROR", "banned-font", path, line, f"brand font `{first}` in `{where[:50]}`: pick from references/typography.md")

    @staticmethod
    def generic_gradient(stops: str) -> bool:
        hues = []
        for hx in re.findall(r"#([0-9a-f]{6})\b", stops):
            r, g, b = (c / 255 for c in bytes.fromhex(hx))
            mx, mn = max(r, g, b), min(r, g, b)
            if mx - mn < 0.25:
                continue
            if mx == r:
                h = ((g - b) / (mx - mn)) % 6
            elif mx == g:
                h = (b - r) / (mx - mn) + 2
            else:
                h = (r - g) / (mx - mn) + 4
            hues.append(h * 60)
        for m in re.findall(r"oklch\(\s*[\d.]+%?\s+([\d.]+)\s+([\d.]+)", stops):
            if float(m[0]) >= 0.1:
                hues.append((float(m[1]) - 30) % 360)  # rough oklch->hsl hue shift
        purple = [h for h in hues if 245 <= h <= 330]
        blue_pink = [h for h in hues if 190 <= h < 245 or 330 < h <= 360 or h < 15]
        return bool(purple) and bool(blue_pink)

    # ---------- markup, JS ----------
    def lint_text(self, path: Path, text: str) -> None:
        ext = path.suffix.lower()

        def flag(pattern, level, rule, msg, flags=re.I, src=text):
            for m, line in self.each(pattern, src, flags):
                if not self.ignored(text, line):
                    self.add(level, rule, path, line, msg if isinstance(msg, str) else msg(m))

        flag(r"from\s+['\"]react-icons", "ERROR", "react-icons", "react-icons import: use one premium library (references/icons.md)", 0)
        flag(r"api\.dicebear\.com", "ERROR", "dicebear-api", "DiceBear HTTP API is non-commercial: generate locally (scripts/avatars.mjs)")
        flag(r"lorem ipsum|dolor sit amet", "ERROR", "lorem", "lorem ipsum: write real draft copy or a marked [token]")
        flag(r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(?![.\d])", "ERROR", "no-zoom", "zoom disabled in the viewport meta")
        flag(r"scale\(\s*0\s*\)|\bscale\s*:\s*0(?![.\d])", "ERROR", "scale-0", "scale(0): start from 0.9 to 0.97 with opacity 0")
        flag(r"transition\s*:\s*['\"]?all\b|\btransition-all\b", "ERROR", "transition-all", "transition all: list the properties")
        flag(r"(?<![-\w])ease-in(?![-\w])", "ERROR", "ease-in", "ease-in on UI: enter with ease-out, move with ease-in-out")
        flag(r"(?<![-\w])(?:power[1-4]|expo|circ|back|sine|quad|cubic|quart|quint)\.(?:out|in|inOut)\b", "WARN", "preset-curve",
             "named preset curve: choose a curve for the move (assets/motion.js)", 0)

        if ext in MARKUP:
            visible = re.sub(r"<(script|style)\b.*?</\1>", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S | re.I)
            flag(r">\s*Loading(\.{2,3}|…)\s*<|['\"`]Loading(\.{2,3}|…)['\"`]", "ERROR", "loading-text",
                 "\"Loading...\" text: use an animated skeleton (assets/skeleton.css)", src=visible)
            # eyebrow labels
            flag(r"class(?:Name)?=[\"'][^\"']*\b(eyebrow|kicker|overline|pretitle|supertitle)\b", "ERROR", "eyebrow",
                 "eyebrow label class: house rule 1 bans labels above headings", src=visible)
            flag(r"<(p|span|div|small)\b[^>]*class(?:Name)?=[\"'][^\"']*(uppercase|tracking-wid|text-xs|label|tag|badge)[^\"']*[\"'][^>]*>[^<]{1,48}</\1>\s*(?:<[^h/][^>]*>\s*)*<h[1-3]\b",
                 "ERROR", "eyebrow", "small label right above a heading: house rule 1 (heading first, then text)", src=visible)
            flag(r"\bspace-[xy]-\d", "WARN", "space-utils", "space-x/y utilities: use flex/grid with gap", 0, src=visible)
            flag(r"\bring-(?:1|2|offset-\d)\b(?![^\"']*focus)", "WARN", "ring-edge", "Tailwind ring as an edge: use border + border-line", 0, src=visible)
            flag(r"bg-clip-text[^\"']*bg-gradient|bg-gradient[^\"']*bg-clip-text", "ERROR", "gradient-text", "gradient text", 0, src=visible)
            flag(r"from-(?:purple|violet|fuchsia|indigo)-\d+[^\"']*to-(?:blue|pink|cyan|sky|indigo|purple)-\d+", "WARN", "generic-gradient",
                 "purple/blue gradient utility: house rule 5", 0, src=visible)
            flag(r"<img\b(?![^>]*\balt=)[^>]*>", "WARN", "img-alt", "img without alt", src=visible)
            # a disabled button with no stated reason is a dead end (references/ux-details.md)
            flag(r"<button\b(?=[^>]*\bdisabled\b)(?![^>]*\b(?:aria-describedby|aria-busy|data-loading|title)\b)[^>]*>", "WARN", "disabled-no-reason",
                 "disabled button with no reason: add aria-describedby pointing at a visible line that says what to do", src=visible)
            # media: no sound on load, captions for speech (references/quality.md, Video and audio)
            flag(r"<(?:video|audio)\b(?=[^>]*\bautoplay\b)(?![^>]*\bmuted\b)[^>]*>", "ERROR", "autoplay-sound",
                 "media autoplays with sound: add muted (decoration) or start paused with controls", src=visible)
            flag(r"<video\b(?![^>]*\bmuted\b)[^>]*>(?:(?!</video>|<track\b[^>]*\bkind=[\"']?(?:captions|subtitles)).)*</video>",
                 "WARN", "video-captions", "video with sound and no captions track: add <track kind=\"captions\">",
                 re.I | re.S, src=visible)
            # copy
            text_only = re.sub(r"<[^>]+>", " ", visible)
            text_only = re.sub(r"\{[^{}]*\}", " ", text_only) if ext in {".jsx", ".tsx", ".vue", ".svelte", ".astro"} else text_only
            for fix, words in FILLER_WORDS.items():
                pat = r"\b(?:" + "|".join(re.escape(w) for w in words) + r")\b"
                for m, line in self.each(pat, text_only, re.I):
                    if not self.ignored(text, line):
                        self.add("WARN", "filler-word", path, line, f"\"{m.group(0)}\": {fix} (references/copy.md)")
            for pat in STOCK_PATTERNS:
                for m, line in self.each(pat, text_only, re.I):
                    if not self.ignored(text, line):
                        self.add("WARN", "stock-line", path, line, f"stock line \"{m.group(0).strip()}\": write the specific claim (references/copy.md)")
            dashes = text_only.count("—")
            words = max(1, len(text_only.split()))
            if dashes >= 4 and dashes / words > 1 / 120:
                self.add("WARN", "em-dash", path, 1, f"{dashes} em dashes: a model-writing tell, use colons, commas or full stops")
            # emoji used as icons/bullets
            flag(r"<(li|button|a|span)\b[^>]*>\s*[\U0001F300-\U0001FAFF✅✨⚡⭐]", "WARN", "emoji-icon",
                 "emoji used as an icon or bullet: use the page's icon library", 0, src=visible)
            # 3D emoji / 3D icon packs used as pictures
            flag(r"<img\b[^>]*src=[\"'][^\"']*(?:/3d/|fluent|3d-icon|emoji)[^\"']*\.(?:png|webp)", "WARN", "icon-3d",
                 "3D emoji or 3D icon art: use a line icon from the page's icon set in a tinted tile (references/icons.md)", re.I, src=text)
            # icon-only buttons need a name that says the action (references/components.md section 2)
            flag(r"<button\b(?![^>]*\baria-label(?:ledby)?\s*=)(?![^>]*\btitle\s*=)[^>]*>\s*"
                 r"(?:<i\b[^>]*>\s*</i>|<span\b[^>]*material-symbols[^>]*>[^<]*</span>|<svg\b.*?</svg>|<[A-Z]\w*\b[^<>]*/>)\s*</button>",
                 "ERROR", "icon-button-name", "icon-only button without aria-label: name the action (\"Previous month\", not \"caret left\")",
                 re.S, src=visible)
            # boxed words for controls that have a conventional icon
            prev_like = r"(?:prev|previous|‹|›|«|»|&lsaquo;|&rsaquo;|&laquo;|&raquo;|&lt;|&gt;|←|→|×|&times;|✕)"
            has_prev = re.search(r"<(button|a)\b[^>]*>\s*(?:prev|previous)\s*</\1>", visible, re.I)
            flag(r"<(button|a)\b[^>]*>\s*" + prev_like + r"\s*</\1>", "WARN", "text-stepper",
                 "text or glyph used as a stepper or close button: use a caret or close (x) icon button with an aria-label (references/components.md section 2)",
                 re.I, src=visible)
            if has_prev:
                flag(r"<(button|a)\b[^>]*>\s*next\s*</\1>", "WARN", "text-stepper",
                     "\"Next\" beside \"Prev\": a stepper, so use caret icon buttons with aria-labels (references/components.md section 2)",
                     re.I, src=visible)
            # a board or calendar is a drag surface: remember it for the project check
            if not self.board_hint:
                m = re.search(r"class(?:Name)?=[\"'][^\"']*\b(kanban|board-col(?:umn)?|pipeline-col(?:umn)?|"
                              r"cal(?:endar)?-(?:day|cell|grid|event)|day-cell|month-grid|week-grid)\b", visible, re.I)
                if m and not self.ignored(text, self.line_of(visible, m.start())):
                    self.board_hint = (str(path), self.line_of(visible, m.start()), m.group(1))
        if re.search(r"data-drag-item|draggable\s*=|@dnd-kit|pragmatic-drag-and-drop|sortablejs|\bSortable\.create|"
                     r"vuedraggable|vue-draggable-plus|svelte-dnd-action|@hello-pangea/dnd|react-beautiful-dnd|"
                     r"\bdragDrop\s*\(|useDraggable|useSortable", text):
            self.has_drag = True

        # icon libraries in use
        for lib, pat in ICON_LIBS.items():
            if re.search(pat, text):
                self.icon_libs.setdefault(lib, str(path))
        if re.search(r"from\s+['\"](motion/react|framer-motion|motion|gsap)['\"]", text):
            self.uses_motion_lib = True
        if re.search(r"useReducedMotion|reducedMotion|prefers-reduced-motion|prefersReducedMotion", text):
            self.has_js_reduced = True
            self.has_reduced_motion = self.has_reduced_motion or "prefers-reduced-motion" in text

        # Google Fonts / next/font / fontsource with banned families
        for m, line in self.each(r"family=([A-Za-z+]+)", text):
            fam = m.group(1).replace("+", " ").lower()
            if fam in BANNED_FONTS:
                self.add("ERROR", "banned-font", path, line, f"loads `{fam}` from Google Fonts: pick from references/typography.md")
        for m, line in self.each(r"import\s*\{([^}]+)\}\s*from\s*['\"]next/font/google['\"]", text):
            for name in m.group(1).split(","):
                fam = name.strip().split(" as ")[0].replace("_", " ").lower()
                if fam in BANNED_FONTS:
                    self.add("ERROR", "banned-font", path, line, f"next/font loads `{fam}`")
        for m, line in self.each(r"@fontsource(?:-variable)?/(inter|roboto|open-sans|poppins|montserrat|lato|space-grotesk|playfair-display)\b", text):
            self.add("ERROR", "banned-font", path, line, f"@fontsource/{m.group(1)}")

        # inline <style> and style attributes in markup
        if ext in MARKUP or ext in {".js", ".mjs", ".ts"}:
            for sm in re.finditer(r"<style\b[^>]*>(.*?)</style>", text, re.S | re.I):
                self.lint_css(path, sm.group(1), base_offset=sm.start(1), full=text)

    # ---------- driver ----------
    def lint_file(self, path: Path) -> None:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return
        self.files += 1
        if path.suffix.lower() in STYLE:
            self.lint_css(path, text)
            for m, line in self.each(r"family=([A-Za-z+]+)", text):
                fam = m.group(1).replace("+", " ").lower()
                if fam in BANNED_FONTS:
                    self.add("ERROR", "banned-font", path, line, f"imports `{fam}`")
        else:
            self.lint_text(path, text)

    def project_checks(self, root: Path) -> None:
        if self.has_motion and not self.has_reduced_motion:
            self.add("ERROR", "reduced-motion", root, 0, "animations found but no prefers-reduced-motion handling anywhere")
        if self.uses_motion_lib and not self.has_js_reduced and not self.has_reduced_motion:
            self.add("WARN", "reduced-motion-js", root, 0, "motion library in use without useReducedMotion / MotionConfig reducedMotion=\"user\"")
        libs = sorted(self.icon_libs)
        if len(libs) > 1:
            self.add("ERROR", "icon-mix", root, 0, f"{len(libs)} icon libraries in use ({', '.join(libs)}): one per site")
        if "lucide" in libs and len(libs) == 1:
            self.add("WARN", "icon-generic", Path(self.icon_libs["lucide"]), 0, "Lucide is the template default: prefer Phosphor or Hugeicons unless the project already standardised on it")
        if "font-awesome" in libs:
            self.add("WARN", "icon-generic", Path(self.icon_libs["font-awesome"]), 0, "Font Awesome free is generic: use Phosphor, Hugeicons, Iconoir or Tabler")
        if self.board_hint and not self.has_drag:
            f, line, what = self.board_hint
            self.add("WARN", "drag-missing", Path(f), line,
                     f"`{what}` looks like a board or calendar but nothing is draggable: items laid out by a status, date or order "
                     "the user changes move by drag, with keyboard and menu paths (references/interaction-patterns.md section 12; "
                     "a date picker or a read-only view: justify it)")


def walk(paths: list[str]):
    for p in paths:
        root = Path(p)
        if root.is_file():
            yield root
            continue
        for f in root.rglob("*"):
            if any(part in SKIP_DIRS for part in f.parts):
                continue
            if f.is_file() and f.suffix.lower() in EXTS and ".min." not in f.name and f.name not in SKIP_FILES:
                yield f


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--strict", action="store_true", help="WARN also fails")
    ap.add_argument("--quiet", action="store_true", help="only the summary and ERRORs")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    a = ap.parse_args()
    lt = Linter()
    for f in walk(a.paths):
        lt.lint_file(f)
    lt.project_checks(Path(a.paths[0]))
    seen, unique = set(), []
    for f in lt.findings:
        key = (f.level, f.rule, f.file, f.line)
        if key not in seen:
            seen.add(key)
            unique.append(f)
    lt.findings = unique
    errors = [f for f in lt.findings if f.level == "ERROR"]
    warns = [f for f in lt.findings if f.level == "WARN"]
    if a.json:
        print(json.dumps({"files": lt.files, "errors": len(errors), "warnings": len(warns),
                          "findings": [asdict(f) for f in lt.findings]}, indent=1))
    else:
        for f in sorted(lt.findings, key=lambda x: (x.level != "ERROR", x.file, x.line)):
            if a.quiet and f.level != "ERROR":
                continue
            loc = f"{f.file}:{f.line}" if f.line else f.file
            print(f"{f.level:5} {f.rule:16} {loc}  {f.message}")
        print(f"\n{lt.files} files, {len(errors)} errors, {len(warns)} warnings")
    return 1 if errors or (a.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
