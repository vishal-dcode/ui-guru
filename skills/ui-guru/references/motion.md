# Motion

Motion explains what happened, where something came from, and what responds to the hand. If an
animation does none of these, delete it.

## 1. The purpose gate (ask before every animation)

1. **How often is it seen?** Something used constantly (typing, keyboard shortcuts, a command menu,
   moving through a list) gets no animation at all. Something seen many times a session (menus,
   tabs, toasts) gets a short, quiet move under 200ms. Rare moments (dialogs, route changes,
   onboarding) can carry more. A one-time moment (the hero, a success state) can be expressive.
2. **What does it tell the person?** Where a thing came from (a popover opening out of its
   trigger), what changed (a switch sliding), how two things relate (an item flying to the cart),
   that an input landed (press feedback), where to look (one new thing), or plain delight, kept to
   places people linger: the hero, empty states, success.
3. **Does anyone have to wait for it?** Input is never blocked by an animation. Interactive state
   stays interruptible: CSS transitions or springs, not keyframes.

## 2. Tokens (in assets/motion.css; JS helpers in assets/motion.js)

```css
/* interface curves */
--ease-out: cubic-bezier(0.2, 0.85, 0.3, 1);      /* appear, respond: most UI */
--ease-in-out: cubic-bezier(0.6, 0, 0.3, 1);      /* travel between two points on screen */
--ease-sheet: cubic-bezier(0.28, 0.8, 0.12, 1);   /* drawers, bottom sheets */
--ease-gentle: cubic-bezier(0.3, 0.65, 0.35, 1);  /* calm styles, long fades */
--ease-linear: linear;                            /* loops only: marquee, spinner, progress */

--d-instant: 100ms;  /* press, toggle highlight */
--d-fast: 150ms;     /* hover, tooltip, small fades */
--d-base: 200ms;     /* menus, dropdowns, tabs */
--d-slow: 300ms;     /* dialogs, sheets, larger moves */
--d-slower: 500ms;   /* page-level, hero pieces */
--d-story: 800ms;    /* one-off reveals, number rolls */
```

The composition curves (`--ease-arrive`, `--ease-unveil` and the rest) are in section 3b.
UI motion stays under 300ms. Marketing reveals can go to 600 to 900ms; luxury styles to 1600ms for
slow fades only.

## 3. Easing rules

- **Appearing or responding:** `--ease-out`. The quick start makes it feel immediate; the long
  tail makes it feel soft.
- **Travelling across the screen** (a sliding indicator, a reordered card): `--ease-in-out`.
- **Leaving:** faster than the entrance (about 0.7×). A layer that closes where it stands (menu,
  popover, tooltip, dialog) fades with `--ease-out` and does not move. Something that leaves the
  screen for good (a dismissed toast, a swiped card, a panel pushed aside by the next) speeds up on
  its way out with `--ease-exit` and never settles.
- **No ease-in on anything that appears or answers input:** the slow start reads as lag.
- **No `linear`** outside loops (marquee, spinner, progress, shimmer).
- **Springs** for what the hand drags or throws, and for playful styles. Motion:
  `{ type: "spring", visualDuration: 0.35, bounce: 0.1 }` for UI, bounce 0.25 to 0.35 for playful.
  Professional styles stay between 0 and 0.15. Financial figures and errors never bounce.
- The CSS keywords `ease` and `ease-in-out` are too weak to carry a style; use the tokens.

## 3b. Composition motion (heroes, reveals, mockups)

Default agent motion is easy to spot: every block fades up 24px on one curve over half a second,
80ms apart, and then the page is still. Composition motion is authored instead. Each move gets a
curve that matches what it is, a time that matches how far it goes, and an order that reads as
cause and effect. The interface rules above still govern controls; this section governs everything
with more freedom (heroes, reveals, mockups, transitions, illustrations).

**Choose a register from the style, then the curves:**

| Register | Styles | Curves | Feel |
|---|---|---|---|
| Product / technical | swiss-minimal, dark-precision, technical-line, fintech-premium | `--ease-out`, `--ease-in-out`, `--ease-snap` for state flips | brief and exact; one device at most |
| Editorial | editorial-warm | `--ease-arrive`, `--ease-unveil`, `--ease-glide` | moves from a distance; one living detail |
| Cinematic / premium | luxury-quiet, glass-depth | `--ease-arrive`, `--ease-glide`, springs at bounce 0 | few moves, long and large |
| Launch / expressive | bold-kinetic, warm-glow | `--ease-snap`, `--ease-coil`, springs at bounce 0.15 to 0.25 | hard snaps against still holds |
| Playful | playful-pop, sticker-bold, soft-expressive | springs at bounce 0.25 to 0.4, `--ease-pop` in one or two places | bouncy, quick to answer |
| Ambient | grain-atmosphere, soft-organic | `--ease-breathe`, `--ease-gentle` | slow, overlapping, no hard stops |

