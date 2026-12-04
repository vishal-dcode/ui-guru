# UX details that decide whether a screen feels finished

Short rules for the small decisions people notice without naming them. Read this at Step 6 for any
screen with a form, a multi-step flow, a list or a button that can be off. Each rule says what to do,
how to build it, and what the finish check looks for.

## Do and don't at a glance

The thirty before-and-after pairs this guide is built on. Detail and numbers are in the sections below.

| # | Don't | Do |
|---|---|---|
| 1 | Move the main button between steps | Pin it in one place at the same width (`position: sticky; bottom: 16px`) |
| 2 | Use a placeholder as the label | A visible label above the input |
| 3 | "Invalid input" | Say how to fix it ("Enter an email like name@example.com"), tied to the field with `aria-describedby` |
| 4 | Send the reader back to the top after a detail page | Save `scrollY` on `pagehide`, restore on `pageshow` |
| 5 | Leave a long flow without a map | "Step 2 of 3" and a `<progress>` |
| 6 | Mark the chosen option with colour only | A border or fill plus a check (`aria-checked`) |
| 7 | Put Delete next to Save | Delete on the far side, quiet, red only on confirm |
| 8 | "No results." | Say what was searched and offer a next step |
| 9 | A grey button with no reason | Point it at the reason with `aria-describedby`, or leave it enabled and explain on press |
| 10 | Text lines of 100+ characters | `max-width: 65ch`, `line-height: 1.6` |
| 11 | Swap the label to "Saved" with no signal | Draw the check and give one short pulse |
| 12 | Open a detail as an unrelated panel | Grow the same element (shared layout) |
| 13 | Hard-swap an icon | Cross-fade with a little scale and blur |
| 14 | Stop dead at a scroll or drag limit | Rubber-band past it, then spring back |
| 15 | Fade everything in | Reveal with a mask or clip |
| 16 | Let a dialog compete with the page | Dim and blur what is behind it |
| 17 | Animate a command menu every time | The more it is used, the less it animates: instant |
| 18 | A tiny close button far from the cursor | A big, close target (44px hit area) |
| 19 | Eight choices at once | Three, with "More" |
| 20 | Wait on the server before the UI moves | Respond in under 400 ms: update at once, roll back on error |
| 21 | Proportional digits in prices and tables | `font-variant-numeric: tabular-nums` |
| 22 | Centre a play triangle by its box | Nudge it right about 15% (`translateX(15%)`) |
| 23 | The same radius inside and outside | Inner radius = outer radius minus padding |
| 24 | A grey hex border (`#ddd`) | An alpha border (`rgb(0 0 0 / 0.12)`) |
| 25 | One heavy blurry shadow | Three layers: 1px, 4px and 16px, each faint |
| 26 | A heading with one word on the last line | `text-wrap: balance` |
| 27 | A popover that scales from its centre | `transform-origin` at the trigger |
| 28 | A mushy toggle (`ease`, 150 ms) | A strong ease-out (`--ease-strong`, 300 to 400 ms) |
| 29 | A chip row cut off by a hard edge | Fade the edges (`.fade-x`) |
| 30 | A button that does not move when pressed | `:active { transform: scale(0.97) }` (on by default in `foundation.css`) |

What the kit does for you: `foundation.css` sets the press scale (30), `text-wrap: balance` (26),
alpha `--line` borders (24), the three-layer `--shadow-float` (25) and `.fade-x` (29); `motion.css` has
`--ease-strong` (28). `ui_lint.py` warns on a grey hex border (24), a scaling popover with no
`transform-origin` (27) and a disabled button with no reason (9); `layout_probe.py` catches the
phone-width failures.

## 1. Forms and flows

- **The main action stays in one place.** In a multi-step flow the primary button keeps the same
  position, width and label pattern on every step (a bar pinned to the bottom on a phone:
  `position: sticky; bottom: 0; padding-bottom: env(safe-area-inset-bottom)`). Users should never
  hunt for "Continue". Secondary actions (Back, Skip) sit away from it, as text links.
- **Show where they are.** Any flow longer than two steps shows progress: a `<progress value="2"
  max="4">` plus the words "Step 2 of 4". A bare dot row is not enough for screen readers.
- **Labels above inputs, always visible.** A placeholder is an example, never the label. Help text
  sits under the field; the error replaces the help text in the same place.
- **Errors say how to fix it.** Link the message to the field with `aria-describedby`, set
  `aria-invalid="true"`, and write the fix ("Enter an email like name@example.com"), not the fault
  ("Invalid input"). Keep what the person typed.
- **A disabled button explains itself.** If the reason is not obvious, point the button at the
  reason: `<button disabled aria-describedby="why">` and a visible line "Tick the box to continue".
  Better: leave the button enabled and show what is missing on press. A silent grey button is a dead end.
  `ui_lint.py` warns on `disabled-no-reason`.
