"""Tests for the UI Guru scripts. Standard library only.

Run from the repo root:  python -m unittest discover -s tests -v
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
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


@unittest.skipUnless(shutil.which("node"), "node not installed")
class NodeScripts(unittest.TestCase):
    def test_syntax(self) -> None:
        for f in sorted(SCRIPTS.glob("*.mjs")) + sorted((SKILL / "assets").rglob("*.js")):
            with self.subTest(file=f.name):
                p = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
                self.assertEqual(p.returncode, 0, p.stderr)


if __name__ == "__main__":
    unittest.main()
