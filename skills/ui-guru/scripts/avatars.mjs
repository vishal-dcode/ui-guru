#!/usr/bin/env node
/*
  UI Guru avatars: write DiceBear SVG avatars to files, generated locally (no HTTP API).
  DiceBear code is MIT; each style has its own art licence (printed after generating).

  Needs the DiceBear packages installed in the PROJECT (or the folder you run this from):
    npm i @dicebear/core @dicebear/styles          (v10/v11, Node 22+)
    or an existing v9 setup: @dicebear/core@9 @dicebear/collection
  This script installs nothing and resolves the packages from the current working directory.

  Usage:
    node <skill>/scripts/avatars.mjs --style glass --seeds "Ada,Lin,Omar" --out public/avatars
         [--size 96] [--radius 50] [--bg e8e4da,dfe6e1] [--zoom 1.3] [--list]
    --seeds   comma-separated names (same name gives the same avatar), or --count 6 for seeds 1..6
    --bg      background colours (hex without #, comma-separated; picked per seed)
    --radius  0 to 50 (50 = circle)
    --zoom    enlarge the art inside its tile, centred (1 = as drawn). shape-grid defaults to 1.3,
              because DiceBear draws it at 65% and the shapes read as small and loose in an icon tile
    --list    print every available style with its licence
*/
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import fs from "node:fs";
import path from "node:path";

const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, a, i, arr) => {
    if (a.startsWith("--")) acc.push([a.slice(2), arr[i + 1] && !arr[i + 1].startsWith("--") ? arr[i + 1] : true]);
    return acc;
  }, [])
);

const req = createRequire(path.join(process.cwd(), "noop.js"));
const tryResolve = (id) => { try { return req.resolve(id); } catch { return null; } };
const load = async (id) => import(pathToFileURL(req.resolve(id)).href);
const camel = (s) => s.replace(/-([a-z])/g, (_, c) => c.toUpperCase());

const corePath = tryResolve("@dicebear/core");
if (!corePath) {
  console.error("DiceBear is not installed here. Run:  npm i @dicebear/core @dicebear/styles   (then run this again from that folder)");
  process.exit(2);
}
const core = await load("@dicebear/core");
function packageDir(id) {
  const entry = tryResolve(id);
  if (!entry) return null;
  let dir = path.dirname(entry);
  while (dir !== path.dirname(dir)) {
    const pj = path.join(dir, "package.json");
    if (fs.existsSync(pj) && JSON.parse(fs.readFileSync(pj, "utf8")).name === id) return dir;
    dir = path.dirname(dir);
  }
  return null;
}
const stylesDirFound = packageDir("@dicebear/styles");
const collectionPkg = tryResolve("@dicebear/collection");
const mode = stylesDirFound && core.Avatar && core.Style ? "v11" : collectionPkg && core.createAvatar ? "v9" : null;
if (!mode) {
  console.error("Found @dicebear/core but no styles. Install @dicebear/styles (v10+) or @dicebear/collection (v9).");
  process.exit(2);
}

const stylesDir = mode === "v11" ? stylesDirFound : null;
function readDefinition(name) {
  const file = path.join(stylesDir, "dist", `${name}.min.json`);
  const alt = path.join(stylesDir, "src", `${name}.json`);
  const f = fs.existsSync(file) ? file : fs.existsSync(alt) ? alt : null;
  return f ? JSON.parse(fs.readFileSync(f, "utf8")) : null;
}

if (args.list) {
  if (mode === "v11") {
    const names = fs.readdirSync(path.join(stylesDir, "src")).filter((f) => f.endsWith(".json")).map((f) => f.slice(0, -5));
    for (const n of names) {
      const d = readDefinition(n);
      console.log(`${n.padEnd(22)} ${d?.meta?.license?.name ?? "?"}${d?.meta?.creator?.name ? "  (" + d.meta.creator.name + ")" : ""}`);
    }
  } else {
    const col = await load("@dicebear/collection");
    console.log(Object.keys(col).join("\n"));
  }
  process.exit(0);
}

const style = String(args.style || "glass");
const seeds = args.seeds
  ? String(args.seeds).split(",").map((s) => s.trim()).filter(Boolean)
  : Array.from({ length: Number(args.count || 6) }, (_, i) => `seed-${i + 1}`);
const out = path.resolve(String(args.out || "avatars"));
const size = Number(args.size || 96);
const radius = Number(args.radius ?? 50);
const zoom = Number(args.zoom ?? (String(args.style || "glass") === "shape-grid" ? 1.3 : 1));
const bg = args.bg ? String(args.bg).split(",").map((c) => c.replace(/^#/, "").trim()) : undefined;
fs.mkdirSync(out, { recursive: true });

let render;
let meta = null;
if (mode === "v11") {
  const def = readDefinition(style);
  if (!def) { console.error(`Unknown style "${style}". Use --list.`); process.exit(2); }
  meta = def.meta || null;
  const st = new core.Style(def);
  render = (seed) => new core.Avatar(st, { seed, size, borderRadius: radius, ...(bg ? { backgroundColor: bg } : {}) }).toString();
} else {
  const col = await load("@dicebear/collection");
  const s = col[camel(style)];
  if (!s) { console.error(`Unknown style "${style}". Use --list.`); process.exit(2); }
  meta = s.meta || null;
  render = (seed) => core.createAvatar(s, { seed, size, radius, ...(bg ? { backgroundColor: bg } : {}) }).toString();
}

// Scale the style's centred canvas transform, e.g. matrix(.65 0 0 .65 17.5 17.5), around the centre.
function applyZoom(svg) {
  if (!(zoom > 0) || zoom === 1) return svg;
  return svg.replace(/matrix\((\d*\.?\d+) 0 0 \1 (\d*\.?\d+) \2\)/g, (m, a, t) => {
    const k = Number(a);
    if (k >= 1 || Math.abs(Number(t) - 50 * (1 - k)) > 0.01) return m; // only centred, shrunk canvases
    const n = Math.min(1, k * zoom);
    const r = (x) => +x.toFixed(3);
    return `matrix(${r(n)} 0 0 ${r(n)} ${r(50 * (1 - n))} ${r(50 * (1 - n))})`;
  });
}

const slug = (s) => s.toLowerCase().normalize("NFKD").replace(/[^\w]+/g, "-").replace(/^-|-$/g, "") || "avatar";
for (const seed of seeds) {
  const file = path.join(out, `${slug(seed)}.svg`);
  fs.writeFileSync(file, applyZoom(render(seed)));
  console.log(path.relative(process.cwd(), file));
}

const lic = meta?.license?.name || meta?.license || "unknown";
console.log(`\nStyle: ${style}  (DiceBear ${mode})  Licence: ${lic}`);
if (/CC BY/i.test(String(lic))) {
  const text = meta?.license?.text || `${style} by ${meta?.creator?.name || meta?.creator}, ${lic}`;
  console.log(`CREDIT REQUIRED on the site's credits/about page and in the report:\n  ${text}`);
} else if (/CC0/i.test(String(lic))) {
  console.log("No credit required (CC0). Mark these avatars as placeholders in the report.");
} else {
  console.log(`Check the licence terms: ${meta?.license?.url || "see @dicebear/styles LICENSE.md"}`);
}
