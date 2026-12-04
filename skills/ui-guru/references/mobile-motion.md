# Mobile app interface and motion (web apps, PWAs, phone mockups)

Read this when the screens are a phone app: a mobile web app or PWA, an app shown in phone frames,
or the mobile layout of a product. The skill builds these on the web (HTML/CSS/JS or React); it does
not write native Swift or Kotlin, but the motion here follows how good native apps feel. Patterns
shared with desktop (morphs, stacks, tickers) are in `interaction-patterns.md`.

## 1. What makes an app feel native in a browser

- **Motion follows the finger.** Anything draggable moves 1:1 with the pointer while held, then a
  spring takes over from the release velocity. Never animate on a fixed curve after a gesture.
- **Springs, not durations.** Interface springs settle in 0.35 to 0.5s with bounce 0 to 0.15;
  playful products go to 0.3. Use `spring({duration, bounce})` from `motion.js` (or Motion's
  `type: "spring"`), and `springCSS()` for CSS `linear()` curves.
- **Everything is interruptible.** A sheet that is closing can be caught again; a tap during an
  animation retargets from the current position, never restarts.
- **Touch feedback on press, not on release.** Pressed controls dim or scale to 0.96 to 0.98 within
  one frame of touch-down (`:active` plus `touch-action: manipulation`), and spring back on release.
- **Safe areas and thumbs.** `env(safe-area-inset-*)` padding; primary actions in the bottom third;
  44 x 44px minimum targets; 8px minimum between targets.
- **No hover-only anything.** Phones have no hover; every hover reveal needs a tap path.
- **Stable layout.** Use `100dvh`, reserve space for the home indicator, never let the keyboard
  cover the focused field (scroll it into view, or move the composer above the keyboard).

## 2. Gestures (each with its keyboard and button path)

| Gesture | Use it for | Feel | Must also offer |
|---|---|---|---|
| **Tap** | the main way to do anything | press scale 0.97, release spring | keyboard Enter/Space |
| **Long press** | a secondary menu, preview, multi-select | 350 to 500ms hold; the item scales to 1.03 and lifts as the threshold nears; a subtle haptic tick on success where supported | a visible "More" button |
| **Swipe on a row** | complete, archive, snooze, delete | content follows the finger; an action colour and icon reveal underneath; past 40% width the action commits with a snap; a light haptic at the threshold | a checkbox or menu with the same actions |
| **Drag to reorder or move** | ordering lists, boards, moving to a day or folder | hold 250 to 400ms to pick up (lift shadow, scale 1.02), siblings make room on a soft spring; full rules in `interaction-patterns.md` section 12 | "Move up / Move down / Move to" in the item menu |
| **Pull to refresh** | refreshing a feed | rubber-band resistance (the content moves at ~0.5x the finger, less as it stretches); the indicator fills as you pull and spins once released | a refresh button, and auto-refresh |
| **Pan / drag a sheet** | bottom sheets, cards, maps | 1:1 while held, snap to the nearest detent using release velocity | a close button and Escape |
| **Flick / fling** | dismissing cards, carousels | velocity over ~0.5px/ms commits even a short drag | arrows or buttons |
| **Scrub** | timelines, sliders, dials, audio | value follows the finger; ticks pass under a fixed indicator; haptic per tick where supported | arrow keys, a text field for exact values |
| **Pinch** | photos, maps, canvases | scale around the pinch centre, clamp with rubber-banding | zoom buttons |

Thresholds: commit a swipe at 40% of width or 0.5px/ms release speed; snap back below. Rubber-band
past limits with `offset * 0.55 / (1 + offset / 400)` style easing so the edge feels soft.
Haptics on the web: `navigator.vibrate(8)` on Android only; never rely on it; never on iOS Safari.
Implementation helpers: `<skill>/assets/gestures.js` (`swipeRow`, `bottomSheet`, `longPress`);
drag to reorder or move: `<skill>/assets/drag.js` (`dragDrop`).

## 3. Bottom sheets and modals

- **Detents**: a sheet rests at 1 to 3 heights (peek about 25%, half, full minus the top inset).
  Dragging the grabber or the sheet header moves it; scroll content inside scrolls first and only
  drags the sheet when scrolled to the top.
- **Open**: rises on a spring (`spring({duration: 0.45, bounce: 0.08})`), the page behind dims to
  30 to 45% and, for full-height sheets, the page scales to 0.94 with its corners rounding, so the
  sheet reads as a layer on top.
- **Close**: drag down past 25% of its height or fling; otherwise snap back. Closing is faster than
  opening (about 70% of the time).
