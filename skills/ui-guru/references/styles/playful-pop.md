# Playful Pop

**Feel:** bright, bouncy, friendly. Big rounded type with chunky 3D objects or a character peeking
over a card, solid colour fields, everything a little squishy. Dials C4 Co5 D2 M4 O3.
**For:** consumer apps, habit and learning apps, education, kids, games, food delivery, community.
**Not for:** finance, legal, luxury, enterprise security.

## Signature moves (pick one)
- A heavy rounded display headline with small 3D objects (blocks, blobs) sitting between words.
- A mascot or character (simple shapes, two eyes) peeking over a card or the hero edge, eyes
  following the pointer.
- Wavy or scalloped section edges (SVG) between colour fields.
- Inline avatar faces inside a headline ("Make [faces] Your App Happen").

## Type
- **Families: one chunky display + one friendly text sans.**
- Free picks (display): **Bricolage Grotesque** (heavy, wide optical size), **Cabinet Grotesk**
  (Extrabold), **Chillax**, **Clash Grotesk**, **Pally**, **Chubbo**, **Fredoka**-style is too
  common: avoid. Text: **Satoshi**, **General Sans**, **Figtree**, **Nunito** (only here).
- Paid upgrades: GT Maru, Cooper BT, PP Mori, GT Walsheim.
- Display 64 to 120px, weight 700 to 800, tracking -0.04em, line height 0.95. Body 17 to 18px.

## Colour
Two or three saturated colours used as fields, one dark ink, one cream:
```
--cream: oklch(0.97 0.03 95); --ink: oklch(0.2 0.02 270);
--pop-1: oklch(0.88 0.18 100) /* sunny yellow */; --pop-2: oklch(0.68 0.2 25) /* tomato */;
--pop-3: oklch(0.75 0.15 155) /* mint */; --pop-4: oklch(0.64 0.19 265) /* violet, only if not the brand */
```
Text on colour fields must still pass 4.5:1: ink on every pop colour (5.2:1 or more); cream or white on none of them.

## Shape
Radius 20 / 28 / 999 (pills). Buttons 52 to 56px tall pills with a 2px ink border and a hard offset
shadow (`4px 4px 0 var(--ink)`) that collapses on press (this hard shadow is the style's one
allowed shadow, it is a graphic, not a soft drop shadow). Cards: solid colour, no border or a 2px
ink border.

## Layout and hero
Big headline, playful object, one main CTA; sections alternate colour fields; phone mockups of the
app at a slight angle (−6 to 6deg); a fan of app screens.

## Imagery and placeholders
3D-ish objects (CSS or SVG blobs, or the client's renders), characters made of simple shapes,
app screenshots in phones. Avatars: DiceBear **Glyphs** (CC BY: credit) by default; for a character feel **Thumbs**, **Big
Smile** (CC BY) or **Croodles** (CC BY). Prefer CC0 **Thumbs**, **Notionists**, **Open Peeps**.

## Icons
Phosphor Bold or Fill (rounded joins), or Hugeicons Stroke Rounded at bold stroke.

## Motion (intensity 4)
Springs with bounce 0.2 to 0.35 for objects and stickers, 0.1 for UI. Hover: buttons lift 2px and
the hard shadow grows; press squashes (scale 0.96). Hero effect: **objects float and follow the
pointer** (parallax 3 depths) or **eyes follow the cursor**. Confetti-like delight only on success
moments. Lenis on (lerp 0.12).

## Don't
Pastel everything (pick saturated), thin weights, grey text, corporate stock photos, bounce on
inputs and menus, emoji as icons.
