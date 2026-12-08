<p align="center">
  <img src="assets/readme/banner.webp" alt="UI Guru: the anti-slop UI/UX skill for AI coding agents" width="100%">
</p>

<p align="center">
  Websites, dashboards and app screens that look designed by a person, checked by scripts before you see them.
</p>

<p align="center">
  <a href="#previews">Previews</a> · <a href="#install">Install</a> · <a href="#use">Use it</a> · <a href="#what-the-checks-catch">Checks</a> · <a href="#same-brief-before-and-after">Examples</a> · <a href="#sponsor">Sponsors</a> · <a href="#faq">FAQ</a>
</p>

<p align="center">
  <a href="https://skills.sh/vishal-dcode/ui-guru"><img src="https://skills.sh/b/vishal-dcode/ui-guru" alt="skills.sh"></a>
  <img src="https://img.shields.io/badge/styles-16-C44728?style=flat-square&labelColor=161614" alt="16 styles">
  <img src="https://img.shields.io/badge/references-27-C44728?style=flat-square&labelColor=161614" alt="27 references">
  <img src="https://img.shields.io/badge/checks-lint%20%C2%B7%20contrast%20%C2%B7%20audit-C44728?style=flat-square&labelColor=161614" alt="Built-in checks">
  <a href="https://github.com/vishal-dcode/ui-guru/actions/workflows/test.yml"><img src="https://img.shields.io/github/actions/workflow/status/vishal-dcode/ui-guru/test.yml?style=flat-square&label=tests&labelColor=161614" alt="tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-C44728?style=flat-square&labelColor=161614" alt="MIT"></a>
</p>

```bash
npx skills add vishal-dcode/ui-guru
```

<p align="center"><sub>Claude Code · Codex · Cursor · Grok Build · Gemini CLI · Copilot · Windsurf · Antigravity · Kiro · any agent that reads <code>SKILL.md</code></sub></p>

