# Showcase patterns

The compositions that make a hero or an app screen feel designed rather than assembled. Each one
is a single device: use one per screen (two when one is quiet, like a grid-paper ground). Each has
a working example in the repo's `examples/` folder (named in brackets).

Contents: 1 fanned card deck · 2 multiplayer cursor tags · 3 floating 3D props · 4 photo flow
(coverflow) behind a device · 5 radial icon cloud · 6 grid-paper canvas · 7 floating sidebar card ·
8 tilted board cards with swatches · 9 floating pill nav with a centre mark · 10 honest logo strip

---

## 1. Fanned card deck [mellow]

Five to seven cards fanned like a hand of playing cards, the middle one larger and in front.
- A flex row of `li.card`, each with inline `--r` (rotation), `--y` (drop) and optional `--x`.
  Typical: `-15deg/96px, -7deg/34px, 0/0, 7deg/34px, 15deg/96px`.
- `transform: translate(var(--x,0), var(--y)) rotate(var(--r)); transform-origin: 50% 120%;`
  and negative inline margins (`calc(var(--w) * -0.1)`) so they overlap.
- Front card: larger `--w`, `z-index: 2`, a small action pill inside ("Try Zip").
- Each card: a two-stop gradient of ONE hue (`--c1`, `--c2` per card class, same lightness steps)
  plus one large line icon (60% of the card width, white at 94%) as the card's character,
  sitting in the lower half. Five hues spaced round the wheel.
- Hover (fine pointers only): lift by 18px, keep the rotation.
- Mobile: drop the two outer cards, keep three.

## 2. Multiplayer cursor tags [mellow]

Two or three cursors with name pills, as if teammates were on the page. Signals "social" or
"collaborative" without a screenshot.
- An SVG arrow (`M2 1.5 14 7 8.4 8.6 6.5 14.5Z`) filled with `--tag`, a pill below-right with the
  name in a dark ink on the same colour. Mirror one (`.flip`: row-reverse, `scaleX(-1)` on the svg).
- Slow drift: `@keyframes drift { 50% { transform: translate(10px, -8px) } }` over 6 to 8 s, the
  second one delayed. Off under reduced motion. `aria-hidden="true"`, `pointer-events: none`.
- Names are plain first names; colours from the page palette, never brand colours.

## 3. Floating icon chips [mellow]

Round chips with one line icon each around the headline, moving slightly with the pointer.
- A circle (`aspect-ratio: 1; border-radius: 50%`) in a near-white, the icon at 50% of the chip
  (`container-type: inline-size` on the chip, `font-size: 50cqw` on the icon), ink coloured.
- Two to four chips, different sizes (56 to 84px), placed on the thirds, never on the text.
  One soft shadow on dark grounds, a hairline instead on light ones.
- `data-depth` (-1 to 1, mix signs so they move against each other) and `data-rotate` (a few deg),
  then `initParallax(hero, { max: 18 })` from `assets/hero-effects/parallax.js`.
- Mobile: keep one, smaller.

## 4. Photo flow behind a device

A phone mockup in the centre, a curved row of photographs passing behind it.
- The row: absolutely positioned `li`s with `--i` from -4 to 4 (skip 0, the phone sits there):
  `translateX(calc(var(--i) * var(--gap) + sign * 70px)) rotateY(calc(var(--i) * -9deg)) translateZ(calc(abs(var(--i)) * -40px))`
  inside a parent with `perspective: 1400px`.
- Edge fade on the row: `mask-image: linear-gradient(90deg, transparent, #000 18%, #000 82%, transparent)`.
- Photos from `photos.mjs` with one theme per strip (lakes, coasts, dunes), radius 16 to 20px, a
  hairline, and a faint bottom shade.
- The phone (`assets/mockups`, `.mk-phone`) shows the product doing its one job (the generated
  picture, the prompt, two actions), rotated -3 to -5deg, with the only big shadow on the page.
- Below: the prompts behind the photos as italic serif captions, so the strip explains itself.

## 5. Radial icon cloud [switchyard]

