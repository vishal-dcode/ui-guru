# AGENTS.md

Instructions for AI coding agents that open this repository (Codex, Cursor, Grok Build, Gemini CLI,
Copilot, Windsurf and any tool that reads `AGENTS.md`).

## What this repository is

UI Guru is an [Agent Skill](https://agentskills.io/specification): a folder with a `SKILL.md`
file, reference guides and scripts that teach a coding agent to design and build distinctive,
accessible website and app UI, then check its own work. The skill lives in `skills/ui-guru/`.
Everything else in the repo is packaging, examples and README images.

## Using the skill in a project

When a user asks you to design, build, redesign or polish a UI, and `skills/ui-guru/SKILL.md`
(or an installed copy under `.agents/skills/`, `.grok/skills/`, `.claude/skills/` or
`~/.codex/skills/`) is available, read that `SKILL.md` to the end and follow its steps. Read the
reference files only at the step that names them.

## Layout

```
ui-guru/
├── skills/ui-guru/          the skill (this is what gets installed)
│   ├── SKILL.md             workflow and house rules
│   ├── references/          29 guides + 16 style files
│   ├── assets/              foundation CSS, motion, drag and drop, hero effects, device frames
│   └── scripts/             ui_lint, copy_lint, contrast, design_audit, layout_probe, project_map, attention_map, check, snap
├── examples/                pages built with the skill, plus "before" versions
├── assets/readme/           README images
├── tests/                   unittest suite for the scripts
├── .claude-plugin/          plugin + marketplace manifest (also read by Grok Build)
├── .codex-plugin/           Codex plugin manifest
├── .cursor-plugin/          Cursor plugin manifest
└── llms.txt                 short index for language models
```

## Working on the skill itself

- Run the tests before and after a change: `python -m unittest discover -s tests -v`
  (Python 3.9+, standard library only).
- Keep `SKILL.md` frontmatter valid: `name` must stay `ui-guru`, `description` under 1024 characters.
- Scripts use the Python standard library only. Node 22+ is needed only for `avatars.mjs` and
  `photos.mjs`.
- Bump the version in `skills/ui-guru/SKILL.md` and in every `*-plugin/plugin.json` together, and
  add a line to `CHANGELOG.md`.
- Examples must use original names and content: no real brands, no photos of real people.
- Write plain, direct copy. No emoji as icons, no gradient text, no stacked eyebrow labels.