A single expressive moment on a product page is fine. Mixing every register makes the page feel
like a showreel.

**The composition curves** (tokens in `motion.css`; the same numbers come from `ease("name")` in
`motion.js` for Motion, and `easeCSS("name")` for the Web Animations API):

| Token | Shape | Use it for |
|---|---|---|
| `--ease-arrive` | fast entry, long settle | things entering a composition |
| `--ease-glide` | slow start, firm stop | heavy panels, camera-like pans |
| `--ease-snap` | wait, jump, wait | toggles, state flips, slide changes |
| `--ease-unveil` | most of the travel early | masked lines of type, image wipes |
| `--ease-exit` | speeds up, never settles | things leaving the screen |
| `--ease-coil` | dips back first | a jump that needs a wind-up |
| `--ease-breathe` | soft at both ends | ambient loops |
| `--ease-pop` | overshoots and returns | playful accents only |

**Rules:**
- **Match the curve to the move.** One preset on every element is the giveaway; two neighbouring
  moves of different kinds should look different.
- **Separate curves on x and y** bend a path into an arc, like something tossed into place. For
  objects entering a composition, not for controls.
- **Time comes from distance.** `timeFor(px, mass)` in `motion.js` returns
  (140ms + 70ms·log2(1 + px/24))·mass: 16px → 192ms, 100px → 306ms, 400px → 430ms. Mass 0.8 for
  light pieces (chips, icons), 1 normal, 1.3 heavy (panels, full images). Small interface moves
  fall inside the UI budget without trying; a big panel earns its extra time. Exits use
  `exitTimeFor()`, about 0.7× of the entrance.
- **A lead, then a cascade.** One element starts; the rest follow with gaps that widen 1.3× each
  step: 0, 60, 140, 240, 370, 540ms (`data-cascade` in `motion.css`, `cascade(i)` in `motion.js`).
  An evenly spaced stagger looks mechanical. A one-frame ripple across many tiny items (a dot
  grid) is a separate effect and is fine.
- **Decide what a piece of text does before choosing its easing.** Most supporting text simply
  **cuts on** with its section (`.cut`, no movement). A title gets one treatment: lines rising from
  a mask (`.rise`), letter-spacing settling to its set value (`.track-in`, premium), typing for
  things people type (terminals, prompts, search), scrambling for machine output (IDs, hashes), or
  a rolling counter for numbers. Masked rises are the most overused of these; keep them for
  headings where the gesture means something.
- **Blur is for speed, not for arrival.** Don't fade type in through a blur by default.
- **Springs:** `spring({ duration, bounce })`. Bounce 0 has no overshoot and a long, calm tail;
  0.1 to 0.2 feels alive without a visible wobble; 0.25 to 0.4 shows a settle (landings, playful
  UI); above 0.5 is cartoon only. Duration 0.25 to 0.35s is snappy, 0.4 to 0.5 standard, 0.55 to
  0.75 weighty. For Motion, `motionSpring({ duration, bounce })` returns
  `{ type: "spring", visualDuration, bounce }`. For plain CSS, `springCSS({ duration, bounce })`
  returns `{ easing: "linear(...)", duration }`: set `--ease-spring` to a cubic-bezier first, then
  override it inside `@supports (transition-timing-function: linear(0, 1))`. Declaring the
  property twice is not a fallback, because custom properties are not validated. A spring travels
  past 1, so use it on transforms only, never on opacity.
- **Spend devices; don't stack them.** The toolbox: an arc, a wind-up (`--ease-coil`), follow-through
  (children trail their parent and settle last), a spring landing, a masked reveal, a purposeful
  exit, typing, parallax, and linked motion (one scroll drives a count and a bar together). Pick
  about one signature device per page; the rest of the craft should go unnoticed.
- **Stillness is allowed.** A web page is read, so still moments are good. Give each screen at most
  one living detail, in the hero or a mockup (a slow drift, a cursor clicking, a chart point
  ticking over), paused off screen and under reduced motion.
- **Overshoot has to earn its place.** Editorial and product pages settle without it: decelerating
  curves and springs at bounce 0.

