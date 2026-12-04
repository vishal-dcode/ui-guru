# Typography

Type carries most of a site's identity. Choose it first, set it precisely, load it fast.

## 1. How many fonts

| Situation | Families | Example |
|---|---|---|
| Default | **2**: one display/text family + one contrast family (mono, serif or sans) | Geist + Geist Mono; Instrument Serif + Switzer |
| Strong single voice | **1** family, several weights or a variable axis | GSAP uses one display face for everything |
| Editorial with code or data | **3** maximum: display serif + text sans + mono | Gambetta + General Sans + JetBrains Mono |

- Never more than 3 families. Never two sans faces that look alike (Satoshi + General Sans).
- Weights per family: 2 to 3 (e.g. 400, 500, 600). A variable font counts as one file; still use
  at most 3 named weights in the UI.
- An accent face (serif italic word in a sans heading, a script tag) counts as a family and is used
  once or twice per page.
- Measured on real award-level sites: Linear (Inter Variable + Berkeley Mono), hairline (Geist +
  Geist Mono + Instrument Serif italic for one word), GSAP (one family: PP Mori), React Bits (Geist
  + Geist Mono), Walton report (compressed serif + serif + Mona Sans). Two is normal; three is the ceiling.

## 2. Sources and licences

| Source | Licence | Use on websites | Notes |
|---|---|---|---|
| **Fontshare** (Indian Type Foundry) | ITF Free Font License (FFL) | free for personal and commercial use | Load from Fontshare's CSS API or self-host. Never resell or redistribute the font files themselves inside a product. Confirm the current licence text at fontshare.com before shipping. |
| **Google Fonts** | SIL Open Font License (OFL) mostly | free, any use | `fonts.google.com`; or `next/font/google`; or self-host with `@fontsource` packages. |
| **OFL on GitHub** | OFL | free | Commit Mono, Departure Mono, Monaspace (GitHub), Velvetyne fonts (Le Murmure, Basteleur, Karrik, Terminal Grotesque). |
| **Collletttivo** | open-source (licence file per family) | free, read the family's licence | Absans and the collective's other open faces; self-host. |
| **Pay-what-you-want foundries** | foundry EULA | only after the client takes the licence | atipo (Archia, Round 8), some Gumroad releases. A €0 "personal" download is not a web licence. |
| **Free-font galleries** | none (an index, not a licence) | check each font's own page | Awwwards "Best Free Fonts", Free Faces (freefaces.gallery). Many entries are demos for personal use only. |
| **Paid foundries** | per-seat or web licence | only if the client owns a web licence | Klim, Grilli Type, Dinamo, Pangram Pangram, Commercial Type, Sharp Type, Swiss Typefaces, CoType. Pangram's free downloads are for personal use only. |

The skill never bundles font files. It links or installs them in the client's project.

**Licence rule for anything outside Fontshare and Google:** open the font's own download page and
look for the words "commercial use" and "web". "Free for personal use", "demo" and "trial" mean the
font may appear in a mock-up the client sees, never on a site that ships. Name the licence in the
report.

## 3. Never as the brand face (generic tells) and what to use instead

| Banned as brand face | Why | Use instead |
|---|---|---|
| Inter, Inter Tight | the default of every template and AI page | Geist, Switzer, Hanken Grotesk, Schibsted Grotesk, Onest |
| Roboto, Open Sans, Lato, Arial, Helvetica, system-ui stack | system defaults, no voice | Switzer, General Sans, Satoshi, Figtree |
| Poppins, Montserrat | overused geometric, low craft at text sizes | Satoshi, General Sans, Cabinet Grotesk, Plus Jakarta Sans (glass only) |
| Space Grotesk | the "tech startup" cliché | Geist, Bricolage Grotesque, Martian Mono for character |
| Playfair Display | the "elegant" cliché | Instrument Serif, Gambetta, Zodiak, Bodoni Moda, Fraunces |
| Outfit, Manrope as display | overused in AI-made pages | Bricolage Grotesque, Cabinet Grotesk, Chillax |

Inter may appear only when the client's brand already uses it (say so in the report).

## 4. The library (free, premium-grade)

