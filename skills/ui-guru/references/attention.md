# Attention: plan what is seen first, measure it, improve it

A page works when people see the right things in the right order. Do not guess: decide the order, build,
**measure where attention goes, change one thing, measure again, and keep only what helped.**

`attention_map.py` gives every element a share of the screen's attention and lists the likely first looks.
It is an **estimate** from the rendered page (contrast, colour, size, position, kind of element), not eye
tracking, and it knows nothing about meaning or faces. It is good at "is B better than A for this button?"
Never present a share as what real visitors did. More attention is not more clicks: that takes a live test.

## 1. Decide first (Step 5, one block per screen)

```
Main thing:    <the one action or fact this screen must land>
First looks:   <1st> > <2nd> > <3rd>
Proof:         <the picture, product view or number that makes it believable>
May be missed: <what can be quiet>
```
A shop page: product > price > Add to cart. A dashboard: what changed > the item that needs work > its
button. A studio: what it offers > the work > book. If nobody named the main thing, infer it and say so.
Mark it in the markup with `data-attention="main"`, so the script measures the right element.

## 2. Measure (Step 8b, every screen that has a main thing)

```bash
python <skill>/scripts/attention_map.py index.html --save before
python <skill>/scripts/attention_map.py http://localhost:3000/pricing --save before     # a running app
```
Open the heatmaps at 1440 and 390 and read the first looks against your plan. `--screen 2` measures the
next screenful.

Then look yourself, five seconds per fresh screenshot: can you say what is offered, did your eye land on the
planned first look, is the next step obvious, what pulled you away? When your eye and the script disagree, say so
and trust your eye.

| It says | Usual cause | Fix, quietest first |
|---|---|---|
| `late`: the main action is not in the first five looks | too low, too pale, far from the reason to act | move it up under the promise; give it the one solid fill; space around it |
| `rival`: another button pulls as hard | two filled buttons | turn the second into a text link |
| `loud-side`: navigation or an avatar wins | a strong active state or a saturated avatar | tint instead of fill; calmer avatar |
| `headline`: the h1 is not in the first three | a picture or badge shouts over it | shrink or crop the picture; remove the badge; raise the type one step |
| `no-action` | the action is below the first screen | shorten the hero until it fits |
| `scattered` | everything has the same weight | pick the one thing; make the rest smaller or lighter |
| your eye: the picture wins but explains nothing | decoration larger than the message | swap it for the product, the work or proof |
| your eye: people hesitate at the button | vague label, hidden cost, no next step | name the outcome; say the cost and what happens next |
| your eye: a list is hard to scan | every row weighs the same | one cue per row: status, figure, picture or open state |

Dashboards and reading pages can be evenly spread on purpose. A warning you keep gets one line in the report.

## 3. The loop

1. Take the problem that costs most: the main thing first, then the headline, then the proof.
2. Change **one** thing. Prefer making the competitor quieter to making the winner louder.
3. `attention_map.py <page> --against before --no-image`. Keep the change only if the main thing gained, the
   headline is still in the first three looks, and it gained or held at **both** widths. Otherwise undo it.
4. Three changes at most. Then run `check.py` again: attention never buys a lint, contrast or layout failure.

**Stay inside the style.** A bigger share is not the goal by itself. No new accent colour, no glow, no pulsing,
no oversized button, no arrow pointing at it. If the plan already holds, stop: there is nothing to win.

**Moves that usually work:** start a line with the important word or figure; break one long sentence into
short lines; put the offer beside the price, where people already look; put the review beside the buy button;
fold a promo-code field behind a link; keep the total next to Pay; give each plan a one-line "best for".

## 4. Several versions of the first screen

When the hero is weak, or the user wants options, build two or three **different compositions** (picture left,
centred with the picture below, headline across the top), not three shades of one:

```bash
python <skill>/scripts/attention_map.py a.html b.html c.html --target ".hero .btn"
```
Use the numbers to drop the worst, then choose by eye between the rest: the best score in an ugly layout
loses. Delete the versions you do not keep.

## 5. Improving a site that already exists

1. Measure the current pages first (`--save original`), home page and the page where people buy or sign up.
2. List the problems, most costly first: **what is seen instead, what is missed, the one change, the file and
   line** (`project_map.py --where` finds it).
3. Work on a copy or a branch. One change, one measurement. Keep the words, brand and structure the user did
   not ask to change.
4. Show before and after: both heatmaps and one line each, such as "Book a table: from the sixth look to the
   second". Then follow `change-requests.md` before touching the other pages.

## 6. Real visitors, when the user has data

Analytics, recordings, support questions and test results beat the estimate every time.
- Say where it comes from and the dates. Keep "observed" and "estimated" apart in the report.
- Look for: going back and forth between options (add a "best for" line), scrolling back up (keep the choice in
  view), stopping at one field (fold it or explain it), a banner nobody sees (move the offer to the decision).
- Believe a problem when several visits show it, or two independent signs agree. One odd visit is not a pattern.
- Say what works too, and leave it alone.
- Never add recording, tracking or analytics code, and never send pages or recordings to a service, without the
  user's clear yes.

## 7. Report

Per screen: the main thing, its place in the first looks before and after, what you changed, what you tried and
undid. Call it an estimate.
