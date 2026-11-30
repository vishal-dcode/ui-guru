# Intake: the questions (Manual) and deciding alone (Auto)

## How to ask

- Use the client's question tool when it has one (Claude Code: one call holds up to 4 questions,
  2 to 4 options each, an "Other" answer is always added by the tool). Without one, print the
  questions as a numbered list with lettered options and stop.
- Each question must make sense on its own: the user may see only the dialog.
- Put the option you recommend first and add "(Recommended)" to its label. Recommend from the brief.
- Two rounds: round 1 = the core four, round 2 = the next two plus up to two follow-ups that the
  round 1 answers made relevant. Never more than three rounds in total.
- Skip a question whose answer is already certain (a stack read from `package.json` becomes a
  one-line confirmation inside another question's description, and its slot goes to a follow-up).
  The minimum of six still counts.

## The six that are always asked

### Q1. What are we making? (header: "Site")
"What is the website for, and which screens do you need?"
- Landing page (one long page: hero, sections, footer)
- Marketing site (home + about + pricing + contact, 4 to 6 screens)
- Product / web app UI (dashboard, lists, settings, auth, empty and loading states)
- Store / portfolio / editorial (catalogue or work grid + detail pages)

### Q2. Tech stack (header: "Stack")
"Which tech stack should the UI be built in?"
- Next.js + Tailwind v4 + shadcn (Base UI) + Motion (Recommended for apps and multi-page)
- Plain HTML + CSS + a little JS (Recommended for a single landing page, fastest, no build)
- React + Vite + Tailwind
- Vue / Nuxt, Svelte / SvelteKit, or Astro (they say which in Other)

### Q3. Target audience (header: "Audience")
"Who is the main audience?"
- Developers and technical teams
- Business buyers and decision makers (B2B)
- Everyday consumers (B2C)
- Creative / design-literate people, or luxury buyers

### Q4. The feeling (header: "Feeling")
"In the first three seconds, what should visitors feel?"
- Trust and calm precision ("this team is serious")
- Excitement and energy ("I want to try this now")
- Warmth and craft ("made by people who care")
- Awe and desire ("this is premium")

### Q5. Tone of voice (header: "Tone")
"What tone should the words and the design speak in?"
- Plain and confident (short sentences, facts, no hype)
- Friendly and playful (warm, light humour in small places)
- Editorial and refined (considered, a little literary, serif-friendly)
- Bold and direct (big claims backed by proof, punchy)

### Q6. Style direction (header: "Style")
"Which visual direction fits best? (I can mix two closest ones)"
Offer the 3 styles from `styles/index.md` that best fit Q1 to Q5, plus "Choose for me".
Each option's description = the style's one-line feel + one signature move. Example options:
- Dark Precision (near-black, hairlines, mono labels, real product UI in the hero)
- Editorial Warm (big serif, warm paper, photographs lead, slow elegant motion)
- Choose for me (I pick the best fit and show you the Direction Card)

When the question tool supports previews, show a tiny ASCII sketch of each style's hero.

## Follow-ups (add when relevant, up to two per round)

| Ask when | Question | Options |
|---|---|---|
| Brand unknown | "Do you have brand assets I must use?" | Logo + colours / Logo only / Nothing yet, design it / I will send them later |
| Motion unclear | "How much motion do you want?" | Subtle (UI feedback only) / Balanced (hero entrance + hover + a few reveals) / Expressive (pointer effects, scroll scenes, smooth scroll) |
| Theme unclear | "Light, dark, or both?" | Light / Dark / Both with a toggle / Follow the system |
| Product page | "Should I show the product in device mockups?" | Yes, laptop + phone / Browser window only / Phone only / No mockups |
| Fonts | "Do you own licences for any paid fonts?" | No, use free premium fonts / Yes (name them) / Suggest paid upgrades only |
| References | "Any sites you love or want to avoid looking like?" | Free text via Other / No references |
| Content | "Is the copy ready?" | Yes, I will paste it / Write it for me from my notes / Use marked placeholders |
| Density (apps) | "How dense should data screens be?" | Comfortable / Compact / Very dense (pro tool) |
| Audience = global | "Which languages or right-to-left scripts must it support?" | English only / Multiple LTR / Includes Arabic, Hebrew, Urdu |
| Conversion | "What is the one action a visitor should take?" | Sign up / Book or buy / Contact or demo / Read or explore |

## Turning answers into decisions

| Answer | Leads to |
|---|---|
| Developers + Trust | Dark Precision or Swiss Minimal; mono accent font; motion 2; product UI hero |
| Business buyers + Trust | Swiss Minimal or Fintech Premium; proof near the CTA; motion 2 |
| Consumers + Excitement | Playful Pop or Bold Kinetic; colour; motion 4; pointer effect in hero |
| Consumers + Warmth | Editorial Warm or Soft Organic; photographs; motion 2 to 3; Lenis on |
| Creative + Awe | Bold Kinetic, Editorial Warm, or Grain Atmosphere; big type; motion 4 |
| Luxury + Awe | Luxury Quiet; serif display; slow, long fades; motion 2; Lenis on |
| AI / tech product + Excitement | Warm Glow, Glass Depth, or Dark Precision; one hero effect |
| Plain tone | Short headings that name the thing; no exclamation; numbers with units |
| Playful tone | Humour only in microcopy; rounded shapes; one mascot or object max |
| Editorial tone | Serif display, long measure for text, italic accents used once |
| Bold tone | Display size one step larger, heavy weight on 1 to 3 words only |

## Deciding alone ("Select best on its own")

Infer each answer in this order and write the result into the Direction Card.

1. **Site type** from the brief's nouns ("landing page", "store", "dashboard", "portfolio").
   Unclear: a landing page for a product, a marketing site for a company.
2. **Stack** from the project files (`references/stacks.md`). Empty folder: plain HTML for one page,
   Next.js for anything with more than three screens or app UI.
3. **Audience** from the product: developer tools and APIs → developers; HR, finance, sales tools →
   business buyers; food, fashion, fitness, travel, apps for daily life → consumers; studios,
   agencies, portfolios, galleries → creative; jewellery, hotels, cars, real estate → luxury.
4. **Feeling** from the category: money, health, security, legal → trust; games, social, events,
   creator tools → excitement; food, craft, local places, non-profits → warmth; luxury and
   flagship products → awe.
5. **Tone** follows feeling: trust → plain; excitement → bold or friendly; warmth → friendly or
   editorial; awe → editorial.
6. **Style** with `direction.md`; avoid the style used on the previous project if
   `.ui-guru/history.json` exists in the workspace (create it after the build:
   `{ "builds": [{ "date": "YYYY-MM-DD", "style": "...", "fonts": [...], "accent": "..." }] }`).
7. **Motion** from the style's intensity. Smooth scroll on for marketing, editorial and portfolio
   sites; off for apps, dashboards, docs and anything with long forms.
8. **Mockups** on when the product is software and the client has no screenshots.

Never ask "are you sure?" in Auto mode. Never stop to confirm the Direction Card. Do list every
assumption in the final report.
