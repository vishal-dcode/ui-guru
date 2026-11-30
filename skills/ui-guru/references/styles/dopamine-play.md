# Dopamine Play

**Feel:** a happy daily ritual. Saturated colour blocks with matched lightness, chunky rounded
numerals, every tap answered with a springy, satisfying response, small earned rewards. Bright but
not childish; clean surfaces, no outlines or hard shadows (that is sticker-bold). Dials C4 Co5 D3 M4 O2.
**For:** habit, to-do, fitness, finance-for-fun, learning and wellbeing apps; mobile-first products.
**Not for:** enterprise tools, legal, medical records, luxury.

## Signature moves (pick one or two)
- **Colour per list:** each list or category owns one hue, carried into its header, checkboxes,
  progress ring and empty state on every screen.
- **Big round numbers:** counts, streaks and times in a rounded display face at 40 to 96px, with
  rolling digits when they change.
- **The satisfying check:** a checkbox that fills with a spring, draws its tick, and sends a small
  burst when it completes the last item of the day.
- **Soft depth tiles:** cards are solid tinted grounds with a 1px inner highlight at the top, like
  soft candy, never outlined.

## Type
- **Families: one rounded or soft display + one clear text sans.**
- Free picks (display): **Nunito** at 800 to 900 (only in this style and playful-pop),
  **Baloo 2**, **Bricolage Grotesque** (heavy, narrow opsz), **Gabarito**. Text: **Figtree**,
  **Plus Jakarta Sans**, **DM Sans** at 15 to 17px.
- Paid upgrades: GT Maru, Recoleta Alt, Söhne Breit for numbers.
- Large titles 30 to 34px weight 800, tracking -0.02em. Numerals tabular when they change.

## Colour
White or warm-white ground, a deep ink, and five list hues at the same lightness (check ink on each):
```
--ground:  oklch(0.985 0.006 95);  --ground-2: oklch(0.96 0.01 95);
--ink:     oklch(0.22 0.03 280);   --ink-2: oklch(0.42 0.03 280); --ink-3: oklch(0.5 0.03 280);
--hue-sun:   oklch(0.86 0.16 90);   /* yellow */
--hue-coral: oklch(0.76 0.15 30);   /* coral */
--hue-mint:  oklch(0.82 0.13 160);  /* mint */
--hue-sky:   oklch(0.8 0.11 235);   /* sky */
--hue-lilac: oklch(0.8 0.1 305);    /* lilac */
--accent:  oklch(0.56 0.2 30);      /* deep coral for primary actions: white text 5.0:1 */
```
Each hue also gets a tint (`color-mix(in oklch, var(--hue-x) 22%, var(--ground))`) for tiles and a
deep version (lightness 0.45 to 0.5, same hue) for text on the tint. Dark mode: ground
`oklch(0.18 0.02 280)`, hues lowered to lightness 0.72.

## Shape
Radius 14 / 22 / 32 and pills. Controls 48 to 56px tall. Cards: tinted grounds, no border, a 1px
inner top highlight (`inset 0 1px 0 color-mix(in oklch, white 60%, transparent)`, which is a
highlight, not an edge ring). Shadows only on sheets, the floating add button and dragged rows.

## Layout (mobile)
Large title header that collapses on scroll, list groups as rounded tiles, a floating add button
bottom right in the accent, a bottom tab bar (liquid glass allowed here), bottom sheets for
creating and editing. Desktop: the same app centred in a 420px column or shown in phone frames.

## Imagery and placeholders
Simple geometric illustrations in the list hues (CSS/SVG), no stock photos. Avatars: DiceBear
**Thumbs** or **Notionists** (CC0) in the list hues as backgrounds.

## Icons
Phosphor Bold or Fill, or Hugeicons Stroke Rounded at 2px. One library.

## Motion (intensity 4, playful temperament)
Springs with bounce 0.25 to 0.35 for checks, chips and counters, 0.1 for sheets and navigation.
Press: scale 0.95 on touch-down. Completion: check fill spring, tick stroke draw (260ms), row text
strike and fade, move to done after 700ms. Milestones: a 10 to 14 particle burst in the list hue.
Streak number rolls up. No Lenis (app). Everything degrades to fades under reduced motion.

## Don't
Colour without meaning, more than five hues, outlines plus hard shadows (wrong style), gamification
that guilts, confetti on ordinary actions, text below 15px, grey-on-colour labels.
