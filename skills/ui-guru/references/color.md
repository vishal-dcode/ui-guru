# Colour

Colour gives the mood and shows what can be clicked. Fewer colours, chosen precisely, look expensive.

## 1. Work in OKLCH

- Write every token in `oklch(L C H)`: L is lightness (0 to 1), C is chroma (0 to about 0.37),
  H is hue in degrees. Equal L steps look like equal steps, which HSL cannot do.
- Mix with `color-mix(in oklch, ...)` for tints, hovers and transparent lines.
- Tailwind v4 uses OKLCH natively; map tokens in `@theme`. shadcn v4 tokens are OKLCH too.
- Check every text pair with `scripts/contrast.py` (it reads oklch and hex).

## 2. The token set (every site has exactly these roles)

| Token | Role | Rule |
|---|---|---|
| `--ground` | page background | never pure #fff on warm styles, never pure #000 on dark (use 0.12 to 0.16 L) |
| `--ground-2` | raised surface, alternate section, input fill | 2 to 4 L steps from ground |
| `--ground-3` | hover fill on rows and ghost buttons | 1 to 2 L steps beyond ground-2 |
| `--ink` | headings and body | 15:1 or more on ground for body comfort; never pure black on white for long reading (use 0.15 to 0.2 L) |
| `--ink-2` | secondary text, second tone of two-tone headings | 4.5:1 minimum |
| `--ink-3` | captions, dates, meta, placeholders | 4.5:1 like all text (only disabled controls are exempt); 3:1 is for icons and boundaries, not words |
| `--line` | hairline borders and dividers | ink at 8 to 14% (light), white at 7 to 12% (dark) |
| `--line-strong` | input borders, focused containers | ink at 18 to 26% |
| `--accent` | the one action colour: primary button, links, focus, selection | one hue; one per site |
| `--accent-ink` | text on accent | 4.5:1 on accent |
| `--accent-hover` | accent fill on hover | accent L ± 0.05 (darker on light grounds, lighter on dark) |
| `--accent-text` | accent used as text (links) | 4.5:1 on ground; equals accent when the accent already passes |
| `--positive`, `--negative`, `--warning` | status only | never decorative; always paired with an icon or word |
| `--focus` | focus ring | usually accent; 3:1 against both ground and the element |

```css
:root {
  --ground: oklch(0.985 0.002 90);
  --ground-2: oklch(0.965 0.003 90);
  --ground-3: oklch(0.94 0.004 90);
  --ink: oklch(0.18 0.01 260);
  --ink-2: oklch(0.45 0.01 260);
  --ink-3: oklch(0.52 0.01 260);
  --line: color-mix(in oklch, var(--ink) 10%, transparent);
  --line-strong: color-mix(in oklch, var(--ink) 22%, transparent);
  --accent: oklch(0.55 0.2 255);
  --accent-ink: oklch(0.99 0 0);
  --focus: var(--accent);
}
```

## 3. Neutrals carry the page

- 90% of a page is neutrals. Tint them lightly toward the accent: light grounds stay under chroma
  0.005 when the hue is warm (35 to 115), cool hues 240 to 270 at 0.002 to 0.01; dark grounds can take
  0.01 to 0.04. Pure grey (chroma 0) is for Swiss and Luxury only.
- **No cream.** A light ground with hue 35 to 115 and chroma 0.006 or more reads as cream or beige.
  Do not use it unless the user or brand asks (`ui_lint.py` warns `cream-ground`; add
  `ui-lint-ignore` on that line when they did). A warm mood comes from the accent, the type and the
  photographs, not from tinted paper. Pick a ground with intent: near-white, deep dark, or one
  saturated field, and do not repeat the last project's palette.
- Build the neutral ramp by stepping L, keeping hue and a low chroma: 0.99, 0.97, 0.94, 0.90, 0.82,
  0.70, 0.55, 0.42, 0.30, 0.20, 0.15.
- Hierarchy order: size, weight, then colour. Do not create five greys of text: ink, ink-2, ink-3.

## 4. The accent

- One accent hue per site. A second hue appears only as a style's documented pair (Playful Pop,
  Sticker Bold), a status colour, or a small partner spark chosen by the harmony rules (section 9).
