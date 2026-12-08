# Project structure: every file has one obvious home

A good build is easy to open a month later. Someone who has never seen the project should find the
pricing page, its plan card and the accent colour without searching. Folders follow use: **files that
are used together sit together.** Decide the tree in Step 5, before the first component, and check it
in Step 8.

## 1. The placement rule

Ask who uses the file, then put it there.

| Used by | Home |
|---|---|
| One screen | Beside that screen |
| Two or more screens | The shared components folder |
| Every screen (header, footer, shell) | The layout's folder: `components/layout/` |
| A bare control with no product meaning (button, input, dialog) | `components/ui/` |
| Design tokens | One stylesheet, nowhere else |
| Pictures, avatars, fonts | `photos/`, `avatars/`, `fonts/`, the folders the scripts write to (in a framework, inside `public/`) |
| Copy and sample data that repeats (plans, FAQs, nav links) | One content folder |

- Start local. A file moves to shared when a **second** screen needs it, not because it might.
- Moving up means moving: never a copy with a small difference. Use a prop or a variant.
- Shared code never imports from a screen, and one screen never imports from another. Both mean
  something is in the wrong folder.
- Two files that import each other are one file, or they need a third that both can read.
- One component per file, with its styles and its data type beside it. Split a file by section at
  about 500 lines.

## 2. Pick the tree by size

Do not give a one-page site the folders of a product. Create a folder when it has its first file.

### One static page

```
index.html
styles.css            tokens for this page, then sections in page order
assets/               kit files: foundation.css, motion.css, reveal.js, one hero effect
photos/  avatars/     only when the page has them (photos.mjs and avatars.mjs write here)
```

### Static site, two pages or more

```
index.html  pricing.html  contact.html       one file per page, lower-case, named like the URL
styles.css            tokens and every shared part
app.js                behaviour shared by the pages
assets/               kit files
photos/  avatars/  brand/    (photos/pricing/ once there are many)
```
When `styles.css` passes about 1500 lines, split it into `styles/tokens.css`, `styles/components.css`
and one file per page. Header and footer markup is the same on every page, byte for byte except the
current-page mark.

### Next.js (App Router)

```
app/
  globals.css                     the tokens
  layout.tsx
  (marketing)/
    layout.tsx
    page.tsx                      home
    _components/hero.tsx          only home and its group use it
    pricing/page.tsx
    pricing/_components/plan-card.tsx
  (app)/
    layout.tsx
    dashboard/page.tsx
    dashboard/_components/
components/
  ui/                             button, input, dialog (shadcn lives here)
  layout/                         site-header, site-footer, app-sidebar
  <shared thing>.tsx              used by two or more screens
content/                          plans.ts, faqs.ts, nav.ts
lib/                              helpers with no markup
public/photos/  public/avatars/  public/brand/
```
Past about 12 loose files in `components/`, group them by the part of the product they serve
(`components/billing/`), not by kind (`components/cards/`).

### Vite, Vue, Svelte, Astro

Same rule, the framework's own page folder. The shared parts go in `src/components/{ui,layout}`,
tokens in `src/styles/`, copy in `src/content/` (Astro: content collections).

| Stack | Pages | One screen's own parts |
|---|---|---|
| React + Vite | `src/pages/pricing/index.tsx` | `src/pages/pricing/` |
| Nuxt | `app/pages/pricing.vue` | `app/components/pricing/` (auto-imported as `PricingPlanCard`) |
| SvelteKit | `src/routes/pricing/+page.svelte` | `src/routes/pricing/` |
| Astro | `src/pages/pricing.astro` | `src/components/pricing/` (every file in `pages/` becomes a URL) |

## 3. Names

- Say what it is: `plan-card.tsx`, `team-at-desk.webp`. Never `Card2`, `new-hero`, `final`, `copy`, `misc`.
- One case per project. kebab-case by default; PascalCase if the project already does that.
- The same word in the URL, the folder, the component and the heading: `pricing` is not `plans` elsewhere.

## 4. A project that already exists

- Read its tree first and **follow its habits**, even where this guide would choose differently. New
  files go where a colleague there would look.
- Never move, rename or delete existing files as a side effect of a UI task. If the structure is in
  the way, list the moves (from, to, why) and ask once. Do them only after a yes, on their own, so
  the moves can be reviewed apart from the design.
- After a move, update every import and link, then run the map: **zero ERROR** before going on.
- "Unused" is a guess from reading the code. Check for names built at run time, then ask.

## 5. The map

```bash
python <skill>/scripts/project_map.py <root> --write
```

It reads every link, import, stylesheet and image path, works out which screens use which files, and
saves `.ui-guru/map.md`: each screen with its own files, the shared files, where the tokens live, and
what is open. `check.py` refreshes it while a build is armed.

| Finding | Do |
|---|---|
| `broken`, `dead-link` | Fix now: the visitor sees it. A link to a page that is not built yet goes in the report |
| `cycle` | Move the shared part into its own file |
| `misplaced` | Another screen needs it: move it to shared |
| `one-screen`, `crowded` | Group the files the way the finding lists them |
| `big-file`, `duplicate`, `loose-assets`, `names` | Fix in your own build; in an existing project, mention it |
| `unused` | Remove only files you made; ask about the rest |

- **Coming back to a project:** read `.ui-guru/map.md` and `.ui-guru/decisions.md` before searching.
- **Before editing a shared file:** `project_map.py <root> --impact <file>` lists the screens it reaches.
  Look at all of them after the edit.
- Keep `map.md` and `decisions.md` with the project; `.ui-guru/shots/` and `build.json` can be ignored by git.

## 6. In the report

Show the tree you made (folders and key files, 15 lines at most) with a few words per folder, so the
user knows where to change a price, a photo and a colour.
