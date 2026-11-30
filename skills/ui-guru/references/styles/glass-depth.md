# Glass Depth

**Feel:** light passing through frosted layers. Translucent panels over a colour field, inner
highlights on the top edge, soft depth, icons that look lit from inside. Dials C3 Co3 D2 M3 O4.
**For:** consumer apps, music and media, wallets, OS-like products, widgets, AI assistants.
**Not for:** text-heavy sites, legal, docs, anything where contrast must be maximal.

## Signature moves (pick one)
- One hero glass panel (or app window) floating over a soft colour field or photograph.
- Lit icons: a gradient-filled tile with an inner shadow, a soft top highlight and lowered opacity
  (the "make it realistic" recipe below).
- Two overlapping translucent circles or shapes showing the blur through each other.

## Glass recipe (the only way glass is built)
```css
.glass {
  background: oklch(1 0 0 / 0.08);            /* dark scenes: 0.06 to 0.12; light: oklch(1 0 0 / 0.55) */
  backdrop-filter: blur(20px) saturate(1.4);
  border: 1px solid oklch(1 0 0 / 0.16);      /* hairline, not a glow */
  box-shadow: inset 0 1px 0 oklch(1 0 0 / 0.22), /* top highlight */
              inset 0 -1px 0 oklch(1 0 0 / 0.04);
}
```
Glass needs something behind it to blur: a colour field, a photograph, or other layers. Glass on a
flat colour is just grey. Text never sits on the bare field (white on a 0.7 to 0.8 L field is only
about 2:1). Panels that hold text on a bright field take a text tint: dark scenes
`background: oklch(0.16 0.02 270 / 0.6)` (white text 7:1+, ink-2 at 78% white 4.9:1+, checked with
contrast.py); light scenes `oklch(1 0 0 / 0.72)` with dark ink. Max 2 glass
layers deep. Provide a solid fallback with `@supports not (backdrop-filter: blur(1px))`.

**Lit icon tile:** gradient fill (two hues 30 to 60deg apart), radius 22% of size,
`box-shadow: inset 0 8px 24px oklch(1 0 0 / 0.2), inset 0 -8px 16px oklch(0 0 0 / 0.2)`, glyph
in white at 90%, one soft drop shadow only when the tile floats.

## Type
- **Families: one sans (rounded or neo-grotesk) + optional mono.**
- Free picks: **Satoshi**, **General Sans**, **Plus Jakarta Sans** (only here, it suits glass),
  **Onest**, **Figtree**. Display alternative: **Clash Display** for punch.
- Paid upgrades: SF Pro is not licensable for web; use Aeonik, GT Walsheim, PP Neue Montreal.
- Display 56 to 72px, weight 600, tracking -0.03em. Body 16px, 1.55.

## Colour
```
field: a 3-hue soft mesh, e.g. oklch(0.7 0.12 250), oklch(0.75 0.1 200), oklch(0.8 0.08 320) blurred 80px
dark scene ground: oklch(0.14 0.02 270); light scene ground: oklch(0.95 0.02 240)
--ink (on tinted glass, dark scene): oklch(0.98 0 0); --ink-2: oklch(0.98 0 0 / 0.78)
--accent: the brightest hue of the field
```

## Shape
Radius 16 / 22 / 28 (big and soft), buttons pill. Hairline borders at 12 to 18% white.
Shadows: only under floating glass (`0 24px 60px oklch(0 0 0 / 0.25)`).

## Layout and hero
Centred or split; a large glass app window or widget stack as the hero object; sections alternate
between glass showcases and calm solid areas (so the effect stays special).

## Imagery and placeholders
Soft abstract colour fields, product UI, blurred photography. Avatars: DiceBear **Glass** (CC0) is
made for this. Image placeholders: blurred colour field + glass frame.

## Icons
Phosphor Fill/Duotone for lit tiles, Regular elsewhere; or Hugeicons Stroke Rounded.

## Motion (intensity 3)
Springs for panels (`{ type: "spring", duration: 0.5, bounce: 0.15 }`), 200 to 400ms fades.
Hero effect: **pointer-reactive light** (a soft radial highlight moving across the glass, 12% white)
or **parallax of layers** (3 layers, 6 to 16px). Lenis on for marketing pages.

## Don't
Glass on every card, glass on white ground, rainbow borders, text below contrast, stacking 3+
blurred layers (GPU cost), blur above 40px on large areas.
