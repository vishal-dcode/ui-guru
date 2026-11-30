#!/usr/bin/env node
// UI Guru photos.mjs: find and download real, licensed photographs for a page, with credits.
//
// Usage:
//   node photos.mjs "<query>" [--count 6] [--out public/photos] [--name lake]
//                   [--orientation landscape|portrait|square] [--provider auto|openverse|unsplash|pexels]
//
// Providers (auto tries them in this order):
//   unsplash   when UNSPLASH_ACCESS_KEY is set (free key: unsplash.com/developers)
//   pexels     when PEXELS_API_KEY is set (free key: pexels.com/api)
//   openverse  always, no key: CC0, public domain and CC BY images (license=cc0,pdm,by)
//
// Writes <out>/<name>-<n>.jpg, appends one line per photo to <out>/CREDITS.md and keeps
// <out>/credits.json for the report. Node 22+ (built-in fetch). Network access required.
// Every photo is licensed for commercial use; CC BY photos must keep their credit line on the
// page or in the site credits. Never use these for real people presented as customers or staff.

import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

const args = process.argv.slice(2);
const query = args.find(a => !a.startsWith('--') && !isFlagValue(a));
function isFlagValue(a) { const i = args.indexOf(a); return i > 0 && args[i - 1].startsWith('--'); }
function opt(name, dflt) { const i = args.indexOf('--' + name); return i >= 0 ? args[i + 1] : dflt; }

if (!query) {
  console.error('Usage: node photos.mjs "<query>" [--count 6] [--out photos] [--name slug] [--orientation landscape|portrait|square] [--provider auto|openverse|unsplash|pexels]');
  process.exit(1);
}
const count = Math.max(1, Math.min(30, parseInt(opt('count', '6'), 10)));
const out = opt('out', 'photos');
const name = opt('name', query.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 32));
const orientation = opt('orientation', 'landscape');
let provider = opt('provider', 'auto');
const UA = 'ui-guru-photos/1.0 (+https://github.com/vishal-dcode/ui-guru)';

if (provider === 'auto') {
  provider = process.env.UNSPLASH_ACCESS_KEY ? 'unsplash' : process.env.PEXELS_API_KEY ? 'pexels' : 'openverse';
}

async function getJSON(url, headers = {}) {
  const r = await fetch(url, { headers: { 'User-Agent': UA, ...headers } });
  if (!r.ok) throw new Error(`${r.status} ${r.statusText} for ${url.split('?')[0]}`);
  return r.json();
}

async function fromUnsplash() {
  const key = process.env.UNSPLASH_ACCESS_KEY;
  if (!key) throw new Error('UNSPLASH_ACCESS_KEY is not set');
  const o = { landscape: 'landscape', portrait: 'portrait', square: 'squarish' }[orientation] || 'landscape';
  const d = await getJSON(`https://api.unsplash.com/search/photos?query=${encodeURIComponent(query)}&per_page=${count}&orientation=${o}&content_filter=high`,
    { Authorization: `Client-ID ${key}`, 'Accept-Version': 'v1' });
  return d.results.map(p => ({
    url: p.urls.regular, w: p.width, h: p.height, alt: p.alt_description || query,
    credit: `Photo by ${p.user.name} on Unsplash`, creditUrl: `${p.links.html}?utm_source=ui-guru&utm_medium=referral`,
    license: 'Unsplash License', licenseUrl: 'https://unsplash.com/license',
    // Unsplash API guideline: tell Unsplash when a photo is used.
    track: () => fetch(p.links.download_location, { headers: { Authorization: `Client-ID ${key}` } }).catch(() => {}),
  }));
}

async function fromPexels() {
  const key = process.env.PEXELS_API_KEY;
  if (!key) throw new Error('PEXELS_API_KEY is not set');
  const d = await getJSON(`https://api.pexels.com/v1/search?query=${encodeURIComponent(query)}&per_page=${count}&orientation=${orientation}`,
    { Authorization: key });
  return d.photos.map(p => ({
    url: p.src.large2x, w: p.width, h: p.height, alt: p.alt || query,
    credit: `Photo by ${p.photographer} on Pexels`, creditUrl: p.url,
    license: 'Pexels License', licenseUrl: 'https://www.pexels.com/license/',
  }));
}

