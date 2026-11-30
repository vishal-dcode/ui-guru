# Copy

Words are half the design. Write the copy before laying out a section: the layout follows what
there is to say. Plain, specific, in the client's voice; never the model's house voice.

## 1. Headings (house rule 1 lives here)

- **No eyebrow labels.** Never a small kicker, tag, number or tracked capital label above a heading
  ("FEATURES", "Why us", "01 / Process", "Write."). Each section is one heading, then its text.
- **Features section:** a title, a subtitle (one or two sentences), then the content. Nothing above
  the title.
- Heading shapes that work (vary them on one page):
  - A plain sentence that says the point: "Your invoices, sent the day the job is done."
  - A verb and the thing: "Track every order from kiln to doorstep."
  - The name with a claim under it (the claim is the subtitle).
  - Two-tone: the point in ink, a second sentence in ink-2, same size ("Built for teams. Every
    workflow runs in one place." works only once per page).
  - One accent word in a serif italic inside a sans heading (once per page).
- Caps: two-fragment headings "X. Y." at most once per page; number-pair headings ("Four projects,
  four problems") never; question headings at most once.
- Sentence case for headings and buttons (title case only when it is the client's house style).
- Headline length: hero 4 to 10 words; section headings 3 to 9 words.

## 2. Body, subtitles, microcopy

- Subtitles say what the reader gets and how, in one or two sentences, max 56ch per line.
- One idea per paragraph; 1 to 3 sentences in marketing sections.
- Concrete nouns and numbers from the brief. If the brief lacks the fact, write a plainer line,
  never an invented specific.
- Write every microcopy string: button labels, empty states, errors, confirmations, tooltips,
  placeholders, 404. They are in the same voice as the hero.
- Buttons: verb + object, the result of clicking. "Start free trial", "Book a table", "Download the
  report", "Create invoice". Never "Submit", "Click here", "Learn more" three times in a row ("Read
  the case study" instead). Secondary links say where they go.
- Errors say what happened and how to fix it, without blame: "That card was declined. Try another
  card or contact your bank."
- Empty states: what is empty + what to do ("No invoices yet. Create one and it shows up here.").
- Confirmations: what happened + what is next ("Booked for Fri 14 Mar, 7:30 pm. We emailed the
  details to you.").

## 3. Tone registers (pick from the intake answer, then hold it)

| Register | Sounds like | Fits |
|---|---|---|
| Plain expert | short, exact, technical words used correctly | developer tools, infrastructure, B2B |
| Warm host | first person plural, welcoming, sensory but factual | hospitality, food, studios, local business |
| Confident editor | measured sentences, strong verbs, some long lines | editorial, culture, reports, agencies |
| Friendly guide | second person, encouraging, simple words | consumer apps, education, health |
| Quiet luxury | few words, no adjectives of praise, facts of craft | fashion, jewellery, hotels, architecture |
| Playful | wordplay in microcopy only, energetic verbs | games, youth brands, communities |
| Precise finance | numbers first, careful claims, no hype | banking, payments, insurance |

The register is chosen per client. Never one warm, wry, slightly literary voice for everyone.

## 4. Page structure from the reader's questions

Order sections by what the reader asks next, not by a template:
1. What is it and is it for me? (hero)
2. How does it work / what do I get? (show the product or the offer)
3. Why trust it? (real proof: customers, numbers with sources, press, guarantees)
4. What does it cost / how do I start? (pricing, booking, contact)
5. What about my worry? (FAQ from real objections)
6. Do it. (final CTA, footer)

Skip any step the brief has no material for, rather than filling it with invented proof.

## 5. Filler and model-writing tells (avoid; `scripts/ui_lint.py` flags the countable ones)

Filler is a word or line doing the job a fact should do. The cure is always the fact: what it
does, how much, for whom, by when. A synonym is not a cure.

**Filler words, by what to write instead:**

| Write instead | Words |
|---|---|
| what it actually does | elevate, unlock, unleash, empower, supercharge, turbocharge, streamline, revolutionise, reimagine, leverage, harness, spearhead, foster, embark, delve |
| the quality you can measure | seamless, effortless, powerful, robust, cutting-edge, state-of-the-art, world-class, best-in-class, next-level, next-generation, game-changing, revolutionary, transformative, unparalleled, unrivalled, unmatched, innovative, holistic |
| the plain noun | tapestry, testament to, realm, beacon, paradigm, synergy, myriad, plethora, interplay, game-changer, multifaceted |
| the detail, shown rather than praised | meticulous, intricate, bespoke, nestled, boasts (for "has"), garner |

A word stays when it is literal in the trade (a harness for climbing, a bespoke suit, a seamless
knit, a robust statistical method) and when it is part of the client's own name.

**Stock lines** (the lint flags the ones marked *):
- Openers: "In today's fast-paced world"*, "Meet X, your AI-powered Y"*, "Introducing X" as the
  whole headline.
- Promises with nothing inside: "Take your X to the next level"*, "Your X, reimagined"*, "Get
  started in minutes"*, "in just a few clicks"*, "Unlock the power of…"*.
- Proof without proof: "Trusted by teams worldwide"*, "Loved by thousands"*, "Join thousands
  of…"*, a logo strip of companies that never agreed to appear.
- Scope claims: "all-in-one platform"*, "Designed for teams of all sizes"*, "Integrates with the
  tools you already use"*, "The future of X is here"*.
- Closers: "Ready to get started?"*, "What are you waiting for?"*.

**Sentence habits:**
- A trailing clause that grades itself (", making every launch a breeze").
- Asking a question and answering it straight away ("Why does it matter? Because time is money.").
- A colon held back for a reveal ("We kept one promise: speed").
- "Serves as", "stands as" and "plays a vital role in" where "is" will do.
- Em dashes in every paragraph, exclamation marks in body copy, emoji as bullets.
- Worn-out metaphors: journey, ecosystem, hub, landscape, "in the X space".

**Page-level habits:**
- Praising our own manner: honest, genuinely, truly, thoughtful, intentional, carefully.
- Made-up precision used as decoration: a batch number, an oddly exact time of day, a fake
  version string. The same goes for suspiciously round results (10×, 99.9%, "2 hours saved").
- Every feature named as a noun plus "AI" ("AI Insights", "Smart Assist").
- "Get started" on every button on the page, whatever each one does.
- Contrast framing used more than twice per page ("isn't X, it's Y", "rather than", "without the").
- Lists of negatives ("No setup, no contracts, no surprises").
- A wry one-liner closing every paragraph, and a poetic sign-off in the footer.
- Testimonials that all have a number, a punchline and the same length.
- Stand-in names nobody chose: Acme Corp, Globex, John Doe and Jane Smith, Alex Rivera, a team
  where everyone is Alex, Jordan or Taylor. Pick names that fit the client's market and mark
  them as placeholders.
- The page narrating itself ("Below you'll find", "Here are three reasons").
- A copyright year that is out of date.

**Swapping one habit for another:** removing a habit tends to grow its neighbour. Em dashes become
comma splices, hype becomes calm-virtue words, threes become pairs everywhere. Check the
replacement as hard as the original.

## 6. What may be assumed, what may not

| May assume (state it in the report) | Never invent |
|---|---|
| section order, layout, the visual approach | customer names, logos, testimonials, quotes |
| draft marketing copy built from the brief's facts | numbers: users, revenue, ratings, uptime, savings |
| microcopy (buttons, errors, empty states) | awards, press mentions, certifications, partners |
| placeholder people for UI mockups (marked, local DiceBear avatars, names fitting the market) | prices, opening hours, addresses, phone numbers |
| neutral sample data inside product mockups | team members, founding stories, years in business |

Unknown facts become visible tokens (`[Price]`, `[Opening hours]`) or the section is left out; every
token is listed in the report.

## 7. Formatting details

- Curly quotes and apostrophes, real ellipsis (…), en dash for ranges (Mon–Fri, 9–17), non-breaking
  space between number and unit, × for dimensions, proper minus sign (−) in negative figures.
- Dates in the audience's format; times with the locale's convention.
- Numbers: digits for 10+ and for all data; thousands separators by locale.
- Links describe their destination; no bare URLs in body copy.
- Copyright: "© <current year> <Legal name>".
