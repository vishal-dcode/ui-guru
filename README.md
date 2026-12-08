<p align="center">
  <img src="assets/readme/banner.webp" alt="UI Guru: the anti-slop UI/UX skill for AI coding agents" width="100%">
</p>

<p align="center">
  Helps your AI coding agent design better websites and apps. It builds them, checks them, and maps where visitors will likely look.
</p>

<p align="center">
  <a href="#install">Install</a> · <a href="#what-people-see-first">First looks</a> · <a href="#previews">Previews</a> · <a href="#what-you-get">What you get</a> · <a href="#what-the-checks-catch">Checks</a> · <a href="#sponsors">Sponsors</a> · <a href="#use">Use it</a> · <a href="#faq">FAQ</a>
</p>

## Sponsors

<table>
  <tr>
    <td width="120" align="center" valign="middle"><a href="https://autoshelf.site"><img src="assets/readme/sponsor-shelf.svg" alt="Shelf" width="56"></a></td>
    <td valign="middle">
      <a href="https://autoshelf.site"><b>Shelf</b></a> · A browser extension that tidies your open tabs.<br>
      Save all your tabs in one click, sort them into shelves, close them, and find any of them again fast.<br>
      Free to start, on Chrome and Firefox. No account needed, works offline, no tracking.
    </td>
  </tr>
</table>

<br>

