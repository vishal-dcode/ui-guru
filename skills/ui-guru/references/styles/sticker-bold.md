# Sticker Bold

**Feel:** loud and lovable. Chunky uppercase display, thick ink outlines, sticker shapes with
white borders stuck on at angles, inline illustrated icons inside headlines, a ticker strip.
Dials C5 Co5 D3 M4 O4.
**For:** communities, collectibles, games, merch, youth brands, festivals, creator collectives.
**Not for:** enterprise, healthcare, finance, luxury.

## Signature moves (pick one)
- Uppercase headline with small illustrated stickers and pills inline between words.
- Stickers (rotated −8 to 8deg, white 4px border, hard shadow) scattered at section corners.
- A ticker strip of facts separated by dots or icons running across the page (one per page).
- Hand-drawn script tags ("EAT MORE / SLEEP TIGHT") as side notes.

## Type
- **Families: one chunky display + one plain text sans.**
- Free picks (display): **Cabinet Grotesk Black**, **Clash Grotesk Bold**, **Tanker**, **Chubbo**,
  **Boxing**, **Bricolage Grotesque ExtraBold**, **Anton** (condensed, overused: only when it fits).
  Text: **Satoshi**, **General Sans**. Script accent: **Pencerio** or **Comico** (Fontshare).
- Paid upgrades: PP Right Grotesk, Druk, GT Flexa Compressed, Cooper Black.
- Display 64 to 120px uppercase, weight 800 to 900, tracking -0.01em (uppercase needs less negative),
  line height 0.95.

## Colour
Dark navy or white ground, 2 to 3 loud colours, white for sticker borders:
```
--ground: oklch(0.24 0.04 270) or oklch(0.99 0.003 90); --ink: oklch(0.98 0 0) or oklch(0.2 0.03 270);
--pop: oklch(0.88 0.2 125) lime, oklch(0.75 0.18 50) orange, oklch(0.7 0.16 230) sky
```

## Shape
Radius 12 / 20 / pill; 2 to 3px ink outlines on stickers and buttons; hard offset shadows
(`4px 4px 0 var(--ink)`) are the style's graphic shadow. No soft shadows.

## Layout and hero
Centred loud headline, stickers around, a "high five to scroll" style cue, ticker below the hero,
collection grids with hover wiggle, big footer sign-off in display type.

## Imagery and placeholders
Illustrated characters and stickers (SVG), collection item cards. Avatars: DiceBear **Pixel Art**,
**Thumbs**, **Bottts** (artist's terms, free commercial use) or **Croodles** (CC BY).
CC0 first: **Pixel Art**, **Thumbs**, **Open Peeps**.

## Icons
Phosphor Bold/Fill, or custom illustrated icons; never thin lines here.

## Motion (intensity 4)
Wiggle on hover (rotate ±3deg spring), stickers peel in (scale 0.9 → 1 + rotate, spring bounce
0.3), ticker 30 to 50s linear loop with pause on hover. Hero effect: **stickers follow the pointer
with different depths** or **drag-to-move stickers** (with keyboard alternative). Lenis on.

## Don't
Thin type, grey palette, subtle hairlines as the main structure, more than one ticker.
