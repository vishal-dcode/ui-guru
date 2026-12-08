# Trends (2026): how to build each one well

Read this when the user names a trend ("make it neo-brutalist", "retro-futuristic", "dopamine
colours", "liquid glass", "something like the 2026 trends"), or when a style file feels too familiar
for the brief and needs one current accent. A trend is not a style: it is a treatment layered on a
style file. The style file still sets type, spacing, radius and the icon library.

**Rules for using a trend**
1. One base style file, plus at most one trend accent per product. Two trends at once reads as a
   mood board, not a brand.
2. The trend applies to every page and screen of the product the same way (see "one system per
   product" in `screens.md`), never to the homepage only.
3. House rules still hold unless the row below names a specific, limited exception.
4. Usability does not bend: contrast 4.5:1, 44px targets, visible focus, reduced motion, readable
   body text, even in the loudest trend.

## The trends

### 3D and immersive
- **Is:** real depth: objects you can rotate, scenes that react to scroll and pointer.
- **Build:** one 3D object or scene per page (Three.js/R3F, Spline export, or CSS 3D for cards);
  pointer tilt under 8°; scroll scrubs the camera, never the text. Static poster image first, the
  3D loads after (lazy, `IntersectionObserver`), paused when off screen.
- **Base styles:** bold-kinetic, glass-depth, technical-line, cinematic-dark.
- **Don't:** 3D behind body text, scenes over 2MB on first load, hijacked scroll.

### Experimental navigation
- **Is:** navigation as a designed object: floating islands, radial or dock menus, full-screen
  overlays with large type, index lists that preview on hover.
- **Build:** keep one predictable path (a menu button with a real list) and make the experiment the
  presentation of it: a floating glass pill that expands into a mega panel (morph rules in
  `interaction-patterns.md`), an overlay menu with 48 to 96px links that cascade in, a hover
  preview image that follows the cursor on index lists.
- **Base styles:** any marketing style; never inside dense apps.
- **Don't:** hide the menu behind an unlabeled icon on desktop, remove the logo-home link, break
  keyboard order.

### Vibrant palettes ("dopamine")
- **Is:** saturated, joyful colour used in fields and blocks, not as decoration on grey.
- **Build:** 3 to 5 high-chroma colours in OKLCH (chroma 0.15 to 0.22) with matched lightness so
  none dominates; ink on colour for text (check 4.5:1 each); colour coded meaning (one colour per
  category or list) carried through every screen.
- **Base styles:** dopamine-play, playful-pop, sticker-bold, soft-expressive.
- **Don't:** neon text on white, colour as the only signal, a rainbow on one component.

### Bold kinetic typography
- **Is:** type as the main visual, moving with scroll and pointer.
- **Build:** a variable display face with a wide weight or width axis; animate the axis, letter
  spacing or line masks on scroll; one kinetic moment per page; text stays selectable and readable
  at rest.
- **Base styles:** bold-kinetic, editorial-warm, swiss-minimal (as a single moment).
- **Don't:** animate body text, split letters for screen readers (keep an `aria-label` on the
  whole word), loop motion on long reads.

### Dark mode as the main mode
- **Is:** products designed dark first, with depth from light instead of shadows.
- **Build:** ground near-black with a hue (not pure #000), three surface steps 3 to 5% apart in
  lightness, hairlines at 8 to 12% white, accent lighter and less saturated than in light mode,
  imagery that carries its own light (orbs, glows, lit products). Offer light mode with the same
  tokens remapped.
- **Base styles:** cinematic-dark, dark-precision, warm-glow, fintech-premium.
- **Don't:** pure white body text on black (use 90 to 94% lightness), grey text under 4.5:1.

### Motion and scrollytelling
- **Is:** the page tells a story as you scroll: pinned scenes, steps that change one visual.
- **Build:** a pinned visual with 3 to 5 steps of text beside it; each step changes one property of
  the visual (a highlight, a zoom, a layer). Scroll-driven animations in CSS where supported, GSAP
  ScrollTrigger otherwise; every step is reachable and readable without scrolling effects.
- **Base styles:** any marketing style, at the style's motion intensity.
- **Don't:** scroll-jacking, more than one pinned scene per page, text that only appears mid-motion.

### Gamified design
- **Is:** progress, streaks, levels and small rewards that make repeated use satisfying.
- **Build:** progress rings, streak rows, milestone moments and earned badges
  (`mobile-motion.md` section 5); rewards tied to the user's own goals.
- **Base styles:** dopamine-play, playful-pop, soft-expressive.
- **Don't:** fake urgency, loss-framing copy, rewards for nothing, leaderboards nobody asked for.

### Neumorphism (soft UI), used carefully
- **Is:** surfaces that look pressed or raised from the same material.
- **Build:** only for a few controls (a dial, a toggle, a player), with a real hairline or tonal
  change so the edge is visible to low-vision users; pair with flat cards elsewhere. The double
  soft shadow is an allowed exception to house rule 3 only on those controls.
- **Base styles:** soft-organic, soft-expressive, luxury-quiet (rarely).
- **Don't:** neumorphic text fields or buttons whose state is unreadable, whole pages in it.

### Retrofuturism
- **Is:** the future as imagined in the past: chrome, CRT glow, grid horizons, split-flap boards,
  space-age type.
- **Build:** a wide or extended display face (Unbounded, Syne, Space Grotesk at bold, or a paid
  extended grotesk), mono labels, a dark ground with one phosphor accent (amber or green), split-flap
  or rolling digits for numbers, a faint scanline or dither texture at 3 to 5% opacity, technical
  hairline illustrations.
- **Base styles:** technical-line, dark-precision, bold-kinetic.
- **Don't:** synthwave purple-pink gradients (house rule 5), heavy chromatic aberration on text.

### Maximalism and collage
- **Is:** more is more: layered photos, cut-outs, stickers, textures, overlapping type.
- **Build:** a strict grid underneath and a clear reading order on top; collage elements at 3 to 4
  depths drifting with pointer and scroll at different rates; paper, grain or halftone textures;
  hand-cut shapes via `clip-path`; body copy stays on a calm surface.
- **Base styles:** editorial-warm, sticker-bold, grain-atmosphere.
- **Don't:** collage over body text, more than one texture per surface, unlicensed cut-out images.

### Neo-brutalism and anti-design
- **Is:** raw, honest, loud: thick outlines, hard offset shadows, system-like type, clashing colour.
- **Build:** 2 to 3px ink borders and hard offset shadows (`4px 4px 0 var(--ink)`), collapsing on
  press; flat saturated fields; a grotesk or mono at heavy weights; visible grid lines. The thick
  border and hard shadow are allowed exceptions to house rules 2 and 3 for this trend only, applied
  to every component consistently (as in sticker-bold).
- **Base styles:** sticker-bold, playful-pop, swiss-minimal (for an anti-design take).
- **Don't:** broken layouts that break reading, illegible type, hidden navigation.

### Sustainable and accessible design
- **Is:** lighter pages and inclusive defaults as part of the look.
- **Build:** system or one variable font file, AVIF/WebP at real sizes, no autoplay video, dark mode
  offered, generous contrast, larger default text (17 to 18px), motion only where it explains.
- **Base styles:** any; strongest with swiss-minimal, soft-organic, editorial-warm.
- **Don't:** claim carbon figures you have not measured.

### Liquid glass (OS-style translucency)
- **Is:** translucent, refractive layers for floating controls: tab bars, toolbars, sheets.
- **Build:** glass only on floating layers over rich content: `backdrop-filter: blur(16 to 24px)
  saturate(1.4)`, a ground tint at 50 to 70%, a fixed light rim (a 1px inner highlight brighter at
  the top-left, not a rotating border), content behind that moves so the glass reads. Solid
  fallback when `backdrop-filter` is missing or `prefers-reduced-transparency` is set.
- **Base styles:** glass-depth, cinematic-dark, dopamine-play (tab bar only).
- **Don't:** glass on resting cards, text on glass over busy imagery without a tint, glass in tables.

## AI product patterns (2026)

- **Agentic interfaces:** the product shows its plan and its steps, lets people approve, edit or
  stop them, and keeps a log. Build with the agent states in `interaction-patterns.md` section 10.
- **Voice:** a mic as a first-class input next to the text field, a real-level waveform, a
  streaming transcript and an obvious stop.
- **Progressive conversations:** forms that become a few questions asked one at a time, each answer
  shaping the next; always a way to see and edit all answers at once.
- **Generative UI:** answers rendered as components (a table, a chart, a card with actions) instead
  of only text; the components use the same design system as the rest of the product.

## Taste variants: one brief, four products

The same brief (say, a task manager) can be built in clearly different tastes by changing the base
style, the temperament (`interaction-patterns.md` section 0) and one trend accent. Offer this when
the user wants options.

| Variant | Base style | Temperament | Trend accent | Signature |
|---|---|---|---|---|
| Calm pro | swiss-minimal | crisp | sustainable | dense lists, hairlines, one citrus accent |
| Night studio | cinematic-dark | fluid | liquid glass | dark atmospheric ground, glass composer, serif italic titles |
| Daily joy | dopamine-play | playful | gamified | colour per list, springy checks, streaks |
| Paper desk | editorial-warm | quiet | collage | serif headings, paper grain on white, photos of the work |

Build only the variant chosen; when asked for options, build each as its own small set of screens
sharing nothing but the content.