- **Selected means two cues.** A chosen option changes fill or border and also gets a check, a
  heavier weight or a marker. Never colour alone (`aria-checked`, `aria-current` or `aria-pressed`
  carries the state for assistive tech).
- **Keep destructive actions apart.** Delete and Remove sit on the other side of the row from Save,
  or in a menu, are never the default focus, and turn red only on the confirm step. Name the thing
  being deleted in the confirm: "Delete project Harbour?".
- **Empty states teach.** A search with no result says what was searched, suggests one fix and offers
  one action ("No matches for 'vegan cookies'. Try a shorter word, or browse Bakery").

## 2. Pages and lists

- **Keep the reader's place.** Going back, reloading or returning from a detail page restores the
  scroll position, the open filters and the loaded pages. In the browser: `history.scrollRestoration
  = 'manual'`, save `scrollY` and the list state in `sessionStorage` on `pagehide`, restore after the
  list has rendered. In frameworks use the router's scroll restoration and keep list state in the URL.
- **Line length 45 to 75 characters.** `max-width: 65ch` on reading text; wider text blocks lose the
  reader at the line break.
- **Tables on a phone** keep the key columns in view (see `layout.md` §10 and `components.md` §10).

## 3. Targets and choices

- **Bigger and closer to the thumb for the common action** (Fitts's law). Primary actions are large
  and sit within reach; a close button or a small icon gets a 44px hit area even if the glyph is 16px
  (`padding` or a `::before` that extends the target). Rarely used and risky actions are small and far.
- **Fewer choices at once** (Hick's law). A menu of eight items becomes three with a "More" row;
  group long lists and mark the one recommended option.
- **Respond within 400 ms** (Doherty threshold). Anything slower shows progress at once: the
  button changes to its loading state, a skeleton appears after 150 ms, an optimistic update
  shows the result and rolls back on error.

## 4. Surfaces and type details

- **Borders are alpha, not grey.** `ui_lint.py` warns on `border-grey-hex`. `border: 1px solid oklch(0 0 0 / 0.12)` on light grounds,
  `oklch(1 0 0 / 0.1)` on dark ones (or `color-mix(in oklch, var(--ink) 12%, transparent)`, which is
  what `--line` is). It stays right on any surface colour; a fixed grey hex goes muddy.
- **Layered shadows for floating layers.** Two or three stacked shadows (a 1px contact shadow, a mid
  blur, a long soft one) read as depth; one big blurred shadow reads as a smudge. Resting cards stay flat.
- **Balanced headings.** `text-wrap: balance` on every heading and short caption (foundation.css
  already sets it); `pretty` on paragraphs.
- **Tabular numbers** wherever digits line up or change: prices, tables, timers, counters.
- **Optical centring.** A play triangle sits about 8 to 15% right of the geometric centre; a heavy
  icon next to text is nudged until it looks level with the cap height, not the box.
- **Concentric radius.** Inner radius = outer radius minus the padding between them
  (`calc(var(--r-outer) - var(--pad))`).
- **Scrollers fade at their edges.** A horizontally scrolling row of chips or a long inner list gets
  `.fade-x` (or `.fade-y`) from `foundation.css`: a `mask-image` gradient so the cut-off reads as
  "more", not as a clipped box.

## 5. Motion details

These extend `motion.md` and `interaction-patterns.md`; the numbers live there.

- **Confirm with a pulse.** A saved button or copied icon changes label and gives one short scale or
  ring pulse (under 300 ms), then settles. No second animation.
- **Expand the same element.** A card that opens into a detail view grows from its own position
  (shared element, `view-transition-name`, or Motion `layoutId`) instead of a new panel appearing.
- **Swap icons with a cross-fade and a little blur** (scale 0.8 to 1, blur 4px to 0, 150 to 200 ms),
  never a hard swap.
- **Stage the focus.** When a dialog or popover opens, dim and slightly blur what is behind it so the
  eye has one place to go.
- **Rubber-band, then settle** at the end of a drag or scroll limit: a short overshoot with a spring.
- **Reveal with a mask or clip**, not a plain fade, when a heading or image enters.
- **Strong ease-out for entrances and toggles** (`var(--ease-strong)`, `cubic-bezier(0.22, 1, 0.36, 1)`,
  300 to 400 ms), and origin-aware popovers (`transform-origin` at the trigger; `ui_lint.py` warns on `popover-origin`).
- **Press feedback on buttons:** `foundation.css` scales every pressed button to 0.97 (use 0.96 on large ones).
  A colour change alone is not a click: add a 1px inner top highlight (`inset 0 1px 0 oklch(1 0 0 / 0.2)`)
  on filled buttons. A button that does not move under the thumb feels dead.
- **The more often something is used, the less it should animate.** Keyboard-driven and
  high-frequency actions (a command menu, a list shortcut) get no entrance animation at all.