**UI Guru is a free [Agent Skill](https://agentskills.io) that teaches AI coding agents to design websites and apps.**
Your agent picks a style, sets the colours, fonts and spacing, and builds the screens. Then it checks its own work
and draws a heatmap of where visitors will likely look, to catch a main button that people may miss.

## Install

Run this in your project:

```bash
npx skills add vishal-dcode/ui-guru
```

It adds the skill to every AI agent it finds, using the [`skills`](https://github.com/vercel-labs/skills) tool.
Add `-g` to use it in all your projects.

You also need:

- **Python 3.9 or newer** to run the checks.
- **Chrome, Edge or Chromium** to take screenshots and draw heatmaps.
- **Node 22 or newer**, only for avatars and photos.

No account or API key is needed.

<details>
<summary>Claude Code plugin</summary>

Type these inside Claude Code:

```
/plugin marketplace add vishal-dcode/ui-guru
/plugin install ui-guru@ui-guru
```

</details>

<details>
<summary>Codex plugin</summary>

First, add the plugin list:

```bash
codex plugin marketplace add vishal-dcode/ui-guru
```

Then open Plugins in the ChatGPT desktop app, choose **UI Guru** and install it.

</details>

<details>
<summary>Just one agent: Cursor, Grok, Gemini CLI, Copilot, Windsurf and others</summary>

| Agent | Command |
|---|---|
| Claude Code | `npx skills add vishal-dcode/ui-guru -a claude-code` |
| OpenAI Codex | `npx skills add vishal-dcode/ui-guru -a codex` |
| Cursor | `npx skills add vishal-dcode/ui-guru -a cursor` |
| Grok Build | `npx skills add vishal-dcode/ui-guru -a grok` |
| Gemini CLI | `npx skills add vishal-dcode/ui-guru -a gemini-cli` |
| GitHub Copilot | `npx skills add vishal-dcode/ui-guru -a github-copilot` |
| Windsurf | `npx skills add vishal-dcode/ui-guru -a windsurf` |
| Any other agent | `npx skills add vishal-dcode/ui-guru -a universal` |

Using a chat app that accepts skills? Zip the `skills/ui-guru` folder, upload it, and turn on code execution.

</details>

<details>
<summary>Download it and link it</summary>

```bash
git clone https://github.com/vishal-dcode/ui-guru
```

Then link the skill folder to your agent. For Claude Code on macOS or Linux:

```bash
ln -s "$PWD/ui-guru/skills/ui-guru" ~/.claude/skills/ui-guru
```

On Windows PowerShell:

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills\ui-guru" -Target "$PWD\ui-guru\skills\ui-guru"
```

Run `git pull` to get updates.

</details>

To update later, run the install command again.

## What people see first

People do not read a whole page. They look at a few things first.

1. The skill decides what visitors should see first, such as the main button.
2. It makes a heatmap that shows where their eyes will probably go.
3. It changes one thing, checks again, and keeps the change only if it helped.

The heatmap is a smart guess made on your computer. It does not record real visitors.
You can see two before and after examples in [Previews](#previews).

## Previews

<img src="assets/readme/cover.webp" alt="Four builds: Relay developer tool, Atelier Noor studio site, Orrery app and Sundial mobile app" width="100%">

<img src="assets/readme/kit-market.gif" alt="Print market in motion: the chart switches from week to month, a heart pops, a bid rolls from $420 to $440, Follow turns to Following, an upload finishes and the sold card and earnings update" width="100%">

<img src="assets/readme/attention-tessera.webp" alt="Tessera heatmaps: before, the Make the board button is not in the first five looks on desktop; after, it is the fourth look on desktop and the first on a phone" width="100%">
<img src="assets/readme/attention-atelier.webp" alt="Atelier Noor phone heatmaps: before, no main button on the first screen; after, Find a class is the first look" width="100%">

### Apps and multi-screen flows

<img src="assets/readme/app-orrery-home.webp" alt="Orrery: an AI agent dashboard" width="100%">

<table>
  <tr>
    <td width="50%"><img src="assets/readme/app-orrery-runs.webp" alt="Orrery runs screen"></td>
    <td width="50%"><img src="assets/readme/app-orrery-thread.webp" alt="Orrery thread screen"></td>
  </tr>
</table>

<img src="assets/readme/app-sundial.webp" alt="Sundial: four screens of one to-do app" width="100%">

### Mockups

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

## What you get

```
  01  ONE QUESTION     You choose: answer a few questions, or let it decide
  02  ONE DESIGN       Colours, fonts and spacing that match on every screen
  03  16 STYLES        Clean, magazine, dark, glass, playful, luxury and more
  04  EVERY SCREEN     Websites, dashboards, apps, AI chat and phone screens
  05  EVERY CASE       Empty, loading, error, very long text, small phones
  06  MOVEMENT         Smooth animation and drag and drop
  07  STAND-INS        Avatars, photos with credit, phone and laptop mockups
  08  CHECKS           Finds design mistakes before you see them
  09  SECOND LOOK      Goes over every page again and improves it
  10  TIDY FILES       Puts each file in a sensible place
  11  FIX IT ONCE      Change one thing, and it asks about the same thing
                       on your other screens
  12  FIRST LOOKS      Shows where visitors will likely look
```

## What the checks catch

| Check | What it finds |
|---|---|
| `ui_lint.py` | Signs of a generic AI design, such as gradient text, cream backgrounds or emoji used as icons. Buttons that are hard to use. |
| `copy_lint.py` | Empty marketing words, such as "unlock" and "seamless". Text in all capitals. |
| `contrast.py` | Text that is too faint to read. |
| `design_audit.py` | Too many fonts, sizes, corner shapes or colours. Uneven spacing. |
| `layout_probe.py` | Pages that scroll sideways or get squeezed on a phone. |
| `project_map.py` | Broken links, missing images and files in the wrong place. |
| `attention_map.py` | A main button that people may miss, or two buttons fighting for attention. |
| `snap.py` | Takes desktop and phone screenshots, so the agent can see its work. |
| `check.py` | Runs the checks together and says what it could not check. |

The checks run on your computer. They need no account.

## Use

Just ask in plain words. For example:

```
Build a landing page for my ceramics studio
Redesign our dashboard, it looks boring
Make four welcome screens for our fitness app
This pricing page looks AI-made. Fix it
Show our app on a phone and a laptop
```

It starts by asking one question:

```
How do you want to work?
  1. Manual control   you answer a few questions first
  2. Select best      it decides, shows you the plan, then builds
```

## FAQ

### What is UI Guru?
> A free skill that helps AI coding agents make websites and apps that do not all look the same.
> It is a folder of design guides and checks that your agent reads and runs.

### Which AI tools does it work with?
> Claude Code, OpenAI Codex, Cursor, Grok Build, Gemini CLI, GitHub Copilot, Windsurf, Antigravity,
> Kiro and other tools that support Agent Skills. See [Install](#install).

### Do I need to install anything else?
> Python for the checks, and Chrome or Edge for screenshots. Without a browser, the skill tells you
> what it could not check. Node is needed only for avatars and photos.

### Will every site look the same?
> No. It chooses one of 16 styles to fit your product and the people who use it.

### Are the fonts, icons and photos free to use?
> It suggests free ones and tells you the licence of each.

### Can I use it on a project I already have?
> Yes. Show it a page or a screenshot and ask it to redesign or improve it.

## Contributing

Ideas, bug reports and changes are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) to start.
See what changed in [CHANGELOG.md](CHANGELOG.md), and who we thank in [CREDITS.md](CREDITS.md).

## Licence

[MIT](LICENSE). It is free to use, and what you build with it is yours.
