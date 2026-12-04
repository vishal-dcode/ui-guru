# Components

Every component gets every state: default, hover (pointer only), focus-visible, active, disabled,
loading, error, empty, success where it applies. Sizes below are defaults; the style file wins.

In React projects, compose existing primitives before writing your own: shadcn/ui (on Base UI or
Radix), cmdk, Sonner, Vaul. Check `components.json`, then `npx shadcn@latest add <name>`.

## Contents
1. Header and navigation
2. Buttons and links
3. Inputs, textarea, labels
4. Select, combobox, menus
5. Checkbox, radio, switch, slider
6. Tabs and segmented controls
7. Cards and tiles
8. Dialogs, drawers, popovers, tooltips
9. Toasts and inline feedback
10. Tables and lists
11. Badges, tags, avatars
12. Pricing
13. FAQ and accordions
14. Forms
15. Search and the command menu
16. Pagination, breadcrumbs, steppers
17. Footer
18. Scrollbars, selection, cursor, focus

## 1. Header and navigation

- Height 56 to 72px (marketing), 48 to 56 (app). Logo 20 to 28px tall. Nav links 13 to 15px,
  weight 500, colour ink-2, hover ink; link hit area 32 to 36px tall with 10 to 12px padding.
- **Sticky behaviour:** `position: sticky; top: 0` (or fixed). Transparent at the top of the page;
  after 8 to 16px of scroll, gain `background: color-mix(in oklch, var(--ground) 80%, transparent)`,
  `backdrop-filter: blur(16px) saturate(1.4)` and a bottom hairline. Transition 200ms ease-out.
  Fallback without backdrop-filter: ground at 96%.
- **Hide on scroll down, show on scroll up** only for long reading pages; never on short pages.
- **Floating pill nav** (Warm Glow, Glass, Playful): detached 12 to 16px from the top, radius pill,
  max width 720 to 960px, hairline border, blur ground. Shadow allowed (it floats).
- **Active indicator** (pick one per site):
  - Text colour change only (most minimal).
  - Sliding pill behind the active/hovered link: one element that moves with `transform` and width
    (Motion `layoutId`, or measure with JS), 200ms `--ease-in-out`.
  - 1px underline that slides between links.
  - Dot under the active link.
  - Folder tab: the active tab joins the panel below (shared edge, no bottom border).
- Primary CTA at the right: the only filled button in the header. A secondary "Log in" is a text
  link or ghost button.
- **Mega menu / dropdown:** opens on hover with a 100ms intent delay and on click/Enter; the panel
  animates from its trigger (origin-aware), 180ms ease-out, opacity + translateY(-4px) +
  scale(0.98). Content: grouped links with one-line descriptions and an icon per link, or a
  feature preview image. Closes on Escape and outside click; keyboard arrow navigation.
- **Mobile menu:** at <= 768px replace nav with a menu button (44px, icon morphs from two lines to
  a cross). The panel is full screen or a sheet from the top, ground colour, links at 24 to 32px,
  stagger in 40ms each, body scroll locked (`overflow: hidden` on html, and `data-lenis-prevent` on
  the panel if Lenis runs), focus trapped, Escape closes. Kit: `<skill>/assets/mobile-menu.js`
  (`initMobileMenu(button)`) does all of this; style the panel per the style file.
- **Skip link:** first focusable element, "Skip to content", visible on focus.
- Announcement bar (optional, max one line, dismissible) sits above the header, never an eyebrow.

## 2. Buttons and links

| Size | Height | Padding x | Font | Radius |
|---|---|---|---|---|
| sm | 32 | 12 | 13 / 500 | r-sm |
| md (default) | 36 to 40 | 16 | 14 / 500 | r-md |
| lg (hero CTA) | 44 to 52 | 20 to 24 | 15 to 16 / 500 | r-md or pill |