### Sans: neutral to neo-grotesk (trust, precision)
| Font | Source | Weights / axes | Best in |
|---|---|---|---|
| Switzer | Fontshare | 100 to 900 + italics | Swiss Minimal, Fintech, Luxury text |
| Geist | Google | variable 100 to 900 | Dark Precision, Technical Line, dev tools |
| Hanken Grotesk | Google | variable 100 to 900 | Swiss Minimal, editorial text |
| Schibsted Grotesk | Google | variable 400 to 900 | news, editorial UI, Swiss |
| Onest | Google | variable 100 to 900 | apps, fintech, dark UI |
| Mona Sans | Google / GitHub | variable weight + width | editorial text, expressive widths |
| General Sans | Fontshare | 200 to 700 + italics | almost any; Warm Glow, Soft Organic text |
| Satoshi | Fontshare | 300 to 900 + italics | Fintech, Glass, Playful text, Warm Glow |

### Sans: with character (energy, personality)
| Font | Source | Notes |
|---|---|---|
| Bricolage Grotesque | Google | optical size axis; heavy weights are lively; Playful, Bold, Warm Glow |
| Cabinet Grotesk | Fontshare | quirky grotesk, great at 800+ |
| Clash Display / Clash Grotesk | Fontshare | sharp display; Bold Kinetic, Glass display |
| Chillax | Fontshare | rounded-geometric, friendly |
| Supreme | Fontshare | strong geometric; Bold Kinetic |
| Figtree | Google | friendly geometric text; Soft Expressive, Organic |
| Pally, Chubbo, Tanker, Boxing | Fontshare | playful/heavy display; Playful, Sticker |
| Syne | Google | wide extra bold; artsy |
| Unbounded, Panchang | Google / Fontshare | wide display; use for short words only |
| Archivo | Google | variable width 62 to 125; condensed or expanded |
| Big Shoulders Display | Google | condensed, sporty |
| Ranade | Fontshare | calm humanist sans with sharp terminals; editorial UI, studios |
| Absans | Collletttivo | squarish modern grotesk; portfolios, tech-culture brands |
| Nohemi, Archia, Round 8 | free or pay-what-you-want (check) | geometric display with personality; check the licence first |

### Display: condensed and poster (the 2025 big-type look)
Award sites lean on big-personality display type: a condensed or poster face set huge, against a
calm text sans. Use one per site, at 72px and up, for a few words.

| Font | Source | Notes |
|---|---|---|
| Big Shoulders Display, Archivo (width 62) | Google | the safe, fully open choices |
| Tanker, Boska | Fontshare | heavy condensed sans / sharp serif display |
| Humane, Mango Grotesque, Thunder | free downloads (check the licence) | very tall condensed sans; posters, sports, launches |
| Galgo Condensed, Unique | free downloads (check the licence) | expressive condensed; fashion, culture |

Rules: tracking 0 to -0.01em (condensed faces are already tight), line height 0.85 to 0.95, never
below 48px, never for body or buttons, and always with a text face that is calm (Satoshi, Switzer,
General Sans, Geist).

### Serif
| Font | Source | Character | Best in |
|---|---|---|---|
| Instrument Serif | Google | condensed, elegant, has italic; display only | Editorial, accent italic word anywhere |
| Gambetta | Fontshare | sharp, literary, text + display | Editorial |
| Zodiak | Fontshare | high contrast, display | Editorial, Luxury |
| Boska | Fontshare | sharp high-contrast display | Luxury, Editorial |
| Sentient, Erode, Rowan, Recia | Fontshare | text-to-display serifs, warm | Editorial, Organic |
| Fraunces | Google | soft, optical size + SOFT + WONK axes | Organic, warm brands |
| Newsreader, Literata, Source Serif 4 | Google | text serifs with optical sizes | long reading |
| Bodoni Moda | Google | Didone, opsz axis | Luxury |
| Gloock, Young Serif | Google | chunky display serifs | Organic, editorial headlines |
| Cormorant Garamond | Google | delicate display only (never below 24px) | Luxury |

