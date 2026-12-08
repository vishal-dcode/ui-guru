# The second look: re-scan and refine every screen

This pass is for your own build. A change the user asks for after it goes through `change-requests.md`.

Step 8 proves the build is not broken. This pass makes it better. Run it after the checks pass,
on every page and screen you built, before the report. The target look is **modern, minimal and
bold**: quiet structure, generous space, one confident palette that you notice at first glance.

Minimal is not empty and bold is not loud. Minimal means every element earns its place. Bold
means the few things that remain are decided: a large type size, a saturated accent, a full-bleed
colour block, a hard contrast. A page that is only minimal reads as a template. A page that is
only bold reads as noise. Each screen needs both.

## 1. Re-scan with numbers first

```bash
python <skill>/scripts/design_audit.py <page or folder>
```

It reads every stylesheet and `<style>` block the pages use and counts what a designer counts:
distinct colours, font families, font sizes and weights, radius values, spacing values off the
4px grid, raw values that bypass the tokens. Every WARN is a place where the system leaks. Fix
the leak in the tokens, not with another one-off value.

Then take fresh screenshots at 1440, 1024, 768, 390 and 320 (`snap.py --widths 1440,1024,768,390,320`)
and look at every one. Squint at each screenshot: the hierarchy should survive the blur (one
headline, one accent, one primary action per screen).

## 2. The six things to look for, per screen

Write one line per item that could be better, with the screen and the selector. Then fix.

### Colour (bold palette)
- One neutral ramp for ground, surfaces, lines and text, tinted toward the direction. Three text
  roles, not ten greys.
- One accent with real chroma (OKLCH chroma 0.14 or more, or a deep ink like a near-black blue).
  Pale, washed accents read timid. Use it where it means something: the primary action, the key
  figure, the selected state, one moment.
- One bold block per page is allowed and usually right: a full-bleed accent or ink section, a
  coloured hero ground, a big swatch behind the product. Bold comes from area, not from many hues.
- Count the hues. More than one accent plus semantic colours means the palette is unsure.
  Supporting colours are tints and shades of the accent or the ramp, or one partner picked by a
  harmony scheme (`color.md` section 9).
- Look at the screenshots in greyscale: every status, chart series and error still reads
  (`color.md` section 10).
- Text on the accent reaches 4.5:1 (`contrast.py`).

### Fonts
- Two families at most (three only with a mono for code or figures).
- A clear scale: about five or six sizes on a page, a big jump between body and display. Bold
  type means a display size that is truly large (clamp to 56 to 96px on desktop for heroes) with
  tight tracking, against calm 16 to 18px body text.
- Weights: two or three per family. Hierarchy from size and colour first.
- Line length 60 to 75 characters for paragraphs; headings balanced (`text-wrap: balance`).
- Numbers tabular where they line up.

### Border radius
- One family from the tokens (`--r-xs` to `--r-xl`, plus pill). Four or five values on a page, never
  a fresh number per component.
- Concentric: inner radius = outer radius minus the padding between them.
- The radius matches the style: sharp (0 to 6) for editorial and technical, soft (10 to 16) by
  default, round (20+) for friendly consumer products. Mixing sharp cards with pill buttons is a
  choice to make on purpose, once.

### Layouts
- Every section has one idea and one shape. Vary the shapes down the page (split, full-bleed,
  grid, list, statement); three centred stacks in a row is the template look.
- Whitespace is part of the layout: more space between sections than inside them, and the same
  spacing for the same relationship everywhere (4px grid).
- The hero composes the first screen whole; nothing important is cut at the fold by accident.
- Remove one thing per screen that does not earn its place. Minimal is subtraction.

### Alignment
- Shared edges: every block starts on the container or a grid column. Nothing floats 7px off.
- Text left-aligned unless it is one or two short centred lines.
- Icons sit in one column with the same box width; labels start on one line.
- Numbers right-aligned in tables and stat rows; currency and units consistent.
- Baselines line up across side-by-side cards; buttons in a row share height.
- Optical fixes where geometry lies: play icons nudged right, round shapes slightly larger,
  caps-height alignment for icons next to text.

### All screens
- Every page, not just the home page. Every state: empty, loading (skeleton), error, success,
  long data (`layout.md` section 11), one item and many.
- Every width: 1440, 1024, 768, 390 and 320. Nothing overflows sideways at 320, tap targets stay 44px.
- Dark mode if the product has one: re-check contrast and that shadows became surface steps.
- Hover, focus and pressed states exist and stay inside the palette.
- The same component looks the same on every screen (one button pair, one card style).

## 3. Fix, then look once more

1. List the improvements, most visible first. Keep the ones that change what a person sees.
2. Apply them in the tokens and shared components first, then per screen.
3. Re-run `design_audit.py` and `check.py`, re-shoot, look again.
4. Two refine rounds at most. Stop when the list holds only nits.

## 4. The final test (each screen)

- **Squint:** one headline, one accent, one primary action survive the blur.
- **Swap:** put a competitor's name on it. If it still fits, push the direction harder in the
  palette, the type or the signature detail.
- **Remove:** is there one more thing you could take away without losing meaning? Take it.
- **Bold:** is there one decided, confident move on the page (a size, a colour block, a contrast)?
  If nothing would be missed in a screenshot, add it.

Report the refine pass in one short list: what changed per screen and the audit numbers before
and after.
