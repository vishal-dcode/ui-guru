# Icons

One library per page, chosen for the style, drawn at one stroke weight that matches the type.
Icons support words, and replace them only for controls with a conventional icon whose subject the
context names (previous / next, close, more, add, refresh, view modes...). The decision rule for
each button, icon only, icon + label or words: `components.md` section 2.

## 1. The approved libraries

| Library | Licence | Set | Character | Packages (checked Nov 2026) |
|---|---|---|---|---|
| **Phosphor** | MIT | 1,512 icons × 6 weights: Thin, Light, Regular, Bold, Fill, Duotone | the most versatile premium set; weights match any type weight | `@phosphor-icons/react` (use `…Icon` names, e.g. `ArrowRightIcon`; RSC: `@phosphor-icons/react/ssr`), `@phosphor-icons/vue`, `phosphor-svelte`, `@phosphor-icons/web` (CDN), `@phosphor-icons/core` (raw SVG) |
| **Iconoir** | MIT | 1,600+ icons, 1.5px stroke (adjustable) | light, elegant, slightly rounded | `iconoir-react`, `@iconoir/vue`, `iconoir` (CSS/SVG) |
| **Hugeicons (free)** | MIT | about 6,100 free icons in Stroke Rounded | friendly, modern, large range for product UI | `@hugeicons/react` + `@hugeicons/core-free-icons` (also `/vue`, `/svelte`) |
| **Tabler** | MIT | 5,900+ icons, 2px stroke (adjustable) | technical, consistent, good for dashboards | `@tabler/icons-react`, `-vue`, `-svelte`, `@tabler/icons-webfont` |
| **Material Symbols** | Apache 2.0 | variable font: FILL, wght 100 to 700, GRAD, opsz; Outlined / Rounded / Sharp | Material-flavoured, best for Soft Expressive | Google Fonts CSS, `material-symbols` (font), `@material-symbols/svg-400` |
| **Remix Icon** | Apache 2.0 | 3,000+ in line and fill | neutral, good line/fill pairs | `remixicon` |
| **Radix Icons** | MIT | 300+ at 15×15 | crisp tiny UI icons for dense apps | `@radix-ui/react-icons` |

Paid upgrades when the client licenses them: Central Icon System, Streamline, Untitled UI Pro icons,
Nucleo.

## 2. Not allowed

- **react-icons** (a grab-bag of mixed sets that leads to mixed styles and big bundles).
- Mixing two libraries on one page (brand logos excepted).
- Emoji as icons or bullets, and 3D emoji or 3D icon packs as pictures (use a line icon in a tinted tile).
- Font Awesome free as the main set (dated, generic), Ionicons, Feather (unmaintained; Lucide forked it).
- **Lucide** as a deliberate choice: it is the shadcn default seen on every template. Keep it only
  when the project already uses it throughout (say so in the report); otherwise swap to Phosphor or
  Hugeicons (`components.json` `iconLibrary` can be changed for new shadcn components).