- Use it on: the primary button, text links, focus ring, selection, one highlight in the hero
  visual, active nav indicator. Not on headings, not on icons in every card, not as section fills
  (except a deliberate single colour-block section the style allows).
- Hover on accent: change L by 0.04 to 0.06 (darker on light ground, lighter on dark), never opacity.
- Accent text on ground must reach 4.5:1; if the brand colour cannot, use it for fills with
  `--accent-ink` on top and a darker shade (`--accent-text`) for links.
- Picking an accent with taste: avoid the default AI hues (violet 280 to 300 at high chroma with
  blue gradients, Tailwind indigo-500, emerald-500 everywhere). Good starting hues: ink blue 255,
  signal orange 45, terracotta 35, moss 130, cobalt 265, vermilion 30, ochre 80, teal 195, plum 340.
  Violet is fine when the style or brand wants it; it is just never the default.

## 5. Dark mode

- Dark is its own palette, not inverted light. Ground 0.12 to 0.16 L with a little hue; raised
  surfaces get lighter (0.17, 0.20, 0.23), not shadowed.
- Lower accent chroma slightly and raise L (0.7 to 0.8) so it does not vibrate.
- Lines: `oklch(1 0 0 / 0.08)` to `0.12`. Text: ink 0.96, ink-2 0.72, ink-3 0.62 (0.55 drops below 4.5:1 on a 0.13 ground).
- Images: lower brightness a touch (`filter: brightness(0.92)`) only if they glare.
- `color-scheme: dark` on `:root` so scrollbars and form controls follow.
- Theme switch: `next-themes` in React; in plain HTML a `data-theme` attribute set before paint
  (inline script in `<head>`) to stop the flash. Respect `prefers-color-scheme` by default.
- Shadows on dark need more opacity and a 1px top highlight (`inset 0 1px 0 oklch(1 0 0 / 0.06)`)
  on floating layers only.

## 6. Gradients: what is allowed

Banned (house rule 5): purple-to-blue, pink-to-orange "sunset" on buttons, rainbow or gradient
text, gradient borders on every card, a gradient on every section, glowing gradient blobs behind
a centred hero.

Allowed, when the style lists it:
- **Eased fades:** many stops following an ease curve, so there is no visible band edge.
```css
background: linear-gradient(to bottom,
  oklch(0.16 0.04 270 / 0) 0%, oklch(0.16 0.04 270 / 0.013) 8.1%,
  oklch(0.16 0.04 270 / 0.049) 15.5%, oklch(0.16 0.04 270 / 0.104) 22.5%,
  oklch(0.16 0.04 270 / 0.175) 29%, oklch(0.16 0.04 270 / 0.259) 35.3%,
  oklch(0.16 0.04 270 / 0.352) 41.2%, oklch(0.16 0.04 270 / 0.45) 47.1%,
  oklch(0.16 0.04 270 / 0.55) 52.9%, oklch(0.16 0.04 270 / 0.648) 58.8%,
  oklch(0.16 0.04 270 / 0.741) 64.7%, oklch(0.16 0.04 270 / 0.825) 71%,
  oklch(0.16 0.04 270 / 0.896) 77.5%, oklch(0.16 0.04 270 / 0.951) 84.5%,
  oklch(0.16 0.04 270 / 0.987) 91.9%, oklch(0.16 0.04 270) 100%);
```
- **Atmosphere fields:** two or three large radial gradients of neighbouring hues with grain on
  top (Grain Atmosphere, Warm Glow). Interpolate in oklch: `linear-gradient(in oklch, ...)`.
- **Light, not colour:** a soft radial highlight (white or accent at 6 to 15%) that follows the
  pointer, or sits behind a product frame.
- **Chart fills:** area under a line, accent from 24% to 0%.
- **Image scrims:** eased fade from transparent to ground behind text on photographs.

Grain on gradients is what stops banding and makes them look printed (`.grain` in foundation.css).

## 7. Colour on surfaces and states

