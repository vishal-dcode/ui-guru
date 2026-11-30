# Soft Expressive

**Feel:** friendly system UI with personality. Tonal pastel palettes generated from one seed
colour, shape-morphing tiles (scalloped, squircle, flower clip shapes), big radius, chunky toggles.
Dials C3 Co4 D3 M3 O2. (Inspired by the expressive-system trend; never copy any OS's branding.)
**For:** productivity and lifestyle apps, widgets, launchers, weather, notes, health trackers,
Android-first products. **Not for:** luxury, editorial, developer infrastructure.

## Signature moves (pick one)
- Avatars and media in morphing clip shapes (squircle, 8-petal flower, scalloped circle) that
  change shape on hover.
- A widget board: different tile sizes, each tile its own tonal colour from the seed.
- Fat pill toggles and segmented buttons with clear states.

## Type
- **Families: one rounded-geometric or grotesk sans (+ optional display).**
- Free picks: **Figtree**, **Onest**, **Plus Jakarta Sans**, **Satoshi**, **Pally**, **Gantari**
  (skip Outfit: it is overused). Display: **Bricolage Grotesque** or **Cabinet Grotesk**.
- Paid upgrades: GT Walsheim, Aeonik, Circular (Lineto).
- Display 48 to 64px, weight 600, tracking -0.025em. Body 16px, 1.5. Labels 14px 500.

## Colour (tonal palettes from one seed)
Pick a seed hue H. Generate tones in OKLCH: `tone-95 oklch(0.95 0.03 H)`, `tone-90 oklch(0.9 0.06 H)`,
`tone-80 oklch(0.8 0.1 H)`, `tone-40 oklch(0.42 0.12 H)`, `tone-20 oklch(0.25 0.08 H)`.
Containers use tone-90, text on them tone-20; primary actions tone-40 with white text.
Add one secondary palette 60 to 120deg away for widgets. Dark mode inverts tone roles.

## Shape
Radius 16 / 24 / 32 and full pills; FAB-style round actions (56px). Clip shapes via SVG
`clip-path: url(#flower)` or CSS `shape()` where supported (with a squircle fallback).
Borders rarely needed: tonal containers separate themselves. Shadows: none at rest.

## Layout and hero
App-like grids of tiles (bento with real widget content), phones showing the app, a gallery of
components. Hero: headline + a cluster of widgets around a phone.

## Imagery and placeholders
Widgets, real-looking app content, people photos in clip shapes. Avatars: DiceBear **Lorelei**,
**Notionists** (CC0) inside flower or squircle clips.

## Icons
Material Symbols Rounded (Apache 2.0, variable FILL/wght/GRAD/opsz axes) fits this style best, or
Phosphor Regular/Fill. Filled icon for the selected state, outline for unselected.

## Motion (intensity 3)
Springs (bounce 0.1 to 0.2) for shape morphs and toggles; 200 to 350ms. Selected state morphs
shape (square → pill) rather than only changing colour. Hero effect: **tiles morph shape on hover**.
Lenis optional (on for marketing).

## Don't
Copying another company's UI kit look one to one, too many palettes, tiny radius, low contrast
pastel text.
