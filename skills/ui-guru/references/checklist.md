# Final checklist

Walk every line against the built page and its screenshots (1440, 1024, 768, 390). Mark each one
pass, fixed, or open (with a reason for the report).

## Direction
- [ ] The style matches the audience and feeling from the brief; it is not the same look as the last build.
- [ ] One signature move is visible and done well; nothing else competes with it.
- [ ] The Direction Card in the report matches what was built.

## Attention (`attention.md`)
- [ ] Every screen has one main thing, marked `data-attention="main"`, and a planned order of first looks.
- [ ] At most one signature pattern per page (`signature-patterns.md`), same content by keyboard, touch and reduced motion.
- [ ] `attention_map.py` at 1440 and 390: the headline is in the first three looks, the main thing in the first five.
- [ ] Only one filled action per group; navigation, badges and decoration are quieter than the main thing.
- [ ] Changes that did not help were undone; the report says "estimate", not "eye tracking".

## Typography
- [ ] 2 font families (3 at most); none from the banned list; loaded fast with fallbacks.
- [ ] Display tracking negative and line height tight; body 16 to 18px at 1.55 to 1.7, never tracked.
- [ ] Measure 60 to 72ch for body; `text-wrap: balance` on headings, `pretty` on paragraphs.
- [ ] Tabular figures where numbers align or change; curly quotes, en dashes, nbsp before units.
- [ ] At 390px: headline 36 to 48px, no word overflow.

## Colour and surface
- [ ] One accent; tinted neutrals; ink/ink-2/ink-3 only.
- [ ] Partner colours chosen by a harmony scheme from the accent (`color.md` section 9); one leads.
- [ ] Colour-blind safe: no meaning carried by colour alone; the screenshots still read in greyscale.
- [ ] All text pairs pass contrast (`contrast.py` output pasted in the report).
- [ ] No cream, beige or pastel-paper ground unless the user asked for it (house rule 14).
- [ ] No generic gradient; any gradient is eased or the style's field, with grain.
- [ ] Edges are 1px hairlines; no outline or spread-shadow rings except the focus ring.
- [ ] Shadows only on floating layers (menus, dialogs, toasts, mockups, cards on a composed widget sheet).
- [ ] Dark mode (if present) is its own palette and passes contrast.

## Layout
- [ ] One container, one spacing scale, one radius family with concentric inner radii.
- [ ] No two neighbouring sections share a shape; every section has a visual.
- [ ] **No eyebrow labels anywhere.** Features section = title, subtitle, content.
- [ ] Icons aligned to the first text line; pill padding optically balanced.
- [ ] Group gaps at least 2× inner gaps; more space above headings than below.

## Components
- [ ] Header: correct height, sticky blur + hairline after scroll, mobile menu with focus trap.
- [ ] Buttons: one family; hover (pointer only), press scale 0.97, focus ring, disabled, loading with fixed width.
- [ ] Every button decided as icon only, icon + label or words (`components.md` section 2): steppers, close,
      more, add, refresh, view modes and row actions are icon buttons; no boxed "Prev" / "Next" / "×" words.
- [ ] Icon-only buttons: `aria-label` names the action, tooltip on hover and focus, 44px touch target,
      grouped in one hairline group, one icon library and weight (`ui_lint.py` icon-button-name clean).
- [ ] Inputs and selects: labels, help/error text, focus, autofill styled, 16px on mobile.
- [ ] Select/menu popups: origin-aware, keyboard complete, `data-lenis-prevent` or nested scroll handled.
- [ ] Tabs/indicators glide with ease-in-out; closable tabs keep the close target stable.
- [ ] Footer: link columns that exist, legal row with the current year, theme toggle if dark mode.
- [ ] Selection colour, scrollbars on inner areas, `scrollbar-gutter: stable`.

## Direct manipulation
- [ ] Every board, calendar, planner and manually ordered list passed the drag test
      (`interaction-patterns.md` section 12): draggable where items sit by a status, date or order the
      user changes; not draggable where the order is computed.
- [ ] Each drag has lift, a slot at the item's size, target tint, edge auto-scroll, a drop that glides,
      Escape to cancel and an undo toast.
