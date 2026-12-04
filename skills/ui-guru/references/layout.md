# Layout, spacing, borders, radius

## 1. Container and grid

| Token | Value | Notes |
|---|---|---|
| `--container` | 1200 to 1280px (product), 1080 to 1160 (editorial text-led), 1440+ (full-bleed galleries) | content max width |
| `--gutter` | `clamp(20px, 4vw, 48px)` | side padding; never under 20px on phones |
| Columns | 12 desktop, 8 tablet, 4 phone | gap 24 to 32px desktop, 16 to 20 phone |
| Reading column | 640 to 720px | articles, docs, legal |

```css
.container { width: min(100% - 2 * var(--gutter), var(--container)); margin-inline: auto; }
```

- Break the grid on purpose, once per page (a full-bleed image, an offset heading, a figure that
  hangs into the margin). Everything else sits on the grid.
- Asymmetry reads as designed: 5/7 or 4/8 splits beat 6/6. Text on the narrow side.
- Use CSS grid with named areas for heroes and bento sections; flex for rows of controls.
- Use `gap`, never margins between siblings (and never `space-y-*` in Tailwind; use `flex flex-col gap-*`).

## 2. Spacing scale

4px base. Use only these: 2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128, 160, 200.

| Use | Value |
|---|---|
| Icon to label | 6 to 8 |
| Inside a button | 8 to 12 vertical, 14 to 20 horizontal |
| Label to input | 6 to 8 |
| Between form fields | 16 to 20 |
| Card padding | 20 to 32 (concentric radius applies) |
| Heading to its text | 12 to 20 (h2 to lead), 8 to 12 (h3 to body) |
| Text to the content block below | 40 to 64 |
| Between cards in a grid | 16 to 24 (dense), 24 to 32 (airy) |
| Section padding (vertical) | `clamp(80px, 10vw, 160px)` marketing; 48 to 80 app pages |
| Header height | 56 to 72 (marketing), 48 to 56 (app) |

- **Proximity:** the gap between groups is at least 2x the gap inside a group.
- Section rhythm varies: not every section 128px. A dense logo strip might take 48, a hero 160.
- Vertical space above a heading is larger than below it (headings belong to what follows).

## 3. Section shapes (vary them)

Never repeat the same shape twice in a row. Pick from:
1. Split: text 5 cols, visual 7 cols (alternate sides only twice per page at most).
2. Stacked: heading + text centred or left, wide visual below (full container).
3. Bento: one large tile + 2 to 4 smaller, each with a real visual, unequal sizes.
4. Rail: horizontal scroll-snap row of cards with visible overflow at the edge.
5. Sticky: heading sticky on the left, content scrolling on the right.
6. List: hairline-divided rows (features, FAQ, changelog, specs), with a detail on hover.
7. Single statement: one large sentence, nothing else (once per page).
8. Tabs/stepper: a product UI that changes with a tab row or steps.
9. Table: comparison or specs, ruled with hairlines.
10. Gallery / masonry: images or work, captions under.

Feature sections: a title, a subtitle (one or two sentences), then the content (house rule 1).
No eyebrow above the title.

## 4. Borders: hairlines, never rings

- Edge = `border: 1px solid var(--line)`. On 2x screens you may use a 0.5px token:
```css
:root { --hair: 1px; }
@media (min-resolution: 2dppx) { :root { --hair: 0.5px; } }
.card { border: var(--hair) solid var(--line); }
```
  (Use 0.5px only for dividers and large cards; buttons and inputs stay 1px for clarity.)
- Never `outline` to draw an edge. Never `box-shadow: 0 0 0 1px` as a border ring. Never glowing
  borders. The only ring is the keyboard focus ring (see section 9).
- Inner lines between items in a list: `border-top` on items except the first, or `divide-y` style,
  full width or inset to the text start (pick one per page).
- Inside nested surfaces, one border per edge: never a bordered card inside a bordered card at
  the same edge; use a ground change for the inner one.
- Images inside bordered frames get an inner hairline (`box-shadow: inset 0 0 0 1px` is not
  allowed; use an `::after` with `border` and `border-radius: inherit`, `pointer-events: none`).
  This hairline sits on top of the image so light images have an edge.
- Tables: horizontal lines only; no vertical lines unless the data is a true matrix.

## 5. Radius: one family, concentric

- Pick one family from the style file, for example `--r-sm: 6px; --r-md: 10px; --r-lg: 16px;
  --r-xl: 24px; --r-pill: 999px`.
- **Concentric rule:** inner radius = outer radius − padding − border width.
  A card radius 20 with 8px padding and 1px border holds an inner image of radius 11.
  If the result is below 2, make the inner corner square.
- Buttons and inputs share a radius. Pill buttons only in styles that list them.
- Large surfaces get larger radii; small controls smaller; never the same 12px everywhere.
- Images in editorial styles may be square (radius 0) while UI controls are rounded: say so in the
  style file and keep it consistent.
- `corner-shape: squircle` (where supported) for app icons and soft styles; fall back to radius.

## 6. Optical alignment (what makes it look right)

- **Icon with text:** the icon sits on the first line, centred on the cap height or line, not the
  block. Wrap the icon in a box of `height: 1lh` with `display: flex; align-items: center`, or size it
  `1cap`/`1em` and align to the first line. A multi-line list item keeps the icon at the top line.
```css
.item { display: grid; grid-template-columns: auto 1fr; gap: 0 10px; }
.item .icon { height: 1lh; display: flex; align-items: center; }
.item .icon svg { width: 1.1em; height: 1.1em; }
```
- **Pills and buttons with an icon:** the icon side needs less padding than the text side (about
  2px less), because the icon has its own side bearing. Example: `padding: 8px 16px 8px 12px` for a
  leading icon.
