# Style atlas

Sixteen directions, each a complete rule set in its own file. Read only the one you pick.
A named trend (neo-brutalism, retrofuturism, liquid glass, dopamine colour...) is an accent on
one of these, not a style of its own: `references/trends.md` maps each trend to a base style.
Dials: Contrast / Colour / Density / Motion / Ornament (1 to 5).

| Style | File | Feel in one line | Best for | Avoid for | Dials C/Co/D/M/O |
|---|---|---|---|---|---|
| Swiss Minimal | `swiss-minimal.md` | Grid, grotesk, hairlines, nothing extra | B2B SaaS, agencies, docs, studios, tools | kids, food, nightlife | 3/1/3/2/1 |
| Dark Precision | `dark-precision.md` | Near-black, mono labels, real product UI, quiet glow | developer tools, AI infra, security, pro apps | warm local brands | 3/1/3/2/2 |
| Editorial Warm | `editorial-warm.md` | Big serif, warm paper, photographs and type collide | culture, non-profits, food, hospitality, publishing, studios | dense dashboards | 4/2/2/3/2 |
| Warm Glow | `warm-glow.md` | Dark ground lit by an ember glow, product mock in perspective | AI products, launches, creator tools | banks, medical | 4/3/2/3/3 |
| Glass Depth | `glass-depth.md` | Frosted layers, inner highlights, light through colour | consumer apps, music, OS-like products, wallets | text-heavy sites, legal | 3/3/2/3/4 |
| Grain Atmosphere | `grain-atmosphere.md` | Grainy mesh light fields, cinematic, few words | brands, studios, events, AI art, launches | data-heavy apps | 4/3/1/3/4 |
| Playful Pop | `playful-pop.md` | Bright colour, rounded shapes, characters, bouncy | consumer apps, education, games, kids, food delivery | finance, legal, luxury | 4/5/2/4/3 |
| Bold Kinetic | `bold-kinetic.md` | Huge type that moves, 3D objects that answer the pointer | creative tools, animation libs, agencies, events | conservative B2B | 5/3/2/5/3 |
| Soft Expressive | `soft-expressive.md` | Shape-morphing tiles, pastel tonal palettes, big radius | productivity and lifestyle apps, widgets, Android-first | luxury, editorial | 3/4/3/3/2 |
| Luxury Quiet | `luxury-quiet.md` | High-contrast serif, vast space, slow fades, monochrome | fashion, jewellery, hotels, real estate, cars | playful consumer | 4/1/1/2/1 |
| Technical Line | `technical-line.md` | Isometric hairline drawings, dotted grids, dither, specs | infra, hardware, APIs, research, data | lifestyle, food | 3/1/3/3/3 |
| Soft Organic | `soft-organic.md` | Earth tones, humanist type, soft photography, calm | wellness, health, beauty, sustainable goods, therapy | developer tools | 2/2/2/2/2 |
| Fintech Premium | `fintech-premium.md` | Deep grounds, crisp numbers, cards as objects, precise motion | banking, payments, crypto, insurance, finance apps | kids, crafts | 3/2/3/3/2 |
| Cinematic Dark | `cinematic-dark.md` | Coloured dark ground lit by one soft light, serif with an italic turn, glass only on floating controls | AI assistants and agents, media and creative tools, premium consumer apps | dense data apps, kids | 4/2/2/3/3 |
| Dopamine Play | `dopamine-play.md` | Saturated colour per list, chunky round numbers, springy checks, earned rewards | habit, to-do, fitness and learning apps, mobile-first products | enterprise, legal, luxury | 4/5/3/4/2 |
| Sticker Bold | `sticker-bold.md` | Thick outlines, sticker shapes, chunky display, loud colour | communities, NFTs and collectibles, games, merch, youth brands | enterprise, health | 5/5/3/4/4 |

## Quick picks by site kind

| Site kind | First choice | Second choice | Third choice |
|---|---|---|---|
| Developer tool / API | Dark Precision | Technical Line | Swiss Minimal |
| AI product | Warm Glow | Cinematic Dark | Dark Precision |
| AI assistant / agent app | Cinematic Dark | Dark Precision | Warm Glow |
| Mobile habit / to-do app | Dopamine Play | Soft Expressive | Playful Pop |
| B2B SaaS | Swiss Minimal | Dark Precision | Fintech Premium |
| Consumer app | Playful Pop | Glass Depth | Soft Expressive |
| Finance / bank | Fintech Premium | Swiss Minimal | Luxury Quiet |
| Agency / studio | Bold Kinetic | Editorial Warm | Swiss Minimal |
| Portfolio | Editorial Warm | Swiss Minimal | Grain Atmosphere |
| Restaurant / cafe / hotel | Editorial Warm | Soft Organic | Luxury Quiet |
| Fashion / jewellery | Luxury Quiet | Editorial Warm | Grain Atmosphere |
| Wellness / health | Soft Organic | Swiss Minimal | Soft Expressive |
| Non-profit / report | Editorial Warm | Swiss Minimal | Technical Line |
| Event / launch | Grain Atmosphere | Bold Kinetic | Warm Glow |
| E-commerce (general) | Swiss Minimal | Editorial Warm | Playful Pop |
| Hardware / device | Technical Line | Dark Precision | Luxury Quiet |
| Education / kids | Playful Pop | Soft Expressive | Sticker Bold |
| Community / game / collectibles | Sticker Bold | Playful Pop | Bold Kinetic |
| Dashboard / web app | Dark Precision (dark) or Swiss Minimal (light) | Fintech Premium | Soft Expressive |

## What every style file contains

Feel, signature moves, type (free picks + paid upgrades, sizes, tracking), colour tokens (OKLCH,
light and dark), shape (radius, borders, surfaces, shadows), layout and hero, imagery and
placeholders, icons, motion (intensity, hero effect, scroll, Lenis), component notes, and don'ts.
Values in a style file override the defaults in `typography.md`, `color.md`, `layout.md` and
`motion.md`; anything a style file does not mention follows those defaults.
