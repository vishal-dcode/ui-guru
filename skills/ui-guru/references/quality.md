# Quality: accessibility, performance, responsive, robustness

## 1. Accessibility (WCAG 2.2 AA as the floor)

- **Semantics:** one `h1` per page; headings in order; landmarks (`header`, `nav`, `main`, `footer`);
  lists as lists; buttons for actions, links for navigation; `lang` on `html`.
- **Contrast:** text 4.5:1 (large 3:1); UI boundaries and meaningful icons 3:1; check hover, focus,
  disabled and placeholder states too (`scripts/contrast.py`).
- **Keyboard:** everything reachable with Tab in visual order; visible focus ring (never removed);
  Escape closes overlays; focus trapped in dialogs and returned on close; skip link first.
- **Targets:** 44×44px on touch (24×24 minimum on desktop per WCAG 2.5.8, with spacing).
- **Images:** meaningful `alt`; decorative images `alt=""`; text never baked into images.
- **Forms:** visible labels tied with `for`/`id`; errors linked with `aria-describedby` and announced;
  `autocomplete` set; don't rely on placeholder text.
- **Motion:** `prefers-reduced-motion` honoured; no flashing more than 3 times per second; loops over
  5s can be paused.
- **Dynamic content:** `aria-live="polite"` for toasts and async results; `aria-busy` while loading;
  `aria-expanded`, `aria-controls`, `aria-current="page"` on nav.
- **Zoom:** works at 200% zoom and at 320px wide without horizontal scroll (except data tables and
  carousels designed to scroll).
- **Colour alone** never carries meaning (status, errors, chart series need labels or patterns).
  Colour-blind safe pairs and chart rules: `color.md` section 10.

### Video and audio
- **Captions** for every video with speech: a `<track kind="captions" srclang="…" label="…">` with a
  WebVTT file, or burned-in captions on short social clips. Captions include who speaks and sounds
  that matter ("[door slams]").
- **Transcripts** for audio and podcasts, and for any video longer than a minute, as text on the page
  or one link away. A voice interface shows the transcript as it streams.
- **Audio description** or a text summary when the picture carries information the sound does not.
- **No sound on load.** Autoplay only muted (`autoplay muted playsinline`) and only for decoration;
  real players start paused with visible controls.
- **Pause, stop, hide:** anything that moves, plays or updates for more than 5 seconds has a visible
  pause control that works by keyboard (WCAG 2.2.2). Background video gets a pause button too.
- **No flashing** more than 3 times per second.

### Easy to understand (cognitive accessibility)
People with dyslexia, ADHD, memory loss, anxiety or a brain injury, people reading in a second
language, and anyone tired or in a hurry all need the same things.
- **Plain language:** short sentences, common words, one idea per paragraph, the action in the
  button label ("Delete project", not "Confirm"). Explain jargon the first time or avoid it.
- **One main task per screen.** Long processes are split into steps with a visible progress
  indicator ("Step 2 of 4") and the ability to go back without losing data.
- **Predictable:** navigation in the same place and order on every page, the same component looks
  and behaves the same everywhere, nothing changes context on focus or on its own (WCAG 3.2).
- **Forgiving:** clear error messages that say what happened and how to fix it, next to the field,
  input kept after an error, undo for destructive actions or a confirmation that names the thing,
  no time limits (or a way to extend them, WCAG 2.2.1).
- **Less to remember:** show options instead of asking to recall them, keep earlier answers visible,
  do not ask for the same information twice (WCAG 3.3.7), no puzzles or memory tests to sign in
  (WCAG 3.3.8: allow paste and password managers).
- **Readable layout:** body text 16px or more, line length 60 to 75 characters, left-aligned (not
  justified), generous line height (1.5 for body), headings that say what follows, icons with labels
  for anything important.
- **Calm:** no autoplaying carousels, no surprise pop-ups, motion that can be turned off, one
  primary action that is easy to find.

## 2. Performance budgets

| Metric | Target |
|---|---|
| LCP | < 2.0s on 4G mid-range phone |
| CLS | < 0.05 |
| INP | < 200ms |
| JS on a marketing page | < 120KB gzipped total (framework included where possible) |
| Fonts above the fold | ≤ 4 files, woff2, subset |
| Hero image | < 200KB AVIF/WebP, responsive `srcset`, `fetchpriority="high"` |

- No layout shift: width/height or aspect-ratio on media, metric-matched font fallbacks, reserved
  space for embeds and late content, skeletons that match the final geometry.
- Lazy-load below-the-fold images and iframes (`loading="lazy"`), defer non-critical JS, load 3D and
  shaders after first paint.
- Animations on compositor properties only; `content-visibility: auto` for long off-screen sections.
- Videos: `muted playsinline loop` for ambient video, a poster image, `preload="metadata"`, under
  3MB, and paused off screen.

## 3. Responsive

- Check 1440, 1280, 1024, 768, 390 and 320 wide. Also check 1920+ (does the layout float in the
  middle with sensible max widths?).
- Fluid type (`clamp`) and fluid spacing for sections; container queries for components.
- Navigation collapses at the width where links no longer fit, not at an arbitrary breakpoint.
- Tables become cards or scroll with a sticky first column; charts simplify (fewer ticks).
- Hover-only interactions have a tap equivalent; pointer effects off on touch.
- Safe areas on phones: `padding: env(safe-area-inset-*)` for fixed bars.
- Landscape phone: hero still fits; fixed elements don't cover content.

## 4. Robustness (the worst-case data catalog)

Test every component with:
- A very long name or title (40+ characters, unbroken words, German compounds) → truncates with … and a
  `title`, clamps, or wraps, never breaks the layout (`layout.md` §11: `min-width: 0` on flex children).
- Empty values and missing images → designed empty state or fallback avatar.
- 0, 1, and 1,000+ items (pluralization, pagination, virtualisation).
- Large numbers (1,234,567.89) and negative values with tabular figures.
- Right-to-left text if the audience needs it (use logical properties: `margin-inline`, `inset-inline`).
- Slow network (skeletons appear after 150 to 200ms, content cross-fades in).
- JavaScript failing (content still visible; reveals don't hide content).
- Fonts failing (fallback stack looks fine, same metrics).
- 200% zoom and large OS font settings.
- Dark mode and forced colours (`@media (forced-colors: active)`: borders stay visible, use
  `CanvasText`/`Canvas` system colours where needed).

## 5. Meta, sharing, polish

- `<title>` per page ("Page — Brand"), meta description (150 to 160 characters), canonical URL.
- Open Graph and Twitter card: 1200×630 image designed in the site's style (title + visual).
- Favicon: SVG favicon (supports dark mode with a media query inside), 180px apple-touch-icon,
  `theme-color` meta matching the ground (one for light, one for dark).
- `color-scheme` meta / CSS property.
- Print styles for articles and invoices (hide nav, show link URLs).
- 404 page designed; custom error pages for apps.
- Analytics and cookie consent only if the client asks; never block content behind consent.
- `robots` and `sitemap.xml` for multi-page sites.

## 6. Security and privacy basics in UI

- External links to user content: `rel="noopener noreferrer"`.
- No secrets in client code; no third-party scripts beyond those the client approves.
- Forms: honeypot or the client's chosen anti-spam; never collect more than the form needs.
- Embed third-party media with privacy-friendly modes (youtube-nocookie) or a click-to-load facade.
