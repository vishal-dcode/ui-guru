# Anti-patterns: what makes a page look AI-made or templated

If a page shows three or more of these, it reads as generated. Fix the top ones first: hero
composition and typography carry most of the identity.

## Layout and structure
- Centred hero with a gradient blob, a pill badge above the headline, two buttons, and three icon
  cards right below.
- Every section shaped the same: eyebrow, heading, one-line sub, three equal cards.
- Eyebrow labels over every heading ("FEATURES", "HOW IT WORKS", "01 — Process"). Banned outright.
- A row of four big numbers with one-word labels under the hero (usually invented).
- Alternating left/right image-text rows for the whole page (zig-zag on every section).
- Logo cloud of fake or placeholder companies.
- Three testimonials in identical cards with five stars and circular stock photos.
- "Most popular" ribbon tilted on the middle pricing card; the middle card scaled up 110%.
- A footer with an enormous newsletter block and twelve columns of invented links.
- Everything centred, every paragraph centred.
- Sections with no visual: heading + text + whitespace.
- Bento grids where every tile has the same icon-title-text content.

## Typography
- Inter, Poppins, Montserrat, Roboto or the system stack as the brand face.
- Space Grotesk for "tech", Playfair Display for "elegant".
- 14px grey body text at 3:1 contrast.
- Tracked uppercase labels everywhere.
- Headings at one size step above body (no hierarchy), or every heading the same size.
- Gradient text in headlines.
- Too many weights (300, 400, 500, 600, 700, 800 on one page).
- Default line heights (1.5 on 72px headings), no negative tracking on large type.

## Colour and surface
- Cream, beige, ivory or pastel-paper page grounds, usually with a serif and terracotta (house rule 14).
- Purple-to-blue or pink-to-orange gradients as the brand.
- Indigo-500 / violet primary by default.
- Glassmorphism on every card; blur everywhere.
- Drop shadows on every card and section; shadows plus borders plus rings on the same element.
- Glowing borders, neon outlines, `box-shadow: 0 0 0 1px` rings instead of borders.
- Pure black on pure white for everything, or grey on grey with no accent.
- Five accent colours, each section its own colour.
- Dark mode made by inverting colours.

## Components and details
- Icons in coloured circles above every card; icons from mixed libraries; emoji as icons.
- react-icons, Font Awesome free, or the shadcn default icons with no thought.
- Buttons with gradients, glows, or all-caps labels; three different button styles on one page.
- Same radius (often 12 or 16px) on everything, with no concentric relationship.
- "Loading..." text or a big spinner instead of skeletons.
- Grey placeholder boxes with an X; lorem ipsum; "John Doe"; picsum photos.
- Inputs with placeholder-as-label; no focus states; outline removed.
- Hover effects that move neighbours or change layout.
- Tooltips on touch devices; hover-only content with no tap path.
- Boxed words for controls that have a universal icon ("Prev", "Next", "Close", "Refresh" around a
  month label or in a toolbar); or the reverse, mystery icons with no label or tooltip for actions
  that have no convention.
- A board with a column per status, or a calendar with posts in day cells, where nothing can be
  dragged and every move means opening the item and editing a field.
- A cookie wall covering half the page.

## Motion
- `transition: all 0.3s ease` on everything.
- The agent default: every element fades up 24px on one curve over 0.4 to 0.6s, 80ms apart, then
  nothing moves. One preset curve for every move; durations unrelated to distance.
- Blur-in / blur-fade on type, shimmer or gradient sweeps across text.
- Glow orbs drifting around the background on their own.
- Even staggers on everything (a lead followed by a widening cascade reads as cause and effect).
- Masked line rises on every heading; fade-out on every exit.
- Fade-up on every element as you scroll, including body text.
- Entrances from `scale(0)`; bounce on everything; long 600ms+ UI transitions.
- Ease-in on UI (slow start feels laggy).
- Parallax on everything; scroll hijacking that breaks keyboard scrolling.
- Multiple competing animations on one screen.
- No reduced-motion support.
- Smooth scroll on an app or dashboard.

## Copy
- Slop words (elevate, unlock, seamless, cutting-edge, empower, robust, powerful).
- Stock lines ("In today's fast-paced world", "Ready to transform your X?", "Join thousands of").
- Invented numbers and testimonials; stand-in names nobody chose (Acme Corp, John Doe, Alex Rivera).
- Every section ending with a quip; every heading a two-fragment "X. Y.".
- "Learn more" on every card.

## The fix order
1. Change the hero composition (hero.md) and pick a real visual.
2. Change the type (typography.md): a distinctive pairing, a bigger scale, tighter display tracking.
3. Cut colours to one accent and tinted neutrals (color.md).
4. Replace shadows and rings with hairlines; vary section shapes (layout.md).
5. Rewrite copy with facts (copy.md).
6. Strip motion to purposeful moments, add one pointer effect (motion.md, hero.md).
