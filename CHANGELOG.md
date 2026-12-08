# Changelog

## Unreleased

- First looks: new `references/attention.md` (28 guides now). Every screen gets one main thing and a planned order
  of first looks. After the refine pass the agent estimates where attention goes, changes one thing, measures
  again and keeps only what helped at 1440 and 390. Existing sites are measured before anything is touched.
- New `attention_map.py` (9 check scripts now): renders a page or a running localhost app, gives every element a share
  of the screen's attention, lists the likely first looks, draws a heatmap, and compares versions or before and
  after. It runs locally and is an estimate, not eye tracking. `check.py` reports it.
- Signature patterns: new `references/signature-patterns.md` (29 guides now). Ten service and project lists, ten menus and
  six hero entrances, each with when to use it and what to watch for. One per page, and only if it shows content.
- House rule 13, "Attention follows intent". No preloader for show.
- House rule 14, "No cream". No cream, beige or pastel-paper backgrounds unless the user asks. `ui_lint.py` warns
  (`cream-ground`). The style guides and examples now use clean white, deep dark or strong colour instead.
- Relay has a lighter slate dark theme, so its terminal is easy to read. Atelier Noor is white and cobalt.
  Sundial sits on tomato red.
- Four more micro-interactions with ready code: cards that expand (`expandCard`), icon morphs (`.ico-swap`),
  buttons that grow (`.btn-expand`) and slides that follow the direction you went (`showPanel`).
- New example, `examples/neap`: a tide clock in Technical Line with fold-out rows. Tessera and Atelier Noor went
  through the attention loop: one clear main button each.
- `attention_map.py` counts a photo collage as one picture, so one card no longer takes four of the first looks.
- Codex plugin marketplace file at `.agents/plugins/marketplace.json`.
- README: new logo and banner, shorter page in a new order, sponsor table, fold-out install steps, attention showcases.

## 1.4.0: File structure (2026-12-08)

- Organised files: new `references/project-structure.md`. The agent plans the folder tree before the first
  component, sized to the project: one screen's files sit beside it, shared files are shared, tokens, images
  and repeated copy each have one home. Existing projects keep their own habits, and nothing moves without a yes.
- One correction, the whole site: new `references/change-requests.md` (27 guides now) and a "Follow-up changes"
  section in `SKILL.md`. When the user changes something, the agent works out the reason, changes it there,
  finds the same thing on every screen, asks, applies what was confirmed and logs it in `.ui-guru/decisions.md`.
- New `project_map.py` (8 check scripts now): reads every link, import and image path, reports broken links,
  dead pages, import loops, misplaced, crowded, duplicate and unused files, and writes `.ui-guru/map.md`.
  `--impact FILE` lists the screens a file reaches. `--where TERM` finds a token, colour, length, class,
  component or wording across the site, sorted into certain, likely and unsure. `check.py` reports it.
- README: new banner.

## 1.3.1 (2026-12-05)

- README: the Shelf sponsor moves above the previews, left-aligned, as a linked logo with no URL line.

## 1.3.0 (2026-12-05)

Found by building six fresh test pages (SaaS landing, ops dashboard, store, AI chat, pricing, docs) and
reading them at 1440 and 390 px.

- New `layout_probe.py`: measures the rendered page in headless Chrome or Edge. Sideways overflow fails the
  check; squeezed columns, tables that hide their key columns, tight tracking on small text and oversized
  headings in sidebars warn. `check.py` runs it with the other checks.
- `ui_lint.py`: warns on a bare `1fr` grid track (the cause of the docs page scrolling sideways on a phone).
- `foundation.css`: every list loses its bullets and the 40px indent unless it sits in `.prose`; new `.h-ui` and `.h-card` for
  headings that are labels, not display titles.
- `design_audit.py`: font tokens the page redefines no longer count the kit's default family.
- New `references/ux-details.md` (25 guides now): flows, forms, disabled buttons, kept scroll position, tap targets,
  surface and motion details. `ui_lint.py` warns on `disabled-no-reason`.
- From three UI/UX tip videos (30 before and after pairs, transcribed and read frame by frame): a do and
  don't table in `ux-details.md`; `foundation.css` now presses every button to 0.97 and ships `.fade-x` and
  `.fade-y` edge fades; `motion.css` adds `--ease-strong`; `ui_lint.py` warns on `border-grey-hex` and
  `popover-origin`.
- Rules: grid tracks, class lists, narrow rows, tables at 390 px, label headings (`layout.md`), tracking by size
  (`typography.md`), phone tables (`components.md`), two new checklist lines.
- Drag and drop: `interaction-patterns.md` section 12 (the drag test for boards, calendars and ordered lists, the
  anatomy, keyboard moves and a "Move to" menu path for WCAG 2.2 SC 2.5.7, libraries per stack). New
  `assets/drag.js` + `drag.css` (ghost, slot, FLIP, edge auto-scroll, long press on touch, keyboard, live
  region) with a preview, `assets/drag.html`. Pointers in `mobile-motion.md`, `stacks.md`, `screens.md`.
- Icon buttons: `components.md` section 2 decides icon only, icon + label or words; steppers, close, more,
  refresh and view modes are icon buttons with an `aria-label` and a tooltip. Pagination and date steppers
  use caret icon buttons.
- `ui_lint.py`: `icon-button-name` (error), `text-stepper` and `drag-missing` (warnings), with tests.
- README: UI Guru logo and palette, animated component previews (GIFs), table of contents, sponsors.
  Shelf branding removed from the component sheets and the laptop mockup icon.

## 1.2.0 (2026-11-30)

- Public release.
- Plugin manifests for Codex, Cursor and the plugin-marketplace format (also read by Grok Build).
- `AGENTS.md`, `llms.txt` and `CITATION.cff` so agents and language models can read the repo.
- Typography guide: free commercial-use sources, condensed poster faces, new pairings.
- Rebuilt examples: Shelf day widgets, Shelf Market, Mellow, Tessera and Sundial.
- Stop hook finds the skill in `.agents`, `.grok` and `.codex` skill folders.

## 1.0.0 (2026-11-29)

- First version: workflow, 24 reference guides, 16 styles, checks and examples.
