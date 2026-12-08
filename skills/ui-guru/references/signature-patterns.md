# Signature patterns: lists, menus and hero entrances

Recipes that make a site feel authored. Pick **one per page**, and only where it shows content or state.
Most pages need none. Follow the style file's motion intensity, and never copy a named site's layout,
assets, words or timing: take the idea and rebuild it in the product's own system.

Every pattern must work by keyboard and touch, read well with motion off, and keep the page order.

## 1. Service and project lists

Start from a plain list that already works. A row is a link when it goes somewhere, a button when it opens
something in place. Title and summary are readable without hover.

| Pattern | Good for | What happens | Watch for |
|---|---|---|---|
| **Fold-out rows** | services with a short explanation | a press opens the row's detail panel | `aria-expanded`; the first row may start open |
| **Disclosure ledger** | dense, practical offers | a row opens to scope, price or deliverables | native `details`; no button inside `summary` |
| **Numbered rhythm** | a real sequence: process, chapters | large numerals set the order, copy stays compact | never number things that have no order |
| **Detail nudge** | technical services, features | arrow and meta shift a few px together | `transform` only; nothing needed hides on hover |
| **Pointer gallery** | image-led portfolios | one fixed preview changes with the active row | focus drives it too; on touch each row has its own picture |
| **Image shutter** | visual work with distinct results | the active row uncovers one picture | same on focus and tap; fixed space, no layout shift |
| **Offset arrival** | expressive studios | rows settle in from alternating sides | once, on first view; small offsets |
| **Stacking panels** | three to five related offers | the next panel slides over the last one | `position: sticky`; each panel fits the screen, else no sticky |
| **Depth reveal** | architecture, editorial | a row grows into a large picture with slight parallax | still picture when motion is reduced |
| **Mosaic expansion** | a few rich case studies | a tile grows into a focused view | a close button, and Back closes it |

Clarity first: fold-out, ledger or numbered. Pictures are the proof: gallery, shutter, stacking or mosaic.

## 2. Navigation

The header is quiet while people read; depth appears when they ask for it. Two to five links on a wide
screen stay visible links: do not hide them behind a menu for effect.

| Pattern | What changes | Good for | Not for |
|---|---|---|---|
| **Top-shell expansion** | the header bar grows down into the menu | compact marketing sites | many levels |
| **Push-down header** | the page moves down, links take the space | calm, simple sites | sticky tables, dense apps |
| **Button-grown drawer** | the menu grows out of its own button | minimal headers | when it would cover the close button |
| **Control morph** | a small control becomes a small menu | two to four items | long site maps |
| **Bottom dock** | a bottom control opens upward, in thumb reach | phone-first products | desktop-first sites |
| **Side push panel** | a panel enters, the page shifts aside | previews or filters | narrow screens |
| **Layered curtain** | two colour layers open, then the links | strong colour systems | restrained styles |
| **Full stage** | the page steps back, links take the screen | portfolios, editorial | docs, tools, unsaved work |
| **Page shelf** | the page slides to show destinations behind it | small portfolios | deep sites |
| **Diagonal stage** | page and menu share one angle | styles already using diagonals | grid-led styles |

- Opens and closes by pointer, touch, Enter and Escape. The close control stays visible at 320px.
- A menu that covers the page is a dialog: focus goes in, stays in, and returns to the button; the page behind does
  not scroll or jump. A small dropdown does not trap focus.
- It never covers an error, a consent banner or an unsaved-work warning.

## 3. Hero entrances

One at most. The headline is in the first paint, or readable within 600ms.

| Family | What happens | Good for |
|---|---|---|
| **Mark to page** | the mark resolves, then makes room | brand-led studios, launches |
| **Frame expansion** | a small frame widens into the product or picture | product demos, portfolios |
| **Type unmask** | one headline line rises through a mask | editorial, luxury |
| **Scale on scroll** | the hero picture eases down into the page | a real product visual |
| **Aperture** | a circle opens on the scene | cinematic styles |
| **Media window** | footage plays inside one shape | licensed footage, quiet layout |

**No preloader for show.** A loading moment is allowed only over a real wait, and the headline is there anyway.

## 4. Small details

- **Buttons:** one hover idea (arrow shift, fill travel, label swap). The hit area stays still.
- **Pictures:** a hover crop shows a detail or marks the selected one, never a random zoom.
- **Theme switch:** only when dark mode helps the people using it. Short change, choice remembered.

## 5. Check

- [ ] One pattern on the page, and it shows content, state or navigation.
- [ ] Same content by mouse, keyboard, touch, and with reduced motion.
- [ ] It does not outrank the main thing (`attention.md`).
