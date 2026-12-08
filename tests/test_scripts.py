"""Tests for the UI Guru scripts. Standard library only.

Run from the repo root:  python -m unittest discover -s tests -v
"""
from __future__ import annotations

import functools
import http.server
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "ui-guru"
SCRIPTS = SKILL / "scripts"
PY = sys.executable

BAD_PAGE = """<!doctype html><html lang="en"><head><style>
:root { --ground: #ffffff; --ink: #bbbbbb; }
body { font-family: Inter, sans-serif; }
.card { box-shadow: 0 0 0 1px #ddd; }
.card:hover { transform: scale(1.05); }
</style></head><body>
<h1>Welcome back, Sam! 👋</h1>
<p>Our AI-powered platform is seamless. Lorem ipsum dolor sit amet.</p>
<span class="badge">New ✨</span>
<p>Trusted by 10,000+ teams</p>
</body></html>
"""

GOOD_PAGE = """<!doctype html><html lang="en"><head><style>
:root { --ground: #ffffff; --ink: #1a1a1a; }
body { font-family: "Hanken Grotesk", sans-serif; }
</style></head><body>
<h1>Invoices for small studios</h1>
<p>Send an invoice in two minutes and get paid by card or bank transfer.</p>
<a href="/pricing">See pricing</a>
</body></html>
"""


def run(script: str, *args: str, cwd: Path | None = None, stdin: str = "") -> subprocess.CompletedProcess:
    return subprocess.run([PY, str(SCRIPTS / script), *args], cwd=cwd, input=stdin, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=300)


