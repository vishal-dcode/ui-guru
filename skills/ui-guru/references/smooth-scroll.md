# Smooth scroll with Lenis

Lenis (darkroom.engineering, MIT licence) smooths wheel and trackpad scrolling while keeping native
scroll, so `position: sticky`, find-in-page, anchors and accessibility keep working.
Repo: github.com/darkroomengineering/lenis. Package: `lenis` (checked at v1.3.x).

## 1. When it is on, when it is off

| On | Off |
|---|---|
| marketing pages, portfolios, editorial, product launches, agencies, store landing pages | dashboards and apps, docs, long forms, data tables, chat UIs, admin, checkout |
| style motion intensity 2 to 5 | motion intensity 1, or the user asked for none |

- Touch devices keep native scrolling (default `syncTouch: false`). Never turn on touch smoothing.
- Reduced motion: Lenis honours `prefers-reduced-motion` by itself (smoothing off, `scrollTo` jumps).
  Leave that default on. Read `lenis.prefersReducedMotion` to adapt your own animations.

## 2. Settings that feel right

| Feel | Option |
|---|---|
| Default, crisp | `lerp: 0.1` (the default) |
| Editorial, calm | `lerp: 0.08` |
| Luxury, slow | `lerp: 0.06` |
| Snappy product | `lerp: 0.12` to `0.14` |

Recommended base options (from the Lenis README):
```js
new Lenis({
  autoRaf: true,              // runs its own loop (set false when GSAP drives it)
  anchors: { offset: -80 },   // smooth anchor links, clearing a sticky header
  allowNestedScroll: true,    // inner scroll areas scroll natively (or use data-lenis-prevent)
  autoToggle: true,           // stops when html gets overflow: hidden (modal scroll locks)
  stopInertiaOnNavigate: true,
  lerp: 0.1,
});
```
Keep `wheelMultiplier` at 1. Never enable `infinite`. If `allowNestedScroll` costs performance on a
heavy page, turn it off and mark scroll areas with `data-lenis-prevent`.

## 3. Required CSS

Import `lenis/dist/lenis.css` (or link `https://unpkg.com/lenis@1.3.29/dist/lenis.css`). It contains:
```css
html.lenis, html.lenis body { height: auto; }
.lenis:not(.lenis-autoToggle).lenis-stopped { overflow: clip; }
.lenis [data-lenis-prevent], .lenis [data-lenis-prevent-wheel], .lenis [data-lenis-prevent-touch],
.lenis [data-lenis-prevent-vertical], .lenis [data-lenis-prevent-horizontal] { overscroll-behavior: contain; }
.lenis.lenis-smooth iframe { pointer-events: none; }
.lenis.lenis-autoToggle { transition-property: overflow; transition-duration: 1ms; transition-behavior: allow-discrete; }
```
Remove `scroll-behavior: smooth` from `html` when Lenis runs (they fight). foundation.css only sets
it under `html:not(.lenis)`.

## 4. Setup by stack

**Plain HTML**: copy `<skill>/assets/smooth-scroll.js` next to the page.
```html
<link rel="stylesheet" href="https://unpkg.com/lenis@1.3.29/dist/lenis.css">
<script src="https://unpkg.com/lenis@1.3.29/dist/lenis.min.js" defer></script>
<script src="smooth-scroll.js" defer></script>
```
Pin the version you tested; for production prefer installing and bundling.

**Vanilla with a bundler**: `npm i lenis`
```js
import Lenis from "lenis";
import "lenis/dist/lenis.css";
export const lenis = new Lenis({ autoRaf: true, anchors: { offset: -80 }, allowNestedScroll: true, autoToggle: true });
```

**React / Next.js (App Router)**: `npm i lenis`
```tsx
// components/smooth-scroll.tsx
"use client";
import { ReactLenis } from "lenis/react";
import "lenis/dist/lenis.css";
export function SmoothScroll() {
  return <ReactLenis root options={{ lerp: 0.1, anchors: { offset: -80 }, allowNestedScroll: true, autoToggle: true }} />;
}
```
Render `<SmoothScroll />` once in the marketing layout (e.g. `app/(marketing)/layout.tsx`), not in
app routes. With `root`, the instance uses `<html>` scroll and `useLenis()` works anywhere.

**Vue / Nuxt**: `import { VueLenis, useLenis } from "lenis/vue"` and `<VueLenis root :options="opts" />`;
Nuxt: `modules: ["lenis/nuxt"]`. **Svelte / Astro**: create the vanilla instance in a client script
that runs once (Astro: a `<script>` in the layout; with view transitions keep one instance).

## 5. Anchors, modals, scroll areas

- Anchor links: `anchors: true` or `{ offset: -80 }`. Programmatic: `lenis.scrollTo("#pricing", { offset: -80 })`.
  Also set `scroll-margin-top` on targets for the no-JS case.
- Elements that scroll on their own (dialogs, menus, selects, code blocks, chat panes, maps,
  carousels) scroll natively with `allowNestedScroll: true`, or mark them `data-lenis-prevent`.
- Modal or mobile menu opens: `lenis.stop()`; closes: `lenis.start()` (or rely on `autoToggle` with
  an `overflow: hidden` lock on `html`).
- SPA route change: `lenis.scrollTo(0, { immediate: true })`; call `lenis.resize()` after content
  changes height without a resize (masonry images loading).

## 6. With GSAP ScrollTrigger

```js
import Lenis from "lenis";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);
const lenis = new Lenis();            // no autoRaf: GSAP drives it
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => lenis.raf(time * 1000));
gsap.ticker.lagSmoothing(0);
```
React: `<ReactLenis root options={{ autoRaf: false }} ref={lenisRef} />` and in an effect
`gsap.ticker.add(t => lenisRef.current?.lenis?.raf(t * 1000))` (remove it on cleanup).
Motion's `useScroll` needs no sync (it reads native scroll).

## 7. Checks

- Wheel feels smooth; keyboard (Space, Page Down, arrows) still scrolls; find-in-page works.
- Sticky header and sticky sections work; anchors land below the header.
- Modals and inner scroll areas scroll on their own; page does not move behind an open modal.
- Reduced motion on: scroll tracks the wheel 1:1.
- Mobile: native scroll, no lag.
- No `scroll-behavior: smooth` active on `html` while Lenis runs.