**UI Guru is an open-source [Agent Skill](https://agentskills.io) that teaches AI coding agents to
design and build website and app interfaces.** It gives the agent a design workflow, 16 visual
styles, 27 reference guides and 8 check scripts. The agent picks a direction, builds a real design
system (colour, type scale, spacing grid, radius), writes the screens, then lints its own output for
generic AI patterns, contrast failures and off-system values before it reports back.

---

## Sponsor

<a href="https://autoshelf.site" target="_blank" rel="noopener"><img src="assets/readme/sponsor-shelf.webp" alt="Shelf sponsor: autoshelf.site" title="Shelf sponsor" width="240"></a>

## Previews

Component sheets built with the skill, moving the way it tells an agent to move things: travelling
indicators, label morphs, rolling digits, drag and drop.

<img src="assets/readme/kit-bento.gif" alt="Day widgets in motion: a day pill travels across the week, Join call morphs to Leave call, the focus timer rolls, a task completes, a message badge pops and an Up next item is dragged to the top" width="100%">
<img src="assets/readme/kit-market.gif" alt="Print market in motion: the chart switches from week to month, a heart pops, a bid rolls from $420 to $440, Follow turns to Following, an upload finishes and the sold card and earnings update" width="100%">

<p align="center">
  <img src="assets/readme/cover.webp" alt="UI Guru: sites, apps and components built by a coding agent with the skill" width="100%">
</p>

## What it kills

```
 x  purple-to-blue gradients, glowing blobs, gradient text
 x  Inter / Poppins / Montserrat as the brand face
 x  emoji as icons, 3D clip-art, icons in coloured circles on every card
 x  three centred stacks in a row (the template look)
 x  ten greys of text, five accents, a new radius per component
 x  labels stacked above every heading, shouty marketing copy
 x  text that breaks the layout when the name is long
 x  grey text below 4.5:1, hover-only actions, no focus ring
```

Every line above is a rule in the skill **and** a check one of its scripts runs.

## What you get

```
  01  ONE QUESTION     "Manual control or select best?" then a Direction Card
  02  A REAL SYSTEM    OKLCH colour, a type scale, a 4px grid, one radius family
  03  16 STYLES        Swiss minimal, editorial warm, dark precision, glass,
                       grain atmosphere, bold kinetic, playful pop, luxury ...
  04  EVERY SCREEN     sites, dashboards, app flows, AI chat, mobile screens
  05  EVERY STATE      empty, loading skeleton, error, long data, 320px wide
  06  MOTION           easing tokens, hero pointer effects, smooth scroll,
                       drag and drop for boards, calendars and lists
  07  PLACEHOLDERS     local avatars, credited photos, device mockups
  08  CHECKS           ui_lint, copy_lint, contrast, design_audit,
                       layout_probe, project_map, screenshots
  09  SECOND LOOK      re-scans every page and refines colour, type, radius,
                       layout and alignment before it reports
  10  TIDY FILES       a folder tree sized to the project: each screen's files
                       beside it, shared parts shared, one home for tokens
  11  ONE CORRECTION   change one thing and it finds the same thing on every
                       screen, asks, then applies it and remembers why
```

## What the checks catch

| Script | What it flags |
|---|---|
| `ui_lint.py` | gradient text, glow blobs, emoji icons, mixed icon sets, eyebrow labels above headings, hover-only actions, missing focus styles, icon buttons with no name, "Prev / Next" text steppers, boards and calendars nothing can be dragged on |
| `copy_lint.py` | stock AI phrases ("unlock", "seamless", "in today's world"), shouty caps, filler CTAs |
| `contrast.py` | colour token pairs below WCAG AA: 4.5:1 for all text, 3:1 for accent UI boundaries |
| `design_audit.py` | more than 3 font families, 8 font sizes, 5 radius values or 4 hues; spacing off the 4px grid; a weak accent |
| `layout_probe.py` | measures the rendered page at 1440 and 390: a page that scrolls sideways fails; squeezed columns, tables hiding their key columns, tight small text and oversized sidebar headings warn |
| `project_map.py` | links and images with nothing behind them, pages that do not exist, import loops, files in the wrong folder; also finds every other place a change applies to |
| `snap.py` | screenshots at 1440px and 390px wide, so the agent looks at what it built |
| `check.py` | runs all of the above as a stop hook and reports what it could not check |

Python 3.9+ and the standard library only. No account, API key or network call.

## Built with UI Guru

Same agents, same prompts. Everything below came out of a coding agent with the skill installed,
first against what it builds without it, then as whole apps, device mockups and a full site.

## Same brief. Before and after.

```
[ BEFORE ]  what a coding agent builds by default
[ AFTER  ]  the same agent, same prompt, with UI Guru
```

<img src="assets/readme/compare-mellow.webp" alt="Mellow: a generic purple gradient hero next to the UI Guru version with flat colour character cards" width="100%">
<img src="assets/readme/compare-tessera.webp" alt="Tessera: a generic moodboard app next to the UI Guru dark version with a blue accent" width="100%">
<img src="assets/readme/compare-switchyard.webp" alt="Switchyard: a generic feature-flag landing page next to the UI Guru version" width="100%">
<img src="assets/readme/compare-relay.webp" alt="Relay CLI: a generic developer-tool landing page next to the UI Guru version" width="100%">

## Apps and multi-screen flows

<img src="assets/readme/app-orrery-home.webp" alt="Orrery: an AI agent dashboard" width="100%">

<table>
  <tr>
    <td width="50%"><img src="assets/readme/app-orrery-runs.webp" alt="Orrery runs screen"></td>
    <td width="50%"><img src="assets/readme/app-orrery-thread.webp" alt="Orrery thread screen"></td>
  </tr>
</table>

<img src="assets/readme/app-sundial.webp" alt="Sundial: four screens of one to-do app" width="100%">
<img src="assets/readme/mobile-new.webp" alt="Mobile screens built with the skill" width="100%">

## Device mockups

<img src="assets/readme/mockups.webp" alt="Laptop, tablet, phone, desk and display mockups" width="100%">

<table>
  <tr>
    <td width="33%"><img src="assets/readme/mock-laptop.webp" alt="Laptop mockup"></td>
    <td width="33%"><img src="assets/readme/mock-tablet.webp" alt="Tablet mockup"></td>
    <td width="33%"><img src="assets/readme/mock-phone.webp" alt="Phone mockup"></td>
  </tr>
  <tr>
    <td width="33%"><img src="assets/readme/mock-desk.webp" alt="Desk scene mockup"></td>
    <td width="33%"><img src="assets/readme/mock-display.webp" alt="Display mockup"></td>
    <td width="33%"><img src="assets/readme/mock-lock.webp" alt="Phone lock screen mockup"></td>
  </tr>
</table>

## A full site

<details>
<summary>Relay CLI landing page, full length</summary>
<img src="assets/readme/site-relay.webp" alt="Relay CLI: a full landing page for a developer tool" width="100%">
</details>

## Install

One command installs into every agent the [`skills`](https://github.com/vercel-labs/skills) CLI finds
on your machine:

```bash
npx skills add vishal-dcode/ui-guru
```

Add `-g` to install for all your projects instead of the current one.

| Tool | Install |
|---|---|
| **Claude Code** | `/plugin marketplace add vishal-dcode/ui-guru` then `/plugin install ui-guru@ui-guru`, or `npx skills add vishal-dcode/ui-guru -a claude-code` |
| **OpenAI Codex** | `npx skills add vishal-dcode/ui-guru -a codex` (installs to `.agents/skills`) |
| **Cursor** | `npx skills add vishal-dcode/ui-guru -a cursor` |
| **Grok Build** | `npx skills add vishal-dcode/ui-guru -a grok` (installs to `.grok/skills`; Grok also reads the plugin marketplace above) |
| **Gemini CLI** | `npx skills add vishal-dcode/ui-guru -a gemini-cli` |
| **GitHub Copilot** | `npx skills add vishal-dcode/ui-guru -a github-copilot` |
| **Windsurf** | `npx skills add vishal-dcode/ui-guru -a windsurf` |
| **Any other harness** | `npx skills add vishal-dcode/ui-guru -a universal` (the shared `.agents/skills` folder) |
| **Chat apps with skill upload** | zip `skills/ui-guru` and upload it; turn code execution on so the checks can run |

<details>
<summary>Manual install</summary>

Copy `skills/ui-guru` into your agent's skills folder: `.agents/skills/ui-guru` in a project, or
`~/.agents/skills/ui-guru` for all projects. Grok Build also reads `.grok/skills/`, Claude Code
`.claude/skills/`.

</details>

## Use

Just ask. The skill picks itself up when the request is about UI.

```
Build a landing page for my ceramics studio
Redesign our dashboard, it looks generic
Make the onboarding flow for our fitness app, four screens
Polish this pricing page, it looks AI-made
Put our app in a phone and laptop mockup for the hero
```

It always starts with one question:

```
How do you want to work?
  1. Manual control   at least six questions: screens, stack, audience, feeling, tone, style
  2. Select best      it decides, shows its Direction Card, then builds
```

## Stacks

HTML and CSS, React, Next.js, Vue, Svelte and Astro, with Tailwind or plain CSS. UI Guru builds in
the stack your project already uses.

## Repository layout

```
ui-guru/
  skills/ui-guru/       the skill that gets installed
    SKILL.md            workflow and house rules
    references/         27 guides (typography, colour, layout, components, motion, hero,
                        placeholders, mockups, screens, copy, icons, quality, refine pass,
                        anti-patterns, checklist ...) and 16 style files
    assets/             foundation.css, motion, skeletons, loaders, interactions,
                        drag and drop (drag.js), 9 hero pointer effects, device mockup
                        frames, component sheets
    scripts/            ui_lint.py, copy_lint.py, contrast.py, design_audit.py,
                        layout_probe.py, project_map.py, check.py, snap.py, avatars.mjs, photos.mjs
  examples/             pages built with the skill, and the "before" versions
  tests/                unittest suite for the scripts
  .claude-plugin/       plugin and marketplace manifest
  .codex-plugin/        Codex plugin manifest
  .cursor-plugin/       Cursor plugin manifest
  AGENTS.md             instructions for agents working in this repo
  llms.txt              short index for language models
```

## FAQ

### What is UI Guru?
UI Guru is a free, MIT-licensed Agent Skill that makes AI coding agents produce distinctive,
accessible website and app UI instead of the generic template look. It is a folder of instructions,
references and Python check scripts that the agent reads and runs.

### Which AI tools does UI Guru work with?
UI Guru works with any tool that reads the Agent Skills format: Claude Code, OpenAI Codex, Cursor,
Grok Build, Gemini CLI, GitHub Copilot, Windsurf, Antigravity, Kiro and others. The install table
above has the command for each.

### Does UI Guru need anything installed?
The checks need Python 3.9+ and nothing else. Screenshots need Chrome, Edge or Chromium; without
one, the skill says what it could not check. Node 22+ is needed only for local avatars and photos.

### Will every site look the same?
No. UI Guru picks one of 16 styles from your product and audience. Its last test is the swap test:
if a competitor's name would fit the page unchanged, it pushes the direction further.

### Are the fonts, icons and photos free to use?
Yes. It recommends Fontshare and Google fonts, Phosphor icons, DiceBear avatars generated on your
machine and openly licensed photos, and it names the licence of each in its report.

### Does UI Guru work on an existing project?
Yes. Point it at a page, a component or a screenshot and ask for a redesign or a polish pass.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[CHANGELOG.md](CHANGELOG.md). Credits for inspiration and third-party assets are in
[CREDITS.md](CREDITS.md).

## Licence

[MIT](LICENSE). What you build with it is yours.
