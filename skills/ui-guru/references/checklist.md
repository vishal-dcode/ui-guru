# Final checklist

Walk every line against the built page and its screenshots (1440, 1024, 768, 390). Mark each one
pass, fixed, or open (with a reason for the report).

## Direction
- [ ] The style matches the audience and feeling from the brief; it is not the same look as the last build.
- [ ] One signature move is visible and done well; nothing else competes with it.
- [ ] The Direction Card in the report matches what was built.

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
- [ ] Inputs and selects: labels, help/error text, focus, autofill styled, 16px on mobile.
- [ ] Select/menu popups: origin-aware, keyboard complete, `data-lenis-prevent` or nested scroll handled.
- [ ] Tabs/indicators glide with ease-in-out; closable tabs keep the close target stable.
- [ ] Footer: link columns that exist, legal row with the current year, theme toggle if dark mode.
- [ ] Selection colour, scrollbars on inner areas, `scrollbar-gutter: stable`.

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

## Quality
- [ ] Keyboard pass through the whole page; skip link; focus visible everywhere.
- [ ] 44px touch targets; works at 320px; no horizontal scroll.
- [ ] Video with speech has captions, audio has a transcript, nothing plays sound on load, moving media can be paused.
- [ ] Easy to understand: plain words, one main task per screen, predictable nav, errors that say how to fix them, no time limits.
- [ ] Images sized (no CLS), hero image prioritised, others lazy.
- [ ] Title, description, Open Graph image, favicon, theme-color.
- [ ] Long names, empty data, huge numbers tested on the main components.
- [ ] `ui_lint.py`: zero ERROR; every WARN fixed or justified in the report.
