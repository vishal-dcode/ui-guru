# Fintech Premium

**Feel:** money handled with precision. Deep ink-blue grounds with a fine grain, crisp numbers in
tabular figures, cards treated as physical objects (plans, debit cards) floating at angles,
motion that is exact. Dials C3 Co2 D3 M3 O2.
**For:** banking, payments, cards, crypto, insurance, accounting, investment apps.
**Not for:** kids, crafts, food.

## Signature moves (pick one)
- Physical card objects (plans, cards, tickets with barcodes) fanned at angles beside the headline,
  tilting toward the pointer.
- A big balance or figure that rolls in with tabular digits (NumberFlow or a digit roll).
- A deep blue-to-violet grainy ground with a perspective grid floor (keep it subtle, 4 to 6%).
- Mixed-style headline: one word in an italic or light weight ("for *Money Management*").

## Type
- **Families: one grotesk + tabular numbers (same family if it has `tnum`) + optional mono.**
- Free picks: **Satoshi**, **General Sans**, **Switzer** (great `tnum`), **Geist**, **Onest**.
  Italic accent: **Instrument Serif** italic or the sans light italic.
- Paid upgrades: Aeonik, Söhne, GT America, ABC Whyte.
- Display 56 to 72px weight 500 to 600, tracking -0.03em. Numbers: `font-variant-numeric:
  tabular-nums slashed-zero`; currency sign smaller (0.6em) and raised.

## Colour
```
--ground: oklch(0.16 0.04 270) /* deep ink blue */; --ground-2: oklch(0.21 0.05 270);
--ink: oklch(0.98 0.005 270); --ink-2: oklch(0.75 0.03 270);
--line: oklch(1 0 0 / 0.1);
--accent: oklch(0.72 0.12 280) /* soft periwinkle */ or oklch(0.75 0.17 160) /* money green */;
--positive: oklch(0.75 0.17 155); --negative: oklch(0.68 0.19 25)
light variant: ground oklch(0.985 0.004 270), ink oklch(0.2 0.03 270)
```
Gains/losses always with a sign and an arrow, never colour alone.

## Shape
Radius 10 / 16 / 24; cards (the objects) radius 18 to 22 with a 1px light border and inner top
highlight; buttons radius 8 to 10. Shadows only under floating card objects.

## Layout and hero
Hero in a device or browser frame on a textured ground (the Pro look), or split with card objects
right. Stats inline in sentences (real numbers only). Security and compliance section with
plain facts. Pricing as plan cards (the plan card IS the object).

## Imagery and placeholders
Card and plan objects in CSS, charts (recharts, area charts with eased gradient fills),
phone mockups. Avatars: DiceBear **Glass** or **Initials** (CC0).

## Icons
Phosphor Regular / Duotone, or Hugeicons Stroke Rounded.

## Motion (intensity 3)
Precise: 180 to 320ms UI, `--ease-out`; numbers roll 800ms; cards settle with spring (bounce 0.1).
Hero effect: **card objects tilt and separate with the pointer** (max 6deg) or **spotlight on the
grid floor**. Charts draw once on view. Lenis on for marketing, off in the app.

## Don't
Neon crypto clichés, coins raining, fake stats ("$2B processed") unless the brief provides them,
red/green without labels, playful bounce on financial data.
