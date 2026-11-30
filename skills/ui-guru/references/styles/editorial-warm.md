# Editorial Warm

**Feel:** a beautifully set magazine on warm paper. A big serif sets the voice, photographs
overlap the type, italics carry emphasis, and the page reads slowly. Dials C4 Co2 D2 M3 O2.
**For:** culture, non-profits and reports, publishing, restaurants, hotels, studios, portfolios,
craft brands. **Not for:** dense dashboards, developer tools.

## Signature moves (pick one)
- A giant compressed or display serif headline with one line in italic, photographs collaged over
  and under the words (z-order alternates), the words still readable.
- An italic serif word inside a sans heading ("Line drawings that *answer* the pointer").
- Drop cap or a large opening paragraph (24 to 28px serif) under the hero.
- Photographs in an arc, fan or curved strip (perspective), captions omitted.

## Type
- **Families: one serif display + one sans for text and UI (or the serif for text too).**
- Free picks (display): **Instrument Serif** (Google), **Gambetta**, **Zodiak**, **Boska**,
  **Sentient**, **Erode**, **Rowan** (Fontshare), **Fraunces** (soft, warm), **Newsreader**,
  **Gloock**, **Bodoni Moda** (high contrast). Text sans: **Switzer**, **General Sans**,
  **Satoshi**, **Hanken Grotesk**, **Mona Sans**. Serif text: **Newsreader**, **Literata**,
  **Source Serif 4**.
- Paid upgrades: GT Super / GT Sectra (Grilli), Tiempos Headline + Text (Klim), Canela, Lyon
  Display (Commercial Type), PP Editorial New (Pangram), Ogg (Sharp Type).
- Display 72 to 160px on desktop (huge is the point): `clamp(3rem, 1rem + 8vw, 10rem)`, weight
  300 to 400, tracking -0.02em to -0.035em, line height 0.9 to 0.95. Italic for one line or word.
  Body 17 to 18px, line height 1.65, measure 60 to 68ch.

## Colour
```
--ground: oklch(0.975 0.008 85);  /* warm paper */   --ground-2: oklch(0.95 0.012 85);
--ink: oklch(0.2 0.012 60);       --ink-2: oklch(0.42 0.014 60);
--line: oklch(0.2 0.012 60 / 0.14);
--accent: oklch(0.55 0.13 40);    /* terracotta; or forest oklch(0.42 0.06 150), or ink only */
dark (evening): ground oklch(0.17 0.01 60), ink oklch(0.94 0.012 85)
```
Optional paper grain: SVG noise at 3 to 5% opacity over the ground (`assets/foundation.css`
`.grain`).

## Shape
Square photographs or radius 2 to 4. Buttons: text links with a drawn underline, or a pill outline
(1px ink). Rules (1px ink at 14%) separate sections and list rows. No cards, no shadows.

## Layout and hero
- Container 1320 to 1440px or full bleed; asymmetric columns (8/4, 5/7); generous top margins.
- Hero options: (a) giant headline across the full width with 3 to 6 photographs collaged
  (different sizes, overlapping letters, some behind, some in front); (b) a single full-bleed
  photograph with the headline set in the calm part; (c) centred classical title + a curved strip
  of photographs below.
- Sections: long-form story with pull quotes, numbered chapters (I, II, III or 01), photo essays,
  a menu or programme set like a printed list, an index of works.

## Imagery and placeholders
Real photographs lead. Without them: warm-toned placeholder frames (ground-2 + a subtle
duotone noise + the subject named for the client in a code comment), never AI people.
Avatars: DiceBear **Notionists** or **Lorelei** (CC0), in ink on paper.

## Icons
Few. Iconoir (stroke-width 1.25) or Phosphor Light; arrows drawn as a short line + head.

## Motion (intensity 3)
Elegant and slower: 400 to 900ms, `--ease-unveil` and `--ease-arrive` (motion.css).
Hero: lines rise from masks (800ms `--ease-unveil`, lines on the cascade), photographs settle from scale 1.06
to 1 over 1.2s. Hero effect: **pointer parallax on the collage photos** (2 to 3 depth layers, max
12px travel) or **image trail** on cursor move. Scroll: photographs reveal with `clip-path:
inset(100% 0 0 0)` → `inset(0)`, 900ms, once; text stays put. Lenis: **on** (lerp 0.08 to 0.1).

## Components
Nav: minimal, centred logo or logo left with 3 to 5 words; a full-screen menu on mobile with the
serif at 40px+. Buttons: underline links ("Read the report") with an arrow that moves 3px.
Footer: big serif sign-off line + small columns.

## Don't
Rounded cards with shadows, icon grids, sans-only headings, stock photos with fake smiles,
captions explaining photos, centring long text.
