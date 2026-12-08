#!/usr/bin/env python3
"""UI Guru finish check: lint + copy lint + contrast + screenshots, in one run. Standard library only.

It also runs on its own when Claude finishes a turn (the Stop hook in SKILL.md), but only in a
folder where a build was started with --start, so it never fires on unrelated work.

Usage:
  python check.py --start index.html [--root DIR]   arm the check for this page (do this in Step 6)
  python check.py [index.html]                      run every check now (uses the armed page if omitted)
  python check.py --hook                            what the Stop hook runs (blocks while checks fail)
  python check.py --done "user said ship it"        stop blocking; open failures go in the report
  python check.py --widths 1440,390 --no-shots      options for a manual run

What it runs, from the page's folder:
  1. ui_lint.py     house rules in the code (ERROR fails)
  2. copy_lint.py   machine-written copy (ERROR fails)
  3. contrast.py    every --ground/--ink token pair in linked local CSS and the page (FAIL fails)
  3b. design_audit.py  colours, hues, fonts, sizes, radii, off-grid spacing (report only, for the refine pass)
  3c. layout_probe.py  measures the rendered page at 1440 and 390: sideways overflow fails, squeezed columns,
                       hidden table columns and tight tracking warn (a missing browser only warns)
  3d. project_map.py  broken links, dead pages, import loops, files in the wrong folder (report only); while a
                       build is armed it also refreshes .ui-guru/map.md
  3e. attention_map.py  estimate of the first looks: does the headline and the main action win (report only)
  4. snap.py        screenshots at 1440 and 390 into .ui-guru/shots (a missing browser only warns)
The hook blocks at most 3 rounds, then lets the turn end and says what is still open.
State lives in .ui-guru/build.json next to where --start ran.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATE_DIR = Path(".ui-guru")
STATE = STATE_DIR / "build.json"
MAX_ROUNDS = 3
PY = sys.executable or "python"


def load_state() -> dict | None:
    for base in (Path.cwd(), *Path.cwd().parents[:2]):
        f = base / STATE
        if f.is_file():
            try:
                d = json.loads(f.read_text(encoding="utf-8"))
                d["_file"] = str(f)
                d["_base"] = str(base)
                return d
            except json.JSONDecodeError:
                return None
    return None


def save_state(d: dict) -> None:
    f = Path(d.pop("_file", STATE))
    d.pop("_base", None)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d, indent=2), encoding="utf-8")


def run(args: list[str], cwd: Path) -> tuple[int, str]:
    try:
        p = subprocess.run([PY, *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=300)
        return p.returncode, (p.stdout + p.stderr).strip()
    except subprocess.TimeoutExpired:
        return 124, "timed out after 300 s"


def linked_css(page: Path) -> list[Path]:
    try:
        src = page.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    out = []
    for href in re.findall(r'<link[^>]+href="([^"]+\.css)"', src):
        if href.startswith(("http:", "https:", "//")):
            continue
        f = (page.parent / href.split("?")[0]).resolve()
        if f.is_file():
            out.append(f)
    return out


def tail(text: str, n: int = 12) -> str:
    lines = [l for l in text.splitlines() if l.strip()]
    return "\n".join(lines[-n:])


def project_root(page: Path, base: Path | None) -> Path:
    """The folder with package.json above the page, else where the build was armed, else the page's folder."""
    folder = page.resolve().parent
    for up in (folder, *list(folder.parents)[:4]):
        if (up / "package.json").is_file():
            return up
        if (up / ".git").exists() or (base and up == base.resolve()):
            break
    return base.resolve() if base and base.resolve() in (folder, *folder.parents) else folder