## 4. Physical rules

- Animate only `transform`, `opacity`, `clip-path`, `filter` (and `background-color`/`color`/
  `border-color` for hovers). Never animate width, height, top, left, margin, padding, box-shadow on
  large areas. Height for accordions: grid-rows trick or `interpolate-size`.
- Never `transition: all`. List the properties.
- **Never `scale(0)`** for entrances: start at 0.9 to 0.97 with opacity 0. Things do not grow from nothing.
- Press feedback: `scale(0.97)` on `:active`, 100 to 160ms ease-out.
- **Origin-aware:** popovers, menus and tooltips scale from the side of their trigger
  (`transform-origin` from the library variable or computed).
- Entrances move a little: 4 to 12px translate for UI, 16 to 32px for marketing reveals. Never 100px.
- Blur in (filter: blur(4px) → 0) helps fast reveals feel smooth; keep it under 8px and short.
- Use `will-change: transform` only during the animation on heavy elements; remove it after.
- Do not animate on page load what the user must read first (headline text should be readable at
  once; a reveal under 600ms total is fine).

## 5. Choreography

- One entrance per container: the container reveals and its children stagger, or the children
  stagger and the container stays still. Not both.
- Followers come in on the cascade (0, 60, 140, 240, 370, 540ms, section 3b), not on an even
  80ms beat. For small UI lists (menu items, toasts) tighten it with `cascade(i, { first: 0.03 })`.
  Past the sixth item, the rest arrive together.
- Order follows reading order (top-left first) or importance (headline, then sub, then CTA, then visual).
- One moving thing per screen at a time draws the eye. A looping effect (marquee, pulse) counts as
  the moving thing.
- Hover effects on lists: only the hovered item changes; neighbours never shift.

## 6. Recipes

**Hover (pointer only)**
```css
@media (hover: hover) and (pointer: fine) {
  .btn:hover { background: var(--accent-hover); }
}
.btn { transition: background-color var(--d-fast) var(--ease-out), transform var(--d-instant) var(--ease-out); }
.btn:active { transform: scale(0.97); }
```

**Dropdown / popover / select**: enter 150 to 200ms ease-out from opacity 0, scale 0.97, translateY(-4px),
origin at the trigger; exit 120ms opacity only.

**Tooltip**: delay 400 to 600ms; enter 125 to 150ms; subsequent tooltips within 300ms show instantly
with no animation.

**Dialog**: overlay fade 200ms; panel opacity + scale(0.96 → 1) 200 to 250ms ease-out; exit 150ms.

**Drawer**: translateY(100% → 0) 400 to 500ms `--ease-sheet`; drag follows the finger 1:1, release
uses velocity to decide close.

**Tabs indicator**: one element, translateX + width (or scaleX with a fixed width), 200 to 250ms
ease-in-out. Panels cross-fade 150ms.

**Toast**: translateY(100%) → 0 + opacity, 300 to 400ms ease-out; stack items scale 0.95 and move up 8px.

**Accordion**: grid-template-rows 0fr → 1fr 250ms ease-out; content opacity 0 → 1 with 50ms delay.

**Switch**: thumb translateX 150 to 200ms ease-in-out; track colour 150ms.

**Checkbox**: check stroke draws in 150ms ease-out (stroke-dashoffset).

**Number roll**: NumberFlow (React/Vue/Svelte/vanilla web component) or digit columns with
translateY, 600 to 900ms ease-out, `tabular-nums`. Use for counters, prices toggling, stats on view.

**Text reveal (headline)**: first choose the treatment (section 3b): cut, line mask, tracking
settle, type-on or scramble. For a line mask: split into lines (SplitText from GSAP, free, or manual
spans); each line in a `overflow: clip` wrapper; translateY(100% → 0) 700 to 900ms `--ease-unveil`,
lines on the cascade. Tracking settle: `.track-in` (letter-spacing from +0.25em to set, 1.1s
`--ease-arrive`).
Words or characters only in bold styles. Keep the text in the DOM unsplit for screen readers
(`aria-label` on the parent, `aria-hidden` on the split spans).

**Image reveal** (`.clip-reveal`): a bottom-anchored mask grows from `100% 0%` to `100% 100%` over
900ms ease-out while the image scales 1.08 → 1 inside. Editorial and luxury styles. Never hide a
scroll-revealed element with a full `clip-path: inset(100% ...)`: Chrome's IntersectionObserver
counts the element's own clip, so it never intersects and never reveals. A mask, opacity or a
transform is safe; on a clip-path, start from a visible sliver or put it on a child.