| State | Change |
|---|---|
| Hover on neutral control | background to `--ground-3`, or line to `--line-strong` |
| Hover on accent button | L ± 0.05 |
| Active (pressed) | scale 0.97 plus L ± 0.08 |
| Selected row / item | `color-mix(in oklch, var(--accent) 8%, var(--ground))` + accent text or marker |
| Disabled | ink-3 text, no fill change, `cursor: not-allowed`; keep shape |
| Error | negative colour on the border and the message + icon; never only red |
| Text selection | accent at 20 to 28% |

## 8. Contrast targets

- Body and small text: 4.5:1. Large text (24px+, or 19px bold): 3:1. Aim for 7:1 on body.
- Icons and control boundaries that carry meaning: 3:1 (WCAG 1.4.11). Decorative hairlines are
  exempt, but inputs need a boundary at 3:1 or a fill that differs from the ground.
- Placeholder text in inputs: 4.5:1 if it gives instructions (better: use a label, not a placeholder).
- Text on photographs: use a scrim and check the worst spot of the image.
- Run: `python <skill>/scripts/contrast.py --pairs "oklch(0.45 0.01 260):oklch(0.985 0.002 90)"`.

## 9. Harmony: choosing the colours that sit with the accent

The accent is chosen first (section 4). Every other colour is chosen *from* it, on the OKLCH hue
wheel, so the palette reads as one decision instead of a collection.

| Scheme | Hues | Feels | Use for |
|---|---|---|---|
| Monochrome | the accent hue only, at different L and C | calm, premium, focused | most products; the safe default |
| Analogous | accent ± 20 to 40° | warm and unified, gentle | editorial, wellness, food, nature |
| Complementary | accent + 180° | bold, high energy | a bold palette: one hue leads, the other is a small spark |
| Split complementary | accent + 150° and + 210° | bold but less harsh | playful products, marketing pages |
| Triadic | accent + 120° and + 240° | lively, childlike if even | Playful Pop or Sticker Bold only, one hue dominant |

- **One leads, the rest support.** Roughly 60% neutrals, 30% the accent family (tints, shades, the
  bold block), 10% the partner hue. Two hues at equal weight fight.
- **Match lightness and chroma across partners.** Hues picked at the same OKLCH L and C look like a
  set; a partner that is much brighter or more saturated than the accent jumps forward.
- **Neutrals lean toward the accent.** Tint the neutral ramp with the accent hue at chroma 0.005 to
  0.02 so greys belong to the palette.
- **Colour carries mood** (pick from the Direction Card, not from habit): blue and ink for trust and
  calm, green for growth and health, orange and red for energy and urgency, yellow for warmth and
  attention, purple for creativity, black and white for luxury and seriousness. Culture changes
  these: in some markets red means luck or celebration, white means mourning. Check the audience.
- **Bold palette:** a saturated accent (chroma 0.14 or more) on a quiet neutral ground, used in one
  large block per page, plus at most one complementary spark. Bold comes from area and contrast, not
  from adding hues. `scripts/design_audit.py` counts hue groups and the strongest chroma.
- Semantic colours (success, warning, error) sit outside the scheme but are tuned to its L and C so
  they belong.

## 10. Colour-blind safe

About 1 in 12 men and 1 in 200 women see colour differently, most often red and green. Design so
nothing depends on telling two hues apart.

- **Never colour alone.** Status, errors, required fields, chart series, links in text and selected
  states also carry an icon, a label, a shape, a pattern, an underline or a position. A red border
  gets an error icon and a message; a green dot gets the word "Active".
- **Pairs that fail:** red with green, green with brown, blue with purple, green with grey at the
  same lightness. If two colours must be told apart, make their OKLCH lightness differ by 0.15 or
  more, so they still differ in greyscale.
- **Charts:** use a palette that separates by lightness as well as hue (for example blue and orange,
  not red and green), label lines directly at their ends instead of a colour-only legend, and add
  markers or dash patterns when there are more than two series.
- **Success and error:** pair the colours with icons (check and cross) and words; if the brand uses
  both red and green, shift green toward teal (hue 170 to 190) and red toward vermilion.
- **Links in running text** are underlined, not only coloured (WCAG 1.4.1).
- **Check:** look at the screenshots in greyscale (or a colour-blindness simulator such as the
  Rendering tab in Chrome DevTools, "Emulate vision deficiencies"). Every meaning must survive.