Variants (one family per site): **primary** (accent or ink fill), **secondary** (ground-2 fill or
hairline border), **ghost** (no fill until hover), **link** (text with underline on hover),
**destructive** (negative colour, only for destructive actions).

- Hover: fill L ± 0.05 or ground-3 for ghost; 150ms ease-out. Gate with `(hover: hover) and
  (pointer: fine)`.
- Press: `transform: scale(0.97)` 100 to 160ms ease-out. Never scale below 0.95.
- Focus-visible: the focus ring, 2px offset.
- Disabled: 50% opacity on the label colour, not the whole button, plus `cursor: not-allowed`;
  prefer explaining why (tooltip) over disabling silently.
- Loading (`.ld-ring` in loaders.css): keep width fixed (the spinner takes the leading icon's place), the label
  stays or changes to a present-tense verb ("Saving"), `aria-busy="true"`; no "Loading...".
- Icon-only buttons: see "Icon, icon + label, or words" below.
- Arrow in CTA: a 12 to 16px arrow that moves 2px right on hover (transform). One per page section,
  not on every button.
- Never: gradient fills, glowing shadows, two primary buttons side by side, all-caps labels in
  non-luxury styles, more than two buttons in a group.
- Two-button hero group: primary + secondary (ghost or text with arrow). Gap 8 to 12px.
- Links in text: underline offset 0.2em, thickness 1px, underline colour at 40% → 100% on hover.
- Magnetic buttons (pointer pulls the button 4 to 8px) only in styles with motion 4 or 5, hero only.

### Icon, icon + label, or words (decide for every button)

Text buttons for controls that have a universal icon make an app look unfinished ("Prev", "Next",
"Close", "More", "Refresh" written out in boxes). Words on everything is wrong; icons on everything
is also wrong. Decide per button:

**Icon only** when both hold:
1. The action has a **conventional icon** people read without a label: previous / next (carets or
   chevrons), close (×), more (three dots), add (+), search, filter, refresh or sync, edit,
   delete (in a row toolbar), copy, download, share, settings, play / pause, zoom, expand /
   collapse, drag handle (six dots), view modes (board, list, calendar, grid).
2. The **context names the subject**: the month label between the carets, the card the toolbar sits
   on, the dialog the × closes, the column the + adds to.

It is the right choice, not just allowed, for controls that repeat (every row and card), dense
toolbars, steppers around a label (month, week, page, zoom level), and collapsed sidebars.

**Icon + label** for actions that matter but have room: the page's own actions in its header
(a "Sync now" that runs a job: refresh icon + label, collapsing to icon only below
768px), view switchers with two to four views (board, list, calendar: icon + label on desktop,
icon only on narrow screens), the sidebar nav, the toolbar's one main action ("New post" with +).

**Words only**: the primary CTA, form submits ("Create account"), destructive confirmations
("Delete 3 posts"), steps in a flow ("Continue", "Next" in a wizard where it is the main action),
"Today" and other actions with no conventional icon, links in text. Never invent an icon metaphor
for an action that has none: write the word.

Worked example, an app header and a month calendar: "Prev / Next" become caret icon buttons
grouped with the month label (`‹ December 2026 ›`); "Today" stays a short word in the same group;
a "Sync now" job button becomes a refresh icon + label that spins while it runs; a three-way
"Board / List / Calendar" switch becomes a segmented control with an icon beside each label.

Rules for every icon button:

- **Name the action, not the picture**: `aria-label="Previous month"`, never "caret left" or
  "chevron". The SVG gets `aria-hidden="true"`; the button is a real `<button type="button">`.
- **Tooltip** on hover and keyboard focus after 400 to 600ms (instant when moving between
  neighbours), saying the same label plus its shortcut ("Previous month  ←"). Never the only place
  the meaning lives: on touch there is no tooltip, so the icon must be conventional.
- **Size**: square 32 (dense), 36 or 40 (default); on touch the hit area is at least 44px (extend
  it with a pseudo-element if the visual stays 32). Icon 16 to 20px from the page's one library,
  same weight as its other icons; `currentColor` in ink-2, ink on hover.
- **Group** related icon buttons (‹ › around a label, a toolbar) in one hairline group or
  segmented track with 2 to 4px between them; never a row of loose bordered squares.
- **States**: hover ground-3, press scale 0.95 to 0.97, focus ring, disabled at 40% icon opacity
  (and say why in the tooltip), busy (the refresh icon spins, `aria-busy="true"`), toggles with
  `aria-pressed` and the filled icon weight when on.
- **Keyboard**: give steppers their keys (← → for previous / next, T for today) and show them in the
  tooltip.

## 3. Inputs, textarea, labels

- Height 36 to 44 (match buttons in the same row), padding 10 to 12px, radius as buttons, 14 to 16px
  text (16px on mobile to stop iOS zoom).
- Border `1px solid var(--line-strong)` or a filled ground-2 with no border (pick one per site).
- Hover: border to ink at 30%. Focus: border to accent + focus ring; 120ms.
- Label above the field (13 to 14px, weight 500, ink), 6 to 8px gap. Never placeholder-as-label.
- Help text below (12 to 13px, ink-2); error text replaces it in negative colour with an icon and
  says how to fix it ("Enter an email like name@company.com").
- Validate on blur, not on every keystroke; re-validate on change after the first error.
- Prefix/suffix (currency, units, icons) inside the field with ink-3; clear button for search.
- Textarea: min 3 rows, `field-sizing: content` where supported (auto-grow), resize vertical only.
- Autofill: style `:-webkit-autofill` with `box-shadow: inset 0 0 0 100px var(--ground-2)` and
  `-webkit-text-fill-color: var(--ink)` (the one place an inset shadow is a fill, not a ring).
- Correct `type`, `inputmode`, `autocomplete` and `name` on every field.

## 4. Select, combobox, menus

- **Native select** for simple forms (best on mobile): style the closed control like an input,
  `appearance: none`, a chevron icon at the right (12 to 16px, ink-2, from the page's icon library),
  padding-right 36px. Where supported, enable the customizable select (`appearance: base-select`)
  so the popup takes the page's styles.
- **Custom select / listbox** (shadcn Select on Base UI or Radix) when you need icons, groups or
  descriptions: trigger like an input, popup aligned to the trigger, min width = trigger width.
  - Popup: ground (or ground-2 on dark), hairline border, radius r-md, padding 4 to 6px, shadow
    (it floats), max height 320px with scroll, `data-lenis-prevent`.
  - Items: 32 to 36px tall, radius r-sm (concentric: popup radius − padding), 8 to 10px padding,
    highlighted item ground-3, selected item with a check icon at the right.
  - Open: 150 to 200ms ease-out, opacity + scale(0.97 → 1) + translateY(-4px → 0), transform origin at
    the trigger side (`--radix-select-content-transform-origin` / Base UI `--transform-origin`).
    Close: 120ms, no movement, just fade.
  - Keyboard: arrows, Home/End, type-ahead, Enter/Space selects, Escape closes, focus returns to trigger.
- **Combobox** (searchable): input + listbox; filter as you type; show "No results for '<q>'" with
  a suggestion, not a blank list; highlight matched text in weight 600.
- **Dropdown menu / context menu:** same popup recipe; items with an icon (16px), label, optional
  shortcut at the right in mono ink-3; separators as hairlines with 4px margin; destructive item
  last in negative colour; submenus open on hover with a safe triangle.

## 5. Checkbox, radio, switch, slider

- Checkbox 16 to 18px, radius 4 to 5, border line-strong; checked: accent fill + check icon that
  draws in (stroke-dashoffset 150ms) or scales from 0.8. Indeterminate shows a dash.
- Radio 16 to 18px circle; checked: accent ring with a 6 to 8px inner dot.
- Whole label row is clickable; 44px hit area on touch.
- Switch 36x20 (or 44x24): track ground-3 → accent; thumb 16px white with a small shadow (it is a
  physical object), moves 16px in 150 to 200ms `--ease-in-out`; on press the thumb widens 2 to 4px.
  Use switches only for settings that apply at once; checkboxes for form choices.
- Slider: 4px track, accent fill, 16 to 20px thumb, value label in a tooltip while dragging,
  `tabular-nums`, keyboard arrows step, Page Up/Down large steps.

## 6. Tabs and segmented controls

- Tab row: labels 14px / 500, ink-2 → ink; a sliding indicator (underline or pill) moves between
  tabs with `transform` 200 to 250ms `--ease-in-out`. Panel content cross-fades 150ms (no slide
  unless it is a stepper).
- Segmented control: a ground-2 track with radius r-md and 2 to 3px padding, the active segment a
  ground pill with a light shadow (it is raised), radius concentric.
- Closable tabs (browser or editor tabs): the close button is **always visible** on the active tab
  and on hover for others, but its hit area is always present so the layout never jumps. Never show
  the close button only on hover where it would appear under the pointer as you move to the tab.
- Folder tabs: active tab shares its bottom edge with the panel (no line), inactive tabs sit 2px lower
  with a hairline; switching glides the active shape in 200ms.
- Keyboard: arrow keys move between tabs, Tab moves into the panel. `role="tablist"` etc. (or a
  library).

## 7. Cards and tiles

- Recipe: ground or ground-2, hairline border, radius r-lg, padding 20 to 32. No shadow at rest.
- Hover (when the card is a link): border to line-strong, or the visual inside moves 2 to 4px, or a
  ground shift. Not a lift with a big shadow. The whole card is the link (one `<a>` covering it with
  a pseudo-element), with a visible focus ring.
- Every card has a real visual: product UI crop, photo, illustration, chart, code, a big number, a
  DiceBear avatar for people. Never an icon in a coloured circle + title + two lines, three times.
- Bento tiles vary in size and content type; their text sits in a consistent corner.
- Media cards: image on top with concentric radius, 12 to 16px gap to text; title 16 to 18px / 500;
  meta in ink-2 13px.
- Stat inside a card: number 32 to 48px, `tabular-nums`, label below in ink-2 — only real numbers.
- Soft widget cards, bento dashboards and kit showcases (lifted cards, icon tiles, avatar stacks):
  `component-sheets.md`.

## 8. Dialogs, drawers, popovers, tooltips

- **Dialog:** width 400 to 560 (forms up to 640), radius r-xl, padding 24, hairline border + shadow
  (it floats), overlay ink at 40 to 60% (dark ground 70%), optional blur 4px. Enter: opacity +
  scale(0.96 → 1) 200 to 250ms ease-out from centre; exit 150ms. Focus moves to the first field or
  the title; Escape closes; focus returns to the trigger; body scroll locked; `data-lenis-prevent`.
  Title 18 to 20px, description ink-2, actions right-aligned (primary at the right) on desktop,
  stacked full-width on mobile.
- **Drawer / sheet (mobile):** Vaul, slides from the bottom with `--ease-sheet`
  (motion.css) over 400 to 500ms, drag to dismiss with velocity, grabber bar 36x4.
  Side sheets on desktop for detail panels, 360 to 480 wide.
- **Popover:** like a menu panel, origin-aware, 150 to 200ms.
- **Tooltip:** 12 to 13px, ink fill with ground text (or reverse on dark), radius 6, padding 4x8,
  delay 400 to 600ms on first hover, instant on subsequent hovers within 300ms (skip the delay
  and the animation). Enter 125 to 150ms fade + 2px slide. Never put essential info only in a tooltip;
  never tooltips on touch.

## 9. Toasts and inline feedback

- Sonner in React. Bottom-right desktop, bottom-centre mobile, max 3 stacked; enter from the edge
  with ease-out 300 to 400ms, swipe to dismiss. Content: an icon, one line, optional action ("Undo").
  Errors stay until dismissed; success auto-dismisses after 4 to 6s; pause on hover.
- Prefer inline feedback where the action happened (button changes to "Saved" with a check for 2s).
- Optimistic UI for quick actions, with undo.
- Form-level errors: a summary at the top linking to each field, plus inline messages.

## 10. Tables and lists

- Row height 40 to 48 (comfortable), 32 to 36 (dense). Header row 12 to 13px weight 500 ink-2,
  sticky with a bottom hairline. Horizontal hairlines between rows; no zebra stripes unless the
  table is very wide.
- Numbers right-aligned, `tabular-nums`; text left; dates in a consistent short format.
- Row hover ground-3; selected row tinted accent 8% with a checkbox column.
- Sort indicator next to the header label; filter chips above; column visibility menu.
- Empty: an Empty state (icon or small illustration, one-line explanation, one action).
- Loading: skeleton rows with the final column widths (never a spinner over the table).
- Mobile (390px): becomes a list of cards with the 3 most important fields, or scrolls horizontally with a
  sticky first column and an edge fade. The status and the key number must be visible without
  scrolling; a wrapper that hides over 25% of the table fails `layout_probe.py` unless it is marked
  `data-scroll-ok` on purpose. Comparison tables (pricing) keep the feature column sticky and snap
  to one plan column per swipe, or become one card per plan.
- Long lists (500+ rows): virtualize (react-virtuoso / TanStack Virtual).

## 11. Badges, tags, avatars

- Badge: 20 to 24px tall, 11 to 12px text weight 500, radius pill or r-sm, padding 0 8; tinted
  fill (status colour at 12 to 16%) + status-colour text at 4.5:1, or hairline outline. Sentence
  case. Badges label data, they never sit above headings.
- Tag/chip (removable): 28 to 32px, with an × button that has its own 24px hit area.
- Avatar: 24 / 32 / 40 / 56px circles (or squircles), 1px inner hairline on top of the image;
  fallback is a DiceBear avatar, then initials on a tinted ground. Avatar stacks overlap by 25 to
  30% with a 2px ground-coloured border between (this border is a cut, not a ring).

## 12. Pricing

- 2 to 4 plans side by side (1 column on mobile, the recommended plan first). The recommended
  plan is marked by a ground change or a border in accent plus a small "Recommended" badge inside
  the card (top right), never by a giant scale-up.
- Price: 40 to 56px `tabular-nums`, currency sign 0.5 to 0.6em and raised, period in ink-2 ("/ month").
- Monthly/yearly toggle (segmented control) with the saving stated plainly ("2 months free"); the
  price changes with a digit roll (NumberFlow) 400 to 600ms.
- Feature lists: 5 to 8 lines with check icons aligned to the first line (1lh rule); differences
  only; a full comparison table below for 10+ features.
- One CTA per plan; the recommended one primary, others secondary.
- Real prices only; if unknown, use a clear placeholder ("€—") and list it in the report.

## 13. FAQ and accordions

- Hairline-divided list; question 16 to 18px / 500 as the button, plus or chevron icon at the right
  that rotates 45/180deg 200ms. Answer expands with height animation (`interpolate-size:
  allow-keywords` + `height: auto` transition where supported, or grid-rows 0fr → 1fr) 250ms
  ease-out, content fades in 150ms after.
- `<details>`/`<summary>` is fine in plain HTML (style the marker away).
- Multiple open allowed for FAQs. 6 to 10 real questions, the last one leads to contact.

## 14. Forms

- One column. Labels above. Group related fields with a small heading and 32px space between groups.
- Mark optional fields "(optional)" instead of starring required ones (when most are required).
- Primary button at the end, left-aligned with the fields (or full width on mobile); its label is the
  result ("Create account", "Send message"), not "Submit".
- Show password toggle; caps lock hint; paste allowed everywhere.
- Multi-step: a stepper with step names, progress kept on back, review step before submit.
- Success: replace the form with a confirmation (check icon draws in, what happens next, a link).

## 15. Search and the command menu

- Search field in the header with a `⌘K` / `Ctrl K` hint (kbd element: mono 11px, hairline, radius 4).
  Show the right modifier for the platform.
- Command menu (cmdk): a dialog 560 to 640 wide at 20vh from top, input 48px tall without border,
  hairline under it, grouped results with icons and shortcuts, recent items first, empty state
  with suggestions. Opens in 150ms (opacity + scale 0.98). Arrow keys, Enter, Escape.
- Results highlight the matched text; loading shows skeleton rows after 150ms (not before, to avoid
  flicker).

## 16. Pagination, breadcrumbs, steppers

- Pagination: previous/next as caret icon buttons (`aria-label="Previous page"`, section 2) around
  the page numbers (ellipsis for long ranges), current page with a ground-2 fill; words ("Older
  posts", "Newer posts") only on reading pages where the label carries meaning; or "Load more" /
  infinite scroll with a skeleton row for feeds.
- Date steppers (calendars, reports, timelines): `‹ label ›` with caret icon buttons, a "Today"
  word in the same group, ← → and T as shortcuts.
- Breadcrumbs: 13px ink-2, separators "/" or a chevron icon in ink-3, the current page in ink and not
  a link; collapse the middle on mobile.
- Stepper: numbered circles 24px connected by a hairline; done = check, current = accent ring.

## 17. Footer

- Top: either a final CTA band (heading + one button, no eyebrow) or a large brand statement /
  wordmark (editorial and bold styles).
- Footer variants (one per product): **oversized wordmark** (the brand name set 18 to 24vw wide,
  bleeding off the bottom edge, links above it); **cinematic image** (a darkened full-bleed
  photograph with the final CTA and the link grid on an eased scrim); **newsletter + columns**
  (the signup on the left third, link columns right); **minimal line** (one row: wordmark,
  three links, copyright) for apps and portfolios.
- Link grid: 3 to 5 columns with headings (13px / 500 ink) and links (13 to 14px ink-2, 8 to 10px
  apart, hover ink). Columns: Product, Company, Resources, Legal (as the site needs; never invent pages).
- Newsletter (optional): an input + button inline, one sentence on what is sent and how often.
- Bottom row: logo or wordmark, © year + legal name, privacy, terms, cookie settings, a theme toggle,
  social links as icons from the page's library (or text links), language switch if needed.
- Hairline at the top or a ground change. Padding 64 to 96 top, 24 to 40 bottom. On mobile the
  columns become two-column or accordions.
- Back to top only on very long pages (Lenis `scrollTo(0)`).
- Status dot ("All systems normal") only if the product has a real status page.

## 18. Scrollbars, selection, cursor, focus

- Scrollbars: `scrollbar-width: thin; scrollbar-color: var(--line-strong) transparent;` on inner
  scroll areas; page scrollbar left native. `scrollbar-gutter: stable` on `html` to stop layout jumps
  when dialogs lock scroll.
- Hidden scrollbars only on horizontal rails that have visible edge fades and arrow buttons.
- Selection: `::selection { background: color-mix(in oklch, var(--accent) 24%, transparent); }`.
- Cursor: pointer on links and buttons only; `cursor: grab/grabbing` on draggable items
  (`interaction-patterns.md` section 12); custom
  cursors only in expressive styles (motion 4 to 5), never hiding the system cursor on text.
- Focus: see layout.md section 9. Test the whole page with the Tab key.
- `-webkit-tap-highlight-color: transparent` and give touch feedback with `:active` styles instead.
- `touch-action: manipulation` on buttons to remove the tap delay.
