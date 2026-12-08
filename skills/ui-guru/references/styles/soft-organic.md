# Soft Organic

**Feel:** calm, natural, human. Earth and botanical tones, a humanist sans or a soft serif,
gentle photography, rounded but not bubbly, slow breathing motion. Dials C2 Co2 D2 M2 O2.
**For:** wellness, therapy, clinics, beauty, skincare, sustainable goods, yoga, food brands.
**Not for:** developer tools, gaming, finance dashboards.

## Signature moves (pick one)
- Arched photo frames (top radius 50%) and pill-shaped image crops.
- A clean pale ground with a sage or clay colour band and one botanical line drawing.
- Large soft serif headline with generous line height and a calm sentence below.

## Type
- **Families: one soft serif or humanist sans + one text sans.**
- Free picks: **Fraunces** (soft, opsz + SOFT axes) or **Young Serif** or **Recia** / **Erode**
  (Fontshare) for display; **Figtree**, **Satoshi**, **General Sans**, **Albert Sans** for text.
- Paid upgrades: Canela Text, GT Alpina, Recoleta, Brother 1816.
- Display 48 to 72px, weight 400 to 500, tracking -0.02em, line height 1.05. Body 17px, 1.7.

## Colour
```
--ground: oklch(0.98 0.006 150) /* mist */; --ground-2: oklch(0.93 0.02 120) /* sage mist */;
--ink: oklch(0.27 0.02 140); --ink-2: oklch(0.47 0.02 140);
--accent: oklch(0.6 0.07 150) /* sage */ or oklch(0.62 0.1 45) /* clay */;
--line: oklch(0.27 0.02 140 / 0.14)
```

## Shape
Radius 16 / 24 / arches; buttons pill 48px. Hairlines or tonal grounds; no shadows except dialogs.

## Layout and hero
Split hero (text left, arched photo right) or centred calm statement with a wide photo below.
Sections: a 3-step "how it works" as a horizontal path with a hand-drawn connector (not 3 cards),
testimonial in large serif (real quotes only), booking widget.

## Imagery and placeholders
Natural light photography, texture close-ups, botanical line art. Placeholders: tonal frames with
a soft radial light + the subject noted. Avatars: DiceBear **Notionists** or **Lorelei** (CC0) in
sage/clay tones.

## Icons
Phosphor Light or Iconoir, rounded caps.

## Motion (intensity 2)
Slow and soft: 400 to 800ms on `--ease-gentle`, loops on `--ease-breathe`. Hero effect: **gentle breathing
of a shape** (scale 1 → 1.03, 6s loop) or **soft light following the pointer** across the photo.
Reveals: fade + 12px rise, 700ms, once, for images only. Lenis on (lerp 0.08).

## Don't
Clinical blue, harsh black, tiny type, stock photos of people meditating on cliffs, neon.