- [ ] Each drag also works by keyboard (pick up, arrows, drop, Escape) and by a "Move to" menu, with
      announcements; on touch it starts on a long press or a handle and the page still scrolls.
- [ ] Other in-place patterns (morphs, stacks, undo, tickers, agent states) walked against
      `interaction-patterns.md` section 14.

## Placeholders and states
- [ ] No "Loading..." text; skeletons match final geometry, delayed 150 to 200ms, static under reduced motion.
- [ ] Empty, error and success states designed for every list, form and async action.
- [ ] Avatars from local DiceBear; CC BY styles credited; nothing hotlinked from the API.
- [ ] Image placeholders designed and marked `data-placeholder`; no lorem ipsum.
- [ ] Every placeholder and assumed fact is listed for the client.

## Motion
- [ ] Every animation passes the purpose gate; none on high-frequency actions.
- [ ] Ease-out to enter, ease-in-out to move, no ease-in on UI, no `transition: all`, no `scale(0)`.
- [ ] UI motion under 300ms; one entrance per container; followers come in on the widening cascade, not an even beat.
- [ ] Register matches the style; each move has a curve chosen for it (not one preset); bigger moves take longer (`dur`).
- [ ] Most supporting text cuts on; one crafted title treatment; no blur-in on type; exits quicker than entrances.
- [ ] Hover gated with `(hover: hover) and (pointer: fine)`.
- [ ] One hero pointer effect, paused off screen, off on touch, static under reduced motion.
- [ ] Lenis on only for marketing/editorial; anchors offset; modals and inner scroll work; off in apps.
- [ ] `prefers-reduced-motion` tested.

## Copy
- [ ] No banned words or stock lines (`ui_lint.py` clean); register held throughout.
- [ ] Headlines say what it is; buttons say what happens.
- [ ] No invented numbers, logos, quotes, awards or names presented as real.
- [ ] Microcopy written: errors, empty states, confirmations, 404.

## Flows and details (`ux-details.md`)
- [ ] The main action is in the same place on every step; a flow over two steps shows "Step n of N" and a `<progress>`.
- [ ] Every disabled control says why; errors say how to fix and are tied to the field with `aria-describedby`.
- [ ] A selected option has two cues (not colour alone); destructive actions sit apart and name what they delete.
- [ ] Back, reload and return-from-detail keep scroll position and filters; reading text is 45 to 75 characters wide.
- [ ] Small icon buttons have a 44px hit area; the common action is large, the risky one small and apart.

## Files
- [ ] The tree matches `project-structure.md` for this size and stack, or the project's own habits if it had some.
- [ ] One screen's files sit beside it; files used by two or more screens are shared; no near-copies.
- [ ] Tokens in one stylesheet, pictures in `photos/` and `avatars/`, repeated copy in one place; names say what a thing is.
- [ ] `project_map.py` has zero ERROR; pages linked but not built are listed in the report.

## Follow-up changes (`change-requests.md`)
- [ ] The reason behind the change is written in one sentence, and every screen was audited for it.
- [ ] Other places changed only after a yes; the decision (or the exception) is in `.ui-guru/decisions.md`.

## Quality
- [ ] Keyboard pass through the whole page; skip link; focus visible everywhere.
- [ ] 44px touch targets; works at 320px; no horizontal scroll.
- [ ] `layout_probe.py` is clean at 390 and 1440: no sideways overflow (grid tracks are `minmax(0, 1fr)`), no
      table hiding its key columns, no column squeezed under 12 characters, no display-size heading in a sidebar.
- [ ] No list sits indented by the browser default (40px) outside `.prose`; rows align to the grid at 390px.
- [ ] Video with speech has captions, audio has a transcript, nothing plays sound on load, moving media can be paused.
- [ ] Easy to understand: plain words, one main task per screen, predictable nav, errors that say how to fix them, no time limits.
- [ ] Images sized (no CLS), hero image prioritised, others lazy.
- [ ] Title, description, Open Graph image, favicon, theme-color.
- [ ] Long names, empty data, huge numbers tested on the main components.
- [ ] `ui_lint.py`: zero ERROR; every WARN fixed or justified in the report.
