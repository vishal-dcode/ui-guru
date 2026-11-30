# Dark Precision

**Feel:** a near-black instrument panel. Hairlines at 8% white, mono labels, real product UI in
the hero, one quiet light source. Engineered, fast, serious. Dials C3 Co1 D3 M2 O2.
**For:** developer tools, AI infrastructure, security, analytics, pro apps, dashboards.
**Not for:** warm local brands, kids, wellness.

## Signature moves (pick one)
- The real product, live HTML, in the hero frame, running one small loop (a command runs, a row
  resolves).
- Mono figure labels ("FIG 0.1", "01 / Intake") in 11 to 12px, used like a technical drawing.
- Two-tone headings: the first sentence in near-white, the rest in grey at 55% (Linear move).
- A thin top light: a faint radial glow (6 to 10% white) behind the hero product, never a gradient
  blob.

## Type
- **Families: one sans + one mono.**
- Free picks: **Geist + Geist Mono** (Google), **Switzer + JetBrains Mono**, **Onest + Martian
  Mono**, **Hanken Grotesk + Fragment Mono**. Commit Mono and Departure Mono (OFL, GitHub) for
  character.
- Paid upgrades: Söhne + Söhne Mono, ABC Diatype + Diatype Mono, Berkeley Mono (US Graphics) as mono.
- Display 56 to 64px, weight 500 to 560 (variable axis), tracking -0.022em, line height 1.0.
  H2 40 to 48px, -0.022em. Body 15 to 16px, 400, line height 1.6, colour `--ink-2`.
  Mono labels 11 to 12px, 400, uppercase allowed ONLY in mono labels, tracking 0.04em.

## Colour
```
--ground: oklch(0.13 0.004 260);  --ground-2: oklch(0.165 0.005 260); --ground-3: oklch(0.2 0.006 260);
--ink: oklch(0.97 0.003 260);     --ink-2: oklch(0.72 0.008 260);   --ink-3: oklch(0.62 0.008 260);
--line: oklch(1 0 0 / 0.08);      --line-strong: oklch(1 0 0 / 0.14);
--accent: oklch(0.62 0.15 275);   /* indigo; or electric green oklch(0.84 0.2 145), or client colour */
--glow: oklch(1 0 0 / 0.06);
light mode (docs, optional): ground oklch(0.99 0 0), ink oklch(0.2 0.005 260), line oklch(0 0 0 / 0.08)
```
Status colours desaturated (success oklch(0.72 0.14 155), danger oklch(0.65 0.18 25)).

## Shape
Radius 6 / 8 / 12; app windows 12 to 16 with a 1px `--line-strong` border and a 1px inner top
highlight (`inset 0 1px 0 oklch(1 0 0 / 0.04)`). Surfaces step by lightness (ground → ground-2 →
ground-3), never by shadow. Floating menus: ground-3 + border + `0 16px 40px oklch(0 0 0 / 0.5)`.

## Layout and hero
- Container 1200 to 1280px. Header 64 to 72px, transparent over the hero, `backdrop-filter:
  blur(20px)` + bottom hairline once scrolled.
- Hero: left-aligned headline (2 lines max) + one-line sub + one primary and one text link; below
  it a full-width product window bleeding off the bottom edge, masked with a fade.
- Sections: logo row in monochrome (60% opacity), a two-tone statement, three columns divided by
  vertical hairlines each with a line illustration, feature spotlight with live UI, changelog-style
  list, dense footer.

## Imagery and placeholders
Product UI (see `mockups.md`), isometric line drawings, code. No stock photos.
Avatars: DiceBear **Glass** or **Rings** (CC0) tinted to the palette; initials fallback.
Images: `--ground-2` panels with a dot grid at 6% white; skeletons shimmer at 4% white.

## Icons
Phosphor Light/Regular at 16px or Hugeicons Stroke Rounded (free, MIT); icons in `--ink-2`,
active in `--ink`.

## Motion (intensity 2)
Fast: hovers 100 to 150ms, menus 150 to 200ms, `--ease-out` strong curve. Nothing animates on
keyboard actions. Hero: the window assembles once (opacity + 12px rise, 700ms) and runs one loop.
Hero effect options: **pointer spotlight on dot grid**, **border beam on the product frame** (slow,
6s, one per page), or none. Scroll reveals: off for text; product shots fade in once. Lenis: on for
the marketing site (lerp 0.1), off in the app.

## Components
Primary button: near-white fill with ground-coloured text (on dark), 32 to 36px tall in the nav,
40px in the hero, radius 8 or pill. Secondary: ground-2 + hairline. Inputs: ground-2, hairline,
focus = accent border + 3px accent ring at 25%. Tables: hairline rows, mono numbers, tabular
figures. Command palette (⌘K) with no open animation.

## Don't
Neon cyberpunk, purple gradient hero, glow on every border, light grey text below 4.5:1, emoji,
pure #000 grounds (use 0.13 lightness), more than one accent.
