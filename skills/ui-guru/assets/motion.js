/*
  UI Guru motion.js
  One motion vocabulary for CSS, the Web Animations API, Motion (motion.dev) and GSAP:
  named curves, travel time from distance, cascade delays and a simulated spring.

  import { ease, easeCSS, bezier, timeFor, cascade, spring, springCSS, motionSpring } from "./motion.js";

  Motion (React): transition={{ duration: timeFor(240), ease: ease("arrive") }}
  WAAPI:          el.animate(frames, { duration: timeFor(240) * 1000, easing: easeCSS("arrive") })
  GSAP:           gsap.to(el, { x: 0, duration: timeFor(240), ease: bezier(...ease("arrive")) })
  CSS:            var(--ease-arrive) in motion.css holds the same four numbers
*/

/*
  The curve set. Each name says what the move is, so a page reads as one hand at work.
*/
export const CURVES = Object.freeze({
  // Interface (controls, menus, dialogs)
  out:     [0.2, 0.85, 0.3, 1],     // default for anything that appears or answers a click
  inOut:   [0.6, 0, 0.3, 1],        // travel between two points that are both on screen
  sheet:   [0.28, 0.8, 0.12, 1],    // drawers and bottom sheets: quick lift, long glide in
  gentle:  [0.3, 0.65, 0.35, 1],    // calm styles and long fades

  // Composition (heroes, reveals, mockups, illustrations)
  arrive:  [0.08, 0.82, 0.2, 1],    // enters at speed and spends most of its time settling
  glide:   [0.72, 0, 0.16, 1],      // heavy things: a slow push-off, then a firm stop
  snap:    [0.9, 0, 0.1, 1],        // state flips: waits, jumps, waits
  unveil:  [0.18, 0.92, 0.32, 1],   // masked type and images: most travel early
  exit:    [0.5, 0, 0.82, 0.3],     // leaves the screen and keeps speeding up, never settles
  coil:    [0.52, -0.25, 0.72, 0.1],// dips back first: a built-in counter-move before a jump
  breathe: [0.45, 0.05, 0.55, 0.95],// ambient loops with no hard stop
  pop:     [0.3, 1.45, 0.6, 1],     // overshoots and returns: playful styles, one or two places
});

/** The four numbers, for Motion's ease prop: ease("arrive") */
export function ease(name) {
  const c = CURVES[name];
  if (!c) throw new Error(`[ui-guru] no curve named "${name}". Try: ${Object.keys(CURVES).join(", ")}`);
  return c;
}

/** The CSS / WAAPI string: easeCSS("arrive") -> "cubic-bezier(0.08, 0.82, 0.2, 1)" */
export const easeCSS = (name) => `cubic-bezier(${ease(name).join(", ")})`;

/**
 * A cubic-bezier as a function of progress, for canvas, three.js or a GSAP custom ease.
 * Both axes use the Bernstein form P(t) = 3(1-t)²t·P1 + 3(1-t)t²·P2 + t³.
 * x(t) is inverted with a coarse lookup table, then Newton steps kept inside a shrinking bracket,
 * so it never escapes [0, 1] even where the slope flattens.
 */
export function bezier(x1, y1, x2, y2) {
  if (x1 === y1 && x2 === y2) return (p) => p;
  const curveAt = (a, b, t) => { const u = 1 - t; return 3 * u * t * (u * a + t * b) + t * t * t; };
  const slopeAt = (a, b, t) => { const u = 1 - t; return 3 * (u * u * a + 2 * u * t * (b - a) + t * t * (1 - b)); };

  const STEPS = 16;
  const table = new Float64Array(STEPS + 1);
  for (let i = 0; i <= STEPS; i++) table[i] = curveAt(x1, x2, i / STEPS);

  function tForX(x) {
    let k = 1;
    while (k < STEPS && table[k] < x) k++;
    let lo = (k - 1) / STEPS, hi = k / STEPS;
    const span = table[k] - table[k - 1];
    let t = lo + (span > 0 ? (x - table[k - 1]) / span : 0) / STEPS;
    for (let n = 0; n < 12; n++) {
      const miss = curveAt(x1, x2, t) - x;
      if (Math.abs(miss) < 1e-7) break;
      if (miss > 0) hi = t; else lo = t;
      const s = slopeAt(x1, x2, t);
      const guess = s > 1e-6 ? t - miss / s : -1;
      t = guess > lo && guess < hi ? guess : (lo + hi) / 2;
    }
    return t;
  }

  return (p) => (p > 0 && p < 1 ? curveAt(y1, y2, tForX(p)) : p > 0 ? 1 : 0);
}

