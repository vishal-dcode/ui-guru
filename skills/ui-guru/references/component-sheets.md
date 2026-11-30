# Component sheets, widgets and bento dashboards

This file covers the soft, friendly product UI seen in good UI kits: floating cards with generous
radius, line icons in tinted tiles, big numbers, chips and avatar stacks. Use it for component
showcases, dashboard widgets, app home screens, bento grids and any "kit" section on a landing page.
Scaffold: `<skill>/assets/sheets/kit.css` + `board.js` (fixed 1200x900 board scaled to the window).
Worked examples live in the ui-guru GitHub repo (`examples/components/`: soft-kit, day-bento, market-kit); they are not installed with the skill.

## 1. When this look fits

- Consumer apps, planners, health, social, marketplaces, education, creator tools.
- A landing section that has to show "lots of product" in one image.
- It does not fit dense pro tools (trading, IDEs, admin tables). Use the calmer recipe in
  `components.md` section 7 there.

## 2. Card anatomy

| Part | Default |
|---|---|
| Radius | 22 to 28px on cards, 16 to 20px on inner panels and images (concentric: inner = outer minus padding) |
| Padding | 18 to 24px; image cards 10 to 12px so the image nearly reaches the edge |
| Fill | white cards on a tinted ground (`oklch(0.93 to 0.97, chroma ≤ 0.01, brand hue)`), or tinted cards on white |
| Edge | either a hairline (`--line`) **or** a soft two-layer shadow, not both: `0 1px 2px hue/.06, 0 18px 36px -18px hue/.22` |
| Inner panel | `--soft` fill (ground 3 to 4% darker), radius 18 to 22, for grouped meta (Category / With / Product) |
| Gap | 14 to 20px between cards, the same everywhere in one sheet |

Shadows are allowed here because every card is a floating layer in a composed sheet. In a normal
page section, cards stay flat with hairlines (house rule). The linter will warn about the shadow
count; that warning is expected on a sheet.

## 3. Layout of a sheet

- **Fixed board, scaled.** Compose on a fixed board (e.g. 1200 x 900) with absolutely placed cards,
  then scale the whole board to the viewport (`zoom` or `scale`) so the composition never reflows
  into a list. Real app screens use grid instead (below).
- **Mix sizes:** 1 or 2 hero cards (tall, with a photo or big object), 3 to 5 medium cards, and
  small pieces (toggles, a search pill, an icon column, a ring) that fill gaps. Odd sizes, aligned
  edges.
- **Overlap on purpose:** one or two small pieces (a heart chip, a 72% ring) straddle a bigger card's
  corner. Never an accidental collision.
- **Bento grid for real screens:** `grid-template-columns: repeat(auto-fill, minmax(137px, 1fr))`
  with 1x1, 2x1, 1x2 and 2x2 tiles (`grid-column: span 2`). Small tiles hold one fact: an icon or 3D
  object in the top right, the fact bottom left (`05 / New tasks`, `45 min / Tennis`).

## 4. The pieces

- **Line icons in tiles** give each card its anchor: a bolt on a "Design review" card, a flame on
  a streak, a bicycle on a workout, a palette on a stats tile. One set, one weight (Phosphor
  Regular). Icon 20 to 28px inside a 40 to 56px circle or rounded square: a pale tint of the card's
  hue with the icon one step darker, or a saturated fill with a white icon and a 4px pale ring drawn
  as a `border`. A product shot without a photo is a 56 to 72px icon on a tinted panel.
  No 3D icon art or emoji art: they read as stock decoration and clash with the line icons.
- **Avatars: DiceBear Glyphs.** For sample people, generate Glyphs avatars
  (`node <skill>/scripts/avatars.mjs --style glyphs --seeds "Ines Duarte,Kofi Mensah" --radius 50`).
  Each person gets a distinct, friendly mark without a real photo. Use Glass for profile covers and
  Shape Grid for workspace or kit icons (roles in `placeholders.md` 1). Credit "Glyphs by Matt
  Houser, CC BY 4.0" in the sheet's note. Never swap in 3D or emoji faces. Name people with names from the product's market.
- **Avatar stacks:** 3 avatars, 34 to 36px, overlap 10px, 2px border in the card colour (a cut, not a
  ring). Place bottom right of a card or inline after meta.
- **Count badges:** pill, min-width 22px, height 22px, 11px/600 white on a red (`oklch(0.6 0.21 25)`).
  Attach them to an avatar corner (offset −4px) or after a name in a list.
- **Big numbers:** 26 to 36px, weight 500 to 800 depending on the style, `tabular-nums`, label below
  in 13 to 15px. Pad small counts (`05`). Money with cents (`$4,356.07`) and a tinted change chip
  (`+12.4%` in green on 5% green).
- **Buttons:** 40 to 44px tall, radius 12 to 14 (or full pill in soft styles), weight 600 to 700.
  Primary in brand, secondary on `--soft`. Round icon buttons 32 to 38px on `--soft` with a bold
  caret.
- **Toggles:** 70 x 40 pill with a 32px knob and a word inside (`on` / `off`); the on state uses the
  brand fill and a soft brand shadow.
- **Day pills:** tall rounded pills (88px) in a row, a dot on top (dark for today), the date at the
  bottom; the selected date gets a brand circle.
- **Ring progress:** SVG circle, 10 to 12px stroke, round caps, track in the brand tint, value
  centred in 18 to 20px bold.
- **Timer / status pill on an image:** 34px tall, white at 78% with `backdrop-filter: blur(10px)`,
  centred near the bottom edge.
- **Charts in widgets:** one smooth area line (gradient fill to transparent), 3 faint gridlines, a
  dashed marker at the highlighted point, a dark tooltip pill with the value, weekday labels 10px.
- **Dropzone:** 1.5px dashed border in the brand tint, tinted fill, an icon, a bold line with the
  action word in brand colour, the limits below in 12px.
- **Notch badge:** a circle (56 to 64px) half outside the card's top edge, with a border in the page
  colour so it looks cut into the card.

## 5. Type and colour

- One rounded or geometric sans (Satoshi, General Sans, Chillax, Plus Jakarta Sans, Geist, Figtree).
  Titles 18 to 21px weight 500 to 800; meta 12 to 13px in `--ink-3`.
- One brand colour and up to two signal colours (red for counts and likes, green for join and gains).
  The icon tiles and avatars bring the rest of the colour; don't add more.
- Neutral ground with a hint of the brand hue so white cards glow slightly.

## 6. Content

- Every card says something specific: a real-sounding event ("Design review, 09:00 to 12:30"), a
  named person, a price, a count. No lorem, no "Card title".
- Use invented brands and people. Never put a real product's logo or name on a kit (no Figma,
  Vuesax, Apple, OpenSea marks), even when a reference shows one.
- Mark the sheet: a small note under it saying names and figures are illustrative, with photo and
  3D credits.

## 7. Check

- [ ] Same radius family, gap and edge treatment across every card
- [ ] Each card has a visual anchor (icon tile, photo, big number, avatar stack or chart)
- [ ] No more than one brand colour, used for the main action in each card
- [ ] Overlaps are deliberate; nothing is clipped by accident
- [ ] Text ≥ 11px at the displayed size; contrast passes on tinted panels
- [ ] Buttons, toggles and inputs still have hover (pointer only), focus-visible and disabled states