**Scroll reveal**: fade + translateY(16 to 24px) 600 to 800ms ease-out, once, when 15 to 20% visible
(IntersectionObserver or Motion `whileInView` with `viewport={{ once: true, amount: 0.2 }}`).
Only for section-level blocks or images, not every paragraph. Never hide content if JS fails.
Plain HTML: `assets/reveal.js` + the `.reveal`, `.rise`, `.clip-reveal`, `.draw-in` classes in
`motion.css`; put `<script>document.documentElement.classList.add("js")</script>` in `<head>` so
the hidden state applies before first paint and only when JS runs.

**Scroll-linked**: CSS scroll-driven animations (`animation-timeline: view()` / `scroll()`) for
progress bars, parallax and sticky reveals where supported, with a static fallback; GSAP
ScrollTrigger for complex pinned stories (sync with Lenis, see smooth-scroll.md). Pin sparingly:
one pinned story per page at most.

**Marquee / ticker**: duplicate the content once, translateX(0 → -50%) linear 30 to 60s infinite;
pause on hover and when off screen; edge fade with mask-image; `prefers-reduced-motion` stops it.

**Shimmer skeleton**: background-position sweep 1.4 to 1.8s linear infinite, or opacity pulse
0.6 ↔ 1 at 1.6s ease-in-out (see placeholders.md). Reduced motion: static.

**Page / route transitions**: View Transitions API (`document.startViewTransition`, or the
cross-document `@view-transition { navigation: auto; }`; in Next.js the experimental
`viewTransition` flag or `next-view-transitions`). Cross-fade 200 to 250ms; shared elements
(`view-transition-name`) morph from list to detail. Never slide whole pages sideways on the web.

**Layout animation**: Motion `layout` / `layoutId` for reordering, filtering grids and shared
elements; 250 to 350ms spring bounce 0 to 0.1.

**Loading → content**: skeleton cross-fades to content 150 to 200ms; no stagger on data that loads
together.

**Success moment**: check icon draws in 300ms + a small scale 0.9 → 1 on the container. Confetti
only for real milestones in playful styles, once.

## 7. Libraries

| Need | Library | Licence |
|---|---|---|
| React / Next.js UI motion, layout, gestures | Motion (`motion`, import from `motion/react`) | MIT |
| Vanilla / any stack, small | Motion (`motion` vanilla API: `animate`, `inView`, `scroll`) | MIT |
| Timelines, scroll stories, text splitting | GSAP + ScrollTrigger + SplitText (all free since 2025) | GSAP standard licence (free, incl. commercial; read its terms) |
| Number rolling | NumberFlow (`@number-flow/react`, `/vue`, `/svelte`, `number-flow`) | MIT |
| Drawer | Vaul | MIT |
| Toasts | Sonner | MIT |
| Smooth scroll | Lenis | MIT |
| 3D hero | three.js / React Three Fiber | MIT |
| Shaders | OGL (small) or three.js | MIT (OGL: Unlicense) |

Never install two animation libraries for the same job. CSS first; Motion for React state; GSAP
only for timeline-heavy or scroll-story pages.

## 8. Reduced motion (always)

```css
@media (prefers-reduced-motion: reduce) {
  :root, :root *, :root ::before, :root ::after {
    scroll-behavior: auto !important;
    transition-delay: 0s !important; transition-duration: 1ms !important;
    animation-delay: 0s !important; animation-duration: 1ms !important;
    animation-iteration-count: 1 !important;
  }
}
```
- Keep opacity fades (they help orientation), remove movement, parallax, marquees, auto-play video
  and pointer effects. In Motion use `useReducedMotion()` or `<MotionConfig reducedMotion="user">`.
- Lenis turns its own smoothing off under reduced motion (leave that default on).
- Auto-playing loops longer than 5s need a pause control (WCAG 2.2.2).

## 9. Intensity scale (the style file sets it)

| Level | What is allowed |
|---|---|
| 1 | hover colour changes, press scale, focus; no reveals; no pointer effect beyond a light spotlight |
| 2 | + soft section reveals (fade, small rise), one quiet hero effect, Lenis optional |
| 3 | + staggered hero entrance, tab/indicator glides, number rolls, one hero pointer effect |
| 4 | + text line reveals, image clip reveals, parallax, magnetic CTA, scroll-linked pieces |
| 5 | + 3D or shader hero, pinned scroll story, kinetic type, custom cursor; still one star per screen |