class Tmp(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = Path(tempfile.mkdtemp(prefix="ui-guru-test-"))
        (self.dir / "bad.html").write_text(BAD_PAGE, encoding="utf-8")
        (self.dir / "good.html").write_text(GOOD_PAGE, encoding="utf-8")

    def tearDown(self) -> None:
        shutil.rmtree(self.dir, ignore_errors=True)


class UiLint(Tmp):
    def test_bad_page_fails(self) -> None:
        p = run("ui_lint.py", str(self.dir / "bad.html"))
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("banned-font", p.stdout)

    def test_good_page_passes(self) -> None:
        p = run("ui_lint.py", str(self.dir / "good.html"))
        self.assertEqual(p.returncode, 0, p.stdout)

    def test_flags_cream_grounds(self) -> None:
        for i, css in enumerate((":root{--ground:oklch(0.975 0.008 85)}", "body{background:#f8f4ec}",
                                 ":root{--bg:beige}", "body{background-color:hsl(40 40% 95%)}")):
            f = self.dir / f"cream{i}.css"
            f.write_text(css, encoding="utf-8")
            self.assertIn("cream-ground", run("ui_lint.py", str(f)).stdout, css)

    def test_allows_white_dark_and_coloured_grounds(self) -> None:
        f = self.dir / "fine.css"
        f.write_text(":root{--ground:oklch(0.985 0.004 80);--ground-2:#0b1020;--bg:#fafafa;--surface:oklch(0.55 0.2 30);"
                     "--ink:oklch(0.95 0.02 90)} body{background:#eef2fb} .chip{background:#fdf6e3}", encoding="utf-8")
        self.assertNotIn("cream-ground", run("ui_lint.py", str(f)).stdout)

    def test_flags_3d_icon_art(self) -> None:
        f = self.dir / "icons.html"
        f.write_text('<html lang="en"><body><img src="img/3d/rocket.png" alt=""></body></html>', encoding="utf-8")
        self.assertIn("icon-3d", run("ui_lint.py", str(f)).stdout)

    def test_flags_media_without_captions_or_with_sound(self) -> None:
        f = self.dir / "media.html"
        f.write_text('<html lang="en"><body>'
                     '<video src="talk.mp4" controls></video>'
                     '<video src="talk.mp4" controls><track kind="captions" src="talk.vtt" srclang="en"></video>'
                     '<video src="loop.mp4" autoplay muted loop playsinline></video>'
                     '<audio src="intro.mp3" autoplay></audio></body></html>', encoding="utf-8")
        out = run("ui_lint.py", str(f)).stdout
        self.assertEqual(out.count("video-captions"), 1, out)
        self.assertEqual(out.count("autoplay-sound"), 1, out)

    def test_flags_incomplete_ellipsis(self) -> None:
        f = self.dir / "trunc.html"
        f.write_text('<html lang="en"><head><style>.mail { text-overflow: ellipsis; }\n'
                     '.ok { min-width: 0; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }'
                     '</style></head><body></body></html>', encoding="utf-8")
        out = run("ui_lint.py", str(f)).stdout
        self.assertEqual(out.count("ellipsis-incomplete"), 1, out)

    def test_flags_bare_fr_tracks(self) -> None:
        f = self.dir / "grid.html"
        rules = ["grid-template-columns: 1fr;", "grid-template-columns: repeat(3, 1fr);",
                 "grid-template-columns: minmax(0, 1fr) 200px;", "grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));",
                 "grid-template-columns: 2fr repeat(3, 1fr);"]
        css = "\n".join(f".r{i} {{ {r} }}" for i, r in enumerate(rules))
        f.write_text(f'<html lang="en"><head><style>\n{css}\n</style></head><body></body></html>', encoding="utf-8")
        out = run("ui_lint.py", str(f)).stdout
        flagged = {int(m) for m in re.findall(r"grid-1fr\s+\S+?:(\d+)", out)}
        self.assertEqual(flagged, {2, 3, 6}, out)  # r0, r1, r4 only; minmax(0, 1fr) and auto-fit are fine

    def test_flags_disabled_button_without_reason(self) -> None:
        f = self.dir / "disabled.html"
        f.write_text('<html lang="en"><body><button disabled>Continue</button>'
                     '<button disabled aria-describedby="why">Continue</button>'
                     '<button disabled aria-busy="true">Saving</button></body></html>', encoding="utf-8")
        out = run("ui_lint.py", str(f)).stdout
        self.assertEqual(out.count("disabled-no-reason"), 1, out)

    def test_flags_grey_hex_borders_and_unanchored_popovers(self) -> None:
        f = self.dir / "details.html"
        f.write_text('<html lang="en"><head><style>\n'
                     '.a { border: 1px solid #ddd; }\n'
                     '.b { border: 1px solid #000; }\n'
                     '.c { border-bottom: 1px solid oklch(0 0 0 / 0.12); }\n'
                     '.d { border: 1px solid #e5e5e5; }\n'
                     '.menu { transform: scale(0.96); }\n'
                     '</style></head><body></body></html>', encoding="utf-8")
        out = run("ui_lint.py", str(f)).stdout
        flagged = {int(m) for m in re.findall(r"border-grey-hex\s+\S+?:(\d+)", out)}
        self.assertEqual(flagged, {2, 5}, out)  # #ddd and #e5e5e5; black outlines and alpha borders are fine
        self.assertIn("popover-origin", out)
        g = self.dir / "origin.html"
        g.write_text('<html lang="en"><head><style>.menu { transform: scale(0.96); transform-origin: top left; }'
                     '</style></head><body></body></html>', encoding="utf-8")
        self.assertNotIn("popover-origin", run("ui_lint.py", str(g)).stdout)

    def test_flags_unnamed_icon_buttons_and_text_steppers(self) -> None:
        f = self.dir / "steppers.html"
        f.write_text('<html lang="en"><body>'
                     '<button class="ib"><i class="ph ph-caret-left"></i></button>'
                     '\n<button class="ib" aria-label="Next month"><i class="ph ph-caret-right"></i></button>'
                     '\n<button>Prev</button>\n<button>Next</button>\n<button>&times;</button>\n'
                     '</body></html>', encoding="utf-8")
        out = run("ui_lint.py", str(f)).stdout
        self.assertEqual(out.count("icon-button-name"), 1, out)
        self.assertEqual(out.count("text-stepper"), 3, out)

    def test_flags_board_without_drag(self) -> None:
        board = '<html lang="en"><body><div class="kanban"><ul class="board-col"><li>Task</li></ul></div></body></html>'
        f = self.dir / "board.html"
        f.write_text(board, encoding="utf-8")
        self.assertIn("drag-missing", run("ui_lint.py", str(f)).stdout)
        (self.dir / "app.js").write_text("dragDrop(document.querySelector('.kanban'));", encoding="utf-8")
        self.assertNotIn("drag-missing", run("ui_lint.py", str(self.dir)).stdout)

    def test_shipped_examples_pass(self) -> None:
        for demo in ("mellow", "switchyard", "tessera", "components", "mockups"):
            with self.subTest(demo=demo):
                p = run("ui_lint.py", str(ROOT / "examples" / demo), "--quiet")
                self.assertEqual(p.returncode, 0, p.stdout)


class CopyLint(Tmp):
    def test_flags_machine_copy(self) -> None:
        p = run("copy_lint.py", str(self.dir / "bad.html"), "--json")
        rules = {f["rule"] for f in json.loads(p.stdout)}
        for rule in ("greeting", "placeholder", "ai-everything", "hype", "emoji-label", "vague-claim"):
            self.assertIn(rule, rules)

    def test_bad_page_exit_code(self) -> None:
        self.assertEqual(run("copy_lint.py", str(self.dir / "bad.html")).returncode, 1)

    def test_good_page_is_clean(self) -> None:
        p = run("copy_lint.py", str(self.dir / "good.html"), "--json")
        self.assertEqual(json.loads(p.stdout), [])

    def test_ignore_marker(self) -> None:
        f = self.dir / "ignored.html"
        f.write_text("<p>Lorem ipsum</p> <!-- copy-lint-ignore: fixture -->\n", encoding="utf-8")
        self.assertEqual(run("copy_lint.py", str(f)).returncode, 0)

    def test_skips_script_and_style(self) -> None:
        f = self.dir / "code.html"
        f.write_text("<script>const s = 'Lorem ipsum!!';</script><style>/* seamless */</style><p>Plain text</p>",
                     encoding="utf-8")
        self.assertEqual(json.loads(run("copy_lint.py", str(f), "--json").stdout), [])


class DesignAudit(Tmp):
    def test_counts_leaks(self) -> None:
        f = self.dir / "leaky.html"
        f.write_text("""<html lang="en"><head><style>
:root { --accent: oklch(0.6 0.2 30); }
h1 { font-family: "Fraunces", serif; font-size: 61px; font-weight: 800; }
p { font-family: "Switzer"; font-size: 15px; font-weight: 300; }
small { font-family: "Geist Mono"; font-size: 11px; font-weight: 500; }
b { font-family: "Outfit"; font-weight: 600; }
.a { color: oklch(0.6 0.2 140); border-radius: 7px; padding: 13px; }
.b { color: oklch(0.6 0.2 220); border-radius: 11px; gap: clamp(13px, 2vw, 27px); }
.c { color: oklch(0.6 0.2 300); }
.d { color: oklch(0.6 0.2 90); }
</style></head><body></body></html>""", encoding="utf-8")
        res = json.loads(run("design_audit.py", str(f), "--json").stdout)
        rows = {r["metric"]: r for r in res["rows"]}
        self.assertEqual(rows["families"]["value"], 4)
        self.assertEqual(rows["families"]["status"], "WARN")
        self.assertEqual(rows["hues"]["value"], 5)
        self.assertEqual(rows["off_grid"]["value"], 1, res["detail"]["off_grid"])  # clamp() is a range, not counted
        self.assertEqual(rows["radii"]["value"], 2)
        self.assertEqual(rows["accent_chroma"]["status"], "OK")

    def test_page_font_tokens_replace_foundation_defaults(self) -> None:
        d = self.dir / "site"
        (d / "assets").mkdir(parents=True)
        shutil.copy(SKILL / "assets" / "foundation.css", d / "assets" / "foundation.css")
        (d / "index.html").write_text(
            '<html lang="en"><head><link rel="stylesheet" href="assets/foundation.css"><style>'
            ':root { --font-display-stack: "Fraunces", serif; --font-text-stack: "Hanken Grotesk", sans-serif; '
            '--font-mono-stack: "JetBrains Mono", monospace; }</style></head><body></body></html>', encoding="utf-8")
        for target in (d / "index.html", d):
            res = json.loads(run("design_audit.py", str(target), "--json").stdout)
            fams = res["detail"]["families"]
            self.assertNotIn("switzer", fams, fams)  # the kit default the page replaced is not a family in use
            self.assertEqual(len(fams), 3, fams)

    def test_report_only_unless_strict(self) -> None:
        f = self.dir / "bad.html"
        self.assertEqual(run("design_audit.py", str(f)).returncode, 0)
        g = self.dir / "fonts.html"
        g.write_text('<style>a{font-family:"A"}b{font-family:"B"}i{font-family:"C"}u{font-family:"D"}</style>',
                     encoding="utf-8")
        self.assertEqual(run("design_audit.py", str(g), "--strict").returncode, 1)


class Contrast(unittest.TestCase):
    def test_selftest(self) -> None:
        p = run("contrast.py", "--selftest")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def test_pairs(self) -> None:
        self.assertEqual(run("contrast.py", "--pairs", "#1a1a1a:#ffffff").returncode, 0)
        self.assertEqual(run("contrast.py", "--pairs", "#bbbbbb:#ffffff").returncode, 1)

    def test_oklch(self) -> None:
        self.assertEqual(run("contrast.py", "--pairs", "oklch(0.2 0.01 260):oklch(0.98 0.002 90)").returncode, 0)


class FinishCheck(Tmp):
    def test_hook_is_silent_without_a_build(self) -> None:
        self.assertEqual(run("check.py", "--hook", cwd=self.dir).returncode, 0)

    def test_hook_blocks_then_gives_up(self) -> None:
        shutil.copy(self.dir / "bad.html", self.dir / "index.html")
        self.assertEqual(run("check.py", "--start", "index.html", cwd=self.dir).returncode, 0)
        codes = [run("check.py", "--hook", "--no-shots", cwd=self.dir, stdin="{}").returncode for _ in range(5)]
        self.assertEqual(codes, [2, 2, 2, 0, 0])
        state = json.loads((self.dir / ".ui-guru" / "build.json").read_text(encoding="utf-8"))
        self.assertEqual(state["status"], "open")

    def test_hook_passes_a_good_page(self) -> None:
        site = self.dir / "site"  # alone in its folder: ui_lint scans the page's whole folder
        site.mkdir()
        shutil.copy(self.dir / "good.html", site / "index.html")
        run("check.py", "--start", "index.html", cwd=site)
        p = run("check.py", "--hook", "--no-shots", cwd=site, stdin="{}")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("PASS", p.stdout)

    def test_done_stops_blocking(self) -> None:
        shutil.copy(self.dir / "bad.html", self.dir / "index.html")
        run("check.py", "--start", "index.html", cwd=self.dir)
        run("check.py", "--done", "ship it", cwd=self.dir)
        self.assertEqual(run("check.py", "--hook", "--no-shots", cwd=self.dir).returncode, 0)


class SkillFile(unittest.TestCase):
    def setUp(self) -> None:
        self.text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.front = self.text.split("---")[1]

    def test_frontmatter(self) -> None:
        self.assertRegex(self.front, r"(?m)^name: ui-guru$")
        desc = re.search(r"(?m)^description: (.+)$", self.front).group(1)
        self.assertLessEqual(len(desc), 1024, "skill descriptions are capped at 1024 characters")
        self.assertIn("check.py", self.front, "the Stop hook must call check.py")

    def test_every_named_reference_exists(self) -> None:
        for ref in sorted(set(re.findall(r"references/[\w./-]+\.md", self.text))):
            with self.subTest(ref=ref):
                self.assertTrue((SKILL / ref).is_file(), f"{ref} is named in SKILL.md but missing")

    def test_every_named_script_exists(self) -> None:
        for s in sorted(set(re.findall(r"scripts/([\w-]+\.(?:py|mjs))", self.text))):
            with self.subTest(script=s):
                self.assertTrue((SCRIPTS / s).is_file(), f"scripts/{s} is named in SKILL.md but missing")

    def test_no_3d_icon_script(self) -> None:
        self.assertFalse((SCRIPTS / "icons3d.mjs").exists())
        self.assertNotIn("icons3d", self.text)

    def test_no_dropped_demo_names(self) -> None:
        for f in [SKILL / "SKILL.md", *(SKILL / "references").rglob("*.md")]:
            self.assertNotIn("lumen", f.read_text(encoding="utf-8").lower(), str(f))


class Foundation(unittest.TestCase):
    def test_lists_lose_bullets_and_indent_except_in_prose(self) -> None:
        css = (SKILL / "assets" / "foundation.css").read_text(encoding="utf-8")
        self.assertRegex(css, r":where\(ul, ol\)\s*\{[^}]*list-style:\s*none[^}]*padding:\s*0")
        self.assertRegex(css, r"\.prose :where\(ul, ol\)\s*\{[^}]*list-style:\s*revert")
        self.assertIn(".h-ui", css)  # label headings that do not inherit the display scale

    def test_kit_ships_the_small_details(self) -> None:
        css = (SKILL / "assets" / "foundation.css").read_text(encoding="utf-8")
        self.assertRegex(css, r":active\)[^{]*\{\s*transform:\s*scale\(0\.97\)")  # every button answers the press
        self.assertIn(".fade-x", css)
        self.assertIn("mask-image", css)
        motion = (SKILL / "assets" / "motion.css").read_text(encoding="utf-8")
        self.assertIn("--ease-strong: cubic-bezier(0.22, 1, 0.36, 1)", motion)


sys.path.insert(0, str(SCRIPTS))
from snap import find_browser  # noqa: E402


@unittest.skipUnless(find_browser(), "no Chrome, Edge or Chromium")
class LayoutProbe(Tmp):
    def probe(self, name: str, body: str, css: str = "", widths: str = "390") -> subprocess.CompletedProcess:
        f = self.dir / name
        f.write_text(f'<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1">'
                     f'<style>body{{margin:0;font:16px/1.5 sans-serif}}{css}</style></head><body>{body}</body></html>', encoding="utf-8")
        return run("layout_probe.py", str(f), "--widths", widths, "--wait", "2000")

    def test_wide_content_in_a_bare_fr_grid_fails(self) -> None:
        p = self.probe("wide.html", '<div class="g"><main><pre>' + "x" * 300 + '</pre></main></div>',
                       ".g{display:grid;grid-template-columns:1fr}pre{white-space:pre}")
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("overflow", p.stdout)

    def test_minmax_zero_grid_passes(self) -> None:
        p = self.probe("ok.html", '<div class="g"><main><pre>' + "x" * 300 + '</pre></main></div>',
                       ".g{display:grid;grid-template-columns:minmax(0,1fr)}pre{overflow-x:auto}")
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertNotIn("overflow  ", p.stdout)

    def test_table_that_hides_columns_warns(self) -> None:
        cells = "".join(f"<td>column {i} value</td>" for i in range(8))
        p = self.probe("table.html", f'<div class="tw"><table><tr>{cells}</tr></table></div>',
                       ".tw{overflow-x:auto}td{white-space:nowrap;padding:8px}")
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertIn("hidden-cols", p.stdout)
        self.assertNotIn("hidden-cols", self.probe("scrollok.html", f'<div class="tw" data-scroll-ok><table><tr>{cells}</tr></table></div>',
                                                   ".tw{overflow-x:auto}td{white-space:nowrap;padding:8px}").stdout)

    def test_squeezed_text_and_tight_small_tracking_warn(self) -> None:
        p = self.probe("squeeze.html",
                       '<div class="row"><small>INV-0142 due 14 Mar 2026</small><b>12 days late and counting</b></div><h3>Small heading here</h3>',
                       ".row{display:flex;width:110px}.row small{width:44px}h3{font-size:14px;letter-spacing:-0.03em}")
        self.assertIn("squeezed", p.stdout)
        self.assertIn("tracking", p.stdout)

    def test_nav_heading_at_display_size_warns(self) -> None:
        p = self.probe("leak.html", '<aside><h2>On this page</h2></aside>', "aside h2{font-size:44px}", widths="1440")
        self.assertIn("heading-leak", p.stdout)

    def test_check_runs_the_probe(self) -> None:
        (self.dir / "wide.html").write_text(
            '<!doctype html><html lang="en"><head><style>:root{--ground:#fff;--ink:#111}.g{display:grid;grid-template-columns:1fr}'
            'pre{white-space:pre}</style></head><body><h1>Title here</h1><div class="g"><main><pre>' + "x" * 400 +
            '</pre></main></div></body></html>', encoding="utf-8")
        p = run("check.py", "wide.html", "--no-shots", "--widths", "390", cwd=self.dir)
        self.assertIn("[FAIL] layout", p.stdout, p.stdout)
        self.assertEqual(p.returncode, 1)


class ProjectMap(Tmp):
    def tree(self, files: dict[str, str]) -> Path:
        root = self.dir / "site"
        for rel, text in files.items():
            f = root / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding="utf-8")
        return root

    def findings(self, root: Path) -> list[tuple[str, str]]:
        p = run("project_map.py", str(root), "--json")
        self.assertEqual(p.returncode, 0, p.stderr)
        return [(x["kind"], x["file"]) for x in json.loads(p.stdout)["findings"]]

    def next_app(self, **extra: str) -> Path:
        files = {
            "package.json": '{"dependencies": {"next": "16", "react": "19"}}',
            "tsconfig.json": '{\n  // aliases\n  "compilerOptions": {"paths": {"@/*": ["./src/*"],}},\n  "include": ["**/*.ts"]\n}',
            "src/app/globals.css": ":root { --accent: #1b7f4b; }",
            "src/app/layout.tsx": 'import "./globals.css";\nimport { SiteHeader } from "@/components/layout/site-header";\n',
            "src/app/page.tsx": 'import { Button } from "@/components/ui/button";\n<Link href="/pricing">Pricing</Link>\n',
            "src/app/pricing/page.tsx": 'import { PlanCard } from "./_components/plan-card";\n',
            "src/app/pricing/_components/plan-card.tsx": "export function PlanCard() { return <div className=\"rounded-xl border p-6\" /> }",
            "src/app/(app)/team/[id]/page.tsx": "export default function Page() { return null }",
            "src/components/ui/button.tsx": "export const Button = () => null",
            "src/components/layout/site-header.tsx": '<Link href="/team/42">Team</Link>',
        }
        files.update(extra)
        return self.tree(files)

    def test_broken_and_unused_files_in_a_static_site(self) -> None:
        root = self.tree({
            "index.html": '<link rel="stylesheet" href="styles.css"><a href="gone.html">x</a><a href="pricing.html#top">y</a>'
                          '<a href="https://example.com/z.html">z</a><!-- <img src="old.png"> -->',
            "pricing.html": '<link rel="stylesheet" href="styles.css?v=2"><a href="/">home</a>',
            "styles.css": "a { background: url('data:image/svg+xml,%3Csvg%3E'); }",
            "extra.js": "export const nothing = 1",
        })
        self.assertEqual(self.findings(root), [("broken", "index.html"), ("unused", "extra.js")])
        self.assertEqual(run("project_map.py", str(root), "--strict").returncode, 1)

    def test_next_aliases_routes_and_groups_resolve(self) -> None:
        self.assertEqual(self.findings(self.next_app()), [])

    def test_next_missing_import_and_dead_route(self) -> None:
        root = self.next_app(**{"src/app/about/page.tsx": 'import { X } from "@/components/x";\n<Link href="/careers">Jobs</Link>'})
        self.assertEqual(self.findings(root), [("broken", "src/app/about/page.tsx"), ("dead-link", "src/app/about/page.tsx")])

    def test_private_file_used_by_another_screen_is_misplaced(self) -> None:
        root = self.next_app(**{"src/app/about/page.tsx": 'import { PlanCard } from "../pricing/_components/plan-card";\n'})
        self.assertIn(("misplaced", "src/app/pricing/_components/plan-card.tsx"), self.findings(root))

    def test_component_for_one_screen_is_noted(self) -> None:
        root = self.next_app(**{"src/components/map.tsx": "export const Map = () => null",
                                "src/app/about/page.tsx": 'import { Map } from "@/components/map";\n'})
        self.assertIn(("one-screen", "src/components/map.tsx"), self.findings(root))

    def test_import_loop(self) -> None:
        root = self.tree({"index.html": '<script type="module" src="a.js"></script>',
                          "a.js": 'import { b } from "./b.js";\n', "b.js": 'import { a } from "./a.js";\n'})
        self.assertIn(("cycle", "a.js"), self.findings(root))

    def test_write_saves_the_map_and_impact_names_the_screens(self) -> None:
        root = self.next_app()
        run("project_map.py", str(root), "--write")
        self.assertIn("src/app/pricing/_components/plan-card.tsx", (root / ".ui-guru" / "map.md").read_text(encoding="utf-8"))
        self.assertIn("reaches: pricing", run("project_map.py", str(root), "--impact", "src/app/pricing/_components/plan-card.tsx").stdout)
        self.assertIn("every screen", run("project_map.py", str(root), "--impact", "src/app/globals.css").stdout)

    def where(self, root: Path, *args: str) -> dict[tuple[str, int], str]:
        p = run("project_map.py", str(root), "--json", "--where", *args)
        self.assertEqual(p.returncode, 0, p.stderr)
        return {(h["file"], h["line"]): h["level"] for h in json.loads(p.stdout)["hits"]}

    def test_where_sorts_hits(self) -> None:
        root = self.tree({
            "index.html": '<a class="plan">Get started</a>\n<a href="#add">GET STARTED</a>\n<p style="color: rgb(27, 127, 75)">x</p>',
            "styles.css": ":root { --ok: #1b7f4b; --r-lg: 12px; }\n"
                          ".plan { border: 1px solid red; padding: 8px; display: grid; border-radius: 12px }\n"
                          ".tile { border: 1px solid red; padding: 8px; display: grid; border-radius: var(--r-lg) }\n"
                          ".note { color: #1c814d; margin: 12px }\n"
                          ".paid { color: var(--ok) }\n",
        })
        self.assertEqual(self.where(root, "#1B7F4B"), {("index.html", 3): "certain", ("styles.css", 1): "certain",
                                                       ("styles.css", 4): "likely", ("styles.css", 5): "certain"})
        self.assertEqual(self.where(root, "--ok"), {("styles.css", 1): "certain", ("styles.css", 5): "certain",
                                                    ("index.html", 3): "likely", ("styles.css", 4): "unsure"})
        self.assertEqual(self.where(root, "12px", "--prop", "border-radius"),
                         {("styles.css", 1): "certain", ("styles.css", 2): "certain", ("styles.css", 3): "certain"})
        self.assertEqual(self.where(root, ".plan"), {("index.html", 1): "certain", ("styles.css", 2): "certain", ("styles.css", 3): "likely"})
        self.assertEqual(self.where(root, "Get started"), {("index.html", 1): "certain", ("index.html", 2): "likely"})

    def test_where_names_the_screens_that_carry_the_class(self) -> None:
        link = '<link rel="stylesheet" href="styles.css">'
        root = self.tree({"index.html": link + '<p class="tile">a</p>', "pricing.html": link + '<p class="plan">b</p>',
                          "styles.css": "body { border-radius: 12px }\n@media (min-width: 9px) { .plan { border-radius: 12px } }\n"
                                        ".tile { border-radius: 12px }\n"})
        p = run("project_map.py", str(root), "--json", "--where", "12px", "--prop", "border-radius")
        self.assertEqual([(h["selector"], h["screens"]) for h in json.loads(p.stdout)["hits"]],
                         [("body", ["home", "pricing"]), (".plan", ["pricing"]), (".tile", ["home"])])

    def test_where_class_list_and_component(self) -> None:
        root = self.next_app(**{"src/app/about/page.tsx": '<div className="rounded-xl border p-4" />\n<PlanCard />\n<TeamCard />'})
        card = "src/app/pricing/_components/plan-card.tsx"
        self.assertEqual(self.where(root, "rounded-xl border p-6"), {(card, 1): "certain", ("src/app/about/page.tsx", 1): "likely"})
        self.assertEqual(self.where(root, "PlanCard"), {(card, 1): "certain", ("src/app/about/page.tsx", 2): "certain",
                                                        ("src/app/about/page.tsx", 3): "unsure"})

    def test_check_reports_the_map_without_failing_on_it(self) -> None:
        root = self.tree({"index.html": GOOD_PAGE.replace("/pricing", "gone.html")})
        p = run("check.py", "index.html", "--no-shots", "--widths", "390", cwd=root)
        self.assertIn("[MAP]", p.stdout)
        self.assertIn("gone.html", p.stdout)
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertFalse((root / ".ui-guru").exists())

    def test_shipped_examples_have_no_broken_links(self) -> None:
        for d in sorted(x for x in (ROOT / "examples").iterdir() if x.is_dir()):
            with self.subTest(example=d.name):
                p = run("project_map.py", str(d), "--strict")
                self.assertEqual(p.returncode, 0, p.stdout + p.stderr)


