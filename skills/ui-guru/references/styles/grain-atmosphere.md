# Grain Atmosphere

**Feel:** cinematic light fields with film grain; a few words float in the dark or the dusk.
Moody, premium, quiet. Dials C4 Co3 D1 M3 O4.
**For:** brand and studio sites, launches, events, AI art, music, portfolios, manifestos.
**Not for:** data-heavy apps, e-commerce catalogues, docs.

## Signature moves (pick one)
- A full-screen grainy mesh field (2 to 4 soft colour lights) with one short line of type and a
  hairline that extends to the edge ("Branding is ———").
- A brand mark centred on a dune-like light field, everything else hidden until scroll.
- Texture panels: four material swatches (gradient, stripes, glow object) as a grid.

## Field recipe
Stack two to four soft colour pools (radial gradients with big radii) on a dark ground, then lay
the grain from `foundation.css` over them and turn it up:
```css
.field {
  background:
    radial-gradient(58% 48% at 28% 34%, oklch(0.62 0.12 60 / 0.9), #0000 72%),
    radial-gradient(46% 44% at 72% 42%, oklch(0.55 0.1 230 / 0.8), #0000 70%),
    radial-gradient(75% 55% at 50% 105%, oklch(0.3 0.05 280 / 0.9), #0000 68%),
    oklch(0.12 0.01 270);
}
```
```html
<section class="field grain" style="--grain-opacity: 0.12">...</section>
```
Animate the field slowly (30 to 60s loops of position) or with the pointer; never fast.

## Type
- **Families: one sans or one serif, light weights, plus nothing.**
- Free picks: **General Sans Light/Regular**, **Switzer Light**, **Satoshi Light**, **Instrument
  Sans**; serif option **Instrument Serif**, **Zodiak**. Wide display option: **Panchang**,
  **Unbounded** (sparingly).
- Paid upgrades: PP Neue Montreal, ABC Favorit, GT America Extended.
- Display 48 to 80px, weight 300 to 400, tracking -0.02em. Few words: a headline is 2 to 6 words.

## Colour
Fields from the brand or the mood: dusk (amber + teal + violet-blue), ember (orange + brown),
ocean (blue + cyan). Ink oklch(0.97 0.01 80). Lines oklch(1 0 0 / 0.5) at 1px.

## Shape
Few shapes. Radius 0 or full pill. Panels: hairline or none. No shadows.

## Layout and hero
Full-viewport hero, content in one quiet corner or centred; small nav in the corners; long scroll
with chapters, each a new field or a texture panel; big quiet footer.

## Imagery and placeholders
Grainy gradients, textured shapes (bevelled glass objects, striped gradients), dotted silhouettes.
Avatars rarely needed: DiceBear **Shapes** or **Rings** (CC0) in field colours.

## Icons
Minimal; Iconoir or Phosphor Thin/Light.

## Motion (intensity 3)
Slow: fades 800 to 1400ms on `--ease-arrive`. Hero effect: **field follows the
pointer** (lights drift toward the cursor with lerp 0.04, max 8% of viewport) or **WebGL noise
field** (one context, paused when off screen, still image under reduced motion). Text appears by
fading + blur(8px → 0). Lenis on (lerp 0.07, a little heavier).

## Don't
Saturated neon, more than 4 lights, sharp gradient bands (always grain + eased), long paragraphs,
busy UI chrome.
