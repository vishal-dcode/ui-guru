# Placeholders, skeletons, empty states

Missing material is designed, never faked and never ugly. A good placeholder looks intentional,
matches the style, and is easy for the client to find and replace.

## 1. Avatars with DiceBear (generated locally)

DiceBear makes deterministic SVG avatars from a seed (the same name gives the same avatar).

**Licences that matter for a sold or commercial site:**
- The DiceBear **code** is MIT. Each avatar **style** has its own licence (listed in
  `@dicebear/styles/LICENSE.md` and in each definition's `meta`).
- The hosted HTTP API (api.dicebear.com) is for non-commercial use. **Generate locally** with the
  npm packages for client work. Never hotlink the API on a commercial site.
- Prefer **CC0** styles (no attribution needed). **CC BY 4.0** styles need a credit (artist, licence,
  link) on the site's credits or about page and in the report. Pablo Stanley's Avataaars and Bottts
  are "free for personal and commercial use" (no attribution required, keep a note).

**Styles by vibe (checked against @dicebear/styles 11.0.0):**

| Vibe | CC0 (no credit) | CC BY 4.0 (credit the artist) |
|---|---|---|
| Abstract, premium, neutral (the default for product UI) | **Glass**, **Shape Grid**, **Disco**, Marbles, Rings, Shapes, Squircles, Waves, Weave, Stripes, Patchwork, Triangles, Slice, Stack, Loops, Constellation, Planets, Landscape, Blobs | **Glyphs** (Matt Houser) |
| Initials and identity | **Initials**, Initial Face, Identicon | |
| Illustrated people, calm | **Notionists**, **Lorelei**, **Open Peeps**, Line Face, Gaze, Moods, Cameo, Cutouts, Shadows | Micah, Personas (Draftbit), Dylan, Adventurer, Toon Head |
| Playful, characters | **Thumbs**, **Pixel Art**, Pixelbot, Voxel Art, Voxel Bot, Clay, Critters, Cats, Dogs, Sprouts | Big Smile, Big Ears, Croodles, Miniavs (no Fun Emoji: emoji faces break the no-emoji rule) |
| Robots | Pixelbot, Voxel Bot | (Bottts: free for commercial use, Pablo Stanley) |
| Generic UI icons | | Icons (Bootstrap, MIT) |

Glyphs, Glass, Disco and Shape Grid are the requested smart placeholders: Glass, Disco and Shape
Grid are CC0; Glyphs needs a CC BY credit ("Glyphs by Matt Houser, CC BY 4.0").

**Default roles (use these unless the style says otherwise):**

| Element | Style | Settings |
|---|---|---|
| Profile pictures, avatar stacks, list rows, comment authors, chat heads | **Glyphs** | `--radius 50`, seed = the person's name; credit Matt Houser (CC BY 4.0) |
| Profile covers, workspace and collection banners, soft gradient fields, empty-state art | **Glass** | `--radius 0`, size 512+, crop with `object-fit: cover` |
| Workspace, team, project and app icons; "kit" or template tiles | **Shape Grid** | `--radius 20 to 30` (squircle), seed = the project name. The script zooms it to 1.3 by default (DiceBear draws it at 65%, which looks small and loose); look at it and try other seeds until the four shapes are close in size |
| Album, playlist and board covers, generative thumbnails | **Shapes** | `--radius 12 to 20` |

If a seed gives a glyph that reads as a generic person silhouette, change the seed (`"noor-studio"`
instead of `"Noor Haddad"`): the point of Glyphs is that each person gets a distinct mark.

**Match the style:** Swiss, Dark Precision, Fintech → Glass, Shape Grid, Initials. Editorial,
Soft Organic → Notionists, Lorelei in the palette's tones. Technical → Identicon, Shape Grid in ink.
Playful, Sticker → Thumbs, Pixel Art, Disco. Luxury → Initials in the serif (`fontFamily` option) or
no avatar at all. Set `backgroundColor` to palette colours so avatars belong to the page.

**Generate (v11, current):** `npm i @dicebear/core @dicebear/styles` (Node 22+)
```js
import { Avatar, Style } from "@dicebear/core";
import glass from "@dicebear/styles/glass.json" with { type: "json" };
const svg = new Avatar(new Style(glass), {
  seed: "Ada Byron", size: 64, borderRadius: 50,
  backgroundColor: ["#e8e4da", "#dfe6e1", "#e6e1ec"],
}).toString();            // or .toDataUri()
```
Runtime choice: `import { get } from "@dicebear/styles"; const def = await get("shape-grid");`.
Projects already on v9 use `createAvatar(glass, { seed })` from `@dicebear/core` +
`@dicebear/collection`; keep the installed major version.

**Static sites:** run the bundled script to write SVG files once:
`node <skill>/scripts/avatars.mjs --style glass --seeds "Ada,Lin,Omar,Sofia" --out public/avatars --bg e8e4da,dfe6e1`
(it installs nothing; run `npm i @dicebear/core @dicebear/styles` in the project or a temp folder first).
It prints the licence of the chosen style and the credit line if one is needed.

Rules: avatars for people only when the people are placeholders (sample users, sample team,
stand-in reviewers), and mark them. Never pair a DiceBear avatar with a fake quote presented as real.
Use `alt=""` when the name is next to it; otherwise `alt="Avatar for <name>"`.

## 2. Image placeholders (designed, not grey boxes)

When the client has no photos yet, build a placeholder that keeps the composition honest:
- **Tonal frame:** the final aspect ratio, a ground-2 fill with a soft radial light in the style's
  accent (6 to 10%) and grain, plus a small mono caption in the corner naming what goes there
  ("Photo: studio interior, warm light, 4:5"). The caption is for the client; mark it with
  `data-placeholder` so it is easy to find.
- **Blurhash-like gradient:** two or three stops from the style palette, blurred, as if a photo were
  loading. Good for galleries.
- **Product UI instead of a photo:** for software, build the UI in HTML (`mockups.md`), never a photo
  of a laptop.
- **Pattern from the brand:** a crop of the logo mark at large scale, a hairline drawing, a dot map.
- **Real photographs** when the design is photo-led (galleries, image generators, moodboards,
  travel, food, places) or the user asks for stock or real images: fetch them with the script in
  2b. Choose specific, natural images (no handshakes, no people pointing at screens).
- Never: grey box with an X, "Image here", lorem picsum random photos, AI images of hands or text.

## 2b. Real photos (script, licensed, credited)

**Photos:** `node <skill>/scripts/photos.mjs "<query>" --count 6 --out <project>/public/photos --name lake --orientation landscape`
- Providers: Unsplash when `UNSPLASH_ACCESS_KEY` is set, Pexels when `PEXELS_API_KEY` is set (both
  free keys), otherwise Openverse with no key (CC0, public domain and CC BY photographs only).
  `--provider` forces one.
- With ffmpeg on the PATH each photo is resized (`--max 1600` long side) and saved as WebP.
- Every run appends to `CREDITS.md` and `credits.json` in the out folder. CC BY photos need their
  credit line on the page or on a credits page; link `CREDITS.md` from the footer or the demo note.
- Search narrowly ("turquoise lake pines", not "nature"), fetch twice what you need, look at every
  photo (contact sheet or screenshot) and drop off-topic, low-quality or watermarked ones. Openverse
  is less curated than Unsplash: check each image before it ships.
- Never use these for real-looking people presented as customers, staff or reviewers. Faces of
  "users" stay DiceBear avatars.

**No 3D icon art.** Fluent-style 3D emoji, clip-art objects and emoji used as pictures look like
stock decoration. Where a card or tile needs a picture and there is no photo, use a line icon from
the page's one icon set (`icons.md`) in a tinted tile. Use 3D only when the user asks for it.

**Brand stand-ins.** A ticket, notification, dock, laptop screen or logo tile that needs a company
uses the user's own product name and logo (ask once if you don't know it), otherwise an invented
name with a simple geometric mark. Never a real third-party brand or logo.

