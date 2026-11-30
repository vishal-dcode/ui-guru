#!/usr/bin/env python3
"""UI Guru copy lint: finds the signs of machine-written interface copy. Standard library only.

Reads the visible text of .html/.htm/.jsx/.tsx/.vue/.svelte/.astro files (and .md copy drafts
when named directly; folder scans skip .md so docs that quote bad examples are not flagged) (tags, scripts and
styles stripped) and checks it against references/copy.md.

Usage:
  python copy_lint.py <file or folder> [more] [--strict] [--json] [--quiet]

Levels:
  ERROR  never ships: placeholder text, greeting headlines, "!!", emoji used as labels.
  WARN   usually wrong: hype words, unverifiable claims, shouting labels, stock phrases.
--strict makes WARN fail the run too. A line containing "copy-lint-ignore" is skipped.
Exit code 1 when anything fails.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".md"}
SKIP_DIRS = {"node_modules", "dist", "build", ".next", ".nuxt", ".svelte-kit", ".astro", "out",
             "coverage", "vendor", ".git", ".ui-guru", "__pycache__"}

# (id, level, regex, message). Regexes run on one line of visible text at a time, case-insensitive.
RULES: list[tuple[str, str, str, str]] = [
    ("placeholder", "ERROR", r"\blorem ipsum\b|\bdolor sit amet\b|\[(?:x|name|company|insert[^\]]*)\]|\bcard title\b|\byour (?:title|headline|text) here\b|\bplaceholder text\b",
     "placeholder text left in the page; write the real line"),
    ("fake-number", "ERROR", r"\b(?:123,456|12,345|1,234,567|000-0000|555-\d{4})\b",
     "placeholder number; use a plausible figure from the product's world"),
    ("greeting", "ERROR", r"^(?:welcome back|hey there|hi there|hello there)\b.*[!👋]",
     "greeting headline; name the context instead (the page, the period)"),
    ("double-bang", "ERROR", r"!!",
     "double exclamation mark"),
    ("emoji-label", "ERROR", r"(?:new|beta|pro|hot)\s*[✨🚀🔥⚡💎🎉]",
     "badge with an emoji; drop it or make it quiet text"),
    ("exclaim", "WARN", r"[a-z0-9)]!(?:\s|$)",
     "exclamation mark in interface text; state it calmly"),
    ("hype", "WARN", r"\b(?:seamless(?:ly)?|game[- ]chang(?:er|ing)|next[- ]gen(?:eration)?|cutting[- ]edge|state[- ]of[- ]the[- ]art|world[- ]class|best[- ]in[- ]class|revolutionary|effortless(?:ly)?|unparalleled|magic(?:al)?|supercharge[sd]?|unlock(?:s|ing)? (?:the|your)|take (?:it|your \w+) to the next level|harness the power)\b",
     "hype word; replace it with what the product actually does"),
    ("ai-everything", "WARN", r"\bai[- ]powered\b|\bpowered by ai\b|\bai[- ]driven\b",
     "\"AI-powered\" says nothing; say what the AI does for the user"),
    ("stock-phrase", "WARN", r"\b(?:in today'?s (?:fast[- ]paced|digital) world|look no further|we'?ve got you covered|whether you'?re a .{1,40} or a|all[- ]in[- ]one (?:platform|solution)|one[- ]stop shop|built for the future|designed with you in mind|join thousands of)\b",
     "stock phrase; cut it or replace it with a specific fact"),
    ("vague-claim", "WARN", r"\b(?:loved|trusted|used) by (?:\d[\d,.]*\+?|thousands|millions|teams)\b|\b\d+x (?:faster|better|more)\b|\b(?:#1|number one) (?:choice|platform|tool)\b",
     "claim that cannot be checked; make it specific and real, or remove it"),
    ("search-anything", "WARN", r"\bsearch (?:anything|everything)\b",
     "say what can be searched, or just \"Search\""),
    ("click-here", "WARN", r"^(?:click here|learn more|read more|get started now)$",
     "link text that says nothing on its own; name the destination or action"),
    ("shouting", "WARN", r"^[A-Z][A-Z &/-]{12,}$",
     "long all-caps label; use sentence case (case-sensitive check)"),
    ("ellipsis-cta", "WARN", r"^(?:loading|please wait|processing)\.{3}$|\bloading\.\.\.$",
     "\"Loading...\" text; show a skeleton or a progress state instead"),
]
CASE_SENSITIVE = {"shouting"}

TAG_BLOCKS = re.compile(r"<(script|style|svg|noscript|code|pre)\b.*?</\1>", re.S | re.I)
COMMENTS = re.compile(r"<!--.*?-->|\{/\*.*?\*/\}", re.S)
BREAKS = re.compile(r"<(?:br|/p|/h[1-6]|/li|/button|/a|/label|/div|/span|/td|/th|/dt|/dd|/figcaption|/small|/b|/strong|/em)\b[^>]*>", re.I)
TAGS = re.compile(r"<[^>]+>")
MD_CODE = re.compile(r"```.*?```|`[^`]*`", re.S)


@dataclass
class Finding:
    file: str
    line: int
    level: str
    rule: str
    text: str
    message: str


def visible_lines(path: Path) -> list[tuple[int, str]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix == ".md":
        body = MD_CODE.sub(lambda m: "\n" * m.group(0).count("\n"), raw)
        return [(i + 1, l.strip(" #>*-\t")) for i, l in enumerate(body.split("\n"))]
    keep_nl = lambda m: "\n" * m.group(0).count("\n")
    body = TAG_BLOCKS.sub(keep_nl, raw)
    body = COMMENTS.sub(keep_nl, body)
    out: list[tuple[int, str]] = []
    raw_lines = raw.split("\n")
    for i, line in enumerate(body.split("\n")):
        if i < len(raw_lines) and "copy-lint-ignore" in raw_lines[i]:
            continue
        parts = BREAKS.split(line)
        for p in parts:
            t = html.unescape(TAGS.sub(" ", p))
            t = re.sub(r"\s+", " ", t).strip()
            if t:
                out.append((i + 1, t))
    return out


def lint_file(path: Path) -> list[Finding]:
    found: list[Finding] = []
    for ln, text in visible_lines(path):
        if "copy-lint-ignore" in text:
            continue
        for rid, level, rx, msg in RULES:
            flags = 0 if rid in CASE_SENSITIVE else re.I
            if re.search(rx, text, flags):
                found.append(Finding(str(path), ln, level, rid, text[:90], msg))
    return found


def collect(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for p in map(Path, paths):
        if p.is_file() and p.suffix in EXTS:
            files.append(p)
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.suffix in EXTS and f.suffix != ".md" and f.is_file() and not (set(f.parts) & SKIP_DIRS) and ".min." not in f.name:
                    files.append(f)
    return files


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="UI Guru copy lint")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true", help="print only failures that affect the exit code")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    files = collect(a.paths)
    findings = [f for p in files for f in lint_file(p)]
    errors = [f for f in findings if f.level == "ERROR"]
    warns = [f for f in findings if f.level == "WARN"]
    if a.json:
        print(json.dumps([asdict(f) for f in findings], indent=2))
    else:
        for f in findings:
            if a.quiet and f.level == "WARN" and not a.strict:
                continue
            print(f"{f.level:5}  {f.rule:15}  {f.file}:{f.line}  \"{f.text}\"  {f.message}")
        print(f"\n{len(files)} files, {len(errors)} errors, {len(warns)} warnings")
    return 1 if errors or (a.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
