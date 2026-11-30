# The hero

The hero carries the page's identity. In 3 seconds it must say what this is, for whom, and show it.
The best heroes on award-level sites share three things: a short, confident headline; a real
visual of the product or the idea; and **one quiet response to the pointer** in the background or
in the visual. Beautiful and minimal: one effect, done well.

## 1. The content (in this order of importance)

1. **Headline:** 4 to 10 words, says the outcome or what the thing is. Two-tone allowed (second half
   in ink-2) or one accent word in a serif italic ("Line drawings that *answer* the pointer.").
2. **Sub:** one or two sentences, 16 to 20px, ink-2, max 56ch. Concrete: what it does, for whom.
3. **Action:** one primary button (+ an optional secondary, or a copyable install command for dev
   tools: `$ npm i package` with a copy button).
4. **The visual:** product UI, a figure, a photo collage, type itself, or an object.
5. Optional proof directly under the action: one line ("Used by the teams at …" with real logos only).

No eyebrow above the headline (house rule 1). A small announcement pill linking to news is allowed
above the headline only if it is a real link to a real announcement, and never on every page.

## 2. Compositions (choose one, vary across projects)

| # | Composition | Seen on | Fits |
|---|---|---|---|
| A | **Centred statement + framed product in perspective:** headline and sub centred, a tab row switching example screens, the product in a browser/device frame tilted in 3D below, a warm field behind | tasteskill.dev | warm glow, AI products, dev tools |
| B | **Left headline + dimmed full product UI:** 2-line headline left at 48 to 64px, a one-line sub, then the full app UI wide and darkened, revealing on scroll | linear.app | dark precision, SaaS |
| C | **Compact centre + figure on a grid floor:** 34 to 48px headline, sub, install command + button, then an isometric line figure that reacts to the pointer | hairline | technical line, libraries |
| D | **Giant kinetic type + objects:** two lines of very large type offset left/right, 3D or illustrated objects tucked between letters that follow the pointer, a bracketed sub-line, one outlined button | gsap.com | bold kinetic, launches, agencies |
| E | **Headline left, sub right + showcase card:** headline 40 to 56px left, a short sub aligned right on the same baseline, then a wide rounded card with an animated background (shader) and floating code/UI windows | reactbits.dev | glass depth, dev tools, creative tools |
| F | **Editorial giant type + photo collage:** stacked display serif at 160 to 220px (compressed + italic mix), photographs overlapping the letters at different depths that drift with the pointer and scroll | Walton Foundation report | editorial warm, reports, culture, NGOs |
| G | **Index hero:** a plain page title, filter tabs, then the grid starts immediately (the content is the hero) | linear.app/customers, hairline/figures | catalogues, customers, blogs, docs |
| H | **Split:** text in 5 columns, visual in 7 (photo with arch crop, device, card objects) | many | soft organic, fintech, local business |
| I | **Full-bleed media:** a video or photograph full width with the headline on an eased scrim, lower left | many | hospitality, fashion, luxury |
| J | **Single sentence:** just a large statement and a link, the visual comes in the next section | studios | luxury, portfolios |
| K | **Atmosphere + serif with an italic turn:** a full-bleed sky, landscape or dusk interior, a centred light serif headline with one italic word, a short sub, a pill button with a round arrow badge, a floating glass nav pill above, a small scroll cue below | 2026 hero libraries | cinematic-dark, luxury-quiet, editorial-warm |
| L | **Light source for AI:** a dark ground with a breathing orb or curtain of light behind a short headline and an inline prompt field (the product's own input as the CTA), example prompts as chips under it | AI products | cinematic-dark, warm-glow |
| M | **Social-proof first:** a small pill above the headline with three overlapping avatars and a real, sourced line ("Used by the design team at <client>"), then headline, sub, one action; only with real proof | SaaS, communities | swiss-minimal, playful-pop |
| N | **Product as hero, app-first:** the live app itself fills the first screen (an interactive demo, not a screenshot) with a one-line headline docked above it | tools, AI apps | dark-precision, cinematic-dark, soft-expressive |

Hero height: content-driven (not always 100vh). A full-screen hero only when the visual deserves it;
use `min-height: min(100svh, 960px)`. The next section should peek in at 768px wide and up when the
hero is short, so people know to scroll.

## 3. The pointer effect library

One effect per hero. Every effect: GPU-friendly (`transform`, `opacity`, canvas), pauses when the
hero is off screen, does nothing on touch (or plays a gentle idle version), and is static under
reduced motion. Files are in `<skill>/assets/hero-effects/` (vanilla JS, no dependencies, work in
any stack; in React call the `init` function in a `useEffect` and call the returned cleanup).

| Effect | File | What it does | Fits styles | Notes |
|---|---|---|---|---|
| **Spotlight grid** | `spotlight.js` | a soft radial light follows the pointer over a hairline grid or dot pattern; the pattern brightens only near the cursor | swiss, dark precision, technical | the most universal and quiet effect |
| **Dot field** | `dot-field.js` | canvas grid of dots; dots near the pointer grow and light up in the accent; optional idle ripple | technical line, dark precision, fintech | cap 6,000 dots; DPR max 2 |
| **Perspective tilt** | `tilt.js` | the product frame tilts toward the pointer (max 4 to 8deg) with a light sheen moving across | warm glow, glass, fintech, playful | spring back on leave |
| **Pointer parallax** | `parallax.js` | elements with `data-depth` drift with the pointer at different depths (collage photos, stickers, 3D objects, figure layers) | editorial, bold kinetic, sticker, technical (figure layers) | depth −1 to 1; max 24px drift |
| **Magnetic** | `magnetic.js` | the CTA (or icons) is pulled 4 to 10px toward the pointer when near | bold, playful, glass (motion 4 to 5) | hero CTA only |
| **Image trail** | `image-trail.js` | moving the pointer drops a trail of images that fade and scale out | editorial, portfolios, fashion | 6 to 10 images, preloaded, small |
| **Pointer glow** | `pointer-glow.js` | a large soft light (accent or white at 6 to 15%) eases after the pointer over a field or photo | grain atmosphere, warm glow, soft organic, luxury | lerp 0.08 for calm lag; a light that answers the hand, never an orb drifting on its own |
| **Shader waves** | `shader-waves.js` | WebGL flowing colour field (2 to 3 style colours) with grain; the pointer bends the flow | warm glow, grain, glass, react-bits-like showcases | 1 draw call; falls back to a CSS gradient |
| **Border beam** | `border-beam.css` | one short highlight travels along the hairline border of a single card or input | dark precision (once per page) | it is light on a hairline, never a glow ring |
| **Figure draw** | `motion.css` (`.draw-in`) + `parallax.js` | SVG line figure draws in on load, layers lift apart with the pointer | technical line | `vector-effect: non-scaling-stroke` |

Usage (plain HTML):
```html
<section class="hero" data-effect="spotlight">...</section>
<script type="module">
  import { initSpotlight } from "./hero-effects/spotlight.js";
  initSpotlight(document.querySelector(".hero"), { radius: 320 });
</script>
```
React:
```tsx
useEffect(() => initSpotlight(ref.current!, { radius: 320 }), []);
```

### Choosing the effect

- Match the style's motion intensity: 1 to 2 → spotlight or pointer glow; 3 → dot field, tilt,
  parallax, figure; 4 to 5 → shader, magnetic, image trail, 3D objects.
- The effect supports the visual; it never fights the headline for attention. Text stays still.
- Where it sits: background (spotlight, dot field, glow, shader) **or** the visual (tilt, parallax,
  figure, trail). Never both.
- On touch: spotlight/glow rest at a fixed position (e.g. top centre); parallax and tilt respond to
  nothing (or to scroll, very gently); trail and magnetic are off.

### 3D objects (bold styles)

For GSAP-like objects that follow the pointer: render objects as images (PNG/WebP with alpha,
pre-rendered from Blender or Spline) and move them with `parallax.js` plus a slight rotation; this is
far cheaper than real-time 3D. Real-time 3D (three.js / React Three Fiber) only when the object must
rotate freely; then lazy-load it after first paint, cap DPR at 1.5, pause when off screen, and show
the still image until it loads.

Only when the user asks for 3D: they supply the renders or a Spline/Blender scene. Never use 3D
emoji or icon packs as hero objects. Give each object a `data-depth` between -1 and 1
and a `data-rotate` of a few degrees, then `initParallax(hero, { max: 18 })` from
`assets/hero-effects/parallax.js`. Showcase compositions built this way (fanned card deck, floating icon chips,
cursor tags, photo flow, icon cloud): `showcase-patterns.md`.

## 4. Hero entrance (on load)

- Decide the treatment per element first (motion.md section 3b). The headline gets the one crafted
  entrance (a line mask rise on `--ease-unveil`, or a tracking settle for premium styles); the sub
  and actions usually just cut on with it; the visual is the lead of its own group and its parts
  (fragments, cards, figure layers) follow on the cascade (0, 60, 140, 240ms).
- Total under 1.2s. Text readable immediately (start from 0 opacity only if the whole thing is under
  600ms; otherwise start text visible and animate the visual only). No blur-in on type, except the
  **blur-dissolve** entrance allowed by fluid styles (cinematic-dark, glass-depth, warm-glow): the
  headline rises 24 to 40px while a blur of at most 8px clears, on a soft spring
  (`spring({duration: 0.7, bounce: 0})`), the nav drops in from -16px, the rest cascade at 90 to
  120ms steps; headline only, under 900ms, never on body text.
- Motion intensity 1 to 2: just a 400ms fade of the visual.
- No entrance on back/forward navigation or when the page is restored from cache.

## 5. Performance budget

- LCP element (headline or hero image) renders without waiting for JS. Preload the hero image
  (`fetchpriority="high"`), never lazy-load it.
- Hero JS under 15KB gzipped for effects (the files here are 1 to 4KB each). Shaders: one canvas,
  one program, resolution scaled to 0.5 to 0.75 of the CSS size on big screens.
- `requestAnimationFrame` only while the pointer moves or an easing is settling; stop when idle.
- IntersectionObserver stops the effect when the hero leaves the viewport.
- No layout reads inside the animation loop (cache `getBoundingClientRect` on resize/scroll).

## 6. Hero checklist

- [ ] Headline says what it is in under 10 words; no eyebrow above it.
- [ ] A real visual (product, figure, photograph, type) that shows the thing.
- [ ] One pointer effect, matched to the style, quiet, paused off screen, off on touch and reduced motion.
- [ ] One primary action; secondary is visibly lower in weight.
- [ ] At 390px: headline 36 to 48px, no overflow, visual still meaningful (crop or swap it).
- [ ] The next section peeks or the hero is clearly complete.
- [ ] LCP fast, no layout shift when fonts load.
