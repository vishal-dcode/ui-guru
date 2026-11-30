# Technical Line

**Feel:** a technical drawing that came alive. Isometric hairline figures, dotted grids and
world maps, dither and halftone, spec labels, and drawings that answer the pointer.
Dials C3 Co1 D3 M3 O3.
**For:** infrastructure, hardware, APIs, research, data platforms, security, open-source libraries.
**Not for:** lifestyle, food, fashion.

## Signature moves (pick one)
- An isometric line figure (stacked layers, a server, a device) on a faint isometric grid floor,
  lines that brighten or lift toward the pointer.
- A dotted world map or dotted silhouette (photo converted to dots) with a few lit points.
- Figure numbering in mono ("FIG 0.2") and spec tables ruled in hairlines.
- Halftone / dither texture on one hero visual.

## Type
- **Families: one grotesk + one mono (mono is visible here).**
- Free picks: **Geist + Geist Mono**, **IBM Plex Sans + IBM Plex Mono**, **Switzer + Martian Mono**,
  **Hanken Grotesk + JetBrains Mono**, **Space Grotesk is overused: avoid**.
- Paid upgrades: Söhne + Söhne Mono, ABC Diatype Semi-Mono, GT America Mono, Berkeley Mono.
- Display 40 to 56px (smaller than other styles: the drawing is the hero), weight 500,
  tracking -0.03em. Mono labels 11 to 12px.

## Colour
Light: ground oklch(0.995 0 0), ink oklch(0.16 0 0), lines oklch(0.16 0 0 / 0.22) for drawings,
grid oklch(0.16 0 0 / 0.06). Dark variant: ground oklch(0.12 0 0), lines oklch(1 0 0 / 0.35).
Accent: one signal colour for lit points (oklch(0.88 0.17 95) yellow, or oklch(0.7 0.14 220) cyan).

## Shape
Radius 6 / 10. Drawings use 1px (1.25px on light, stroke `vector-effect: non-scaling-stroke`).
Cards: white with hairline; card hover lifts the drawing 4px inside, not the card.

## Layout and hero
Centred compact hero (headline 34 to 48px, sub, install command + button) with the figure below
on its grid floor; or split with the figure right. Catalogue pages: left sidebar filter with counts,
grid of figure cards with labels.

## Imagery and placeholders
SVG line drawings (draw your own with simple isometric math: x' = (x - y) cos30, y' = (x + y) sin30
- z), dotted maps (canvas or SVG circles from a land mask), dithered photos (Floyd–Steinberg via
canvas). Avatars: DiceBear **Identicon** or **Shape Grid** (CC0) in ink.

## Icons
Phosphor Light or Iconoir; 1.5px strokes matching the drawings.

## Motion (intensity 3)
Line draw-in on enter (`stroke-dasharray` + `stroke-dashoffset`, 900ms, `--ease-out`), pulses
travelling along connector lines (2.5 to 4s loops, one per screen). Hero effect: **figure answers
the pointer** (layers separate by 2 to 8px, rotation clamped to 4deg) or **dots light up near the
cursor**. Lenis on for marketing.

## Don't
Thick strokes, filled colourful illustrations, shadows, gradients, mixing line weights.
