#!/usr/bin/env python3
"""UI Guru project map: what uses what, what sits in the wrong folder, where else a change applies.
Standard library only. It reads files and never moves, edits or deletes one.

Usage:
  python project_map.py [ROOT]                       check the structure and print the findings
  python project_map.py [ROOT] --write               also save the map to ROOT/.ui-guru/map.md
  python project_map.py [ROOT] --impact FILE         which screens a change in FILE reaches
  python project_map.py [ROOT] --where TERM          every place that shows the same thing
      TERM is a token (--accent), a colour (#1b7f4b), a length (12px, best with --prop border-radius),
      a class (.card), a class list ("rounded-xl border p-6"), a component (PlanCard) or visible text.
      Force the reading with --kind token|colour|length|class|classes|component|text.
  python project_map.py [ROOT] --strict              exit 1 while a reference is broken
  Add --json for machine-readable output, --all to print every line.

Findings (references/project-structure.md):
  ERROR broken     a relative link, image or import points to a file that is not there
  WARN  dead-link  a site link with no page behind it
  WARN  cycle      files that import each other in a loop
  WARN  misplaced  a screen's private file used by another screen
  NOTE  one-screen, crowded, loose-assets, big-file, duplicate, unused, names

--where sorts its hits (references/change-requests.md):
  certain  the same token, value, class, component or words
  likely   almost the same value, or another rule built the same way
  unsure   looks related; ask about it, never change it silently

Exit: 0, 1 with --strict and an ERROR, 2 on bad input.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from posixpath import normpath
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contrast import parse  # noqa: E402
from design_audit import COLOUR_RE, srgb_to_oklch  # noqa: E402

SKIP_DIRS = {"node_modules", "dist", "build", "out", "vendor", "coverage", "venv", "__pycache__", "target"}
CODE = {".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}
VIEW = {".jsx", ".tsx", ".vue", ".svelte", ".astro"}
STYLE = {".css", ".scss", ".sass", ".less"}
HTML = {".html", ".htm"}
DATA = {".json", ".md"}
ASSET = {".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif", ".svg", ".ico", ".woff", ".woff2", ".ttf", ".otf",
         ".mp4", ".webm", ".mp3", ".wav", ".pdf", ".glb", ".riv", ".lottie"}
TEXT = CODE | STYLE | HTML | DATA
TRY_EXT = [".ts", ".tsx", ".js", ".jsx", ".mjs", ".vue", ".svelte", ".astro", ".mdx", ".css", ".scss", ".json"]
TEST_RE = re.compile(r"(^|/)(__tests__|__mocks__|tests?|e2e|cypress|\.?storybook)/|\.(test|spec|stories)\.[a-z]+$", re.I)
FRAMEWORKS = ("next", "nuxt", "@sveltejs/kit", "astro", "vite", "react", "vue", "svelte")
MAX_FILES, MAX_BYTES = 6000, 1_500_000
CROWDED, BIG_CODE, BIG_STYLE, LOOSE = 12, 500, 1500, 3
SERVER_DIRS = {"scripts", "functions", "server", "api", "supabase", "worker", "workers", "prisma", "db", "tools"}
SCREEN_DIRS = {"pages", "screens", "views", "routes"}
STRING_OR_COMMENT = re.compile(r'"(?:\\.|[^"\\])*"|//[^\n]*|/\*.*?\*/', re.S)


def blank(m: re.Match) -> str:
    return re.sub(r"[^\n]", " ", m.group(0))


def read_jsonc(f: Path) -> dict:
    """tsconfig-style JSON: comments and trailing commas allowed, '/*' inside strings left alone."""
    try:
        src = f.read_text(encoding="utf-8-sig", errors="replace")
        src = STRING_OR_COMMENT.sub(lambda m: m.group(0) if m.group(0)[0] == '"' else "", src)
        d = json.loads(re.sub(r",(\s*[}\]])", r"\1", src))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def pascal(s: str) -> str:
    return "".join(w[:1].upper() + w[1:] for w in re.split(r"[^A-Za-z0-9]+", s) if w)


def kebab(s: str) -> str:
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "-", s).lower()


class Project:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.capped = False
        self.files = self.scan()
        self.known = set(self.files)
        self.text: dict[str, str] = {}
        for rel in self.files:
            p = self.root / rel
            if p.suffix.lower() in TEXT and p.stat().st_size <= MAX_BYTES:
                self.text[rel] = p.read_text(encoding="utf-8", errors="replace")
        pkg = read_jsonc(self.root / "package.json")
        self.deps = {**(pkg.get("dependencies") or {}), **(pkg.get("devDependencies") or {})}
        self.framework = next((f for f in FRAMEWORKS if f in self.deps), "")
        self.aliases = self.read_aliases()
        self.out: dict[str, set[str]] = {f: set() for f in self.files}      # every reference
        self.imports: dict[str, set[str]] = {f: set() for f in self.files}  # runtime code imports only
        self.findings: list[dict] = []
        self.role = {f: self.role_of(f) for f in self.files}
        self.routes = self.read_routes()
        for rel, src in self.text.items():
            self.extract(rel, src)
        self.auto_imports()
        self.into: dict[str, set[str]] = {f: set() for f in self.files}
        for a, bs in self.out.items():
            for b in bs:
                self.into[b].add(a)

    # ---------- files

    def scan(self) -> list[str]:
        found: list[str] = []
        for base, dirs, names in os.walk(self.root):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
            for n in sorted(names):
                if Path(n).suffix.lower() in TEXT | ASSET and not n.startswith("."):
                    rel = (Path(base) / n).relative_to(self.root).as_posix()
                    if not TEST_RE.search(rel) and not re.search(r"(^|/)(package-lock|composer)\.json$|\.min\.(js|css)$", rel):
                        found.append(rel)
        ignored = self.git_ignored(found)
        found = [f for f in found if f not in ignored]
        if len(found) > MAX_FILES:
            self.capped = True
            found = found[:MAX_FILES]
        return found

    def git_ignored(self, rels: list[str]) -> set[str]:
        """Files .gitignore leaves out. A root that is itself ignored, or no git, leaves out nothing."""
        try:
            p = subprocess.run(["git", "check-ignore", "-z", "--stdin"], cwd=self.root, input="\0".join(rels).encode("utf-8"),
                               capture_output=True, timeout=30)
        except (OSError, subprocess.SubprocessError):
            return set()
        hit = {x for x in p.stdout.decode("utf-8", "replace").split("\0") if x}
        return set() if len(hit) >= len(rels) else hit

    def read_aliases(self) -> list[tuple[str, str, str]]:
        """(folder the config covers, alias prefix, target folder), deepest config first."""
        out = []
        for rel in self.files:
            if not re.search(r"(^|/)[tj]sconfig[\w.-]*\.json$", rel):
                continue
            here = str(PurePosixPath(rel).parent)
            opts = read_jsonc(self.root / rel).get("compilerOptions") or {}
            base = normpath(f"{here}/{opts.get('baseUrl') or '.'}")
            for key, targets in (opts.get("paths") or {}).items():
                for t in targets if isinstance(targets, list) else []:
                    out.append((here, key, normpath(f"{base}/{t}")))
            if opts.get("baseUrl"):
                out.append((here, "*", normpath(f"{base}/*")))
        out.sort(key=lambda a: (-len(PurePosixPath(a[0]).parts), a[1] == "*", -len(a[1])))
        defaults = [("$lib/*", "src/lib/*")] if "@sveltejs/kit" in self.deps else []
        for mark in ("@/*", "~/*"):
            defaults += [(mark, "src/*"), (mark, "app/*"), (mark, "*")]
        return out + [(".", k, t) for k, t in defaults]

    def role_of(self, rel: str) -> str:
        """screen, frame (layouts and entry points, seen on every screen), kit, tool, piece, style, asset, data."""
        p = PurePosixPath(rel)
        ext, stem = p.suffix.lower(), p.name.split(".")[0]
        parts = [x for x in p.parts[:-1]]
        if parts[:1] == ["src"]:
            parts = parts[1:]
        if ext in HTML:
            return "frame" if self.framework and len(p.parts) == 1 else "screen"
        if ext in ASSET:
            return "asset"
        if ext in STYLE:
            return "style"
        if ext in DATA:
            return "data"
        if rel.endswith(".d.ts") or re.search(r"\.config\.\w+$", rel) or (parts and parts[0] in SERVER_DIRS) \
                or (len(parts) == 0 and stem in ("middleware", "proxy", "instrumentation", "sw", "hooks", "env")):
            return "tool"
        if "next" in self.deps and parts[:1] == ["app"]:
            if stem == "page":
                return "screen"
            if stem in ("layout", "template", "error", "global-error", "not-found", "loading", "default", "route",
                        "icon", "apple-icon", "opengraph-image", "twitter-image", "sitemap", "robots", "manifest"):
                return "frame"
        if stem.startswith("+"):
            return "screen" if stem == "+page" and ext == ".svelte" else "frame"
        if "layouts" in parts:
            return "frame"
        if (parts and parts[0] in SCREEN_DIRS) or (self.framework == "nuxt" and parts[:2] == ["app", "pages"]):
            if stem in ("_app", "_document", "_error") or "api" in parts:
                return "frame"
            if ext in VIEW | {".mdx"} or (self.framework in ("next", "astro") and ext in (".js", ".ts")):
                private = any(x.startswith("_") or x == "components" for x in parts[1:])
                return "piece" if private else "screen"
        if len(parts) == 0 and re.fullmatch(r"main|index|app|App|root|entry[\w-]*", stem) and (self.framework or stem == "main"):
            return "frame"
        if "ui" in parts and ("components" in parts or "packages" in parts):
            return "kit"
        return "piece"

    def read_routes(self) -> list[str]:
        """Regexes for the URLs the framework serves; empty when a router decides them in code."""
        out = []
        for rel, role in self.role.items():
            p = PurePosixPath(rel)
            parts = list(p.parts[1:] if p.parts[0] == "src" else p.parts)
            stem = p.name.split(".")[0]
            if "next" in self.deps and parts[0] == "app" and stem in ("page", "route"):
                segs = parts[1:-1]
            elif self.framework in ("next", "astro") and parts[0] == "pages" and role == "screen":
                segs = parts[1:-1] + ([] if stem == "index" else [stem])
            elif "@sveltejs/kit" in self.deps and parts[0] == "routes" and stem in ("+page", "+server"):
                segs = parts[1:-1]
            else:
                continue
            segs = [s for s in segs if not re.match(r"\((?!\.)|@", s)]
            rx, rx_bare = "", ""
            for i, s in enumerate(segs):
                part = r"(/.*)?" if s.startswith(("[...", "[[")) else r"/[^/]+" if "[" in s else "/" + re.escape(s)
                rx += part
                rx_bare += "" if i == 0 and "[" in s else part  # /[locale]/about also answers /about
            out += [rx, rx_bare]
        return sorted(set(out))

    # ---------- references

    def find(self, path: str) -> str | None:
        """A project path as written in an import -> the file it means."""
        path = normpath(path)
        if path in self.known:
            return path
        m = re.match(r"(.*)\.(js|jsx|mjs)$", path)  # TypeScript writes ./x.js for x.ts
        for c in [path + e for e in TRY_EXT] + ([m.group(1) + e for e in (".ts", ".tsx")] if m else []) \
                + [f"{path}/index{e}" for e in TRY_EXT + [".html"]]:
            if c in self.known:
                return c
        head, _, name = path.rpartition("/")  # Sass partials
        return next((c for c in (f"{head}/_{name}{e}".lstrip("/") for e in ("", ".scss", ".sass")) if c in self.known), None)

    def on_disk(self, path: str) -> bool:
        """There, or written by the last build (a bundle that a hand-made page in public/ loads)."""
        built = normpath(path)
        built = built.split("/", 1)[1] if built.startswith(("public/", "static/")) else built
        try:
            return (self.root / path).exists() or (bool(self.framework) and any(
                (self.root / d / built).exists() for d in ("dist", "build", "out")))
        except OSError:
            return False

    def add(self, level: str, kind: str, file: str, msg: str, line: int = 0) -> None:
        self.findings.append({"level": level, "kind": kind, "file": file, "line": line, "message": msg})

    def module(self, rel: str, spec: str, line: int, runtime: bool) -> None:
        spec = spec.split("?")[0]
        hit, local = None, spec.startswith(".")
        if local:
            target = str(PurePosixPath(rel).parent / spec)
            hit = self.find(target)
            if not hit and (self.on_disk(target) or re.search(r"(^|/)(\$types|\+types)(/|$)|\.json$", spec)):
                return
        else:
            for scope, key, target in self.aliases:
                if scope != "." and not rel.startswith(scope + "/"):
                    continue
                pre, star, post = key.partition("*")
                if (star and spec.startswith(pre) and spec.endswith(post)) or spec == key:
                    path = target.replace("*", spec[len(pre):len(spec) - len(post) or None]) if star else target
                    hit = self.find(path)
                    if hit or (path != "." and self.on_disk(path) and key != "*"):
                        break
            else:
                local = spec.startswith(("@/", "~/", "$lib/"))
        if hit and hit != rel:
            self.out[rel].add(hit)
            if runtime:
                self.imports[rel].add(hit)
        elif not hit and local:
            self.add("ERROR", "broken", rel, f'imports "{spec}", which is not there', line)

    def url(self, rel: str, raw: str, line: int, link: bool = False) -> None:
        u = raw.strip()
        if not u or re.match(r"[a-z][\w+.-]*:|//|#|%23|\?", u, re.I) or re.search(r"[${}<>`+]|\s\w+\(", u):
            return
        u = unquote(re.split(r"[?#]", u)[0])
        ext = PurePosixPath(u).suffix.lower()
        markup = PurePosixPath(rel).suffix.lower()
        if u.startswith("/"):
            path = u.strip("/")
            for base in ("", "public/", "static/"):
                hit = self.find(base + path) if path else self.find("index.html")
                hit = hit or (self.find(base + path + ".html") if path else None)
                if hit:
                    self.out[rel].add(hit)
                    return
            if path and any(self.on_disk(base + path) for base in ("", "public/", "static/")):
                return
            if ext in ASSET | STYLE | CODE | HTML:
                self.add("WARN", "dead-link", rel, f'points to "{u}", and no such file is served', line)
            elif link and not path.startswith(("api/", "_")):
                clean = "/" + path if path else ""
                if (self.routes and not any(re.fullmatch(r, clean) for r in self.routes)) or (not self.framework and path):
                    self.add("WARN", "dead-link", rel, f'links to "{u}", and no page answers it', line)
            return
        if self.framework and markup not in HTML and not u.startswith("."):
            if u.startswith(("@/", "~/")):
                self.module(rel, u, line, False)
            return  # a package stylesheet, or text
        if self.framework and markup in (".jsx", ".tsx", ".js", ".ts", ".mdx"):
            return  # relative URLs in JSX resolve against the page address, not the file
        target = str(PurePosixPath(rel).parent / u)
        hit = self.find(target) or (self.find(target + ".html") if link else None)
        if hit:
            if hit != rel:
                self.out[rel].add(hit)
        elif not self.on_disk(target):
            self.add("ERROR", "broken", rel, f'points to "{u}", which is not there', line)

    def extract(self, rel: str, src: str) -> None:
        ext = PurePosixPath(rel).suffix.lower()
        if ext in DATA:
            return

        def at(m: re.Match) -> int:
            return src.count("\n", 0, m.start()) + 1

        src = re.sub(r"<!--.*?-->", blank, src, flags=re.S) if ext in HTML | {".vue", ".svelte", ".astro"} else src
        src = re.sub(r"(?m)^[ \t]*(/\*.*?\*/|//[^\n]*)", blank, src, flags=re.S) if ext not in HTML else src
        script = src if ext in CODE else ""
        markup, css = src, src if ext in STYLE else ""
        if ext in HTML:
            keep = lambda tag: re.sub(rf"(?is)(?:\A|</{tag}>).*?(?=<{tag}\b|\Z)", blank, src)  # noqa: E731
            script, css = keep("script"), keep("style")
            markup = re.sub(r"(?is)(<script\b[^>]*>)(.*?)(?=</script>)", lambda m: m.group(1) + "\n" * m.group(2).count("\n"), src)
        elif ext in (".vue", ".svelte", ".astro"):
            css = re.sub(r"(?is)(?:\A|</style>).*?(?=<style\b|\Z)", blank, src)
        if script:
            for m in re.finditer(r"""(?m)^[ \t]*(?:import|export)\s+(type\s+)?(?:[\w*{$][^'";]*?\sfrom\s*|[{*][^'";]*?from\s*)?["']([^"'\n]+)["']""", script):
                if ext not in HTML or m.group(2).startswith("."):
                    self.module(rel, m.group(2), at(m), not m.group(1))
            for m in re.finditer(r"""\b(?:import|require)\(\s*["']([^"'\n]+)["']\s*\)""", script):
                if ext not in HTML or m.group(1).startswith("."):
                    self.module(rel, m.group(1), at(m), False)  # lazy: not part of a load-order loop
            for m in re.finditer(r"""new URL\(\s*["'](\.[^"'\n]+)["']\s*,\s*import\.meta""", script):
                self.module(rel, m.group(1), at(m), False)
        if ext in STYLE or css.strip():
            for m in re.finditer(r"""@(?:import|use|forward)\s+(?:url\()?\s*["']([^"']+)["']|url\(\s*["']?([^"')]+)["']?\s*\)""", css):
                self.url(rel, m.group(1) or m.group(2), at(m))
        if ext in HTML | VIEW | {".mdx"}:
            for m in re.finditer(r"""(?<![\w:.-])(href|src|poster|to)=\{?["']([^"'{}]+)["']""", markup):
                tag = re.search(r"<([\w.-]+)[^<]*\Z", markup[max(0, m.start() - 600):m.start()])
                name = tag.group(1) if tag else ""
                if not name or (m.group(1) == "to" and name not in ("Link", "NavLink", "NuxtLink", "RouterLink", "router-link")):
                    continue
                self.url(rel, m.group(2), at(m), link=m.group(1) in ("href", "to") and name != "link")
            for m in re.finditer(r"""\bsrcset=["']([^"'{}]+)["']""", markup, re.I):
                for part in re.split(r",\s+", m.group(1)):
                    self.url(rel, part.split()[0] if part.split() else "", at(m))

    def auto_imports(self) -> None:
        """Nuxt uses components by tag, without an import line."""
        if "nuxt" not in self.deps:
            return
        names: dict[str, str] = {}
        for rel in self.files:
            m = re.match(r"(?:app/|src/)?components/(.+)\.vue$", rel)
            if m:
                segs = [pascal(s) for s in m.group(1).split("/")]
                names["".join(segs)] = names[segs[-1]] = rel
        for rel, src in self.text.items():
            if rel.endswith(".vue"):
                for tag in set(re.findall(r"<([A-Za-z][\w-]*)", src)):
                    hit = names.get(pascal(tag)) if "-" in tag or tag[0].isupper() else None
                    if hit and hit != rel:
                        self.out[rel].add(hit)

    # ---------- reading the graph

    def screens_of(self, rel: str) -> tuple[set[str], bool]:
        """Screens that show this file, and whether a frame (so every screen under it) does."""
        if self.role[rel] == "screen":
            return {rel}, False
        screens, framed, seen, todo = set(), self.role[rel] == "frame", {rel}, [rel]
        while todo:
            for up in self.into[todo.pop()] - seen:
                seen.add(up)
                if self.role[up] == "screen":
                    screens.add(up)
                elif self.role[up] == "frame":
                    framed = True
                else:
                    todo.append(up)
        return screens, framed

    def name(self, rel: str) -> str:
        p = PurePosixPath(rel)
        if p.name.split(".")[0] in ("page", "+page", "index") and len(p.parts) > 1:
            segs = [s for s in p.parts[:-1] if s not in ("src", "app", "pages", "routes") and not s.startswith("(")]
            return "/".join(segs) or "home"
        stem = p.name.split(".")[0]
        return "home" if stem == "index" else stem

    def owner(self, rel: str) -> str | None:
        """The folder a private file belongs to: a route folder, a page folder or one feature."""
        parts = PurePosixPath(rel).parts[:-1]
        i = 1 if parts[:1] == ("src",) else 0
        if len(parts) <= i:
            return None
        if parts[i] == "app" and "next" in self.deps:
            end = next((k for k, s in enumerate(parts) if s.startswith("_") or s == "components"), len(parts))
            return "/".join(parts[:end])
        if parts[i] in ("features", "modules", *SCREEN_DIRS) and len(parts) > i + 1:
            end = next((k for k, s in enumerate(parts) if s.startswith("_") or s == "components"), len(parts))
            return "/".join(parts[:i + 2] if parts[i] in ("features", "modules") else parts[:end])
        return None

    def cycles(self) -> list[list[str]]:
        index, low, stack, on, out = {}, {}, [], set(), []
        for start in self.files:
            if start in index:
                continue
            work = [(start, iter(sorted(self.imports[start])))]
            index[start] = low[start] = len(index)
            stack.append(start)
            on.add(start)
            while work:
                node, it = work[-1]
                nxt = next(it, None)
                if nxt is None:
                    work.pop()
                    if work:
                        low[work[-1][0]] = min(low[work[-1][0]], low[node])
                    if low[node] == index[node]:
                        group = []
                        while True:
                            x = stack.pop()
                            on.discard(x)
                            group.append(x)
                            if x == node:
                                break
                        if len(group) > 1:
                            out.append(sorted(group))
                elif nxt not in index:
                    index[nxt] = low[nxt] = len(index)
                    stack.append(nxt)
                    on.add(nxt)
                    work.append((nxt, iter(sorted(self.imports[nxt]))))
                elif nxt in on:
                    low[node] = min(low[node], index[nxt])
        return out

    def judge(self) -> None:
        screens = [f for f, r in self.role.items() if r == "screen"]
        for group in self.cycles():
            self.add("WARN", "cycle", group[0], "import each other in a loop: " + ", ".join(group[:5])
                     + (f" +{len(group) - 5} more" if len(group) > 5 else ""))

        folders: dict[str, list[str]] = {}
        for f, role in self.role.items():
            folders.setdefault(str(PurePosixPath(f).parent), []).append(f)
            own = self.owner(f)
            if own and role in ("piece", "style") and PurePosixPath(f).suffix.lower() in VIEW | STYLE:
                feature = re.match(r"(src/)?(features|modules)/", own)
                outside = [u for u in sorted(self.into[f]) if not u.startswith(own + "/")
                           and not (feature and self.role[u] in ("screen", "frame"))]
                if outside:
                    self.add("WARN", "misplaced", f, f"belongs to {own}/ but {outside[0]}"
                             + (f" and {len(outside) - 1} more use it" if len(outside) > 1 else " uses it")
                             + ": move it to the shared components folder")

        for folder, inside in folders.items():
            last = PurePosixPath(folder).name
            pieces = [f for f in inside if self.role[f] == "piece" and PurePosixPath(f).suffix.lower() in VIEW]
            code = [f for f in inside if self.role[f] in ("piece", "style", "screen") and self.role[f] != "asset"]
            if last in ("components", "src") and len(screens) >= 3:
                plan: dict[str, list[str]] = {}
                for f in pieces:
                    s, framed = self.screens_of(f)
                    plan.setdefault(self.name(next(iter(s))) if len(s) == 1 and not framed else "shared", []).append(f)
                single = {k: v for k, v in plan.items() if k != "shared"}
                if len(pieces) > CROWDED:
                    self.add("NOTE", "crowded", folder, f"{len(pieces)} components loose in one folder; by who uses them: "
                             + "; ".join(f"{k} ({', '.join(PurePosixPath(x).stem for x in v)})" for k, v in sorted(plan.items())))
                else:
                    for k, v in sorted(single.items()):
                        for f in v:
                            self.add("NOTE", "one-screen", f, f'only the "{k}" screen uses it: it can sit beside that screen')
            elif len(code) > CROWDED and last not in ("ui", "icons", "lib", "hooks", "content", *SCREEN_DIRS):
                self.add("NOTE", "crowded", folder, f"{len(code)} files loose in one folder: group them by screen or by job")
            loose = [f for f in inside if self.role[f] == "asset" and not re.match(r"(favicon|icon|apple|og|logo)", PurePosixPath(f).name, re.I)]
            if len(loose) >= LOOSE and any(self.role[f] in ("screen", "frame", "piece") for f in inside) \
                    and last not in ("assets", "icons", "images"):
                self.add("NOTE", "loose-assets", folder, f"{len(loose)} images or fonts sit among the code: give them one assets folder")
            style = {("Pascal" if re.match(r"[A-Z]", s) else "kebab") for f in pieces
                     for s in [PurePosixPath(f).name.split(".")[0]] if re.match(r"[A-Z]", s) or "-" in s}
            if len(style) > 1:
                self.add("NOTE", "names", folder, "mixes PascalCase and kebab-case component files: keep one")

        mentioned = "\n".join(self.text.values())
        hashes: dict[str, str] = {}
        for f, role in self.role.items():
            p = PurePosixPath(f)
            ext = p.suffix.lower()
            if re.search(r"(?i)([ _-]copy([ _-]?[0-9]+)?$|[ _-](final|old|backup|v[0-9]+)$|^untitled|[(][0-9]+[)]$)", p.stem) and ext not in DATA:
                self.add("NOTE", "names", f, "name says when it was made, not what it is")
            if f in self.text and role in ("piece", "screen", "style") and ext not in HTML:
                n, limit = self.text[f].count("\n") + 1, BIG_STYLE if ext in STYLE else BIG_CODE
                if n > limit:
                    self.add("NOTE", "big-file", f, f"{n} lines (over {limit}): split it by section")
            if role in ("piece", "style", "asset"):
                raw = (self.root / f).read_bytes() if (self.root / f).stat().st_size <= MAX_BYTES * 4 else b""
                if len(raw) > 200:
                    h = hashlib.sha256(raw).hexdigest()
                    if h in hashes and not re.match(r"(favicon|icon|apple|og)", p.name):
                        self.add("NOTE", "duplicate", f, f"same content as {hashes[h]}: keep one")
                    hashes.setdefault(h, f)
                served = p.parts[0] in ("public", "static") and re.match(r"(favicon|icon|apple|og|robots|site|manifest)", p.name)
                if not self.into[f] and not served and not (role == "asset" and re.match(r"(favicon|icon|apple|og)", p.name)) \
                        and not re.search(rf"(?<![\w-]){re.escape(p.name)}", mentioned) \
                        and not (ext in CODE and re.search(rf"[\"'/]{re.escape(p.stem)}[\"']", mentioned)):
                    self.add("NOTE", "unused", f, "nothing seems to use it: check for dynamic use, then ask before removing it")
        for kind in ("unused", "duplicate"):  # one line per folder once it repeats
            by: dict[str, list[dict]] = {}
            for x in [x for x in self.findings if x["kind"] == kind]:
                by.setdefault(str(PurePosixPath(x["file"]).parent), []).append(x)
            for folder, xs in by.items():
                if len(xs) > 3:
                    self.findings = [x for x in self.findings if x not in xs]
                    names = ", ".join(PurePosixPath(x["file"]).name for x in xs[:6]) + (f" +{len(xs) - 6} more" if len(xs) > 6 else "")
                    self.add("NOTE", kind, folder, (f"nothing seems to use {len(xs)} files; check for dynamic use, then ask before removing: "
                                                    if kind == "unused" else f"{len(xs)} files repeat others: ") + names)
        order = {"ERROR": 0, "WARN": 1, "NOTE": 2}
        self.findings.sort(key=lambda x: (order[x["level"]], x["kind"], x["file"], x["line"]))

    # ---------- the written map

    def markdown(self) -> str:
        cut = lambda xs, n: ", ".join(xs[:n]) + (f" +{len(xs) - n} more" if len(xs) > n else "")  # noqa: E731
        screens = [f for f, r in self.role.items() if r == "screen"]
        own: dict[str, list[str]] = {s: [] for s in screens}
        shared: list[tuple[int, str, str]] = []
        for f, role in self.role.items():
            if role in ("piece", "style", "kit"):
                s, framed = self.screens_of(f)
                if len(s) == 1 and not framed:
                    own[next(iter(s))].append(f)
                elif s or framed:
                    shared.append((len(screens) if framed else len(s), f, "every screen" if framed else f"{len(s)} screens"))
        shared.sort(key=lambda x: (-x[0], x[1]))
        tokens = sorted(((len(re.findall(r"(?m)(?:^|[{;])\s*--[\w-]+\s*:", t)), f) for f, t in self.text.items()
                         if PurePosixPath(f).suffix.lower() in STYLE | HTML), reverse=True)
        lines = ["# Project map", "",
                 "Written by `project_map.py --write`. Read it before searching the project; refresh it after files move.",
                 "Design decisions the user confirmed are in `decisions.md` beside this file.", "",
                 f"{len(self.files)} files, {len(screens)} screens" + (f", {self.framework}" if self.framework else ", static") + ".", "",
                 "## Screens", "", "| Screen | File | Its own files |", "|---|---|---|"]
        lines += [f"| {self.name(s)} | `{s}` | {cut([f'`{x}`' for x in own[s]], 8) or 'none'} |" for s in screens[:60]]
        if len(screens) > 60:
            lines.append(f"| +{len(screens) - 60} more | | |")
        lines += ["", "## Shared (a change here shows in more than one place)", ""]
        lines += [f"- `{f}`: {label}" for _, f, label in shared[:25]] or ["- nothing yet"]
        if len(shared) > 25:
            lines.append(f"- +{len(shared) - 25} more")
        lines += ["", "## Where the design tokens live", ""]
        lines += [f"- `{f}`: {n} custom properties" for n, f in tokens[:4] if n > 2] or ["- no token file found"]
        lines += ["", "## Open findings", ""]
        lines += [f"- {show(x)}" for x in self.findings[:30]] or ["- none"]
        if len(self.findings) > 30:
            lines.append(f"- +{len(self.findings) - 30} more")
        return "\n".join(lines) + "\n"


def show(x: dict) -> str:
    return f"{x['level']:<5} {x['kind']:<12} {x['file']}{':' + str(x['line']) if x['line'] else ''}: {x['message']}"


# ---------- where else does this appear

RADIUS = r"border(?:-[a-z]+)*-radius|--r(?:ad(?:ius)?)?(?:-[\w-]+)?|--[\w-]+-radius"


def same_prop(prop: str, want: str) -> bool:
    prop = kebab(prop)
    if want in ("radius", "border-radius"):
        return bool(re.fullmatch(RADIUS, prop))
    return prop == want or prop.startswith(want + "-")


def prop_before(src: str, pos: int) -> str:
    m = re.search(r"([\w-]+)[\"']?\s*[:=]\s*[^:;{}\n]*\Z", src[max(0, pos - 160):pos])
    return m.group(1) if m else ""


def rules(src: str, ext: str):
    """(selector, declarations, offset) for each CSS rule in a stylesheet or a <style> block."""
    if ext in HTML | VIEW:
        src = re.sub(r"(?is)(?:\A|</style>).*?(?=<style\b|\Z)", blank, src)
        src = re.sub(r"(?i)<style\b[^>]*>", blank, src)
    elif ext not in STYLE:
        return
    src = re.sub(r"/\*.*?\*/", blank, src, flags=re.S)
    for m in re.finditer(r"([^{};]+)\{([^{}]*)\}", src):
        sel = m.group(1).strip()
        decl = {re.sub(r"\s+", " ", d.strip().lower()) for d in m.group(2).split(";") if ":" in d}
        if sel and decl and not sel.startswith(("@", "from", "to", "0%", "100%")):
            yield re.sub(r"\s+", " ", sel), decl, m.start(1) + len(m.group(1)) - len(m.group(1).lstrip())


def selector_at(src: str, pos: int) -> str:
    """The CSS selector a position sits in (or starts), without its @media wrapper."""
    depth, i = 0, pos - 1
    while i >= 0:
        if src[i] == "}":
            depth += 1
        elif src[i] == "{":
            if depth == 0:
                sel = re.search(r"[^{};]*\Z", src[:i]).group(0).strip()
                if not sel.startswith("@"):
                    return re.sub(r"\s+", " ", sel)
                break
            depth -= 1
        i -= 1
    m = re.match(r"\s*([^{};]+)\{", src[pos:])
    return re.sub(r"\s+", " ", m.group(1).strip()) if m else ""


def px(v: str) -> float | None:
    m = re.fullmatch(r"(-?\d*\.?\d+)(px|rem)", v.strip().lower())
    return float(m.group(1)) * (16 if m.group(2) == "rem" else 1) if m else None


def lab(c: str) -> tuple[float, float, float, float] | None:
    import math
    try:
        r, g, b, a = parse(c)
    except (ValueError, IndexError, TypeError):
        return None
    L, C, H = srgb_to_oklch(r, g, b)
    return L, C * math.cos(math.radians(H)), C * math.sin(math.radians(H)), a


def guess_kind(term: str, p: Project) -> str:
    words = term.split()
    if re.fullmatch(r"--[\w-]+", term):
        return "token"
    if COLOUR_RE.fullmatch(term):
        return "colour"
    if px(term) is not None:
        return "length"
    if re.fullmatch(r"\.[\w-]+", term):
        return "class"
    if len(words) > 1 and sum(bool(re.search(r"[-:\[]", w)) for w in words) * 2 >= len(words):
        return "classes"
    if re.fullmatch(r"[A-Z]\w+", term) and any(re.search(rf"<{term}\b", t) for t in p.text.values()):
        return "component"
    return "text"


def where(p: Project, term: str, kind: str, prop: str) -> list[dict]:
    hits: dict[tuple[str, int], dict] = {}
    rank = {"certain": 0, "likely": 1, "unsure": 2}

    seen_on: dict[tuple[str, str], list[str]] = {}

    def shown_on(rel: str, sel: str) -> list[str]:
        """Screens that show it. For a class rule: only those whose markup carries the class."""
        if (rel, sel) not in seen_on:
            all_screens = reach(p, {rel})
            classes = re.findall(r"\.([A-Za-z][\w-]*)", sel.split(",")[0])
            if classes and "," not in sel:
                rx = re.compile(rf"(?<![\w.-]){re.escape(classes[-1])}(?![\w-])")
                users = {f for f, t in design.items() if PurePosixPath(f).suffix.lower() not in STYLE and
                         any(rx.search(m) for m in re.findall(r"class(?:Name|List)?[^\"'`\n]{0,24}[\"'`]([^\"'`]*)", t))}
                named = reach(p, users)
                # a shared script may draw the class anywhere; the pages that hold it in markup are the better answer
                pages = reach(p, {f for f in users if p.role[f] == "screen"})
                all_screens = (pages or named) if not p.framework else named
            seen_on[rel, sel] = all_screens
        return seen_on[rel, sel]

    def hit(level: str, rel: str, pos: int, why: str) -> None:
        src = p.text[rel]
        line = src.count("\n", 0, pos) + 1
        old = hits.get((rel, line))
        if old and rank[old["level"]] <= rank[level]:
            return
        code = src.splitlines()[line - 1].strip() if src else ""
        col = pos - (src.rfind("\n", 0, pos) + 1)
        if len(code) > 110:
            code = "..." + src.splitlines()[line - 1][max(0, col - 40):col + 70].strip() + "..."
        sel = selector_at(design[rel], pos) if PurePosixPath(rel).suffix.lower() in STYLE and rel in design else ""
        hits[rel, line] = {"level": level, "file": rel, "line": line, "why": why, "code": code, "selector": sel,
                           "screens": shown_on(rel, sel)}

    design = {f: re.sub(r"/[*].*?[*]/", blank, t, flags=re.S) if PurePosixPath(f).suffix.lower() in STYLE else t
              for f, t in p.text.items() if PurePosixPath(f).suffix.lower() not in DATA and p.role[f] != "tool"}
    tokens = [(f, m) for f, t in design.items() for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;{}]+)", t)]

    def token_uses(name: str) -> None:
        tail = re.sub(r"^--(color|radius|text|font|shadow|spacing)-", "", name)
        for f, t in design.items():
            for m in re.finditer(rf"(?<![\w-]){re.escape(name)}(?![\w-])", t):
                defines = re.match(r"\s*:", t[m.end():m.end() + 4])
                hit("certain", f, m.start(), f"{'sets' if defines else 'uses'} {name}")
            if tail != name:
                for m in re.finditer(rf"(?<![\w-])(?:[a-z]+-)+{re.escape(tail)}(?![\w-])", t):
                    if PurePosixPath(f).suffix.lower() not in STYLE:
                        hit("certain", f, m.start(), f"utility class of {name}")

    if kind == "token":
        token_uses(term)
        for value in {re.sub(r"\s+", " ", m.group(2).strip()) for _, m in tokens if m.group(1) == term}:
            if COLOUR_RE.fullmatch(value):
                for h in where(p, value, "colour", prop):
                    key = (h["file"], h["line"])
                    if key not in hits:
                        hits[key] = {**h, "level": "likely" if h["level"] == "certain" else "unsure",
                                     "why": f"{h['why']} as {term}, without the token"}
    elif kind == "colour":
        target = lab(term)
        if not target:
            return []
        carriers = set()
        for f, t in design.items():
            for m in COLOUR_RE.finditer(t):
                if re.search(r"(href=[\"']?|&|url\([\"']?)\Z", t[max(0, m.start() - 8):m.start()]):
                    continue
                c = lab(m.group(0))
                if not c or abs(c[3] - target[3]) > 0.02:
                    continue
                gap = sum((x - y) ** 2 for x, y in zip(c[:3], target[:3])) ** 0.5
                if gap <= 0.035:
                    name = prop_before(t, m.start())
                    hit("certain" if gap < 0.004 else "likely", f, m.start(),
                        ("same colour" if gap < 0.004 else f"almost the same colour, {m.group(0)}") + (f", on {name}" if name else ""))
                    if gap < 0.004 and name.startswith("--"):
                        carriers.add(name)
        for name in carriers:
            token_uses(name)
    elif kind == "length":
        size = px(term)
        carriers = {m.group(1) for _, m in tokens if px(m.group(2)) == size and (not prop or same_prop(m.group(1), prop))}
        for f, t in design.items():
            for m in re.finditer(r"(?<![\w.#-])-?\d*\.?\d+(?:px|rem)\b", t):
                got = px(m.group(0))
                name = prop_before(t, m.start())
                util = re.search(r"([a-z-]+)-\[\Z", t[max(0, m.start() - 24):m.start()])
                name = {"rounded": "border-radius", "gap": "gap", "p": "padding", "m": "margin"}.get(util.group(1), util.group(1)) if util else name
                if got is None or not name:
                    continue
                if not prop:
                    if got == size:
                        hit("likely", f, m.start(), f"same length, on {name}")
                elif same_prop(name, prop):
                    if got == size:
                        hit("certain", f, m.start(), f"same length, on {name}")
                    elif abs(got - size) <= max(2, size * 0.25):
                        hit("unsure", f, m.start(), f"close: {m.group(0)} on {name}")
            for name in carriers:
                for m in re.finditer(rf"var\(\s*{re.escape(name)}(?![\w-])", t):
                    on = prop_before(t, m.start())
                    if not prop or same_prop(on, prop):
                        hit("certain" if prop else "likely", f, m.start(), f"uses {name}" + (f", on {on}" if on else ""))
    elif kind == "class":
        cls = term.lstrip(".")
        every = [(f, sel, decl, pos) for f, t in design.items() for sel, decl, pos in rules(t, PurePosixPath(f).suffix.lower())]
        mine = [d for _, sel, d, _ in every if any(re.fullmatch(rf"\.{re.escape(cls)}", s.strip()) for s in sel.split(","))]
        mine_all = set().union(*mine) if mine else set()
        for f, sel, decl, pos in every:
            if re.search(rf"\.{re.escape(cls)}(?![\w-])", sel):
                hit("certain", f, pos, f"rule for .{cls}")
            else:
                both = mine_all & decl
                if len(both) >= 3 and len(both) / len(mine_all | decl) >= 0.5:
                    hit("likely", f, pos, f"built the same way ({len(both)} shared declarations)")
        for f, t in design.items():
            for m in re.finditer(r"class(?:Name)?=\{?[\"'`]([^\"'`]*)", t):
                names = m.group(1).split()
                if cls in names:
                    hit("certain", f, m.start(), f"element with .{cls}")
                elif any(n.startswith((cls + "-", cls + "_")) for n in names):
                    hit("unsure", f, m.start(), f"class named after .{cls}")
    elif kind == "classes":
        want = set(term.split())
        for f, t in design.items():
            for m in re.finditer(r"[\"'`]([^\"'`\n]{3,})[\"'`]", t):
                got = set(m.group(1).split())
                both = want & got
                if both == want:
                    hit("certain", f, m.start(), "has every class")
                elif len(both) >= 2 and len(both) / len(want) >= 0.6:
                    hit("likely", f, m.start(), f"has {len(both)} of {len(want)}; missing {' '.join(sorted(want - both))}")
    elif kind == "component":
        last = re.findall(r"[A-Z][a-z0-9]*", term)[-1:]
        for f, t in design.items():
            for m in re.finditer(r"<([A-Z]\w*)|<([a-z]+(?:-[a-z]+)+)", t):
                name = pascal(m.group(1) or m.group(2))
                if name == term:
                    hit("certain", f, m.start(), f"shows {term}")
                elif last and name.endswith(last[0]):
                    hit("unsure", f, m.start(), f"another {last[0].lower()}: {name}")
            for m in re.finditer(rf"(?:function|const|class)\s+{re.escape(term)}\b", t):
                hit("certain", f, m.start(), f"defines {term}")
    else:
        rx = r"\s+".join(re.escape(w) for w in term.split())
        for f, t in p.text.items():
            if p.role[f] == "tool" or (p.role[f] == "data" and not re.search(r"(^|/)(content|data|locales|messages|posts|blog)/", f)):
                continue  # notes and settings are not on the page
            for m in re.finditer(rf"(?<!\w){rx}(?!\w)", t, re.I):
                same = re.sub(r"\s+", " ", m.group(0)) == " ".join(term.split())
                hit("certain" if same else "likely", f, m.start(), "same words" if same else "same words, other case")
    return sorted(hits.values(), key=lambda h: (rank[h["level"]], h["file"], h["line"]))