def check(page: Path, root: Path | None, widths: str, shots: bool, base: Path | None = None) -> tuple[bool, list[str]]:
    folder = page.parent
    report: list[str] = []
    ok = True

    code, out = run([str(HERE / "ui_lint.py"), str(folder), "--quiet"], folder)
    report.append(f"[{'PASS' if code == 0 else 'FAIL'}] ui_lint\n{tail(out)}")
    ok &= code == 0

    code, out = run([str(HERE / "copy_lint.py"), str(page), "--quiet"], folder)
    report.append(f"[{'PASS' if code == 0 else 'FAIL'}] copy_lint\n{tail(out)}")
    ok &= code == 0

    targets = [str(p) for p in linked_css(page)] + [str(page)]
    code, out = run([str(HERE / "contrast.py"), "--tokens", *targets], folder)
    fails = [l for l in out.splitlines() if l.startswith("FAIL")]
    report.append(f"[{'PASS' if code == 0 else 'FAIL'}] contrast\n" + ("\n".join(fails) or tail(out, 2)))
    ok &= code == 0

    code, out = run([str(HERE / "design_audit.py"), str(page)], folder)
    warns = [l for l in out.splitlines() if l.startswith(("WARN", "  "))]
    report.append("[AUDIT] design numbers for the refine pass (references/refine.md; report only):\n"
                  + ("\n".join(warns) or "no leaks found"))

    probe_args = [str(HERE / "layout_probe.py"), str(page), "--widths", widths]
    if root:
        probe_args += ["--root", str(root)]
    code, out = run(probe_args, folder)
    if "no Chrome" in out or "not measured" in out:
        report.append("[WARN] layout: not measured (no Chrome/Edge). Say so in the report.")
    else:
        report.append(f"[{'PASS' if code == 0 else 'FAIL'}] layout (measured in the browser)\n{tail(out, 10)}")
        ok &= code == 0

    code, out = run([str(HERE / "project_map.py"), str(project_root(page, base)), *(["--write"] if base else [])], folder)
    found = [l for l in out.splitlines() if l.startswith(("ERROR", "WARN", "NOTE"))]
    report.append("[MAP] project structure (references/project-structure.md; report only):\n"
                  + ("\n".join(found[:12] + ([f"+{len(found) - 12} more: run project_map.py"] if len(found) > 12 else []))
                     or (tail(out, 3) if code else "every file is linked and in its place")))

    att = [str(HERE / "attention_map.py"), str(page), "--widths", widths, "--no-image"]
    if root:
        att += ["--root", str(root)]
    code, out = run(att, folder)
    keep = [l for l in out.splitlines() if l.startswith(("UI GURU", "  first looks", "  main thing", "WARN", "NOTE"))]
    report.append("[LOOKS] what people likely see first (references/attention.md; an estimate, report only):\n"
                  + ("\n".join(keep) or tail(out, 3)))

    if shots:
        args = [str(HERE / "snap.py"), str(page), "--widths", widths, "--out", str(Path.cwd() / STATE_DIR / "shots")]
        if root:
            args += ["--root", str(root)]
        code, out = run(args, folder)
        if code == 0:
            report.append("[LOOK] screenshots (open and read every one):\n" + tail(out, 6))
        else:
            report.append("[WARN] screenshots could not be taken (no Chrome/Edge?):\n" + tail(out, 3))
    return ok, report


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="UI Guru finish check")
    ap.add_argument("page", nargs="?")
    ap.add_argument("--start", metavar="PAGE")
    ap.add_argument("--root")
    ap.add_argument("--hook", action="store_true")
    ap.add_argument("--done", metavar="REASON")
    ap.add_argument("--widths", default="1440,390")
    ap.add_argument("--no-shots", action="store_true")
    a = ap.parse_args(argv)

    if a.start:
        page = Path(a.start)
        save_state({"page": str(page), "root": a.root, "rounds": 0, "status": "armed", "started": time.time()})
        print(f"UI GURU CHECK: armed for {page}. It runs when you finish; run it yourself any time.")
        return 0

    state = load_state()

    if a.done:
        if not state:
            print("UI GURU CHECK: nothing armed here.")
            return 0
        state.update(status="done", reason=a.done)
        save_state(state)
        print(f"UI GURU CHECK: DONE ({a.done}). List the open failures in the report.")
        return 0

    if a.hook:
        try:
            sys.stdin.read()  # the hook payload; the round counter below prevents loops
        except Exception:
            pass
        if not state or state.get("status") in ("done", "passed", "open"):
            return 0
        base = Path(state["_base"])
        page = base / state["page"]
        if not page.is_file():
            return 0  # page not written yet: nothing to check
        ok, report = check(page, base / state["root"] if state.get("root") else None, a.widths, not a.no_shots, base)
        if ok:
            state.update(status="passed")
            save_state(state)
            print("UI GURU CHECK: PASS\n" + "\n\n".join(report))
            return 0
        state["rounds"] = int(state.get("rounds", 0)) + 1
        if state["rounds"] > MAX_ROUNDS:
            state.update(status="open")
            save_state(state)
            print("UI GURU CHECK: OPEN after 3 rounds; report every failure below.\n" + "\n\n".join(report))
            return 0
        save_state(state)
        sys.stderr.write(f"UI GURU CHECK: FAIL (round {state['rounds']} of {MAX_ROUNDS}). Fix these, then finish again. "
                         f"If the user said to ship as is: python check.py --done \"<their words>\".\n\n" + "\n\n".join(report) + "\n")
        return 2

    page = Path(a.page) if a.page else (Path(state["_base"]) / state["page"] if state else None)
    if not page or not page.is_file():
        print("UI GURU CHECK: give a page, or arm one with --start index.html")
        return 2
    root = Path(a.root) if a.root else (Path(state["_base"]) / state["root"] if state and state.get("root") else None)
    ok, report = check(page, root, a.widths, not a.no_shots, Path(state["_base"]) if state else None)
    print(("UI GURU CHECK: PASS" if ok else "UI GURU CHECK: FAIL") + "\n\n" + "\n\n".join(report))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