- Apple SF Symbols on the web (Apple's licence forbids it outside Apple platforms).
- Icons in coloured circles above every card title.

## 3. Choosing by style

| Style | Library and weight |
|---|---|
| Swiss Minimal | Phosphor Regular or Iconoir |
| Dark Precision | Phosphor Light/Regular at 16px, or Hugeicons Stroke Rounded |
| Editorial Warm | very few; Iconoir (stroke 1.25) or Phosphor Light |
| Warm Glow | Phosphor Regular/Bold, or Hugeicons Stroke Rounded |
| Glass Depth | Phosphor Fill/Duotone in lit tiles, Regular elsewhere; or Hugeicons |
| Grain Atmosphere | Iconoir or Phosphor Thin/Light |
| Playful Pop | Phosphor Bold/Fill, or Hugeicons Stroke Rounded at stroke 2 |
| Bold Kinetic | Phosphor Bold, or custom drawn arrows and brackets |
| Soft Expressive | Material Symbols Rounded (filled = selected) |
| Luxury Quiet | almost none; Iconoir at stroke 1 or Phosphor Thin |
| Technical Line | Phosphor Light or Iconoir at 1.5px to match the drawings |
| Soft Organic | Phosphor Light or Iconoir |
| Fintech Premium | Phosphor Regular/Duotone, or Hugeicons Stroke Rounded |
| Sticker Bold | Phosphor Bold/Fill, or illustrated icons |
| Dashboards (any style) | the style's pick at 16px; Tabler if the app needs a huge range |

## 4. Size and stroke

- Size to the text it sits with: icon ≈ 1.15 to 1.25 × the font size (16px text → 18 to 20px icon;
  13px nav → 16px icon). Standalone UI icons: 16 (dense), 20 (default), 24 (touch, mobile nav).
- Stroke matches the type weight: text 400 → stroke 1.5 (Phosphor Regular / Light at small sizes);
  text 500 to 600 → stroke 1.75 to 2 (Regular / Bold); thin display serif → Light or Thin.
- One weight across the page. Fill or Duotone only for selected/active states or lit tiles.
- Colour: `currentColor`, usually ink-2, ink on hover/active, accent only for the one highlighted
  state. Never multi-colour icons unless the set is Duotone by design.
- Strokes stay crisp: use icons at their design grid sizes (16, 20, 24, 32) or let the library
  scale strokes; avoid 17px or 22px with 1px strokes on 1x screens.

## 5. Alignment

- Next to text, align the icon to the first line (the `1lh` box method in layout.md section 6),
  never to the middle of a multi-line block.
- Gap icon → label: 6px at 13 to 14px text, 8px at 16px, 10px at 18px+.
- Leading icon in a button: padding on the icon side 2 to 4px smaller than the text side.
- Arrows that suggest movement ("→" on links) get a 2px nudge on hover, transform only.
- Chevrons in selects and accordions: 12 to 16px, ink-2, rotate on open (180deg, 200ms).

## 6. Install and use

**React / Next.js (Phosphor)**
```tsx
import { ArrowRightIcon, CheckIcon } from "@phosphor-icons/react";        // client components
// import { ArrowRightIcon } from "@phosphor-icons/react/ssr";            // server components
<ArrowRightIcon size={16} weight="regular" aria-hidden />
```
Set defaults once with `<IconContext.Provider value={{ size: 20, weight: "regular" }}>`.

**React (Hugeicons free)**
```tsx
import { HugeiconsIcon } from "@hugeicons/react";
import { ArrowRight01Icon } from "@hugeicons/core-free-icons";
<HugeiconsIcon icon={ArrowRight01Icon} size={20} strokeWidth={1.5} aria-hidden />
```

**Plain HTML**: inline the SVG (copy from the library's site or `@phosphor-icons/core/assets/<weight>/`)
so it inherits `currentColor` and needs no runtime; or the web package:
`<script src="https://unpkg.com/@phosphor-icons/web@2.1.2"></script>` then `<i class="ph ph-arrow-right"></i>`
(weights: `ph-light`, `ph-bold`, `ph-fill`, `ph-duotone`, `ph-thin`). Inline SVG is preferred for
production (no font flash).

**Material Symbols**: load only the axes and icons used:
`https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,300..500,0..1,0&icon_names=home,search,settings&display=block`
then `<span class="material-symbols-rounded" aria-hidden="true">home</span>`;
selected state: `font-variation-settings: "FILL" 1`.

## 7. Accessibility

- Decorative icons (next to a label): `aria-hidden="true"`.
- Icon-only buttons: `aria-label` on the button naming the action ("Previous month", not "caret
  left"), tooltip for sighted pointer users (`components.md` section 2).
- Status icons pair with text ("Paid", "Failed"), never colour or icon alone.
- Icons inside links underline-free; the link text carries meaning.

## 8. Brand and social logos

Use official press-kit SVGs or Simple Icons (CC0 SVG paths of brand logos; brand trademarks still
apply: use logos only to link to the brand or show real integrations/customers). Monochrome in
ink-2 for logo strips; full colour only in integration grids.
