# Direction: choosing the taste for this site

Taste is not one look. A bank, a bakery, a developer tool and a fashion label each have a right
answer, and the answers look nothing alike. This file turns the brief into one style and a few
dial settings. The style file then decides the details.

## 1. Read four things from the brief

1. **What the visitor came to judge.** Software: the product UI. A place: the room and the food.
   A service: the people and the work. A physical product: the object. Art or a brand: the mood.
   The hero shows that thing, not a mood picture of it.
2. **The feeling** (trust, energy, warmth, awe) and the **tone** (plain, playful, editorial, bold).
3. **The audience's taste level.** Designers and developers punish template moves hardest.
4. **The material available.** No photographs → a type-led or UI-led style, or designed
   placeholders the client replaces. Never fake photography of real people with AI.

## 2. The five dials (set each 1 to 5, write them in the plan)

| Dial | 1 | 3 | 5 |
|---|---|---|---|
| **Contrast** (type size ratio, ink vs ground) | quiet, small display | balanced | huge display, black on white or white on black |
| **Colour** | monochrome + one accent used rarely | neutral + accent | colour is the identity (fields of colour) |
| **Density** | very spacious (marketing, luxury) | standard | dense (dashboards, pro tools) |
| **Motion** | feedback only | entrance + hover + some reveals | pointer effects, scroll scenes, smooth scroll |
| **Ornament** (texture, grain, effects, illustration) | none, pure type and space | one texture or one effect | rich: grain + effect + objects (still one hero effect) |

Each style file sets its default dial values. Adjust by at most 1 step for the brief; changing more
means you picked the wrong style.

## 3. Pick the style

Use the table in `styles/index.md`. Rules:

- Pick one primary style. You may borrow one element from a second style (for example Swiss
  Minimal with Editorial Warm's serif italic accent word); write the borrowed element down.
- Never two "ornament 4+" styles mixed (glass + grain + 3D objects = noise).
- The style is chosen by audience and feeling first, by what is trendy never.
- If `.ui-guru/history.json` exists, do not repeat the previous build's style + fonts + accent
  combination.

## 4. What makes a direction memorable (one per site, named in the plan)

Pick exactly one **signature move** and execute it perfectly; everything else stays quiet:

- A type move: a headline set huge, a serif italic word inside a sans heading, two offset lines.
- A material move: grain, frosted glass, paper texture on a white or deep ground (never cream), halftone, a lit glow behind the product.
- An object move: one 3D object or line drawing that answers the pointer.
- A layout move: photographs overlapping giant type, an asymmetric split, a full-bleed product.
- A motion move: a hero that assembles once, a scroll scene, a cursor spotlight on a grid.

Two signature moves fight. Zero signature moves is a template.

## 5. Translate feeling into concrete choices

| Feeling | Type | Colour | Shape | Motion |
|---|---|---|---|---|
| Trust | grotesk or neo-grotesk, medium weight, tight headings | neutral ground, one deep accent | small radius 6 to 10, hairlines | fast, short, ease-out, little travel |
| Energy | wide or heavy display, big sizes | saturated accent or colour fields | big radius or sharp + bold | springy (bounce 0.1 to 0.25), pointer effects |
| Warmth | serif or humanist sans, softer weights | warm neutrals, earthy or food colours | soft radius 12 to 20 or square photographs | slower (300 to 600ms), gentle fades, Lenis |
| Awe | high-contrast serif or extended display | near monochrome, deep grounds | sharp or pill, generous space | slow reveals (600 to 1200ms), few moving parts |

## 6. Write the plan (before code)

```
Kind: <software | product | service | place | editorial | portfolio | store>
Feeling / tone: <..> / <..>
Style: <primary> (+ <borrowed element> from <second style>)
Dials: contrast <n> colour <n> density <n> motion <n> ornament <n>
Signature move: <one>
Hero: <composition> + <effect>
Sections: <id: one idea, its visual>, ...
```
