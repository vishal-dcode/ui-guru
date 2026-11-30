# Mockups and device frames

A mockup shows the product working, framed so the eye lands on the one thing it does. All frames are
original CSS in `<skill>/assets/mockups/devices.css` (preview: `devices.html`). No device photos, no
copyrighted device renders, no Apple marketing frames.

## 1. The frames

| Class | Frame | Use |
|---|---|---|
| `.mk-browser` | browser window: top bar with three dots (neutral, not traffic-light colours unless the style is playful), an address pill, hairline border, radius 12 | web apps, landing pages |
| `.mk-window` | desktop app window: title bar with centred title, sidebar slot | desktop software, editors |
| `.mk-phone` | modern phone: radius 44, bezel 10px, a dynamic-island pill, screen radius concentric (34) | mobile apps |
| `.mk-tablet` | tablet: radius 28, bezel 14px | tablet layouts, reading apps |
| `.mk-laptop` | laptop: screen with bezel 12px + a base with a notch cut, perspective-ready | hero compositions |
| `.mk-card` | floating card/panel with shadow (it floats) | UI fragments, widgets, notifications |
| `.mk-terminal` | terminal window, mono, dark | CLIs, install steps |

### Studio frames (product-shot realism)

Add these modifiers when the mockup is the hero image itself and should read like a product photo:
a metal edge drawn with a border gradient, thin bezels and small hardware details. They have no
logos, so no real device is copied.

| Class | Frame | Notes |
|---|---|---|
| `.mk-phone.mk-punch` | phone with a punch-hole camera, metal edge, side keys | radius 52, bezel 9 |
| `.mk-tablet.mk-slim` | slim tablet, landscape 1.52:1 (`.mk-portrait` for upright) with top keys | radius 40, bezel 16 |
| `.mk-laptop.mk-pro` | laptop: thin bezel, camera notch, dark base slightly wider than the lid | lid + base markup as `.mk-laptop` |
| `.mk-display` | desktop monitor, 16:9, black border, silver neck and foot (`.mk-dark` for a dark stand) | `<div class="mk mk-display"><div class="mk-screen">…</div><div class="mk-stand"></div></div>` |
| `.mk-keyboard` | plain keyboard (15 x 5 keys) for desk scenes | `--kb-w`, `--kb-bottom` place it |

### Scenes (where the device sits)

A frame on a blank page reads as a diagram. A frame in a scene reads as a product. Wrap the frame in
`.mk-scene` and pick one setting:

| Scene | What it draws | Pair with |
|---|---|---|
| `.is-soft` | flat studio grey | tablets, phones with bright screens |
| `.is-studio` | white sweep with a floor glow; a soft reflection under any `.mk-stand` | displays, phones |
| `.is-plinth` | the device standing on a concrete block (`<div class="mk-plinth is-ledge">` after the frame), hard light with a raking cast shadow and a contact shadow | laptops, a speaker, any object with a flat base |
| `.is-desk` | wall, then a desk top from `--desk-at` down; add `.mk-keyboard` | desktop displays |

Scene rules:
- **One device per scene, large.** The device fills 60 to 80% of the scene's width. If it is small
  in the middle of an empty field, it reads as a placeholder.
- **Size in container units.** Give the scene `container-type: inline-size` and an aspect ratio
  (4:3 or 16:10), then set `--mk-w` in `cqw` so the shot keeps its proportions at every width. A
  phone's `.mk-screen` is its own container; set `container-type: normal` on it if its content
  should size against the scene.
- **Screen content is a poster, not a UI dump.** One big moment: a ticket, a number, a wordmark, a
  lock screen over a photo. Large type, few elements, the brand colour once.
- **Light agrees.** The plinth's shadow rakes from the left, so floating cards in the same section
  cast to the right.
- Studio scenes are images: mark them `aria-label` on the scene and `aria-hidden` on decorative
  parts (keyboard, plinth).

Each frame: a hairline edge, ground-coloured bezel (dark bezel on light pages for phones), a shadow
because it floats (`--shadow-float` from foundation.css), and a `.mk-screen` slot that clips content
with the concentric radius. The screen holds real HTML UI, or a screenshot `<img>` the client supplies.

## 2. What goes inside

- **Real UI built in HTML**, using the site's own type, colours and icons, filled with plausible,
  specific sample data from the product's world (an invoicing app shows invoices with real-looking
  client names for that market, amounts, statuses). Placeholder people get local DiceBear avatars.
- Show one moment: the dashboard with one row highlighted, the editor mid-edit, the chart with a
  tooltip open. A cursor (SVG arrow) or a selection rectangle can point at the action.
- Crop with intent: show the part that matters at a readable size; let the rest fall off the frame
  edge or fade (eased gradient to ground) rather than shrinking everything to fit.
- Text inside mockups is at least 11px at the displayed size; if smaller, it is decoration and must
  be clearly secondary (or replaced with skeleton bars).
- Dark UI inside a light page (or the reverse) gives contrast; keep the brand accent consistent.

## 3. Compositions

| Composition | How |
|---|---|
| **Single framed screen** | browser frame, full container width, slight perspective (`rotateX(8deg)` settling to 0 on scroll, or tilt on pointer) |
| **Laptop + phone** | laptop centred, phone overlapping its lower right edge at 30 to 35% of laptop width, both sharing one light direction |
| **Cascade** | 3 screens offset diagonally (24 to 48px), back ones dimmed to 70% |
| **Floating fragments** | the main screen plus 2 to 3 `.mk-card` fragments (a notification, a chart, a comment) floating outside its edges at different depths (pointer parallax allowed) |
| **Phone row** | 3 to 5 phones in a row, the middle one raised 24px, showing a flow left to right |
| **Flow board** | screens as thumbnails in a grid with hairline connectors and labels (multi-screen deliverables) |
| **Isometric stack** | layers of UI separated in 3D (`rotateX(55deg) rotateZ(-45deg)` on a parent with `transform-style: preserve-3d`), for explaining architecture |
| **Hand-off crop** | a very large crop of one part of the UI (a button group, a chart) at 200%, edge-to-edge |

## 4. Framing rules

- One light source: all floating shadows fall the same way (down, slightly right or straight down).
- Perspective: `perspective: 1600px to 2400px` on the parent; rotations stay under 12deg so text
  remains readable; the frame settles flat on hover or as it scrolls into place.
- Background behind frames: the style's field (grain, glow, dot grid, tonal ground). Never a random
  stock desk photo.
- Leave breathing room: a frame never touches the section edge unless it bleeds off on purpose.
- Mobile: swap the laptop+phone composition for the phone alone, or the browser frame cropped to the
  important part; never shrink a desktop screenshot to 390px wide.
- Mark sample data: a small note in the report that mockup data is illustrative.

## 5. Mockup motion

- Entrance: the frame rises 24px and fades in (700ms ease-out); fragments follow with 80ms stagger.
- Living UI (motion 3+): one thing happens inside the screen on a loop (a row gets added, a cursor
  clicks, a chart point updates) every 3 to 5s, paused off screen and under reduced motion.
- Tilt toward pointer with `hero-effects/tilt.js` (max 6deg) for hero mockups only.