- **Play triangles and arrows** sit 1 to 2px off centre toward the point.
- **Round shapes overshoot:** a circle next to a square needs to be 2 to 4% larger to look equal.
- **Text in a box:** caps-heavy text looks low; nudge 1px up, or use `text-box: trim-both cap
  alphabetic` where supported for exact vertical centring.
- **Hanging punctuation:** quotes in large pull quotes hang into the margin (`hanging-punctuation:
  first` in Safari; otherwise negative indent of about 0.4em).
- **Numbers in columns** align right with `tabular-nums`.
- **Left edge:** headings, text, buttons and images share one left edge per column.

## 7. Header and footer layout

- Header: logo left, nav centre or left after the logo, actions right; 56 to 72px tall; sticky with
  a background that appears after scroll (transparent at the top, then `--ground` at 80% + blur
  12 to 20px + a bottom hairline). Full details in `components.md`.
- Footer: a grid of link columns (3 to 5) with small headings, a sign-off row (logo, copyright,
  legal links, theme switch), optional large brand statement or wordmark. Top hairline or ground
  change. Padding 64 to 96 top, 32 bottom.

## 8. Z-index scale

```css
--z-base: 0; --z-raised: 10; --z-sticky: 100; --z-header: 200; --z-overlay: 300;
--z-dialog: 400; --z-popover: 500; --z-toast: 600; --z-tooltip: 700;
```
Never a raw `z-index: 9999`. Use `isolation: isolate` on components that stack internally.

## 9. Focus ring (the one allowed ring)

```css
:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; border-radius: inherit; }
```
Never remove it without a replacement. Inputs may show the ring as a border colour change plus
the outline. The ring follows the element's radius.

## 10. Responsive behaviour

- Design at 1440, check at 1024, 768, 390 and 320.
- Reflow, do not shrink: 3 columns become 1 with full-width cards, splits stack visual-first only
  if the visual explains the product, otherwise text-first.
- Tap targets 44px minimum on touch even if the visible control is smaller (pad the hit area).
- Hide hover-only content behind tap or show it by default on touch (`(hover: none)`).
- Use container queries (`@container`) for components that live in different widths.
- Use `svh`/`dvh` for full-height heroes so mobile browser bars do not cut them.
- Long words and URLs: `overflow-wrap: anywhere` in user content.
- **Grid tracks are `minmax(0, 1fr)`, never a bare `1fr`.** A bare `1fr` is `minmax(auto, 1fr)`: it
  will not shrink below its content, so one long line, a `pre` or a wide table makes the whole page
  scroll sideways at 390px. Same for `repeat(3, 1fr)`: write `repeat(3, minmax(0, 1fr))`. Flex
  children that hold text get `min-width: 0`. `ui_lint.py` warns on `grid-1fr`; `layout_probe.py`
  fails the page when it is wider than the screen.
- **Lists are layouts until they sit in prose.** `foundation.css` removes the bullets and the 40px
  indent from every `ul` and `ol` (keep `role="list"` on the ones you style so Safari still announces
  them). Real bulleted text goes inside `.prose`, which brings them back. Never rely on the browser
  default list, and never leave a 40px indent in a card, sidebar or row.
- **A row with a name, meta, badge and amount needs a phone layout.** At 480px or less, stack the
  meta line under the name or drop it into a second row; never leave a text column under about 12
  characters wide (the probe's `squeezed` finding: a date wrapping to eight lines).
- **A table at 390px keeps its key columns in view.** The name, the status and the one number that
  matters sit inside the first screen width. Either turn rows into cards (3 fields each), drop
  low-priority columns, or scroll with a sticky first column and an edge fade and mark the box
  `data-scroll-ok`. A table that hides more than a quarter of itself with no hint fails `hidden-cols`.
- **Headings inside a sidebar, "on this page" list, card header or footer column are labels.**
  `h1` to `h3` carry the display size in `foundation.css`, so give these `class="h-ui"` (14px) or
  `class="h-card"` (16px). A 48px "On this page" in a docs sidebar is the classic miss.

## 11. Text overflow (long names, emails, URLs)

Real data is longer than the mock. Every text slot gets one of three behaviours, chosen on purpose:

| Slot | Behaviour | CSS |
|---|---|---|
| One-line label in a row: name, email, file name, URL, table cell, tab, breadcrumb | Truncate with … | `.truncate` |
| Short description in a card or list | Clamp to 2 or 3 lines | `.clamp-2` / `.clamp-3` |
| Money, codes, IDs, anything the user must read in full or copy | Wrap, never cut | `overflow-wrap: anywhere` |

```css
.truncate { min-width: 0; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
.clamp-2 { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; line-clamp: 2; overflow: hidden; }
```

- **`min-width: 0` is the part that gets forgotten.** A flex or grid child will not shrink below
  its text, so the ellipsis never shows and the text spills out of the card. Put `min-width: 0`
  on every flex child between the row and the text (the text block next to an avatar, for
  example). In Tailwind: `min-w-0` on the wrapper, `truncate` on the text.
- Keep the fixed parts fixed: the avatar, icon, badge and button next to the text get
  `flex-shrink: 0` so the text gives way, not them.
- Put the full value in `title="…"` on truncated text so it shows on hover, and keep the real
  text in the DOM (screen readers read it all).
- Truncate the end for names and titles. For file names keep the extension
  (`quarterly-rep….pdf`): split the name and keep the last part in its own `flex-shrink: 0` span.
- Do not truncate headings, prices, totals, error messages or the only label on a button.
- Check with a 40+ character value in every slot (see `quality.md` §4), e.g.
  `MyNameIsJohnDoe200301@example.com`.