/**
 * Seconds a move should take, from how far it travels. Perceived effort grows with the log of
 * distance, so long moves earn more time without dragging:
 *   time = (140ms + 70ms · log2(1 + px / 24)) · mass, capped at 1.2s.
 *   0px -> 140ms, 16px -> 192ms, 100px -> 306ms, 400px -> 430ms, 1000px -> 517ms.
 * mass: 0.8 light (chips, icons, labels), 1 normal, 1.3 heavy (panels, sheets, full images).
 * Small interface moves land inside the 300ms UI budget on their own.
 */
export function timeFor(distancePx, mass = 1) {
  const px = Math.max(0, Math.abs(distancePx));
  return Math.min(1.2, (0.14 + 0.07 * Math.log2(1 + px / 24)) * mass);
}

/** Exits run at about 0.7x of the matching entrance. */
export const exitTimeFor = (distancePx, mass = 1) => timeFor(distancePx, mass) * 0.7;

/**
 * Delay in seconds for item i after a lead (i = 0 is the lead). Gaps widen by `growth` each
 * step, so the group reads as a chain of causes rather than a metronome:
 *   0, 60, 138, 239, 371, 543ms with the defaults; items past `cap` share the cap's delay.
 * For small UI lists (menu items, toasts) pass first: 0.03.
 */
export function cascade(i, { first = 0.06, growth = 1.3, cap = 5 } = {}) {
  const n = Math.max(0, Math.min(i, cap));
  if (n === 0) return 0;
  return Math.round(first * ((growth ** n - 1) / (growth - 1)) * 1000) / 1000;
}

/**
 * A damped spring, simulated rather than solved, so every bounce value behaves the same way.
 *   duration: how long the main move feels (s). 0.25 to 0.35 snappy, 0.4 to 0.5 standard,
 *             0.55 to 0.75 weighty.
 *   bounce:   0 = no overshoot (product, editorial, premium), 0.1 to 0.2 alive,
 *             0.25 to 0.4 visible settle (playful), above 0.5 cartoon only.
 * Returns { ease(p), duration: total seconds until it rests, overshoot: peak above 1 }.
 * The curve passes 1, so use it on transforms only, never on opacity or colour.
 */
export function spring({ duration = 0.45, bounce = 0.15 } = {}) {
  const zeta = 1 - Math.min(0.9, Math.max(0, bounce));   // damping ratio
  const omega = 5 / Math.max(0.05, duration);            // natural frequency: ~96% of the way at `duration` when bounce is 0
  const dt = 1 / 600;
  const path = [0];
  let x = 0, v = 0, peak = 0;
  for (let step = 1; step < 6000; step++) {              // semi-implicit Euler, 10s ceiling
    v += (omega * omega * (1 - x) - 2 * zeta * omega * v) * dt;
    x += v * dt;
    path.push(x);
    if (x > peak) peak = x;
    if (Math.abs(1 - x) < 2e-3 && Math.abs(v) < 2e-3 * omega) break;
  }
  path[path.length - 1] = 1;
  const last = path.length - 1;
  const easeFn = (p) => {
    const f = Math.min(Math.max(p, 0), 1) * last;  // position along the recorded path
    const i = Math.min(Math.floor(f), last - 1);
    return path[i] + (path[i + 1] - path[i]) * (f - i);
  };
  return { ease: easeFn, duration: last * dt, overshoot: Math.max(0, peak - 1) };
}

/**
 * The same spring as a CSS easing: { easing: "linear(...)", duration: "620ms" }.
 * Paste both into tokens for transitions on transform. Custom properties are not validated, so a
 * second declaration is NOT a fallback; gate the linear() version with @supports:
 *   :root { --ease-spring: cubic-bezier(0.3, 1.3, 0.6, 1); }
 *   @supports (transition-timing-function: linear(0, 1)) { :root { --ease-spring: linear(...); } }
 */
export function springCSS(opts = {}, samples = 48) {
  const { ease: e, duration } = spring(opts);
  const points = [];
  for (let i = 0; i <= samples; i++) points.push(+e(i / samples).toFixed(4));
  return { easing: `linear(${points.join(", ")})`, duration: `${Math.round(duration * 1000)}ms` };
}

/**
 * The same settings for a Motion (motion.dev) spring transition. Motion's duration-based spring
 * takes visualDuration and bounce on the same 0 to 1 scale, so this is close in feel, not identical.
 */
export function motionSpring({ duration = 0.45, bounce = 0.15 } = {}) {
  return { type: "spring", visualDuration: duration, bounce: Math.min(0.9, Math.max(0, bounce)) };
}

/** Respect reduced motion in JS-driven animation. */
export const prefersReducedMotion = () =>
  typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;
