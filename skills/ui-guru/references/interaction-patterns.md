# Interaction patterns (micro-interactions, app motion, agent states)

Read this when a screen has controls that change state in place: buttons that confirm, tabs, lists
that grow, toasts, number readouts, stacks of cards, AI replies in progress, theme switches, and
items people move by dragging (boards, calendars, ordered lists: section 12). Hero and
page-scroll motion live in `motion.md` and `hero.md`; mobile gestures in `mobile-motion.md`.
Ready-made CSS and JS for most patterns: `<skill>/assets/interactions.css` and
`<skill>/assets/interactions.js` (preview in the three app examples).

Every pattern below gives: the job it does, the taste variants (pick the one that matches the style
file's motion intensity), the numbers in kit tokens, the reduced-motion fallback and the access note.
Numbers refer to `motion.css` tokens and `motion.js` helpers: `--ease-*` curves, `timeFor(px)`,
`spring({ duration, bounce })`, `springCSS()` and `cascade(i)`.

## 0. Taste variants (the same pattern, four temperaments)

One component can feel very different depending on its springs, blur and scale. Pick one temperament
per product and use it for every pattern on every screen; never mix temperaments in one product.

| Temperament | Feels | Springs | Blur on swaps | Scale range | Fits styles |
|---|---|---|---|---|---|
| **Crisp** | precise, instrument-like | no bounce: `spring({duration: 0.3, bounce: 0})` or `--ease-out` 160 to 220ms | none | 0.98 to 1 | swiss-minimal, dark-precision, technical-line, fintech-premium |
| **Quiet** | calm, expensive, slow to settle | `--ease-gentle` 280 to 400ms, no overshoot | 2px at most | 0.99 to 1 | luxury-quiet, soft-organic, editorial-warm |
| **Fluid** | soft, liquid, modern app | `spring({duration: 0.4, bounce: 0.12})` | 2 to 4px | 0.9 to 1 | glass-depth, cinematic-dark, warm-glow, soft-expressive |
| **Playful** | elastic, rewarding, toy-like | `spring({duration: 0.5, bounce: 0.3})`; `--ease-pop` for small pops | 0 to 3px | 0.6 to 1.08 | playful-pop, dopamine-play, sticker-bold |

The temperament is part of the design system, like the radius family: write it in the Direction Card
under Motion ("intensity 3, fluid temperament").

## 1. Content swap inside one control (morph)

Job: one container whose label, icon or size changes (Copy → Copied, Follow → Following, a search
pill that opens into a field, a button that becomes a progress pill).

How it works: the container animates its size (width/height via a layout animation, or a
`grid-template-columns` change in CSS) while the old content leaves and the new content arrives
**inside** it. The size change and the content change are two clocks:

- The container moves on a spring or `--ease-in-out` sized by `timeFor(Δwidth)`.
- The outgoing content leaves fast (`exitTimeFor`, about 60% of the enter time) with opacity to 0,
  a slight scale down and, in fluid tastes, a blur up to 3px.
- The incoming content enters on the container's clock with the reverse: opacity 0 → 1, scale from
  0.5 (fluid/playful) or 0.96 (crisp/quiet) to 1, blur from 3px to 0.
- Both stay in the same place in flow while swapping (absolute-position the leaving one, or use
  Motion's `AnimatePresence mode="popLayout"`), so the container never measures both at once.

Variants: crisp (no blur, opacity plus 2px y-shift, 160ms), fluid (blur 3px, scale 0.5 → 1 spring),
playful (icon rotates in from -45° with bounce 0.3, label slides from below). A success morph keeps
its state 1.2 to 2s, then returns on the same choreography reversed.

Reduced motion: cross-fade only, 120ms, size snaps. Access: the button keeps one accessible name or
announces the new one through a polite live region ("Copied"); width changes never move the pointer
target away from the cursor (anchor the morph on the side the user clicked).

CSS: `.swap` + `data-state` in `interactions.css`; JS: `swapText(el, next)`.

## 2. Shared indicator (the pill that travels)

Job: show the selected item in tabs, segmented controls, nav and filter rows by moving one indicator
instead of fading one off and another on.

- One indicator element per group; it moves and resizes to the active item (FLIP: measure, set
  transform, animate to identity; or Motion `layoutId`).
- Clock: a firm spring for short hops (`spring({duration: 0.32, bounce: 0.1})`), sized by distance
  for long rows (`timeFor(px)` with `--ease-in-out`). The label colour change runs on a shorter
  clock (120ms) so the text is legible before the pill lands.
- Shapes per taste: filled pill behind the label (fluid, playful), a 2px underline that stretches
  then contracts (crisp: the leading edge moves first, the trailing edge 40ms later), a hairline box
  (technical), or a soft ground tint (quiet).
- Hover preview (pointer devices only): a second, fainter indicator follows hover; it never moves
  the selected one.

Reduced motion: the indicator jumps. Access: real `role="tablist"`/`radiogroup`, arrow keys move
selection, the indicator is decoration (`aria-hidden`).

CSS/JS: `.seg` + `.seg-pill`, `segmented(el)` in `interactions.js`.

## 3. Stacks (dialogs, cards, notifications)

Job: show that one layer sits on top of another, and keep the way back visible.

- **Dialog stack** (a second step opens over the first): the lower layer recedes (scale 0.94 to
  0.96, y −8 to −12px, dimmed 30 to 40%) while the new one rises from y +40 to +56px and scale 0.95.
  Going back reverses it. At most three visible layers; deeper ones collapse behind.
- **Notification stack**: toasts pile with each lower one scaled 0.05 smaller and peeking 8 to 12px;
  hovering or focusing the stack fans them out to full size with 8px gaps; new toasts enter from the
  stack's edge, the oldest leaves when a fourth arrives.
- **Card stack / deck** (onboarding, reviews, flashcards): the top card is interactive, the next two
  show as offsets (scale 0.96 and 0.92, y +10 and +20px). Dismissing sends the top card along the
  gesture's direction with rotation proportional to distance (max 12 to 18°), and the next card
  springs up to replace it.

Variants: quiet (no rotation, fade-and-recede), fluid (spring 0.42/0.1), playful (rotation, small
overshoot on the card that takes the top). Reduced motion: layers cross-fade with no scale.
Access: focus moves into the new top layer and returns to the trigger on close; Escape closes the
top layer only; dismissable cards have buttons ("Skip", "Keep") as well as the gesture.

## 4. Inline confirm and undo (instead of "Are you sure?")

Job: let people act fast and change their mind.

- **Hold or two-step confirm** for destructive actions in a row: the first press turns the button
  into "Confirm delete" (a morph, section 1) for 3s; a second press commits. A press-and-hold
  variant fills the button's ground left to right over 600 to 900ms and commits at the end
  (keyboard: hold Enter or Space, or a visible "Confirm" step for people who cannot hold).
- **Undo window**: commit visually at once, show an inline toast or row banner with "Undo" and a
  countdown. The countdown is a shrinking bar or digits that roll down one per second
  (each digit change: old digit slides up and fades, new digit slides in from below, 14ms stagger
  between digits that change together). Undo restores the row in place with the insert choreography
  (section 6).
- Never a modal for reversible actions.

Reduced motion: the bar shrinks in steps, digits swap without sliding. Access: the toast is a
`role="status"` region, "Undo" is reachable by keyboard and its window pauses while focused or
hovered (WCAG 2.2.1 timing).

## 5. Numbers that change (tickers, split-flap, counters)

Job: make a changing value readable and give the change a direction.

- **Rolling digits** (balances, counts, timers): each digit is a vertical strip; only digits that
  change move; the strip moves up for increase and down for decrease; digits further right start
  first with a 14 to 30ms stagger; widths are fixed by `font-variant-numeric: tabular-nums`.
- **Split-flap** (status boards, launches, retro tastes): the top half falls over on `--ease-exit`
  (it is leaving, so it may speed up; about 150ms), the bottom half lands on a slightly longer
  ease-out with a tiny overshoot (about 230ms). Use it only where the retro board is the idea.
- **Count up on reveal**: once, under 1.2s, `--ease-arrive`, from a sensible start (not from 0 for
  large numbers: start at 90% of the value).
- **Delta chips**: a "+12" chip pops beside the number (`--ease-pop`, 280ms), then fades after 2s.

Reduced motion: the value replaces in place. Access: the changing number sits in a polite live
region only if the change matters to the task (a cart total, not a decorative counter); digits are
real text, not images. Library for React: NumberFlow (MIT) does rolling digits well.

## 6. Lists and tables that grow and shrink

Job: show where a row came from and where it went, without the layout jumping.

- **Insert**: the row's height opens from 0 (`grid-template-rows: 0fr → 1fr` on a wrapper, or a
  measured height), while its content slides in from just under the row above it and fades in. The
  fade finishes before the movement does (fade on about 65% of the clock), so the text is readable
  while it is still settling. Clock: `timeFor(rowHeight)` with `--ease-out`, about 220 to 280ms.
- **Delete**: the content fades first (short clock), then the height closes on `--ease-in-out`. Rows
  below move up together; never one by one.
- **Reorder** (drag or sort): rows move with FLIP on `--ease-in-out`; the dragged row lifts (scale
  1.02, shadow because it is floating now) and the others make room on a soft spring. When to make
  something draggable, and the full anatomy: section 12.
- **New item highlight**: a ground tint that fades over 1.2 to 2s, never a flashing border.
- **Batch of rows arriving** (search results, an agent's output): cascade the first five
  (`cascade(i)`), the rest arrive together.

Reduced motion: rows appear and disappear in place with a short fade, height snaps.
CSS: `.grow-row` with `data-state="in|out"` and `insertRow()`/`removeRow()` in `interactions.js`.

## 7. Floating bars (scroll island, dock, contextual action bar)

Job: keep the next action close without a permanent toolbar.

- **Scroll island**: a compact pill (progress, section name, one action) appears after the first
  screen scrolls by; it expands on hover or tap into a wider panel (section links, share). Expand on
  a fluid spring (duration 0.6 to 0.7s, bounce 0.15 to 0.2), content swaps inside with the morph
  rules (section 1).
- **Dock**: icons in a row that grow toward the pointer (neighbours scale by distance: 1.0 → 1.35 at
  the pointer, falling off over about 2 icon widths), labels as tooltips above. Pointer-fine only;
  on touch it is a plain bar. Use it only where a dock is the product's idea (OS-like, creative tools).
- **Contextual bar**: appears when items are selected ("3 selected · Move · Delete"), rises from the
  bottom 12 to 16px with a fade; when the action set changes, labels swap with a 4px blur and a short
  horizontal slide in the direction of the change.

Reduced motion: bars fade in and out, no growth. Access: never hide a bar's only copy of a command;
the dock and the island are reachable by keyboard (Tab lands on them, Escape collapses).

## 8. Theme switch (light/dark)

Job: make the switch feel like a deliberate change, not a flicker.

- **Circular reveal**: capture the page with the View Transitions API, then grow a circle
  (`clip-path: circle()`) from the toggle's position to the farthest corner over 450 to 600ms on
  `--ease-in-out`. During the capture, pause every other transition so elements do not animate twice.
- **Quiet variant**: a 200ms cross-fade of the whole page (the View Transition default).
- Without View Transitions support, switch instantly.

Reduced motion: instant. Access: the toggle is a real button with `aria-pressed` or a menu with
Light / Dark / System; the choice persists and respects `prefers-color-scheme` on first visit.
JS: `themeReveal(button, applyFn)` in `interactions.js`.

## 9. Scroll edges inside panels (scroll fade)

Job: show that a panel (chat thread, sidebar, table body, sheet) has more content above or below.

- Fade the edge that has hidden content: a 24 to 40px mask (`mask-image` linear gradient) or a soft
  progressive blur under a sticky header. Show the top fade only once the panel has scrolled
  (ramp it in over the first 24px of scroll), the bottom fade only while more is below.
- Never fade text the user is reading at the bottom of a chat that is pinned to the bottom.

CSS/JS: `.scroll-fade` + `scrollFade(el)` (sets `--fade-top` and `--fade-bottom` from scroll
position). Reduced motion: unchanged (it is not motion).

## 10. AI and agent states

The interface for a product that thinks needs its own vocabulary of waiting. Rules first:

1. **Say what it is doing**, in a short present-tense line that changes as the work changes
   ("Reading 4 sources", "Comparing prices", "Writing the summary"), with an elapsed time after 3s.
2. **Show progress as structure, not a spinner**: a step list (agent log) whose rows arrive one by
   one, each with a state (queued, running, done, failed) and a way to open details.
3. **Stream text in chunks, not letters**: append words or phrases as they arrive; never fake a
   typewriter on text that is already complete. Keep the reading position stable (do not scroll if
   the user has scrolled up; show a "Jump to latest" chip instead).
4. **The wait indicator belongs to the reply**, sitting where the answer will appear, not in a
   global overlay.
5. **Stop is always available** while work runs; it replaces Send in the composer (a morph).

Thinking indicators (pick one per product, sized to the text line, monochrome or accent):

| Variant | What moves | Temperament |
|---|---|---|
| **Wave** | a 3x3 or 4x4 dot grid; a brightness wave crosses it diagonally every 1.2 to 1.6s | crisp, technical |
| **Orbit** | one bright dot circles a faint ring with a fading tail, 1.1 to 1.4s per lap | fluid, cinematic |
| **Spark** | three to five small four-point stars twinkle at staggered times | playful, warm |
| **Breathing orb** | a soft blurred disc scales 0.92 ↔ 1 and shifts hue slightly over 2.4 to 3.2s | quiet, consumer AI |
| **Dots** | three dots rise in turn (`.ld-thinking` in loaders.css) | any, the safe default |

**Status label shimmer**: a single-colour label with a moving light band, made with an animated
`mask-image` (the text stays one solid colour; the mask dims it except where the band passes),
2.4 to 3.4s per pass. This is not gradient text and stays within house rule 5. `.shimmer-label` in
`interactions.css`.

**Agent log rows**: each new row opens with the insert choreography (section 6) and its text
sharpens from a 4 to 6px blur and a 4px lift over about 400ms; the row height settles slightly before
the text is fully sharp, so the eye sees space being made, then words. A thin tree line on the left
draws down to the new row as it arrives. Finished rows dim to ink-2; the running row keeps its
indicator; a failed row shows the reason and a retry.

**Composer while working**: the composer's outline gets a slow travelling highlight (a short bright
segment moving around a rounded rectangle path, 2.4 to 3s per lap, fading in and out over 400ms
when work starts and stops), the Send button morphs into Stop, the input stays editable so people
can queue the next message. Under reduced motion the outline is static accent and the label says
"Working".

**Sources and tools**: show tool calls and sources as compact chips that expand inline (accordion
with the grid-rows technique), never as a wall of raw JSON. Favicons or monograms for sources;
counts in tabular figures.

**Voice**: a live waveform from real input level (bars at 40 to 60ms updates, eased), a big round
mic button that morphs into a stop square, a transcript that streams under it. Never fake a
waveform when the mic is off.

Access: the running status sits in `role="status"` (polite) and is announced at most every few
seconds; the log is a list; Stop is a real button with a keyboard shortcut (Escape).

## 11. Small confirmations

| Moment | Crisp | Fluid | Playful |
|---|---|---|---|
| Copy | icon cross-fades to a check, 1.4s | label morphs "Copy" → "Copied" with blur swap | check draws its stroke (`stroke-dashoffset`) then pops 1.08 |
| Toggle on | thumb slides on `--ease-out` 160ms | thumb stretches 30% wider mid-travel, then settles | thumb overshoots with bounce 0.3 |
| Like / save | fill appears | icon scales 0.85 → 1 spring | burst of 6 to 8 small particles, 400ms, once |
| Add to cart | count updates | item thumbnail flies to the cart icon (FLIP) | cart icon wiggles ±8° twice |
| Form saved | inline "Saved" text, fades after 2s | button morphs to a check pill | check plus a short confetti sprinkle only for real milestones |

Rules: celebrations scale with the size of the achievement (a saved setting gets a word, finishing
onboarding can get a sprinkle); never block the next action; every confirmation also exists as text.

## 11b. Cards that expand

Job: open the detail of a card without losing your place. The panel grows out of the pressed card and shrinks back
into it, so people see where it came from.

- Grow on `--ease-in-out`, 320 to 420ms; close on the same path, a little faster. Reveal by clipping, never by
  stretching the text.
- The card is a real button or link. The detail is a `<dialog>` (or a page with its own address when people will
  share it). Escape, a visible close button and Back all close it; focus returns to the card.
- Closing mid-way reverses from where it is.

Reduced motion: the dialog just opens. JS: `expandCard(card, dialog)`; across pages use View Transitions
(`view-transition-name`) or Motion `layoutId`.

## 11c. Icon morph

Job: one button, two meanings: play and pause, menu and close, plus and check, show and hide.

- Both icons sit in the same spot; one turns and fades out while the other turns in. Same size, same stroke weight.
- Only when the two are opposite states of one control. Different actions get different buttons.
- The accessible name says what pressing does now; `aria-pressed` or `aria-expanded` carries the state.

Reduced motion: plain swap. CSS: `.ico-swap` (no JS; follows `aria-pressed`, `aria-expanded` or `.is-on`).

## 11d. Buttons that grow

Job: keep a row quiet as icons, and show the words when someone is about to press.

- The label opens on hover and keyboard focus. On touch it is always shown, because there is no hover.
- The icon stays where it is; only the far side grows. The label is real text, so it is also the button's name.
- For secondary actions only, never the main action, and never where growing would push a neighbour under the pointer.
- A button that grows into a field or a progress bar is a morph (1).

Reduced motion: the label appears at once. CSS: `.btn-expand`.

## 11e. Slide in the direction you went

Job: make tabs, steps, dates and pages feel like places side by side.

- Forward: the new panel comes from the right and the old one leaves to the left. Back: the other way round.
- Short travel (16 to 32px) with a fade, 220 to 300ms; the old panel leaves faster. A full-width slide is for phones.
- Match the order people see: left to right for tabs, up and down for a vertical list, mirrored in right-to-left languages.
- A quick second press must not queue: jump to the newest panel.

Reduced motion: swap at once. JS: `showPanel(host, index)`, with `segmented(el, { onChange: (_, i) => showPanel(host, i) })`.

## 12. Drag and drop (boards, calendars, ordered lists)

Job: let people move a thing to where it belongs by moving it, instead of opening it and editing a
field. If a screen shows items laid out by a value the user changes, the layout is the editor.

**The drag test.** Make items draggable when **all** of these hold:

1. The item has a **status, date, order or group** that the user owns and changes often (a card's
   column, a post's publish day, a task's priority, a file's folder, an assignee, a time slot).
2. The screen **already lays items out by that value**: columns per status, cells per day, a list
   whose order is the priority, folders in a sidebar.
3. The move needs **no extra input** to be valid (or the drop can ask for it in a small popover).

Signals that the test passes: a board with one column per status and a count in each header; a
month or week grid with items in day cells; copy such as "edit status, date and notes"; a list
with a manual "position" or "priority" field; a sidebar of folders next to a list of files.

Not draggable: read-only data, a list whose order is computed (sorted by date, score or name: the
sort control is the editor), table rows sorted by a column, items the user does not own, and moves
with big side effects (publishing, sending, charging) unless the drop asks to confirm.

| Screen | Drag what | Drop onto | The drop changes |
|---|---|---|---|
| Kanban / pipeline board | cards | another column, or a position inside one | status (and order) |
| Month / week calendar | item chips or event blocks | another day cell or time slot | date (and time) |
| Week planner, schedule | blocks; drag the bottom edge to resize | a slot | start and duration |
| Priority list, playlist, nav editor, layers | rows by their handle | a position in the same list | order |
| Files, notes, mail | rows | a folder or label in the sidebar | group |
| Dashboard builder | widgets by their header | a grid position | layout |
| Upload area | files from the desktop | the drop zone | adds files |

**Anatomy (every part is required):**

- **Grab affordance.** On pointer-fine devices the whole card can be dragged after a 4 to 6px move,
  so a click still opens it; `cursor: grab` on hover, `grabbing` while held. A six-dot handle icon
  appears on hover and focus where the card also has its own clickable parts (rows with buttons,
  list editors). On touch, drag starts after a 250 to 400ms long press or straight away from a
  handle; a plain swipe keeps scrolling the page.
- **Lift.** The held item floats: shadow (it is a floating layer now, house rule 3), scale 1.02 to
  1.03, and in fluid or playful temperaments a 1 to 2° tilt. It follows the pointer 1:1, never on a
  curve.
- **Slot.** The place the item will land is held open at the item's exact size: a ground-2 shape
  with a dashed hairline in place of the card. Never a gap that collapses, never a thin line only.
- **Make room.** Neighbours slide aside with FLIP on `--ease-in-out`, 160 to 220ms, all together.
- **Target.** The column or day under the pointer tints its ground (accent at 5 to 8%) and its
  hairline goes to the accent; a target that refuses the item shows `cursor: no-drop` and no slot.
  Columns update their counts live. A day cell shows the new date in the slot or a small chip
  ("Fri 5 Dec") so the user knows what will change before letting go.
- **Edges.** Near the edge of a scrolling column, board or page (48 to 64px), it scrolls on its own,
  faster the closer the pointer is.
- **Drop.** The item glides from the pointer to the slot on `--ease-in-out` sized by `timeFor(px)`,
  then the shadow fades. Escape, or a drop outside any target, sends it back the same way.
- **After the drop.** Commit at once (optimistic), save in the background, show an undo toast with
  what changed ("Moved to Review · Undo", section 4). If saving fails, the item glides back and
  an inline error says why.
- **Empty targets** stay a usable size (an empty column is at least one card tall), and say "Drop
  here" only while a drag is on.

**Never without the other paths** (WCAG 2.2 SC 2.5.7, Dragging Movements, asks for a way to do
every drag with single clicks or taps):

- **Keyboard:** every item is focusable; Space or Enter picks it up; arrow keys move it (up and down
  inside a list or column, left and right across columns; in a calendar left and right move a day,
  up and down a week); Space or Enter drops; Escape cancels and restores. Focus stays on the item.
- **Menu:** the item's menu (the "More" button, or the detail view) has "Move to" with the columns,
  a date picker, or "Move up / Move down / Move to top". On phones this is often the main path.
- **Announcements:** a polite live region says what happens ("Picked up: Spring menu post. Review,
  position 1 of 3." … "Dropped in Done, position 2 of 2." … "Move cancelled.").

Temperaments: crisp (no tilt, scale 1.02, neighbours on `--ease-out` 160ms), quiet (no scale, a
softer shadow, 240ms), fluid (tilt 1°, spring for the drop), playful (tilt 2 to 3°, a small
overshoot when it lands). Reduced motion: no tilt or scale, neighbours and drops snap, the slot
and target tint still show.

Phone layouts: a month grid is too small to drag accurately at 390px; switch to an agenda or week
list there, keep long-press drag for reordering, and lean on the "Move to" menu.

Build it with:

| Stack | Library | Licence |
|---|---|---|
| React / Next.js | dnd kit (`@dnd-kit/core` + `@dnd-kit/sortable`; `DragOverlay` for the lifted copy, its keyboard sensor and announcements) | MIT |
| React, very large boards or files from the desktop | Pragmatic drag and drop (`@atlaskit/pragmatic-drag-and-drop`) | Apache 2.0 |
| Vue / Nuxt | `vue-draggable-plus` | MIT |
| Svelte | `svelte-dnd-action` | MIT |
| Static HTML or vanilla JS | the kit: `<skill>/assets/drag.js` + `drag.css` (preview `assets/drag.html`) | the skill's licence |

Use pointer events (all of the above do), not the HTML5 `draggable` API, for moving things inside
the page: its drag image cannot be styled, it has no keyboard path and it behaves differently on
touch. HTML5 drag events are right for one job only: files dropped from the desktop.

## 13. Choosing a pattern (quick table)

| You need to show… | Use |
|---|---|
| the same control in a new state | morph (1) |
| which option is selected | shared indicator (2) |
| something opened on top of something | stack (3) |
| the detail of a card | expanding card (11b) |
| one control with two opposite states | icon morph (11c) |
| a quiet row of secondary actions | button that grows (11d) |
| the next or previous tab, step or date | directional slide (11e) |
| a destructive action that can be undone | undo window (4) |
| a value changing | rolling digits (5) |
| items added, removed or sorted | grow and shrink rows (6) |
| actions for a selection or the current section | floating bar (7) |
| a theme change | circular reveal or cross-fade (8) |
| more content inside a panel | scroll fade (9) |
| an AI working | status line + log + composer state (10) |
| items laid out by a status, date or order the user changes | drag and drop with keyboard and menu paths (12) |

## 14. Checklist

- One temperament for the whole product, written in the Direction Card.
- Size changes and content changes on separate clocks; exits shorter than entrances.
- No pattern runs on every element: one moving thing per interaction.
- Every gesture or hover reveal has a keyboard and a visible button path.
- Every pattern has its reduced-motion fallback in the CSS, tested with the media feature emulated.
- Live regions announce state changes that matter, never every frame.
- Every board, calendar and manually ordered list passed the drag test (section 12): draggable
  where it passes, with lift, slot, target tint, edge scroll, undo, and a keyboard and a "Move to"
  menu path; not draggable where the order is computed.
