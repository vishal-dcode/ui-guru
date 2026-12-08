# Luxury Quiet

**Feel:** silence as luxury. A high-contrast serif or a fine wide sans, vast margins, monochrome
with one material colour, slow fades, photographs that breathe. Dials C4 Co1 D1 M2 O1.
**For:** fashion, jewellery, watches, hotels, real estate, cars, perfume, architecture.
**Not for:** playful consumer, discount retail, SaaS.

## Signature moves (pick one)
- A single photograph filling the viewport with a small serif wordmark and two words of copy.
- Ultra-thin rules and tiny uppercase labels in a WIDE sans (the one place tracked caps work:
  brand-scale wordmarks and 11px navigation, tracking 0.12em, never section eyebrows).
- Slow cross-dissolve of photographs (1.6 to 2.4s) in the hero.

## Type
- **Families: one high-contrast serif + one wide or fine sans.**
- Free picks (serif): **Bodoni Moda**, **Cormorant Garamond** (display only), **Gloock**, **Boska**,
  **Zodiak**, **Gambetta**. Sans: **Switzer Light**, **General Sans**, **Hanken Grotesk Light**,
  **Syne Regular** (wide), **Archivo Expanded**.
- Paid upgrades: Canela, Ogg, GT Super, PP Editorial New, Saol, Neue Haas Grotesk Display.
- Display 64 to 120px, weight 300 to 400, tracking -0.01em, line height 1.0. Body 15 to 16px with
  generous line height 1.7, small labels 11 to 12px.

## Colour
```
--ground: oklch(0.985 0.004 80) /* white */ or oklch(0.14 0.004 80) /* night */;
--ink: oklch(0.15 0.004 80); --ink-2: oklch(0.45 0.006 80); --line: oklch(0.15 0.004 80 / 0.12);
--material: the product's colour (gold oklch(0.75 0.09 85), oxblood oklch(0.38 0.1 25), sage)
```
No accent buttons in bright colour; buttons are ink or outline.

## Shape
Radius 0 (sharp) everywhere, or full pill buttons only. Hairlines 1px at 12%. No shadows, no cards.

## Layout and hero
Full-bleed photography, asymmetric placement, one product per screen, very large margins (gutters
8 to 12vw), split screens (photo | text). Navigation hidden behind a menu or 3 to 5 words.

## Imagery and placeholders
Photography only; placeholder frames in white/night with a fine grain and the subject noted for the
client. Avatars rarely used; DiceBear **Initials** in serif style if needed.

## Icons
Almost none. Iconoir at stroke-width 1 or Phosphor Thin; arrows as long thin lines.

## Motion (intensity 2)
Slow and soft: fades 900 to 1600ms on `--ease-gentle`, images
scale 1.08 → 1 over 2s. Hero effect: **slow photo cross-dissolve** or a **cursor-following
magnifier on product detail**. No bounce, no springs. Lenis on (lerp 0.07).

## Don't
Discount badges, bright buttons, icon grids, dense text, fast animation, more than 2 fonts.
