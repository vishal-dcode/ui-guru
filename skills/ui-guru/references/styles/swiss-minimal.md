# Swiss Minimal

**Feel:** a grid you can sense, a grotesk that says exactly what it means, hairlines instead of
boxes, and space doing the work. Calm authority. Dials C3 Co1 D3 M2 O1.
**For:** B2B SaaS, studios, agencies, documentation, productivity tools, e-commerce that lets the
product speak. **Not for:** kids, nightlife, food that needs warmth.

## Signature moves (pick one)
- A strict 12-column grid with content hanging from one vertical line; headings left-aligned.
- Two-tone headings: the claim in ink, the elaboration in muted grey in the same sentence block.
- Ruled lists: rows separated by a 1px line, numbers in tabular figures, no cards.
- One serif italic word inside a sans heading (borrowed accent; once per page).

## Type
- **Families: one sans (+ one mono for small labels and code, optional).**
- Free picks: **Switzer** (Fontshare), **Geist** + Geist Mono (Google), **Hanken Grotesk**,
  **Schibsted Grotesk**, **General Sans** (Fontshare). Accent italic: **Instrument Serif** italic.
- Paid upgrades: Söhne + Söhne Mono (Klim), Suisse Int'l (Swiss Typefaces), Neue Haas Unica,
  ABC Diatype (Dinamo), Founders Grotesk.
- Display 56 to 72px desktop (`clamp(2.5rem, 1.6rem + 3.2vw, 4.5rem)`), weight 500 to 600,
  tracking -0.03em, line height 1.02. H2 36 to 48px, -0.025em. Body 16 to 17px, 400, 1.6.
  Labels 13px 500, sentence case, never tracked capitals.

## Colour
```
--ground: oklch(0.99 0.002 90);   --ground-2: oklch(0.97 0.003 90);
--ink: oklch(0.18 0.005 260);     --ink-2: oklch(0.45 0.008 260);  --ink-3: oklch(0.53 0.008 260);
--line: oklch(0.18 0.005 260 / 0.1);  --line-strong: oklch(0.18 0.005 260 / 0.18);
--accent: oklch(0.55 0.2 255);    /* one deep accent: blue, or the client's */
dark:  --ground oklch(0.16 0.004 260); --ink oklch(0.96 0.003 260); --line oklch(1 0 0 / 0.09)
```
Accent appears on the primary button, links, focus and one detail per screen. Under 5% of any screen.

## Shape
Radius 6 / 8 / 12 (controls / cards / frames), buttons 8 or full pill (pick one). Hairlines
everywhere a box would go. No shadows except menus and dialogs (`--shadow-float`). Section
separation by space (120 to 160px) or a single full-width hairline.

## Layout and hero
- Container 1200 to 1280px, side gutters 24 / 48 / 80px (phone / tablet / desktop).
- Hero options: (a) left-aligned headline over a full-width product frame below; (b) asymmetric
  split 7/5 with product UI on the right running off the edge; (c) headline only, huge, with a
  ruled list of three facts below.
- Section shapes: ruled list, 2-column text + visual, a single big statement, a table, a bento with
  unequal tiles (never four equal cards).

## Imagery and placeholders
Product UI (real or faux, see `mockups.md`), neutral photography in natural light, line icons.
Avatars: DiceBear **Initials** (CC0) in the neutral palette or **Shape Grid** for anonymous users.
Image placeholders: flat `--ground-2` with a 1px line and an aspect-ratio box; skeleton shimmer.

## Icons
Phosphor (Regular, 1.5px look at 20px) or Iconoir. Sized to the cap height of adjacent text.

## Motion (intensity 2)
Durations 120 to 240ms on `--ease-out`. Hero entrance once: words
rise from masks 600ms (`--ease-unveil`, on the cascade), or simply cut on. Hero effect: **cursor spotlight on a hairline grid** or none.
Reveals: optional, only for section visuals (not text), 8px rise + fade 500ms, once. Lenis: on for
marketing sites (lerp 0.1), off in apps and docs.

## Components
Primary button: ink fill on light ground (or accent), 40 to 44px, 16 to 20px side padding.
Secondary: hairline border, no fill. Nav: 13 to 14px words, active = 1px underline or 2px bar.
Footer: 4 link columns on a hairline grid, the legal row in 13px muted.

## Don't
Gradients, glass, glows, tracked caps, centred everything, rounded-2xl cards with shadows,
more than one accent, decorative illustrations.
