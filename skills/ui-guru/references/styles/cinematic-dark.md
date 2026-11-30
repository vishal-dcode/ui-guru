# Cinematic Dark

**Feel:** a film still at dusk. A deep, coloured dark ground lit by one soft light source (an orb, a
horizon, a lit object), a refined serif headline with one italic word, glass only on the floating
controls, slow fluid motion. Calm and premium, never neon. Dials C4 Co2 D2 M3 O3.
**For:** AI assistants and agents, creative and media tools, premium consumer apps, launches, audio.
**Not for:** dense data apps (use dark-precision), children, bargain retail.

## Signature moves (pick one or two)
- **The light source:** a large blurred orb or a horizon glow behind the main content, breathing
  slowly (scale 0.96 ↔ 1 over 6 to 8s), that brightens when the product is working.
- **Serif with an italic turn:** a light serif display where one word turns italic ("Ask *anything*
  about your notes").
- **Glass dock or composer:** the one floating control (the composer, a tab bar, the nav pill) is
  liquid glass over the light; everything resting is flat.
- **Atmospheric full-bleed image** (marketing pages): a landscape, sky or interior photograph,
  darkened with an eased scrim, the headline set inside the image.

## Type
- **Families: one serif display + one neutral sans + optional mono for data.**
- Free picks (display): **Instrument Serif** (regular + italic), **Newsreader** (display opsz),
  **Fraunces** (soft, opsz high, SOFT 50). Text: **Geist**, **Hanken Grotesk**, **Onest**.
  Mono: **Geist Mono**, **JetBrains Mono**.
- Paid upgrades: PP Editorial New, GT Super, Ogg; text: Söhne, ABC Diatype.
- Display 44 to 88px at weight 400, tracking -0.02em, line height 1.02. Italic word in the same
  family, never a different typeface. App UI 14 to 15px sans; titles in the serif at 22 to 32px.

## Colour (dark first, light mode remapped)
```
--ground:   oklch(0.15 0.012 230);   /* blue-black with a sea tint */
--ground-2: oklch(0.19 0.014 230);
--ground-3: oklch(0.23 0.016 230);
--ink:      oklch(0.94 0.008 85);    /* warm white, never #fff */
--ink-2:    oklch(0.76 0.01 85);
--ink-3:    oklch(0.66 0.012 85);    /* 4.5:1 on ground-2 */
--line:     color-mix(in oklch, var(--ink) 11%, transparent);
--accent:   oklch(0.82 0.12 75);     /* lamplight amber, text-safe on ground */
--glow-a:   oklch(0.62 0.13 175);    /* sea green light */
--glow-b:   oklch(0.74 0.13 65);     /* amber light */
```
The light is green-to-amber (sea and lamp), never purple-blue. Accent appears on the primary action,
the active state and the working light; never on large areas.
Light mode: ground `oklch(0.97 0.006 85)`, ink `oklch(0.2 0.012 230)`, accent `oklch(0.52 0.12 65)`.

## Shape
Radius 10 / 16 / 24 (the composer and sheets 24, cards 16, controls 10, pills 999). Hairlines at 11%
ink. Glass layers: `backdrop-filter: blur(20px) saturate(1.4)`, ground at 60%, a 1px inner rim that
is brighter on the top edge (fixed, never rotating). Shadows only under glass and menus: a wide,
low-opacity shadow tinted with the ground hue.

## Layout
Marketing: hero composition I (full-bleed atmosphere) or J (single sentence) from `hero.md`, a
floating glass nav pill, an oversized wordmark footer. App: a slim left rail (icons + labels on
hover/focus), a centred reading column 680 to 760px for conversation, side panels as sheets.

## Imagery and placeholders
Atmospheric photography (skies, water, interiors at night) from the client or marked placeholders
with a dark tonal gradient and grain; the orb drawn in CSS (two blurred radial layers) or the
kit's `shader-waves.js` with the glow colours. Avatars: DiceBear **Glass** or **Shapes** (CC0) for
agents, **Notionists** (CC0) for people.

## Icons
Phosphor Light or Regular, or Hugeicons Stroke Rounded at 1.5px stroke. One library.

## Motion (intensity 3, fluid temperament)
Fluid springs (`spring({duration: 0.4, bounce: 0.12})`), blur swaps up to 4px on morphs, a headline
entrance that rises 24 to 40px while a blur of up to 8px clears (this style's one allowed blur-in on
type, headline only, under 900ms). Agent states: **orbit** or **breathing orb** thinking indicator,
the shimmer status label, the travelling highlight on the composer outline. Lenis on for marketing,
off in the app. Hero effect: the orb follows the pointer slightly (max 24px, eased) or
`shader-waves.js` in the glow colours.

## Don't
Pure black, neon accents, purple-blue gradients, glass on every card, a second serif, glowing text,
fast or bouncy motion, light that pulses quickly (it reads as an alarm).