- **Two-step sheets** (choose, then confirm): the sheet's height morphs to fit the next step and the
  content cross-slides inside it with the morph rules; never stack a second sheet on a sheet.
- **Access**: `role="dialog"`, `aria-modal`, focus trapped while open, a visible close button,
  Escape closes, focus returns to the trigger.

## 4. Screen-to-screen transitions

- **Push / pop** (drill-down): the new screen slides in from the right 100%, the old one moves left
  about 25% and dims; back reverses it. Edge-swipe from the left goes back interactively.
- **Shared element** (list → detail): the tapped card's image and title grow into the detail
  screen's hero (View Transitions `view-transition-name` or Motion `layoutId`); the rest of the
  detail fades in after 80 to 120ms.
- **Tab switch**: no slide between unrelated tabs; a quick cross-fade (150ms) and the tab icon
  animates (fill, small bounce).
- **Modal**: a sheet from the bottom (section 3), never a slide from the right.

Reduced motion: every transition becomes a 150ms cross-fade.

## 5. Patterns by moment

### Splash and launch
The splash shows only while the app really loads (target under 1s). The logo can settle with one
quiet move (scale 0.96 → 1, opacity), then the first screen appears from the logo's position. No
looping logo animations, no forced splash after the app is ready.

### Onboarding
Three to four steps at most, each with one idea and one picture; a progress indicator (segments);
Skip on every step; the final step does something real (pick a goal, add the first item). Steps
move with a horizontal cross-slide; illustrations can arrive on a short cascade.

### Empty states
One illustration or icon, one line saying what will appear here, one action that makes it appear.
Light idle motion is fine (a slow float of 4 to 6px over 3 to 4s) if the style allows it.

### Success and completion
Match the celebration to the achievement:
- Small (one task checked): the checkbox fills with a spring, the check stroke draws in 250 to
  300ms, the row's text strikes through left to right and fades to ink-3, then the row moves to the
  done group after a short pause (600 to 900ms) so people can undo.
- Medium (all tasks for today): a short burst (8 to 14 particles, 500 to 700ms), a counter ticks,
  the day's progress ring closes.
- Large (a streak milestone, a goal reached): a full-screen moment with a big number, a short
  message and one button; dismiss returns to where they were.

### Streaks, rewards and progress
- A streak is a count of days plus a row of the last 7 days (filled, today highlighted, missed
  shown honestly). The number ticks up with rolling digits when it grows.
- Progress rings and bars animate from the previous value to the new one, never from zero.
- Rewards are earned, never random pop-ups; they appear right after the action that earned them.
- Gamified does not mean manipulative: no fake urgency, no guilt copy ("You let your streak die"),
  a way to pause a streak (holiday, sick day).

### Timers and live activity
A ring or bar that depletes smoothly (CSS `@property` animation or a rAF loop), digits in tabular
figures, a clear pause/resume control, and a sound or haptic at the end only if the user opted in.

### Quick actions and menus
Long-press menus open from the pressed item (scale from 0.9 at the touch point, 200ms), with the
item lifted above a dimmed backdrop. Action sheets list destructive actions last, in `--negative`.

### Toasts on mobile
Top or bottom (pick one per app), full width minus 16px margins, swipe to dismiss, auto-hide after
4s unless it has an action (then 6 to 8s with Undo).

## 6. Mobile layout rules

- Status bar area (in mockups) 44 to 54px; nav bar 44px; tab bar 49 to 56px plus the safe area.
- Large titles (28 to 34px) on top-level screens that collapse into the nav bar on scroll.
- Side padding 16 to 20px; list rows 44 to 64px; section headers sentence case (house rule 1 still
  applies: no eyebrow labels above headings).
- One primary action per screen: a bottom button, or a floating add button bottom right
  (56 to 64px), never both.
- Text never below 15px for reading; 13px for metadata at most.

## 7. Phone mockups for previews

Show app screens in `devices.css` phone frames (`.mk-phone`) side by side in flow order, each frame
interactive, with the screen name under it. Keep the same sample person, the same tasks and the same
dates across every frame so they read as one story (`screens.md` section 5). Below 640px wide, show
the screens without frames, one after another.

## 8. Checklist

- Every gesture has a button or keyboard path; every target is 44px or more.
- Drags follow the finger 1:1 and end on a velocity-aware spring; animations can be interrupted.
- Sheets have detents, a grabber, a close button, Escape, a focus trap and focus return.
- Celebrations scale with the achievement and never block the next task.
- Reduced motion: slides and springs become fades, particles are skipped, progress still updates.
- Tested at 320, 375 and 430px wide, and with the keyboard open on the composer screens.