```html
<figure class="img-ph" style="aspect-ratio: 4 / 5" data-placeholder>
  <figcaption>Photo: the studio wheel, morning light (4:5)</figcaption>
</figure>
```
The `.img-ph` class in `foundation.css` (named so it never collides with Phosphor's `ph` icon class) gives the tone: the second ground with a faint pool of accent
light near the top left, an inner hairline, and the caption pinned bottom left in small mono type
in ink-3. Change the tone per image with `--accent` or a style colour on the figure.

## 3. Skeletons (never "Loading...")

- A skeleton is the final layout in grey: same sizes, same radii, same gaps. Text lines are bars of
  `0.8em` height with the line height gap; the last line 60% wide; headings 40 to 60% wide.
- Colour: ground-2 bars on ground (or `color-mix(in oklch, var(--ink) 6%, transparent)`).
- Animation (in `assets/skeleton.css`):
  - **Shimmer:** a soft highlight sweeps left to right, 1.6s linear infinite, highlight 8 to 12% lighter,
    width about 40% of the element. Sync all bars by using `background-attachment: fixed` or one
    shared gradient position so the sweep crosses the whole layout at once.
  - **Pulse:** opacity 1 → 0.55 → 1, 1.6s ease-in-out infinite (calm styles, dark UIs).
- Show a skeleton only if loading takes longer than 150 to 200ms (delay it) and keep it at least 400ms
  once shown, so it does not flash.
- Cross-fade skeleton → content in 150 to 200ms; content takes the exact space (no shift).
- Accessibility: the container gets `aria-busy="true"`; add one visually hidden live text
  ("Loading orders") for screen readers. The visible UI never says "Loading...".
- Reduced motion: no shimmer, static bars.
- Buttons: spinner inside (section 3b) with the label kept; never a skeleton button.
- Images: the tonal placeholder with a blur-up when the real image arrives.
- Never a full-page spinner. Never a skeleton for content that loads in under 200ms.

```html
<div class="sk-card" aria-busy="true">
  <span class="sr-only">Loading project</span>
  <div class="sk sk-media"></div>
  <div class="sk sk-line" style="width: 55%"></div>
  <div class="sk sk-line"></div>
  <div class="sk sk-line" style="width: 70%"></div>
</div>
```

## 3b. Loaders and progress (`assets/loaders.css`, `assets/progress.js`, preview `assets/loaders.html`)

Choose by what you know:

| You know… | Use | Class / helper |
|---|---|---|
| the shape of what is coming | skeleton | `skeleton.css` |
| an action is running in a control | busy button: the ring replaces the leading icon, width fixed | `.btn[aria-busy="true"] > .ld-ring` |
| how much is done | determinate bar or ring with a real value | `.progress`, `.progress-ring`, `setProgress(el, v)` |
| nothing, and it takes over ~1s | indeterminate bar (a segment that stretches as it travels) | `.progress` without `aria-valuenow` |
| a page or route is changing | top route bar: waits 160ms, creeps toward 90%, never claims done early | `.topbar`, `createTopBar()` |
| a process is live right now | pulsing dot next to its status word | `.ld-live` |
| an AI reply is being written | dots plus what it is doing, updated as steps change | `.ld-thinking` |
| position in a sequence | segments; `.is-timed` fills the current one (stories) | `.progress-steps` |
| a long read | reading bar, CSS scroll timeline with a JS fallback | `.scroll-progress`, `scrollProgress()` |
| an image is on its way | tonal placeholder that sharpens | `.img-load`, `blurUp()` |

Rules:
- Every value-based indicator is a real `role="progressbar"` with `aria-valuenow` (and
  `aria-valuetext` when the number alone is unclear, e.g. "3 of 12 files"). Indeterminate ones omit
  `aria-valuenow`. Busy regions get `aria-busy="true"`; status lines use `role="status"`.
- Pair every indicator with words that say what is happening and, when known, how long
  ("Uploading report.pdf · 12s left"). Never "Loading..." on its own, never a percentage that
  goes backwards, never a full-page spinner.
- Fast work stays invisible: delay any indicator 150 to 200ms, and once shown keep it at least
  400ms so it does not flash.
- Spinners live inside controls or small regions only, sized to the text (1em), in `currentColor`.
- Errors turn the bar to `--negative` and keep it at the value where it stopped, with a retry
  action next to it; success flashes `--positive` briefly, then the row resolves.
- Under reduced motion loaders fade in place instead of spinning or travelling (built in); they
  never freeze, because a frozen loader reads as a crash.
- Fake progress only in previews and mockups (`simulateUpload`), never on real work.

**Libraries (all free).** The kit covers plain HTML and any framework. In projects that already
use one of these, keep it and style it with the same tokens; do not add a second one:

| Need | Free option | Licence |
|---|---|---|
| Accessible progress primitive (React) | Base UI or Radix `Progress` (via shadcn) | MIT |
| Skeleton component (React) | shadcn `Skeleton` | MIT |
| Route bar (Next.js) | `nextjs-toploader`, or NProgress elsewhere | MIT |
| Counting percentages | NumberFlow | MIT |
| Illustrated or branded loaders | Lottie via `@lottiefiles/dotlottie-web` (player); the animation file needs its own licence (free LottieFiles animations use the Lottie Simple License) | MIT player |
| Interactive vector loaders | Rive runtime (`@rive-app/canvas`) | MIT runtime |

If the loader you want only exists in a paid pack (premium Lottie or icon animations, paid UI kits),
rebuild it in CSS with these classes or as an inline SVG animation instead of buying or copying it.

## 4. Empty states

Every list, table, search, inbox and dashboard has a designed empty state:
- A small visual (an icon from the page's library at 24 to 32px in a soft tile, a hairline
  illustration, or a DiceBear abstract shape), a heading that says what is empty ("No invoices
  yet"), one sentence on why or what to do, and one action ("Create invoice").
- First-use empty states teach (show what it will look like, with a sample). Search empty states
  suggest ("No results for 'refnd'. Try 'refund'"). Error states say what happened and offer retry.
- Centre it in the area it replaces, at the same height the content would have, so layout holds.
- shadcn's `Empty` component covers this in React projects.

## 5. Copy placeholders

- Never lorem ipsum. Write realistic draft copy from the brief and mark it for review, or use a
  clear token for unknown facts: `[Price]`, `[Client name]`, `[Year founded]`.
- Unknown numbers: never invent ("10,000+ users"). Use a token or leave the stat out.
- Logos of customers: only real ones the user provided. Otherwise omit the logo strip or show
  clearly marked neutral wordmark placeholders in the report, not on the shipped page.
- Every placeholder appears in the final report list for the client.