A grid of rounded tiles that fades out from the centre, some tiles holding objects, the brand
tile in the middle. Reads as "connects to everything" without logos.
- `ul` grid, 9 columns by 5 rows, tile `clamp(56px, 5vw, 76px)`, gap 18% of the tile.
- Fade: `mask-image: radial-gradient(closest-side, #000 58%, transparent 100%)`.
- About 40% of tiles filled (a line icon at about 40% of the tile, one step darker than the tint) on a tint of their own hue
  (`oklch(0.955 0.035 var(--h))`, a border one step darker), the rest empty white tiles.
  Spread the filled ones in a checker rhythm, never in a block.
- Centre tile: the brand mark on the solid brand colour, with a soft ring of the same colour at 10%.
- Use categories (Design, Payments, Docs) as `alt`, never real company logos unless the client
  has the integrations and the rights.
- The call to action sits just under the fade, overlapping it slightly.
- Mobile: 5 columns (hide the outer two on each side).

## 6. Grid-paper canvas [tessera]

The app lives on a sheet of grid paper inside a rounded frame, on a slightly darker page.
- Page `--ground` with 10 to 18px padding; the canvas: radius 24 to 28px, a hairline, and
  `background-image: linear-gradient(var(--grid) 1px, transparent 1px), linear-gradient(90deg, var(--grid) 1px, transparent 1px); background-size: 28px 28px;`
  with `--grid` a step darker than the paper at about 80%.
- Everything on it floats (cards, sidebar, composer), so it is the one place shadows are allowed
  on resting items: soft, wide, low (`0 24px 40px -26px`).

## 7. Floating sidebar card [tessera]

A sidebar that is a card sitting on the canvas, not a full-height strip.
- `position: absolute; inset: 18px auto 18px 18px; width: 220px;` radius 22px, a hairline, a
  white at 92% fill, a soft shadow.
- Logo at top, 4 to 6 links (active one filled with ink, text in the ground colour), a small
  plan or usage card with a meter pinned to the bottom (`margin-top: auto`).
- Main content pads left by the card width plus both gaps.
- Mobile: hide it; the top tools carry a menu button.

## 8. Tilted board cards with swatches [tessera]

Cards like printed boards pinned slightly crooked: a 2x2 photo collage, a row of four colour
dots, a name with a serif-italic word, one line of description.
- `transform: translateY(var(--y)) rotate(var(--r))`, rotations between -6 and 6deg alternating
  sign, drops between -6 and 30px. Hover straightens the card and lifts it 10px.
- Collage: `grid-template-columns: 1fr 1fr; gap: 4px;` square, radius 14px, `object-fit: cover`.
- Swatches: 18px circles taken from the photos (pick by eye or sample them), inset hairline.
- Name: sans for the first word, the second word in the italic serif (`Retro <em>drive</em>`).

## 9. Floating pill nav with a centre mark [mellow]

A glassy pill holding the links, the logo mark in a solid square in the middle of it.
- `border-radius: 999px; border: 1px solid var(--line); backdrop-filter: blur(16px);` a fill of the
  ground at 60%.
- Mark: 38px square, radius 12px, ink fill, ground-coloured glyph. Tiny dots (3px) between links
  are fine as separators.
- Mobile: keep the mark and two links.

## 10. Honest logo strip

References often show a row of customer logos. You never invent them.
- If the client gave logos (and permission), show them monochrome at one optical size, in a
  single row with a mask fade, no hover colour.
- If not, either omit the strip or show **marked placeholders**: neutral rounded rectangles with a
  mono caption "Client logo", `data-placeholder`, and a note in the report.
- Never draw lookalike marks, never type fake company names in a logo font, never "Trusted by
  10,000+ teams".

---

### Choosing

| The product is about | Reach for |
| --- | --- |
| People, characters, avatars, community | 1 deck + 2 cursors + 3 props |
| Making images, photos, places | 4 photo flow + 9 pill nav |
| Connecting tools, integrations, platforms | 5 icon cloud |
| Collecting, curating, boards, notes | 6 canvas + 7 sidebar + 8 tilted cards |
| Anything with customers | 10, honestly |
