# Bold Kinetic

**Feel:** the type is the hero and it moves. Giant words on two offset lines, glossy 3D objects
that drift with the pointer, colour used like a stage light. Confident and fun. Dials C5 Co3 D2 M5 O3.
**For:** creative tools, animation and graphics libraries, agencies, events, music, sports, launches.
**Not for:** conservative B2B, healthcare, anything for elderly or low-bandwidth audiences.

## Signature moves (pick one)
- Two-line display headline, the second line indented to the right ("Animate / anything"), 160 to
  220px, with one or two glossy 3D shapes overlapping letters.
- Words that rearrange on scroll (SplitText per character, scrubbed).
- A marquee of huge outline + solid words alternating (only one marquee per page).
- Braces, brackets or arrows as graphic devices around the tagline.

## Type
- **Families: one display (often the only family) + optional mono.**
- Free picks: **Clash Display**, **Cabinet Grotesk**, **Satoshi Black**, **Supreme**, **Panchang**,
  **Unbounded**, **Syne** (extra bold), **Archivo** (variable width, Expanded), **Big Shoulders
  Display** (condensed), **Bricolage Grotesque**.
- Paid upgrades: PP Mori, PP Formula (condensed), ABC Monument Grotesk, GT Flexa, Druk (Commercial
  Type).
- Display `clamp(4rem, 1rem + 12vw, 14rem)`, weight 500 to 700, tracking -0.04em, line height 0.88.
  Body 16 to 18px, weight 400 to 500.

## Colour
Dark stage + white ink + one electric accent (or the reverse):
```
--ground: oklch(0.15 0.008 150); --ink: oklch(0.98 0.004 100) /* white */;
--accent: oklch(0.88 0.24 140) /* electric green */ or oklch(0.7 0.25 30) /* hot orange */;
3D objects: glossy gradients in 2 hues (orange + pink, violet + magenta) - the style's allowed
gradient, ONLY on the objects.
```

## Shape
Pill outline buttons (1.5px accent border, accent text) or solid accent; radius 0 elsewhere or 24
for media cards. No shadows except under 3D objects (soft, coloured).

## Layout and hero
Full-viewport hero, headline spanning the width; tagline bottom-left in a bracket device, CTA
bottom-right; announcement bar at the top in the accent colour. Sections: scroll scenes (pinned
with `position: sticky`), big numbered showcases, a showcase grid of videos that play on hover.

## Imagery and placeholders
3D objects (Spline or Three.js, or pre-rendered PNG/WebM with transparency), short looping videos,
kinetic type. Avatars: DiceBear **Disco** or **Shapes** (CC0).

## Icons
Phosphor Bold, or custom drawn brackets/arrows as SVG.

## Motion (intensity 5)
GSAP + ScrollTrigger + SplitText (all free since 2025) or Motion. Hero entrance (the page's one
signature moment): a character cascade 1 to 2 frames apart (17 to 33ms) through masks on
`--ease-unveil`, or a slam from scale 1.6 to 1 on `--ease-glide`; the objects are thrown in on
arcs (x and y on different curves) and settle on springs at bounce 0.2 to 0.3. No preset curves
(`power4.out`): choose each from `assets/motion.js`. Hero effect: **3D objects follow the
pointer** (rotation 10 to 25deg, position 20 to 40px, spring or lerp 0.08). Scroll: one pinned scene
per 3 sections at most; everything scrubbed reversibly. Lenis on (lerp 0.1), synced to
ScrollTrigger. Reduced motion: static composition, no scrubbing.

## Don't
Moving everything at once, more than one marquee, scroll-jacking that breaks the scrollbar, text
under 16px, objects covering the CTA, autoplay sound.