### Mono
| Font | Source | Notes |
|---|---|---|
| Geist Mono | Google | clean, pairs with Geist |
| JetBrains Mono | Google | code-first, ligatures optional |
| Martian Mono | Google | wide, characterful labels |
| Fragment Mono | Google | Helvetica-like mono |
| IBM Plex Mono | Google | technical, pairs with Plex Sans |
| Commit Mono, Departure Mono | OFL (GitHub) | Commit: neutral code; Departure: pixel-retro labels |
| Azeret Mono | Google | geometric labels |
| Disket Mono, Heming | free downloads (check the licence) | grid-based display mono / variable mono for labels |

## 5. Pairings that work

| Pairing | Mood |
|---|---|
| Geist + Geist Mono | precise developer product |
| Switzer + Instrument Serif (italic accent) | Swiss with one human moment |
| Instrument Serif (display) + Hanken Grotesk | modern editorial |
| Gambetta + General Sans | literary, warm studio |
| Zodiak + Switzer Light | refined, luxury-adjacent |
| Fraunces (SOFT 100) + Figtree | gentle wellness |
| Bricolage Grotesque 800 + Satoshi | playful consumer app |
| Clash Display + Satoshi + JetBrains Mono | bold tech launch |
| Satoshi + Geist Mono | warm AI product |
| Bodoni Moda + Syne | fashion, gallery |
| Cabinet Grotesk 900 + General Sans | loud community brand |
| Onest + Martian Mono | modern fintech/dev |
| Satoshi 700 (display, -0.03em) + Satoshi 400 | one-family modern minimal; the safest bold look |
| Tanker or Big Shoulders (huge) + Satoshi | poster launch, sports, events |
| Ranade + Geist Mono | calm studio, design tools |
| Boska (display) + Switzer | bold editorial with a sharp serif moment |

## 6. Paid upgrade map (offer when the client licenses fonts)

| Free choice | Paid upgrade |
|---|---|
| Switzer, Hanken, Geist | Söhne (Klim), Suisse Int'l, ABC Diatype, Neue Haas Unica |
| General Sans, Satoshi | PP Neue Montreal, Aeonik, ABC Whyte |
| Instrument Serif, Gambetta | PP Editorial New, Tiempos Headline, GT Super |
| Zodiak, Boska, Bodoni Moda | Canela, Ogg, Saol, GT Sectra |
| Fraunces, Young Serif | Recoleta, GT Alpina, Cooper |
| Clash Display, Supreme | PP Mori, ABC Monument Grotesk, GT Flexa |
| Geist Mono, JetBrains Mono | Berkeley Mono, Söhne Mono, GT America Mono |
| Bricolage, Cabinet Grotesk | GT Walsheim, GT Maru, PP Right Grotesk |

## 7. The scale

Use a fluid scale with `clamp()`; desktop ratio about 1.25 to 1.333 for UI, up to 1.5 for display.

| Role | Desktop | Phone (390) | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| Display / h1 | 56 to 96 (style decides; editorial up to 200) | 36 to 48 | 500 to 600 (serif 300 to 400) | 0.9 to 1.05 | -0.02 to -0.045em |
| H2 | 36 to 56 | 28 to 36 | 500 to 600 | 1.05 to 1.15 | -0.02 to -0.03em |
| H3 / card title | 20 to 24 | 18 to 20 | 500 to 600 | 1.25 | -0.01em |
| Lead / sub | 18 to 22 | 17 to 18 | 400 | 1.5 | -0.005em |
| Body | 16 to 18 | 16 | 400 | 1.55 to 1.7 | 0 |
| UI / label | 13 to 15 | 13 to 14 | 500 | 1.3 | 0 |
| Small / legal | 12 to 13 | 12 to 13 | 400 | 1.4 | 0 to 0.01em |
| Mono label | 11 to 12 | 11 to 12 | 400 to 500 | 1.3 | 0.02 to 0.06em |

- **Tracking follows size:** the bigger the type, the tighter (about -0.022em at 64px, -0.035em at
  84px, -0.045em at 120px+). Body text is never tracked. Uppercase text gets +0.04 to +0.12em,
  and uppercase is allowed only for mono labels, wordmarks and tiny navigation in luxury styles.
  Never for section eyebrows (house rule 1).