class AttentionMap(Tmp):
    PAGE = ('<!doctype html><html lang="en"><head><style>body{margin:0;font:16px/1.5 sans-serif;background:#fff;color:#111}'
            'main{padding:80px}h1{font-size:56px;line-height:1.1;margin:0 0 24px}.b{display:inline-block;padding:12px 24px;'
            'background:#eee;color:#111}.go{%s}.alt{%s}</style></head><body><main><h1>Invoices for small studios</h1>'
            '<p>Send an invoice in two minutes.</p><a class="b go" href="#a">Start now</a> <a class="b alt" href="#b">See a demo</a>'
            '<p class="sr" style="position:absolute;width:1px;height:1px;overflow:hidden">Hidden words</p></main></body></html>')

    def page(self, name: str, go: str = "background:#c22a10;color:#fff", alt: str = "") -> str:
        (self.dir / name).write_text(self.PAGE % (go, alt), encoding="utf-8")
        return name

    def look(self, *args: str) -> list[dict]:
        p = run("attention_map.py", *args, "--widths", "1440", "--json", "--out", "att", cwd=self.dir)
        if "no Chrome" in p.stdout:
            self.skipTest("no browser")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        return json.loads(p.stdout)

    def test_clear_page_has_headline_then_action(self) -> None:
        r = self.look(self.page("a.html"))[0]
        self.assertEqual(r["items"][r["looks"][0]]["tag"], "H1")
        self.assertEqual(r["items"][r["main"]]["text"], "Start now")
        self.assertEqual(r["found"], [])
        self.assertNotIn("Hidden words", [i["text"] for i in r["items"]])
        self.assertTrue((self.dir / "att" / "a-1440.jpg").read_bytes().startswith(b"\xff\xd8"))

    def test_stronger_higher_and_lower_versions_rank_as_expected(self) -> None:
        pages = [self.page("a.html"), self.page("pale.html", go="background:#f4f4f4;color:#999"),
                 self.page("low.html", go="background:#c22a10;color:#fff;margin-top:420px")]
        strong, pale, low = (r["main_share"] for r in self.look(*pages, "--target", ".go"))
        self.assertGreater(strong, pale * 1.5)
        self.assertGreater(strong, low)

    def test_covered_and_folded_away_elements_are_not_counted(self) -> None:
        pic = '<div role="img" aria-label="%s" style="width:300px;height:100px;background:#e0e"></div>'
        page = (self.PAGE % ("background:#c22a10;color:#fff", "")).replace("</main>", (
            '<div style="position:relative">' + pic % "Under" + '<div style="position:absolute;inset:0;background:#fff">Row</div></div>'
            '<details><summary>More</summary>' + pic % "Folded" + "</details>" + pic % "Shown" + "</main>"))
        (self.dir / "c.html").write_text(page, encoding="utf-8")
        seen = [i["text"] for i in self.look("c.html")[0]["items"]]
        self.assertIn("Shown", seen)
        self.assertNotIn("Under", seen)
        self.assertNotIn("Folded", seen)

    def test_a_photo_collage_counts_once(self) -> None:
        tile = '<div role="img" aria-label="%s" style="width:100px;height:100px;background:#07a"></div>'
        page = (self.PAGE % ("background:#c22a10;color:#fff", "")).replace("</main>", (
            '<div aria-label="Mood" style="display:grid;grid-template-columns:100px 100px;gap:4px">' + tile % "A" + tile % "B" + "</div>"
            '<div style="display:flex;gap:80px">' + tile % "Left" + tile % "Right" + "</div></main>"))
        (self.dir / "g.html").write_text(page, encoding="utf-8")
        seen = [i["text"] for i in self.look("g.html")[0]["items"]]
        self.assertIn("Mood", seen)
        self.assertNotIn("B", seen)
        self.assertIn("Left", seen)
        self.assertIn("Right", seen)

    def test_rival_button_and_missing_target(self) -> None:
        r = self.look(self.page("two.html", alt="background:#c22a10;color:#fff"), "--target", ".go")[0]
        self.assertIn("rival", [f["kind"] for f in r["found"]])
        r = self.look("two.html", "--target", ".nope")[0]
        self.assertIn("no-action", [f["kind"] for f in r["found"]])

    def test_save_then_against_and_a_served_page(self) -> None:
        self.look(self.page("p.html", go=""), "--target", ".go", "--save", "before")
        self.page("p.html")
        p = run("attention_map.py", "p.html", "--target", ".go", "--widths", "1440", "--out", "att", "--against", "before", cwd=self.dir)
        self.assertRegex(p.stdout, r"was [\d.]+% \(\+")
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(self.dir))
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            r = self.look(f"http://127.0.0.1:{srv.server_port}/p.html", "--target", ".go")[0]
        finally:
            srv.shutdown()
            srv.server_close()
        self.assertEqual(r["items"][r["main"]]["text"], "Start now")

    def test_bad_input(self) -> None:
        self.assertEqual(run("attention_map.py", "gone.html", cwd=self.dir).returncode, 2)
        self.assertEqual(run("attention_map.py", "good.html", "--save", "../x", cwd=self.dir).returncode, 2)


@unittest.skipUnless(shutil.which("node"), "node not installed")
class NodeScripts(unittest.TestCase):
    def test_syntax(self) -> None:
        for f in sorted(SCRIPTS.glob("*.mjs")) + sorted((SKILL / "assets").rglob("*.js")):
            with self.subTest(file=f.name):
                p = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
                self.assertEqual(p.returncode, 0, p.stderr)


if __name__ == "__main__":
    unittest.main()