def reach(p: Project, rels: set[str]) -> list[str]:
    names, framed = set(), False
    for rel in rels:
        s, fr = p.screens_of(rel)
        framed |= fr
        names |= {p.name(x) for x in s}
    return (["every screen that shares the layout"] if framed else []) + sorted(names)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    argv = list(sys.argv[1:] if argv is None else argv)
    for i, a in enumerate(argv[:-1]):  # let --where take a value that starts with dashes
        if a == "--where":
            argv[i:i + 2] = [f"--where={argv[i + 1]}"]
            break
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--impact", metavar="FILE")
    ap.add_argument("--where", metavar="TERM")
    ap.add_argument("--kind", choices=["token", "colour", "length", "class", "classes", "component", "text"])
    ap.add_argument("--prop", default="", help="with a length: the CSS property it sits on, such as border-radius")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args(argv)
    root = Path(a.root)
    if not root.is_dir():
        print(f"not a folder: {root}", file=sys.stderr)
        return 2
    p = Project(root)
    if p.capped:
        print(f"UI GURU MAP: only the first {MAX_FILES} files were read; point it at one app.", file=sys.stderr)

    if a.where is not None:
        term = a.where.strip()
        if not term:
            print("--where needs something to look for", file=sys.stderr)
            return 2
        kind = a.kind or guess_kind(term, p)
        found = where(p, term, kind, a.prop.lower())
        screens = {lv: sorted({s for h in found if h["level"] == lv for s in h["screens"]}) for lv in ("certain", "likely", "unsure")}
        if a.json:
            print(json.dumps({"term": term, "kind": kind, "hits": found, "screens": screens}, indent=2))
            return 0
        print(f'UI GURU MAP: where "{term}" appears (read as {kind})')
        for lv in ("certain", "likely", "unsure"):
            rows = [h for h in found if h["level"] == lv]
            if rows:
                print(f"\n{lv} ({len(rows)} places in {len({h['file'] for h in rows})} files) on: {', '.join(screens[lv]) or 'no screen yet'}")
                for h in rows if a.all else rows[:30]:
                    print(f"  {h['file']}:{h['line']}  {h['selector'] + ': ' if h['selector'] else ''}{h['why']}"
                          f"  [{', '.join(h['screens']) or 'not on a screen'}]\n      {h['code']}")
                if len(rows) > 30 and not a.all:
                    print(f"  +{len(rows) - 30} more (--all)")
        if not found:
            print("nothing found; try another --kind, or look at the screenshots")
        return 0

    if a.impact:
        raw = Path(a.impact)
        options = [raw.resolve()] if raw.is_absolute() else [p.root / raw, raw.resolve()]
        rel = next((r for o in options for r in [Path(os.path.relpath(o, p.root)).as_posix()] if r in p.known), None)
        if not rel:
            print(f"not in the project: {a.impact}", file=sys.stderr)
            return 2
        screens = reach(p, {rel})
        if a.json:
            print(json.dumps({"file": rel, "used_by": sorted(p.into[rel]), "screens": screens}, indent=2))
        else:
            print(f"UI GURU MAP: {rel}\nused by: {', '.join(sorted(p.into[rel])) or 'nothing'}\nreaches: {', '.join(screens) or 'no screen'}")
        return 0

    p.judge()
    if a.write:
        out = p.root / ".ui-guru" / "map.md"
        out.parent.mkdir(exist_ok=True)
        out.write_text(p.markdown(), encoding="utf-8")
    errors = [x for x in p.findings if x["level"] == "ERROR"]
    if a.json:
        print(json.dumps({"root": str(p.root), "framework": p.framework, "files": len(p.files), "roles": p.role,
                          "uses": {k: sorted(v) for k, v in p.out.items() if v}, "findings": p.findings}, indent=2))
    else:
        screens = sum(r == "screen" for r in p.role.values())
        print(f"UI GURU MAP: {len(p.files)} files, {screens} screens, {sum(map(len, p.out.values()))} links between files")
        for x in p.findings if a.all else p.findings[:40]:
            print(show(x))
        if len(p.findings) > 40 and not a.all:
            print(f"+{len(p.findings) - 40} more (--all)")
        print(f"{len(errors)} errors, {sum(x['level'] == 'WARN' for x in p.findings)} warnings, "
              f"{sum(x['level'] == 'NOTE' for x in p.findings)} notes" + (f"; map saved to {out}" if a.write else ""))
    return 1 if a.strict and errors else 0


if __name__ == "__main__":
    sys.exit(main())