- **Small headings get no tight tracking.** The tracking tokens in `foundation.css` are for display
  sizes. Below about 24px (card titles, chat titles, sidebar headings, a logo wordmark) use 0 to
  -0.01em; with a condensed serif such as Instrument Serif keep 0 to -0.01em at every size.
  `layout_probe.py` warns on `tracking` when text under 24px is tighter than -0.02em.
- **Line height falls as size rises** (body 1.6, h2 1.1, display 0.95).
- Example fluid tokens:
```css
--t-display: clamp(2.5rem, 1.2rem + 4.8vw, 5.5rem);
--t-h2: clamp(1.875rem, 1.3rem + 2vw, 3rem);
--t-h3: clamp(1.15rem, 1.05rem + 0.4vw, 1.375rem);
--t-lead: clamp(1.0625rem, 1rem + 0.3vw, 1.25rem);
--t-body: 1rem; --t-ui: 0.875rem; --t-small: 0.8125rem; --t-mono: 0.75rem;
```

## 8. The small details

- `text-wrap: balance` on headings (up to 6 lines), `text-wrap: pretty` on paragraphs (no orphans).
- Measure: body 60 to 72ch (`max-width: 68ch`), leads 52 to 60ch, captions 40ch.
- Muted text is never below 4.5:1. Use weight and size for hierarchy before grey.
- Two-tone headings: a span in `--ink-2` for the second sentence, same size, same weight.
- Numbers that change or align: `font-variant-numeric: tabular-nums`. Prices: `tabular-nums` +
  smaller currency sign. Phone numbers, codes: `slashed-zero` in mono.
- A number never breaks from its unit: `12&nbsp;GB`, `€&nbsp;40`, `3&nbsp;min`.
- Curly quotes and apostrophes (’ “ ”), real ellipsis (…), en dash for ranges (9–5), × for dimensions.
- Links in text: `text-decoration-thickness: 1px; text-underline-offset: 0.2em;` colour at 40%
  that goes to 100% on hover; never only colour to mark a link.
- Optical sizes: set `font-optical-sizing: auto` for fonts with an `opsz` axis (Fraunces,
  Newsreader, Bodoni Moda, Bricolage).
- Stylistic sets when the face offers better alternates (e.g. Geist `ss01`; check the specimen).
- `-webkit-font-smoothing: antialiased` only on dark grounds (light text looks too heavy otherwise).
- `hyphens: auto` with the right `lang` for narrow columns in long-form text, never in headings.
- `::selection { background: color-mix(in oklch, var(--accent) 25%, transparent); color: inherit; }`
- Italic: real italic files, never synthesized (`font-synthesis: none`).
- Headings never end with a full stop except two-sentence headings and deliberate editorial voice.
- Never all-caps paragraphs; never justify text on the web; never centre more than 3 lines.

## 9. Loading (fast, no flash, no layout shift)

- **Fontshare CSS API:**
  `<link rel="preconnect" href="https://api.fontshare.com" crossorigin>`
  `<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700&f[]=gambetta@400,500&display=swap">`
  Family names in CSS: `"Satoshi"`, `"Gambetta"`, `"General Sans"`, `"Cabinet Grotesk"`.
- **Google Fonts:** one request, only the weights used:
  `https://fonts.googleapis.com/css2?family=Geist:wght@400..600&family=Geist+Mono:wght@400;500&display=swap`
  In Next.js use `next/font/google` (self-hosts, adds metric-matched fallbacks automatically).
  Fontshare fonts in Next.js: download the woff2 from Fontshare and use `next/font/local`.
- **Self-host** for production when possible: woff2 only, subset to the needed scripts,
  `font-display: swap` for text (or `optional` for very fast pages), preload only the one display
  file used above the fold.
- **Fallback metrics** to stop layout shift: define a fallback face with `size-adjust`,
  `ascent-override`, `descent-override` (or let `next/font` / Fontaine generate it):
```css
@font-face { font-family: "Satoshi Fallback"; src: local("Arial"); size-adjust: 101%;
  ascent-override: 92%; descent-override: 24%; line-gap-override: 0%; }
--font-text-stack: "Satoshi", "Satoshi Fallback", ui-sans-serif, system-ui, sans-serif;
```
- Never load more than 4 font files above the fold. Check in the network panel.
