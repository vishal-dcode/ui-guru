/* Sundial preview script.
   A classic script (not a module) so the page also works when opened straight from disk.
   It holds the kit helpers it uses, each in its own scope, then the app itself. */
(() => {
"use strict";
  /* ---------- from ui-guru/assets/interactions.js (unchanged apart from the wrapper) ---------- */
  const { swapText, segmented, insertRow, removeRow, rollNumber, undoToast, burst, announce } = (() => {
/*
  UI Guru interactions.js
  Small, dependency-free controllers for interactions.css. Each one keeps ARIA in step and does the
  plain thing under prefers-reduced-motion. Patterns and numbers: references/interaction-patterns.md

  import { swapText, segmented, insertRow, removeRow, scrollFade, rollNumber, undoToast,
           burst, themeReveal, streamWords, announce } from "./interactions.js";
*/

const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const frame = () => new Promise((r) => requestAnimationFrame(() => r()));

/** Polite announcement through one shared, visually hidden live region. */
function announce(text) {
  let region = document.getElementById("ix-live");
  if (!region) {
    region = document.createElement("div");
    region.id = "ix-live";
    region.className = "sr-only";
    region.setAttribute("role", "status");
    document.body.append(region);
  }
  region.textContent = "";
  setTimeout(() => { region.textContent = text; }, 40);
}

/**
 * Morph the content of a .swap container. `next` is a string or a node. The container's width
 * eases from the old content to the new one; the old content leaves on a shorter clock.
 */
function swapText(el, next, { say } = {}) {
  el.classList.add("swap");
  // bare text inside the container becomes a span so it can leave like any other content
  [...el.childNodes].forEach((n) => {
    if (n.nodeType === 3 && n.textContent.trim()) n.replaceWith(Object.assign(document.createElement("span"), { textContent: n.textContent }));
    else if (n.nodeType === 3) n.remove();
  });
  const current = el.querySelector(":scope > :not(.swap-out)");
  const from = el.getBoundingClientRect().width;
  const incoming = typeof next === "string" ? Object.assign(document.createElement("span"), { textContent: next }) : next;
  incoming.classList.add("swap-in");
  if (current) {
    current.classList.remove("swap-in");
    current.classList.add("swap-out");
    current.setAttribute("aria-hidden", "true");
    current.addEventListener("animationend", () => current.remove(), { once: true });
    setTimeout(() => current.remove(), reduced() ? 130 : 900); // in case no animation runs
  }
  el.append(incoming);
  // measure the new width with only the incoming content in flow
  if (current) current.style.position = "absolute";
  const to = el.getBoundingClientRect().width;
  if (current) current.style.position = "";
  el.style.width = `${from}px`;
  frame().then(() => { el.style.width = `${to}px`; });
  el.addEventListener("transitionend", () => { el.style.width = ""; }, { once: true });
  if (say) announce(say);
  return incoming;
}

/**
 * A travelling indicator for a tablist, radiogroup or nav. Items: [role=tab], [role=radio] or
 * a[aria-current]. Arrow keys move the selection for tabs and radios.
 */
function segmented(group, { onChange, line = false } = {}) {
  const items = [...group.querySelectorAll('[role="tab"], [role="radio"], a, button')];
  let pill = group.querySelector(":scope > .seg-pill");
  if (!pill) {
    pill = document.createElement("span");
    pill.className = "seg-pill" + (line ? " is-line" : "");
    pill.setAttribute("aria-hidden", "true");
    group.prepend(pill);
  }
  const isOn = (b) => ["aria-selected", "aria-checked"].some((a) => b.getAttribute(a) === "true") || b.getAttribute("aria-current") === "page";
  const place = (b, instant) => {
    if (instant) pill.style.transition = "none";
    pill.style.setProperty("--seg-x", `${b.offsetLeft}px`);
    pill.style.setProperty("--seg-w", `${b.offsetWidth}px`);
    if (instant) { pill.offsetWidth; pill.style.transition = ""; }
  };
  const select = (b, focus) => {
    items.forEach((i) => {
      const on = i === b;
      if (i.hasAttribute("aria-selected")) i.setAttribute("aria-selected", String(on));
      if (i.hasAttribute("aria-checked")) i.setAttribute("aria-checked", String(on));
      if (i.getAttribute("role")) i.tabIndex = on ? 0 : -1;
    });
    place(b);
    if (focus) b.focus();
    onChange?.(b, items.indexOf(b));
  };
  items.forEach((b) => {
    b.addEventListener("click", () => { if (b.getAttribute("role")) select(b); else place(b); });
    b.addEventListener("keydown", (e) => {
      if (!b.getAttribute("role")) return;
      const i = items.indexOf(b);
      const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (e.key === "Home" || e.key === "End" || step) {
        e.preventDefault();
        const n = e.key === "Home" ? 0 : e.key === "End" ? items.length - 1 : (i + step + items.length) % items.length;
        select(items[n], true);
      }
    });
  });
  const start = items.find(isOn) || items[0];
  place(start, true);
  new ResizeObserver(() => place(items.find(isOn) || start, true)).observe(group);
  return { select: (i) => select(items[i]) };
}

/**
 * Insert a row with the grow choreography. `row` is the inner content; it is wrapped in
 * .grow-row > div. Options: before (node), sharpen (agent-log text sharpening), fresh (tint),
 * className (extra classes on the wrapper), role (e.g. "listitem" when the list is a div).
 */
function insertRow(list, row, { before = null, sharpen = false, fresh = false, tag, className = "", role } = {}) {
  const outer = document.createElement(tag || (list.tagName === "UL" || list.tagName === "OL" ? "li" : "div"));
  outer.className = ["grow-row", sharpen && "is-sharpen", fresh && "is-fresh", className].filter(Boolean).join(" ");
  if (role) outer.setAttribute("role", role);
  const inner = document.createElement("div");
  inner.append(row);
  outer.append(inner);
  if (reduced()) { list.insertBefore(outer, before); return outer; }
  outer.dataset.state = "closed";
  list.insertBefore(outer, before);
  outer.offsetHeight; // commit the closed state before opening
  outer.dataset.state = "open";
  return outer;
}

/** Remove a .grow-row (or the row inside one): content fades, then the height closes. */
function removeRow(el) {
  const outer = el.closest(".grow-row") || el;
  return new Promise((done) => {
    if (reduced() || !outer.classList.contains("grow-row")) { outer.remove(); return done(); }
    outer.dataset.state = "leaving";
    const end = (e) => { if (e.target === outer && e.propertyName === "grid-template-rows") { outer.remove(); done(); } };
    outer.addEventListener("transitionend", end);
    setTimeout(() => { if (outer.isConnected) { outer.remove(); done(); } }, 700);
  });
}

/** Show top/bottom fades on a .scroll-fade panel only where content is hidden. */
function scrollFade(el) {
  const update = () => {
    const top = Math.min(1, el.scrollTop / 24);
    const rest = el.scrollHeight - el.clientHeight - el.scrollTop;
    el.style.setProperty("--fade-top", top.toFixed(3));
    el.style.setProperty("--fade-bottom", Math.min(1, rest / 24).toFixed(3));
  };
  el.addEventListener("scroll", update, { passive: true });
  new ResizeObserver(update).observe(el);
  new MutationObserver(update).observe(el, { childList: true, subtree: true });
  update();
  return update;
}

/**
 * Render `value` into a .digits element as rolling digits. Only changed digits move; the rightmost
 * moves first. Non-digits (commas, colons, signs) are static. Sets aria-label to the plain value.
 */
function rollNumber(el, value, { stagger = 22 } = {}) {
  const text = String(value);
  el.setAttribute("aria-label", text);
  const cells = [...el.children];
  if (cells.length !== text.length || cells.some((c, i) => /\d/.test(text[i]) !== c.classList.contains("d"))) {
    el.replaceChildren(...[...text].map((ch) => {
      const c = document.createElement("span");
      c.setAttribute("aria-hidden", "true");
      if (!/\d/.test(ch)) { c.textContent = ch; return c; }
      c.className = "d";
      const strip = document.createElement("span");
      for (let n = 0; n < 10; n++) strip.append(Object.assign(document.createElement("i"), { textContent: n }));
      c.append(strip);
      return c;
    }));
  }
  const strips = [...el.children];
  let order = 0;
  for (let i = strips.length - 1; i >= 0; i--) {
    const c = strips[i];
    if (!c.classList.contains("d")) continue;
    const strip = c.firstChild;
    const n = Number(text[i]);
    if (strip.style.getPropertyValue("--n") !== String(n)) {
      strip.style.setProperty("--d-delay", `${order++ * stagger}ms`);
      strip.style.setProperty("--n", String(n));
    }
  }
}

/**
 * An undo toast inside `host`. Calls onUndo if pressed before `time` ms, onCommit otherwise.
 * The countdown pauses while the toast is hovered or focused.
 */
function undoToast(host, message, { time = 5000, onUndo, onCommit, label = "Undo" } = {}) {
  const toast = document.createElement("div");
  toast.className = "undo";
  toast.setAttribute("role", "status");
  toast.style.setProperty("--undo-time", `${time}ms`);
  const text = Object.assign(document.createElement("span"), { textContent: message });
  const btn = Object.assign(document.createElement("button"), { type: "button", textContent: label });
  toast.append(text, btn);
  host.append(toast);
  let settled = false;
  const close = () => {
    toast.classList.add("is-leaving");
    setTimeout(() => toast.remove(), reduced() ? 0 : 200);
  };
  btn.addEventListener("click", () => { if (settled) return; settled = true; onUndo?.(); close(); });
  toast.addEventListener("animationend", (e) => {
    if (e.pseudoElement === "::after" && !settled) { settled = true; onCommit?.(); close(); }
  });
  return toast;
}

/**
 * A small particle burst from an element's centre. Use for real milestones only.
 */
function burst(from, { count = 12, colors = ["currentColor"], spread = 70, time = 620 } = {}) {
  if (reduced()) return;
  const r = from.getBoundingClientRect();
  const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
  for (let i = 0; i < count; i++) {
    const p = document.createElement("i");
    p.className = "burst-p";
    const angle = (i / count) * Math.PI * 2 + Math.random() * 0.5;
    const dist = spread * (0.6 + Math.random() * 0.5);
    p.style.left = `${cx - 3}px`;
    p.style.top = `${cy - 3}px`;
    p.style.background = colors[i % colors.length];
    p.style.setProperty("--px", `${Math.cos(angle) * dist}px`);
    p.style.setProperty("--py", `${Math.sin(angle) * dist}px`);
    p.style.setProperty("--pr", `${(Math.random() - 0.5) * 360}deg`);
    p.style.setProperty("--p-time", `${time * (0.8 + Math.random() * 0.4)}ms`);
    p.addEventListener("animationend", () => p.remove(), { once: true });
    document.body.append(p);
  }
}

/**
 * Light/dark switch with a circular reveal from `origin` (an element or {x, y}). `apply` flips the
 * theme. Falls back to an instant switch without View Transitions or under reduced motion.
 */
async function themeReveal(origin, apply, { time = 520 } = {}) {
  if (!document.startViewTransition || reduced()) { apply(); return; }
  const r = origin.getBoundingClientRect ? origin.getBoundingClientRect() : { left: origin.x, top: origin.y, width: 0, height: 0 };
  const x = r.left + r.width / 2, y = r.top + r.height / 2;
  const radius = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
  document.documentElement.classList.add("vt-freeze");
  const t = document.startViewTransition(() => apply());
  try {
    await t.ready;
    document.documentElement.animate(
      { clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${radius}px at ${x}px ${y}px)`] },
      { duration: time, easing: "cubic-bezier(0.6, 0, 0.3, 1)", pseudoElement: "::view-transition-new(root)" }
    );
    await t.finished;
  } finally {
    document.documentElement.classList.remove("vt-freeze");
  }
}

/**
 * Append text to `el` in word chunks, the way a streamed reply arrives (for previews and for
 * pacing real token streams). Resolves when done; `signal` (AbortSignal) stops it.
 */
function streamWords(el, text, { chunk = [1, 4], pace = [28, 70], signal } = {}) {
  const words = text.split(/(\s+)/);
  let i = 0;
  return new Promise((done) => {
    if (reduced()) { el.append(text); return done(); }
    const tick = () => {
      if (signal?.aborted) return done();
      const n = 2 * (chunk[0] + Math.floor(Math.random() * (chunk[1] - chunk[0] + 1)));
      el.append(words.slice(i, i + n).join(""));
      i += n;
      if (i >= words.length) return done();
      setTimeout(tick, pace[0] + Math.random() * (pace[1] - pace[0]));
    };
    tick();
  });
}

  return { swapText, segmented, insertRow, removeRow, rollNumber, undoToast, burst, announce };
  })();

  /* ---------- from ui-guru/assets/gestures.js (unchanged apart from the wrapper) ---------- */
  const { swipeRow, bottomSheet, longPress } = (() => {
/*
  UI Guru gestures.js
  Touch-first gestures for phone app screens that still work with a mouse and a keyboard:
  a swipeable row, a bottom sheet with detents and a long press. No dependencies.
  Feel and thresholds: references/mobile-motion.md

  import { swipeRow, bottomSheet, longPress } from "./gestures.js";

  Every gesture here needs a visible alternative in the markup (a checkbox for swipe-to-complete,
  a close button for the sheet, a "More" button for long press). These helpers do not add them.
*/

const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
// soft resistance past a limit: grows ever slower the further you pull
const rubber = (over, size = 400) => (over * 0.55) / (1 + Math.abs(over) / size);
const SPRING_OUT = "cubic-bezier(0.2, 0.9, 0.25, 1.04)";

/**
 * A row whose content slides with the finger. Past `threshold` (fraction of width) or a fast flick,
 * it commits: onCommit(direction) where direction is "right" or "left". The row needs an inner
 * element `.swipe-face` (the content that moves) and may contain `.swipe-under` (revealed actions).
 * Sets --swipe (px) and --swipe-p (0..1) on the row for the CSS to colour the reveal.
 */
function swipeRow(row, { onCommit, threshold = 0.4, directions = ["right", "left"] } = {}) {
  const face = row.querySelector(".swipe-face");
  if (!face) return () => {};
  let startX = 0, startY = 0, x = 0, lastX = 0, lastT = 0, v = 0, tracking = false, locked = null, id = null;

  const paint = (px) => {
    x = px;
    face.style.transform = `translateX(${px}px)`;
    row.style.setProperty("--swipe", `${px}px`);
    row.style.setProperty("--swipe-p", clamp(Math.abs(px) / (row.offsetWidth * threshold), 0, 1).toFixed(3));
    row.dataset.dir = px > 0 ? "right" : px < 0 ? "left" : "";
  };
  const settle = (to, then) => {
    face.style.transition = reduced() ? "none" : `transform ${to === 0 ? 380 : 260}ms ${SPRING_OUT}`;
    paint(to);
    const end = () => { face.style.transition = ""; then?.(); };
    if (reduced()) end(); else face.addEventListener("transitionend", end, { once: true });
  };

  const down = (e) => {
    if (e.button > 0 || e.target.closest("button, a, input, label, [role=checkbox]")) return;
    tracking = true; locked = null; id = e.pointerId;
    startX = lastX = e.clientX; startY = e.clientY; lastT = e.timeStamp; v = 0;
    face.style.transition = "none";
  };
  const move = (e) => {
    if (!tracking || e.pointerId !== id) return;
    const dx = e.clientX - startX, dy = e.clientY - startY;
    if (locked === null && Math.hypot(dx, dy) > 6) {
      locked = Math.abs(dx) > Math.abs(dy) ? "x" : "y";
      if (locked === "x") row.setPointerCapture(id);
    }
    if (locked !== "x") return;
    e.preventDefault();
    const dt = Math.max(1, e.timeStamp - lastT);
    v = (e.clientX - lastX) / dt; lastX = e.clientX; lastT = e.timeStamp;
    const allowed = (dx > 0 && directions.includes("right")) || (dx < 0 && directions.includes("left"));
    const limit = row.offsetWidth * 0.75;
    let px = allowed ? dx : rubber(dx, 60);
    if (Math.abs(px) > limit) px = Math.sign(px) * (limit + rubber(Math.abs(px) - limit));
    const crossed = Math.abs(px) >= row.offsetWidth * threshold;
    if (crossed !== row.classList.contains("is-armed")) {
      row.classList.toggle("is-armed", crossed);
      if (crossed && navigator.vibrate) navigator.vibrate(8);
    }
    paint(px);
  };
  const up = (e) => {
    if (!tracking || e.pointerId !== id) return;
    tracking = false;
    row.classList.remove("is-armed");
    if (locked !== "x") return;
    const dir = x > 0 ? "right" : "left";
    const far = Math.abs(x) >= row.offsetWidth * threshold;
    const flick = Math.abs(v) > 0.5 && Math.sign(v) === Math.sign(x) && Math.abs(x) > 24;
    if ((far || flick) && directions.includes(dir)) {
      settle(Math.sign(x) * row.offsetWidth, () => { onCommit?.(dir); paint(0); });
    } else settle(0);
  };
  row.style.touchAction = "pan-y";
  row.addEventListener("pointerdown", down);
  row.addEventListener("pointermove", move);
  row.addEventListener("pointerup", up);
  row.addEventListener("pointercancel", up);
  return () => {
    row.removeEventListener("pointerdown", down);
    row.removeEventListener("pointermove", move);
    row.removeEventListener("pointerup", up);
    row.removeEventListener("pointercancel", up);
  };
}

/**
 * A bottom sheet with detents (fractions of the container height it can rest at). The sheet is an
 * element with role="dialog" inside a positioned container; `.sheet-grab` is its drag handle.
 * Returns { open(detentIndex), close(), snap(index) }. Escape closes, focus is trapped while open
 * and returns to the opener on close. The backdrop is any element passed as `backdrop`.
 */
function bottomSheet(sheet, { detents = [0.5, 0.92], backdrop, onClose, container } = {}) {
  const host = container || sheet.offsetParent || document.body;
  const H = () => host.clientHeight;
  let current = -1, opener = null, y = 0, startY = 0, startOffset = 0, lastY = 0, lastT = 0, v = 0, dragging = false;
  const offsetFor = (i) => H() * (1 - detents[i]);
  const paint = (px) => {
    y = px;
    sheet.style.transform = `translateY(${px}px)`;
    if (backdrop) backdrop.style.opacity = String(clamp(1 - px / H(), 0, 1));
  };
  const animateTo = (px, fast) => {
    sheet.style.transition = reduced() ? "opacity 150ms" : `transform ${fast ? 280 : 440}ms cubic-bezier(0.22, 0.95, 0.3, 1.02)`;
    if (backdrop) backdrop.style.transition = reduced() ? "opacity 150ms" : `opacity ${fast ? 240 : 380}ms ease-out`;
    paint(px);
  };
  const focusables = () => [...sheet.querySelectorAll('button, [href], input, textarea, select, [tabindex]:not([tabindex="-1"])')].filter((n) => !n.disabled && n.offsetParent !== null);
  const onKey = (e) => {
    if (e.key === "Escape") { e.preventDefault(); api.close(); }
    if (e.key === "Tab") {
      const f = focusables(); if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  };
  const api = {
    open(i = 0) {
      opener = document.activeElement;
      sheet.hidden = false;
      if (backdrop) backdrop.hidden = false;
      sheet.style.transition = "none";
      paint(H());
      sheet.offsetHeight;
      current = i;
      animateTo(offsetFor(i));
      host.classList.add("has-sheet");
      sheet.addEventListener("keydown", onKey);
      requestAnimationFrame(() => (sheet.querySelector("[autofocus]") || focusables()[0] || sheet).focus({ preventScroll: true }));
    },
    snap(i) { current = clamp(i, 0, detents.length - 1); animateTo(offsetFor(current)); },
    close() {
      if (current < 0) return;
      current = -1;
      host.classList.remove("has-sheet");
      animateTo(H(), true);
      sheet.removeEventListener("keydown", onKey);
      const done = () => { sheet.hidden = true; if (backdrop) backdrop.hidden = true; onClose?.(); };
      if (reduced()) setTimeout(done, 150); else sheet.addEventListener("transitionend", done, { once: true });
      opener?.focus?.({ preventScroll: true });
    },
    get isOpen() { return current >= 0; },
  };
  const grab = sheet.querySelector(".sheet-grab") || sheet;
  grab.style.touchAction = "none";
  grab.addEventListener("pointerdown", (e) => {
    if (e.target.closest("button:not(.sheet-grab), input, textarea, a")) return;
    dragging = true; startY = lastY = e.clientY; startOffset = y; lastT = e.timeStamp; v = 0;
    sheet.style.transition = "none";
    grab.setPointerCapture(e.pointerId);
  });
  grab.addEventListener("pointermove", (e) => {
    if (!dragging) return;
    const dt = Math.max(1, e.timeStamp - lastT);
    v = (e.clientY - lastY) / dt; lastY = e.clientY; lastT = e.timeStamp;
    let px = startOffset + (e.clientY - startY);
    const top = offsetFor(detents.length - 1);
    if (px < top) px = top - rubber(top - px, 200);
    paint(px);
  });
  const release = () => {
    if (!dragging) return;
    dragging = false;
    if (v > 0.6 || y > H() * (1 - detents[0] * 0.6)) return api.close();
    // nearest detent, nudged by velocity
    const aim = y + v * 160;
    let best = 0;
    detents.forEach((_, i) => { if (Math.abs(offsetFor(i) - aim) < Math.abs(offsetFor(best) - aim)) best = i; });
    api.snap(best);
  };
  grab.addEventListener("pointerup", release);
  grab.addEventListener("pointercancel", release);
  grab.addEventListener("keydown", (e) => {
    if (e.key === "ArrowUp") { e.preventDefault(); api.snap(current + 1); }
    if (e.key === "ArrowDown") { e.preventDefault(); current === 0 ? api.close() : api.snap(current - 1); }
  });
  backdrop?.addEventListener("click", () => api.close());
  return api;
}

/**
 * Long press: calls onPress after `ms` of holding without moving. Sets .is-pressing while held so
 * the CSS can lift the item as the threshold nears (use --press-ms for the transition). Also fires
 * on the context-menu key / Shift+F10 for keyboard users.
 */
function longPress(el, onPress, { ms = 450 } = {}) {
  let timer = 0, sx = 0, sy = 0;
  el.style.setProperty("--press-ms", `${ms}ms`);
  const cancel = () => { clearTimeout(timer); el.classList.remove("is-pressing"); };
  el.addEventListener("pointerdown", (e) => {
    if (e.button > 0) return;
    sx = e.clientX; sy = e.clientY;
    el.classList.add("is-pressing");
    timer = setTimeout(() => { el.classList.remove("is-pressing"); if (navigator.vibrate) navigator.vibrate(10); onPress(e); }, ms);
  });
  el.addEventListener("pointermove", (e) => { if (Math.hypot(e.clientX - sx, e.clientY - sy) > 8) cancel(); });
  ["pointerup", "pointercancel", "pointerleave"].forEach((t) => el.addEventListener(t, cancel));
  el.addEventListener("contextmenu", (e) => { e.preventDefault(); cancel(); onPress(e); });
  return cancel;
}

  return { swipeRow, bottomSheet, longPress };
  })();

  /* ---------- the app ---------- */
/* Sundial preview: four screens of one app, all rendered from one task state. Sample data. */


const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const TICK = '<svg viewBox="0 0 14 14" class="tick" aria-hidden="true"><path d="M3 7.4 5.8 10 11 4.2" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg>';

const LISTS = {
  home: { name: "Home", cls: "l-sun", icon: "ph-house-simple" },
  work: { name: "Work", cls: "l-sky", icon: "ph-briefcase" },
  errands: { name: "Errands", cls: "l-coral", icon: "ph-basket" },
  health: { name: "Health", cls: "l-mint", icon: "ph-heartbeat" },
  reading: { name: "Reading", cls: "l-lilac", icon: "ph-book-open" },
};
const state = {
  streak: 12,
  paused: false,
  tasks: [
    { id: 1, title: "Draft the grant reply", list: "work", due: "10:00", done: false },
    { id: 2, title: "Send invoices to Ola", list: "work", due: "Before lunch", done: false },
    { id: 3, title: "Buy oat milk and lemons", list: "errands", due: "On the way home", done: false },
    { id: 4, title: "20 minute walk", list: "health", due: "Evening", done: false },
    { id: 5, title: "Water the balcony plants", list: "home", due: "Today", done: true },
    { id: 6, title: "Book the dentist", list: "health", due: "Today", done: true },
  ],
  more: { home: [5, 2], work: [9, 4], errands: [3, 1], health: [6, 3], reading: [4, 1] }, // [total, done] beyond today
};
let nextId = 7;
// one undo toast at a time: a new one replaces the last (that action simply stays done)
const toast = (msg, opts) => { $("#toast").replaceChildren(); return undoToast($("#toast"), msg, { time: 4000, ...opts }); };
const todayTasks = () => state.tasks;
const openCount = () => state.tasks.filter((t) => !t.done).length;

/* ---------- Today ---------- */
function taskEl(t) {
  const l = LISTS[t.list];
  const el = document.createElement("div");
  el.className = `task ${l.cls}${t.done ? " is-done" : ""}`;
  el.dataset.id = t.id;
  el.innerHTML = `
    <div class="swipe-under" aria-hidden="true"><span class="done-side"><i class="ph-bold ph-check"></i>Done</span><span class="snooze-side">Tomorrow<i class="ph-bold ph-moon"></i></span></div>
    <div class="swipe-face">
      <button class="chk" type="button" role="checkbox" aria-checked="${t.done}" aria-label="${t.title}"><span>${TICK}</span></button>
      <div class="task-text"><b>${t.title}</b><small><i class="ph-bold ph-clock" aria-hidden="true"></i>${t.due}</small></div>
      <button class="more" type="button" aria-label="More for ${t.title}" data-snooze><i class="ph-bold ph-moon" aria-hidden="true"></i></button>
    </div>`;
  if (!t.done) swipeRow(el, { onCommit: (dir) => (dir === "right" ? complete(t.id) : snooze(t.id)) });
  return el;
}
function groupFor(list) {
  let g = $(`#today .group[data-list="${list}"]`);
  if (!g) {
    g = document.createElement("section");
    g.className = `group ${LISTS[list].cls}`;
    g.dataset.list = list;
    g.innerHTML = `<h3>${LISTS[list].name}</h3><div class="tasks" role="list"></div>`;
    $("#groups").append(g);
  }
  return $(".tasks", g);
}
function renderToday() {
  $("#groups").replaceChildren();
  $("#done-list").replaceChildren();
  for (const t of todayTasks()) {
    const row = insertRow(t.done ? $("#done-list") : groupFor(t.list), taskEl(t), { role: "listitem" });
    row.removeAttribute("data-state"); // first paint: no entrance
  }
  updateCounts();
}
function updateCounts() {
  const total = state.tasks.length;
  const done = total - openCount();
  $("#ring").style.setProperty("--p", total ? (done / total).toFixed(3) : 0);
  $("#ring span").textContent = `${done}/${total}`;
  $("#ring").setAttribute("aria-label", `${done} of ${total} done today`);
  $("#done-count").textContent = done;
  $("#all-clear").hidden = openCount() > 0;
  $$("#today .group").forEach((g) => { if (!$(".task", g)) g.remove(); });
  renderLists();
  renderStreak();
}
async function complete(id, { quiet } = {}) {
  const t = state.tasks.find((x) => x.id === id);
  if (!t || t.done) return;
  t.done = true;
  const el = $(`#today .task[data-id="${id}"]`);
  el?.classList.add("is-done");
  el?.querySelector(".chk").setAttribute("aria-checked", "true");
  const allDone = openCount() === 0;
  updateCounts();
  if (allDone) celebrate(el);
  // pause so the check reads (and can be undone), then the row moves to Done
  await new Promise((r) => setTimeout(r, reduced() ? 0 : 700));
  if (!t.done) return;
  if (el) await removeRow(el);
  insertRow($("#done-list"), taskEl(t), { role: "listitem" });
  updateCounts();
  if (!quiet) toast(`Done: ${t.title}`, { onUndo: () => { reopen(t); renderToday(); announce("Back in today"); } });
}
// undo or uncheck after the day was complete: the day is not done any more, so it stops counting
function reopen(t) {
  t.done = false;
  if (state.todayDone) { state.todayDone = false; state.streak -= 1; }
}
function snooze(id) {
  const t = state.tasks.find((x) => x.id === id);
  if (!t) return;
  const at = state.tasks.indexOf(t);
  state.tasks.splice(at, 1);
  const el = $(`#today .task[data-id="${id}"]`);
  removeRow(el).then(updateCounts);
  toast("Moved to tomorrow", { onUndo: () => { state.tasks.splice(at, 0, t); renderToday(); } });
}
function celebrate(from) {
  const colors = ["var(--hue-sun)", "var(--hue-coral)", "var(--hue-mint)", "var(--hue-sky)", "var(--hue-lilac)"];
  burst($("#ring"), { count: 14, colors, spread: 80 });
  // the day counts once; reopening a task takes it back (see reopen)
  if (!state.paused && !state.todayDone) {
    state.streak += 1;
    state.todayDone = true;
  }
  announce(`All done for today. Streak: ${state.streak} days`);
}
function today() {
  renderToday();
  const screen = $("#today");
  screen.addEventListener("click", (e) => {
    const chk = e.target.closest(".chk");
    if (chk) {
      const id = Number(chk.closest(".task").dataset.id);
      const t = state.tasks.find((x) => x.id === id);
      if (t.done) { reopen(t); renderToday(); announce(`${t.title} not done`); }
      else complete(id);
      return;
    }
    const sn = e.target.closest("[data-snooze]");
    if (sn && !sn.closest(".is-done")) snooze(Number(sn.closest(".task").dataset.id));
  });
  // add-task sheet
  const sheet = bottomSheet($("#sheet"), { detents: [0.8, 0.95], backdrop: $("#backdrop"), container: screen });
  $("#fab").addEventListener("click", () => { $("#toast").replaceChildren(); sheet.open(0); });
  $("#sheet-close").addEventListener("click", () => sheet.close());
  $("#sheet-form").addEventListener("submit", (e) => {
    e.preventDefault();
    const title = $("#new-title").value.trim();
    if (!title) return $("#new-title").focus();
    const list = $("#sheet-form").list.value;
    const due = $("#sheet-form").due.value;
    const t = { id: nextId++, title, list, due, done: false };
    state.tasks.push(t);
    sheet.close();
    $("#new-title").value = "";
    setTimeout(() => {
      insertRow(groupFor(list), taskEl(t), { fresh: true, role: "listitem" });
      updateCounts();
      announce(`Added ${title}`);
    }, reduced() ? 0 : 260);
  });
}

/* ---------- Lists ---------- */
function renderLists() {
  for (const [key, l] of Object.entries(LISTS)) {
    const tile = $(`#lists [data-list="${key}"]`);
    if (!tile) continue;
    const mine = state.tasks.filter((t) => t.list === key);
    const total = mine.length + state.more[key][0];
    const done = mine.filter((t) => t.done).length + state.more[key][1];
    $("small", tile).textContent = `${total - done} open · ${done} done`;
    $(".mini span", tile).style.setProperty("--v", (done / total).toFixed(3));
  }
}
function lists() {
  renderLists();
  const screen = $("#lists");
  const openMenu = (tile, at) => {
    closeMenu();
    const scrim = Object.assign(document.createElement("div"), { className: "menu-scrim" });
    const menu = document.createElement("div");
    menu.className = "menu";
    menu.setAttribute("role", "menu");
    menu.setAttribute("aria-label", `${$("b", tile).textContent} actions`);
    menu.innerHTML = `<button role="menuitem" type="button"><i class="ph-bold ph-pencil-simple" aria-hidden="true"></i>Rename</button>
      <button role="menuitem" type="button"><i class="ph-bold ph-palette" aria-hidden="true"></i>Change colour</button>
      <button role="menuitem" type="button" class="danger"><i class="ph-bold ph-archive" aria-hidden="true"></i>Archive</button>`;
    const sr = screen.getBoundingClientRect(), tr = tile.getBoundingClientRect();
    const left = Math.min(Math.max(8, tr.left - sr.left), sr.width - 198);
    menu.style.left = `${left}px`;
    menu.style.top = `${Math.min(tr.bottom - sr.top + 6, sr.height - 170)}px`;
    menu.style.setProperty("--ox", `${(at?.clientX ?? tr.left + 20) - sr.left - left}px`);
    screen.append(scrim, menu);
    tile.style.zIndex = 8;
    scrim.addEventListener("click", closeMenu);
    menu.addEventListener("click", closeMenu);
    menu.addEventListener("keydown", (e) => {
      const items = $$("button", menu);
      const i = items.indexOf(document.activeElement);
      if (e.key === "Escape") { e.preventDefault(); closeMenu(); }
      if (e.key === "ArrowDown") { e.preventDefault(); items[(i + 1) % items.length].focus(); }
      if (e.key === "ArrowUp") { e.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
    });
    menu._opener = tile.querySelector(".more");
    $("button", menu).focus();
  };
  function closeMenu() {
    const m = $(".menu", screen);
    $(".menu-scrim", screen)?.remove();
    $$(".list-tile", screen).forEach((t) => (t.style.zIndex = ""));
    if (m) { m._opener?.focus(); m.remove(); }
  }
  $$(".list-tile", screen).forEach((tile) => {
    longPress(tile, (e) => openMenu(tile, e));
    $(".more", tile).addEventListener("click", (e) => { e.stopPropagation(); openMenu(tile); });
  });
}

/* ---------- Streak ---------- */
function renderStreak() {
  rollNumber($("#streak-num"), state.streak);
  $("#streak-chip-num").textContent = state.streak;
  const allDone = openCount() === 0;
  $("#day-today").classList.toggle("is-on", allDone);
  $("#streak-note").textContent = state.paused
    ? "Paused. Your streak waits for you."
    : allDone ? "Today is done. See you tomorrow." : `${openCount()} left today to keep it going.`;
  const toBadge = 15;
  $("#badge-bar").style.setProperty("--v", Math.min(1, state.streak / toBadge).toFixed(3));
  $("#badge-left").textContent = state.streak >= toBadge ? "Badge earned" : `${toBadge - state.streak} days to go`;
}
function streak() {
  const sw = $("#pause");
  sw.addEventListener("click", () => {
    state.paused = sw.getAttribute("aria-checked") !== "true";
    sw.setAttribute("aria-checked", String(state.paused));
    renderStreak();
  });
  renderStreak();
}

/* ---------- Focus ---------- */
function focus() {
  let length = 25 * 60, left = length, timer = 0, last = 0;
  const ring = $("#timer");
  const play = $("#play");
  const fmt = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
  const paint = () => {
    rollNumber($("#time"), fmt(Math.ceil(left)));
    ring.style.setProperty("--t", (left / length).toFixed(4));
    ring.setAttribute("aria-valuenow", String(Math.round((1 - left / length) * 100)));
  };
  const tick = (now) => {
    left = Math.max(0, left - (now - last) / 1000);
    last = now;
    paint();
    if (left > 0 && play.getAttribute("aria-pressed") === "true") timer = requestAnimationFrame(tick);
    else if (left === 0) setPlaying(false);
  };
  const setPlaying = (on) => {
    play.setAttribute("aria-pressed", String(on));
    play.setAttribute("aria-label", on ? "Pause focus timer" : "Start focus timer");
    const icon = document.createElement("i");
    icon.className = `ph-fill ${on ? "ph-pause" : "ph-play"}`;
    icon.setAttribute("aria-hidden", "true");
    swapText($(".swap", play), icon);
    $("#timer-note").textContent = on ? "Focusing" : left < length ? "Paused" : "Ready";
    if (on) { last = performance.now(); timer = requestAnimationFrame(tick); } else cancelAnimationFrame(timer);
  };
  play.addEventListener("click", () => setPlaying(play.getAttribute("aria-pressed") !== "true"));
  segmented($("#lengths"), { onChange: (b) => {
    setPlaying(false);
    length = left = Number(b.dataset.min) * 60;
    $("#timer-note").textContent = "Ready";
    paint();
  } });
  paint();
}

today(); lists(); streak(); focus();
})();
