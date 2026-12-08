# Warm Glow

**Feel:** a dark room lit from below by an ember sunrise. Warm near-black fades into orange light,
crisp white type, a product frame tilted in perspective catching the glow. Dials C4 Co3 D2 M3 O3.
**For:** AI products, launches, creator tools, agent products, dev tools with personality.
**Not for:** banks, hospitals, legal.

## Signature moves (pick one)
- The ground: warm near-black at the top easing (multi-stop, eased) into a saturated orange band and
  then clean white below the hero. Light, not a "gradient".
- A product frame in perspective (rotateX 8 to 14deg) whose top edge catches the light.
- A floating pill nav (glass over the glow, 12 to 14px blur, 1px light border).
- A copyable install command next to the primary button.

## Type
- **Families: one sans + one mono.**
- Free picks: **Satoshi + Geist Mono**, **General Sans + JetBrains Mono**, **Bricolage Grotesque**
  (optical sizes, characterful) **+ Fragment Mono**, **Onest + Martian Mono**.
- Paid upgrades: Aeonik (CoType), PP Neue Montreal, GT Walsheim + GT America Mono.
- Display 72 to 88px, weight 600, tracking -0.04em, line height 1.0, centred. Sub 18 to 20px,
  400, 85% white. Body below the hero (on white) 16 to 17px.

## Colour
```
--ground-top: oklch(0.16 0.02 50);   --ember: oklch(0.68 0.2 45);  --sun: oklch(0.78 0.16 65);
--paper: oklch(0.99 0.003 75);        --ink-on-dark: oklch(0.98 0.01 70);
--ink: oklch(0.2 0.02 50);           --ink-2: oklch(0.45 0.02 50);
--line: oklch(0.2 0.02 50 / 0.12);   --line-on-dark: oklch(1 0 0 / 0.14);
--accent: oklch(0.66 0.21 40);       --accent-ink: oklch(0.2 0.02 50) /* dark text on the ember accent */
hero ground: linear-gradient(180deg, var(--ground-top) 0%, oklch(0.3 0.08 45) 38%, var(--ember) 62%,
  var(--sun) 74%, var(--paper) 92%) - with 8+ stops placed on an ease curve, plus 3% grain.
```
Contrast: white text only on the dark top of the field (18:1); white on ember or on the accent is
about 3:1 and fails, so text over the ember/sun band and on accent buttons uses `--ink` (5.3:1+).

## Shape
Radius 10 / 14 / 20, buttons radius 10 to 12. Product frame radius 18 to 24 with a 1px light
border. On the white area: hairline-bordered panels, flat.

## Layout and hero
- Hero centred, 1 to 2 line headline, sub, two actions (install command + docs), a segmented
  control to switch the demo, and the product frame in perspective, its bottom cut by the fold.
- Below: sponsor/partner strip in a bordered panel, then sections on white with large rounded
  panels showing the product working.

## Imagery and placeholders
Product UI and code. Avatars: DiceBear **Glass** (CC0) in warm hues, or **Disco** for playful
contexts. Image placeholders: ember-toned panels with a soft radial light.

## Icons
Phosphor Regular / Bold for small UI, or Hugeicons Stroke Rounded. Real brand marks for partners
(press kit SVGs only).

## Motion (intensity 3)
Hero entrance: headline lines rise through their masks (`--ease-unveil`, lines on the cascade
0 / 67ms), sub and actions cut on, the product frame leads its own group and settles from rotateX 18
to 10deg and opacity 0 to 1 over 1.1s (`--ease-arrive`). Hero effect: **tilt
toward the pointer** on the product frame (max 4deg, spring) or **glow that follows the pointer**
along the frame edge. Segmented control: sliding indicator 240ms. Lenis on (lerp 0.1).

## Components
Nav: floating pill, centred, 46 to 50px tall, max-width 760px. Primary: white on dark, dark on
white. Code chip: mono 13px, copy button that swaps to a check for 1.5s.

## Don't
Purple, rainbow gradients, more than one glow, glowing text, glass on every panel below the hero.