const clean = s => (s || '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();

async function fromOpenverse() {
  const ar = { landscape: 'wide', portrait: 'tall', square: 'square' }[orientation] || 'wide';
  const d = await getJSON(`https://api.openverse.org/v1/images/?q=${encodeURIComponent(query)}&license=cc0,pdm,by&category=photograph&aspect_ratio=${ar}&size=large&page_size=${Math.min(count * 3, 40)}`);
  return d.results
    .filter(r => r.url && /\.(jpe?g|png|webp)(\?|$)/i.test(r.url))
    .slice(0, count * 2)
    .map(r => ({
      url: r.url, w: r.width, h: r.height, alt: clean(r.title) || query,
      credit: `${clean(r.title) ? `"${clean(r.title)}"` : 'Photo'} by ${clean(r.creator) || 'unknown'} (${r.source})`,
      creditUrl: r.foreign_landing_url,
      license: `${r.license === 'pdm' ? 'Public Domain Mark' : r.license === 'cc0' ? 'CC0' : 'CC ' + r.license.toUpperCase()} ${r.license_version || ''}`.trim(),
      licenseUrl: r.license_url,
    }));
}

// With ffmpeg on the PATH, resize to --max px on the long side (default 1600) and save as WebP
// (quality 80). Without ffmpeg the original file is kept and the script says so once.
const maxSide = parseInt(opt('max', '1600'), 10);
let ffmpegWarned = false;
function shrink(file) {
  const webp = file.replace(/\.(jpe?g|png|webp)$/i, '.webp');
  const tmp = webp + '.tmp.webp';
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', file,
    '-vf', `scale='if(gt(iw,ih),min(${maxSide},iw),-2)':'if(gt(iw,ih),-2,min(${maxSide},ih))'`,
    '-c:v', 'libwebp', '-quality', '80', tmp]);
  if (r.error || r.status !== 0) {
    if (!ffmpegWarned) { console.error('ffmpeg not found: photos kept at full size (install ffmpeg to resize to WebP)'); ffmpegWarned = true; }
    try { fs.rmSync(tmp, { force: true }); } catch {}
    return file;
  }
  fs.rmSync(file, { force: true });
  fs.renameSync(tmp, webp);
  return webp;
}

const sources = { unsplash: fromUnsplash, pexels: fromPexels, openverse: fromOpenverse };
if (!sources[provider]) { console.error(`Unknown provider: ${provider}`); process.exit(1); }

let items;
try { items = await sources[provider](); }
catch (e) {
  if (provider !== 'openverse') { console.error(`${provider} failed (${e.message}); falling back to openverse`); provider = 'openverse'; items = await fromOpenverse(); }
  else { console.error(`openverse failed: ${e.message}`); process.exit(1); }
}

fs.mkdirSync(out, { recursive: true });
const jsonPath = path.join(out, 'credits.json');
const credits = fs.existsSync(jsonPath) ? JSON.parse(fs.readFileSync(jsonPath, 'utf8')) : [];
const saved = [];
for (const it of items) {
  if (saved.length >= count) break;
  try {
    const r = await fetch(it.url, { headers: { 'User-Agent': UA } });
    if (!r.ok) continue;
    const type = r.headers.get('content-type') || '';
    if (!type.startsWith('image/')) continue;
    const buf = Buffer.from(await r.arrayBuffer());
    if (buf.length < 20000) continue;                       // skip tiny or broken files
    const ext = type.includes('png') ? 'png' : type.includes('webp') ? 'webp' : 'jpg';
    let file = path.join(out, `${name}-${saved.length + 1}.${ext}`);
    fs.writeFileSync(file, buf);
    file = shrink(file);
    it.track?.();
    const rec = { file: path.basename(file), query, provider, alt: it.alt, width: it.w, height: it.h,
      credit: it.credit, source: it.creditUrl, license: it.license, licenseUrl: it.licenseUrl };
    credits.push(rec);
    saved.push(rec);
    console.log(`OK ${file}  ${it.credit}  [${it.license}]`);
  } catch { /* try the next result */ }
}
fs.writeFileSync(jsonPath, JSON.stringify(credits, null, 2));
const md = ['# Photo credits', '', ...credits.map(c => `- \`${c.file}\`: ${c.credit}. [Source](${c.source}), ${c.licenseUrl ? `[${c.license}](${c.licenseUrl})` : c.license}.`), ''];
fs.writeFileSync(path.join(out, 'CREDITS.md'), md.join('\n'));
if (!saved.length) { console.error('No photos saved. Try a broader query.'); process.exitCode = 2; }
else console.log(`${saved.length} photo(s) from ${provider}. Credits: ${path.join(out, 'CREDITS.md')}`);
// No process.exit() here: exiting with sockets still closing crashes Node on Windows.
