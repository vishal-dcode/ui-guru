/* Orrery preview script.
   A classic script (not a module) so the page also works when opened straight from disk.
   It holds the kit helpers it uses, each in its own scope, then the app itself. */
(() => {
"use strict";
  /* ---------- from ui-guru/assets/interactions.js (unchanged apart from the wrapper) ---------- */
  const { swapText, insertRow, scrollFade, streamWords, themeReveal, announce } = (() => {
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

  return { swapText, insertRow, scrollFade, streamWords, themeReveal, announce };
  })();

  /* ---------- from ui-guru/assets/progress.js (unchanged apart from the wrapper) ---------- */
  const { setProgress } = (() => {
/*
  UI Guru progress.js
  Controllers for loaders.css: a top route bar that never flashes on fast loads, a value setter
  that keeps ARIA in step, a scroll-progress fallback and image blur-up. No dependencies.

  import { createTopBar, setProgress, scrollProgress, blurUp, simulateUpload } from "./progress.js";

  const bar = createTopBar();          // finds or creates <div class="topbar">
  bar.start();  await fetchPage();  bar.done();      // or bar.fail()

  setProgress(document.querySelector(".progress"), 64);   // 0..100, or null for indeterminate
  scrollProgress(document.querySelector(".scroll-progress"));
  blurUp();                            // every .img-load on the page
*/

const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

/**
 * Set a .progress / .progress-ring / .topbar value (0..100). Pass null to switch a .progress
 * to indeterminate. Keeps aria-valuenow, aria-valuetext and --ld-value together.
 */
function setProgress(el, value, { label } = {}) {
  if (!el) return;
  if (value == null) {
    el.removeAttribute("aria-valuenow");
    el.removeAttribute("aria-valuetext");
    el.style.removeProperty("--ld-value");
    return;
  }
  const v = Math.round(clamp(value, 0, 100) * 10) / 10;
  el.style.setProperty("--ld-value", String(v));
  if (el.getAttribute("role") === "progressbar") {
    el.setAttribute("aria-valuenow", String(Math.round(v)));
    if (label) el.setAttribute("aria-valuetext", label);
  }
  const readout = el.querySelector(":scope > span");
  if (readout) readout.textContent = `${Math.round(v)}%`;
}

/**
 * A route-change bar. It waits `delay` ms before showing (fast loads never flash), creeps toward
 * 90% on its own with ever smaller steps (it can never claim to be finished), stays at least
 * `minVisible` ms once shown, then completes and fades.
 */
function createTopBar({ el, delay = 160, minVisible = 450, creep = 0.09 } = {}) {
  let bar = el || document.querySelector(".topbar");
  if (!bar) {
    bar = document.createElement("div");
    bar.className = "topbar";
    bar.setAttribute("aria-hidden", "true");
    document.body.prepend(bar);
  }
  let value = 0, shownAt = 0, waitTimer = 0, creepTimer = 0, running = false;

  const paint = (v) => { value = v; bar.style.setProperty("--ld-value", String(v)); };
  const show = () => {
    shownAt = performance.now();
    paint(8);
    bar.classList.add("is-active");
    creepTimer = setInterval(() => paint(value + (90 - value) * creep), 280);
  };
  const finish = (fill) => {
    clearTimeout(waitTimer);
    clearInterval(creepTimer);
    if (!running) return;
    running = false;
    if (!shownAt) return;                       // finished before it was ever shown
    const wait = Math.max(0, minVisible - (performance.now() - shownAt));
    setTimeout(() => {
      if (fill) paint(100);
      bar.classList.remove("is-active");
      setTimeout(() => { if (!running) paint(0); }, 450);
      shownAt = 0;
    }, wait);
  };

  return {
    start() {
      if (running) return;
      running = true;
      shownAt = 0;
      waitTimer = setTimeout(show, delay);
    },
    set(v) { if (running && shownAt) paint(clamp(v, value, 99)); },
    done() { finish(true); },
    fail() { bar.style.setProperty("--ld-fill", "var(--negative, #c33)"); finish(true); setTimeout(() => bar.style.removeProperty("--ld-fill"), 900); },
    get active() { return running; },
  };
}

/** Scroll progress where CSS scroll timelines are missing (Firefox without the flag, older Safari). */
function scrollProgress(el) {
  if (!el || CSS.supports("animation-timeline: scroll()")) return () => {};
  let queued = false;
  const update = () => {
    queued = false;
    const max = document.documentElement.scrollHeight - innerHeight;
    el.style.setProperty("--ld-value", String(max > 0 ? (scrollY / max) * 100 : 0));
  };
  const onScroll = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", onScroll, { passive: true });
  update();
  return () => { removeEventListener("scroll", onScroll); removeEventListener("resize", onScroll); };
}

/** Clear .img-load placeholders as their images arrive. */
function blurUp(scope = document) {
  scope.querySelectorAll(".img-load").forEach((frame) => {
    const img = frame.querySelector("img");
    if (!img) return;
    const ready = () => frame.classList.add("is-loaded");
    if (img.complete && img.naturalWidth) ready();
    else {
      img.addEventListener("load", ready, { once: true });
      img.addEventListener("error", ready, { once: true }); // show the alt text rather than a blur
    }
  });
}

/**
 * Demo helper for previews and mockups: drives a bar from 0 to 100 at an uneven, believable
 * pace (fast start, a stall, a finish). Returns a stop function. Never use it for real work.
 */
function simulateUpload(el, { duration = 4000, onDone } = {}) {
  const start = performance.now();
  let frame = 0;
  const pace = (t) => (t < 0.35 ? t * 1.6 : t < 0.6 ? 0.56 + (t - 0.35) * 0.3 : 0.635 + (t - 0.6) * 0.9125);
  const step = (now) => {
    const t = clamp((now - start) / duration, 0, 1);
    setProgress(el, pace(t) * 100);
    if (t < 1) frame = requestAnimationFrame(step);
    else onDone?.();
  };
  frame = requestAnimationFrame(step);
  return () => cancelAnimationFrame(frame);
}

  return { setProgress };
  })();

  /* ---------- the app ---------- */
/* Orrery preview: one script for every screen. The agent run is scripted sample content. */


const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const wait = (ms, signal) => new Promise((res) => { const t = setTimeout(res, ms); signal?.addEventListener("abort", () => { clearTimeout(t); res(); }); });
const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const THINK = {
  orbit: '<span class="think think-orbit" aria-hidden="true"></span>',
  wave: '<span class="think think-wave" aria-hidden="true">' + "<i></i>".repeat(9) + "</span>",
  spark: '<span class="think think-spark" aria-hidden="true"><i></i><i></i><i></i></span>',
  orb: '<span class="think think-orb" aria-hidden="true"></span>',
};
const thinkStyle = () => localStorage.getItem("orrery-think") || "orbit";

/* ---------- theme (every screen) ---------- */
const applyTheme = (t) => { document.documentElement.dataset.theme = t; localStorage.setItem("orrery-theme", t); };
$$("[data-theme-toggle]").forEach((b) => {
  const sync = () => b.setAttribute("aria-pressed", String(document.documentElement.dataset.theme === "light"));
  sync();
  b.addEventListener("click", () => themeReveal(b, () => { applyTheme(document.documentElement.dataset.theme === "light" ? "dark" : "light"); sync(); }));
});

/* ---------- composer (home and thread) ---------- */
function composer(form, { onSend, onStop } = {}) {
  const field = $("textarea", form);
  const send = $(".send", form);
  const label = $(".swap", send);
  let mode = "send";
  const setMode = (m) => {
    if (m === mode) return;
    mode = m;
    send.dataset.mode = m;
    send.setAttribute("aria-label", m === "stop" ? "Stop (Esc)" : "Send");
    const icon = document.createElement("i");
    icon.className = `ph-fill ${m === "stop" ? "ph-stop" : "ph-arrow-up"}`;
    icon.setAttribute("aria-hidden", "true");
    swapText(label, icon);
    form.classList.toggle("is-working", m === "stop");
  };
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    if (mode === "stop") return onStop?.();
    const text = field.value.trim();
    if (!text) return field.focus();
    onSend?.(text);
  });
  field.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); form.requestSubmit(); }
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && mode === "stop") onStop?.(); });

  // voice: a real level meter from the microphone, never a fake waveform
  const mic = $(".mic", form);
  let stream, ctx, raf;
  mic?.addEventListener("click", async () => {
    if (mic.getAttribute("aria-pressed") === "true") return stopMic();
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    } catch {
      $(".composer-hint", form).textContent = "Microphone is blocked. Allow it in the browser to talk to Orrery.";
      return;
    }
    mic.setAttribute("aria-pressed", "true");
    form.classList.add("is-listening");
    ctx = new AudioContext();
    const an = ctx.createAnalyser();
    an.fftSize = 64;
    ctx.createMediaStreamSource(stream).connect(an);
    const bins = new Uint8Array(an.frequencyBinCount);
    const bars = $$(".wave i", form);
    const draw = () => {
      an.getByteFrequencyData(bins);
      bars.forEach((b, i) => b.style.setProperty("--lv", (bins[i + 2] / 255).toFixed(2)));
      raf = setTimeout(draw, 50);
    };
    draw();
  });
  function stopMic() {
    clearTimeout(raf);
    stream?.getTracks().forEach((t) => t.stop());
    ctx?.close();
    mic.setAttribute("aria-pressed", "false");
    form.classList.remove("is-listening");
  }
  return { setMode, field };
}

/* ---------- home ---------- */
function home() {
  const form = $("#composer");
  composer(form, { onSend: (q) => { location.href = `thread.html?q=${encodeURIComponent(q)}`; } });
  $$(".prompts .chip").forEach((c) => c.addEventListener("click", () => {
    const f = $("textarea", form);
    f.value = c.dataset.prompt;
    f.focus();
  }));
}

/* ---------- thread: a scripted agent run ---------- */
const STEPS = [
  ["Reading your question", "A 1920s mid-terrace, solid brick walls, about 85 m²"],
  ["Searching 3 sources", "heatguide.example · retrofit-notes.example · forum.example"],
  ["Comparing 4 heat pumps", "Output at −3 °C, noise at 1 m, installed price"],
  ["Checking grant rules", "Eligibility for older homes with solid walls"],
  ["Writing the summary", ""],
];
const ANSWER_1 = "For a solid-wall terrace of this size, a 6 to 8 kW air-to-water unit is the sensible range. Solid brick loses heat faster than cavity walls, so sizing on the cold-day figure, not the brochure figure, matters more than the brand.";
const ANSWER_2 = "Two of the four models stay under 45 dB at one metre, which matters in a terrace where the outdoor unit sits close to a neighbour's window. The grant applies to your house type, but the installer has to complete a heat loss survey first.";

function thread() {
  const q = new URLSearchParams(location.search).get("q") || "Which heat pump suits a 1920s terraced house, and what would it cost?";
  $("#q").textContent = q;
  $("#title").textContent = q;
  document.title = `${q.slice(0, 48)} — Orrery`;
  const view = $(".view");
  const scroller = $("#thread");
  const first = $("#first-reply");
  const blank = first.cloneNode(true);       // an empty reply block, cloned for each follow-up
  blank.removeAttribute("id");
  $(".sources", blank).remove();
  $(".follow", blank).remove();
  const jump = $("#jump");
  let stick = true;
  scrollFade(scroller);
  scroller.addEventListener("scroll", () => {
    stick = scroller.scrollHeight - scroller.scrollTop - scroller.clientHeight < 80;
    jump.hidden = stick;
  }, { passive: true });
  const follow = () => { if (stick) scroller.scrollTo({ top: scroller.scrollHeight, behavior: reduced() ? "auto" : "smooth" }); };
  jump.addEventListener("click", () => { stick = true; jump.hidden = true; follow(); });

  let ctrl;
  const ui = composer($("#composer"), { onStop: () => ctrl?.abort(), onSend: (text) => {
    // follow-ups: the question, then a new reply block under it (short canned reply for the preview)
    const m = document.createElement("div");
    m.className = "msg-user reveal-up";
    m.textContent = text;
    const reply = blank.cloneNode(true);
    $("#col").append(m, reply);
    ui.field.value = "";
    stick = true; follow();
    run(reply, true);
  } });

  async function run(reply, short) {
    const status = $(".status", reply), log = $(".log", reply), answer = $(".answer", reply);
    ctrl = new AbortController();
    const { signal } = ctrl;
    view.classList.add("is-working");
    ui.setMode("stop");
    const started = performance.now();
    status.classList.remove("is-done");
    status.innerHTML = `${THINK[thinkStyle()]}<span class="shimmer-label status-text">Starting</span><time aria-hidden="true"></time>`;
    const clock = setInterval(() => {
      const s = Math.round((performance.now() - started) / 1000);
      if (s >= 3) $("time", status).textContent = `${s}s`;
    }, 500);
    const setStatus = (t) => { swapText($(".status-text", status), t); };
    let stopped = false;
    signal.addEventListener("abort", () => { stopped = true; });

    const steps = short ? [["Checking your follow-up against the sources", ""], ["Writing the reply", ""]] : STEPS;
    let done = 0;
    for (const [title, detail] of steps) {
      if (stopped) break;
      setStatus(title);
      const row = document.createElement("div");
      row.className = "step";
      row.dataset.state = "running";
      row.innerHTML = `<b>${title}</b>${detail ? `<small>${detail}</small>` : ""}`;
      const li = insertRow(log, row, { sharpen: true });
      log.style.setProperty("--log-p", "1");
      follow();
      if (title.startsWith("Searching")) {
        await wait(700, signal);
        $(".sources", reply).hidden = false;
        $$(".sources .src", reply).forEach((s, i) => { s.style.animationDelay = `${i * 90}ms`; s.classList.add("reveal-up"); });
      }
      await wait(short ? 700 : 1100, signal);
      row.dataset.state = stopped ? "stopped" : "done";
      done++;
      li.dataset.done = "";
    }
    if (!stopped) {
      setStatus("Writing");
      const p1 = document.createElement("p");
      answer.append(p1);
      await streamWords(p1, short ? "Yes. Both quiet models fit a narrow side return, but the second needs a 1.2 m clearance at the front, so check the path width before you choose it." : ANSWER_1, { signal });
      follow();
      if (!short && !stopped) {
        const table = $("#compare-tpl").content.cloneNode(true);
        const box = table.firstElementChild;
        box.classList.add("reveal-up");
        answer.append(box);
        follow();
        await wait(400, signal);
        const p2 = document.createElement("p");
        answer.append(p2);
        await streamWords(p2, ANSWER_2, { signal });
        $(".follow", reply).hidden = false;
        $(".follow", reply).classList.add("reveal-up");
      }
      follow();
    }
    clearInterval(clock);
    const secs = Math.max(1, Math.round((performance.now() - started) / 1000));
    status.classList.add("is-done");
    status.innerHTML = stopped
      ? `<i class="ph-light ph-stop-circle" aria-hidden="true"></i><span>Stopped after ${done} of ${steps.length} steps</span>`
      : `<i class="ph-light ph-check-circle" aria-hidden="true"></i><span>Worked for ${secs}s · ${steps.length} steps</span>`;
    announce(stopped ? "Stopped" : "Answer ready");
    view.classList.remove("is-working");
    ui.setMode("send");
  }
  $$(".follow .chip", first).forEach((c) => c.addEventListener("click", () => { ui.field.value = c.textContent.trim(); ui.field.focus(); }));
  setTimeout(() => run(first, false), reduced() ? 100 : 500);
}

/* ---------- runs ---------- */
function runs() {
  // live progress on the running agent (preview pacing)
  const bar = $("#run-1 .progress");
  let v = 34;
  const tick = setInterval(() => {
    v = Math.min(100, v + Math.random() * 6);
    setProgress(bar, v, { label: `${Math.round(v)}% of 40 listings checked` });
    $("#run-1-note").textContent = `${Math.round(v * 0.4)} of 40 listings checked`;
    if (v >= 100) {
      clearInterval(tick);
      bar.dataset.state = "done";
      const st = $("#run-1 .run-state");
      st.className = "run-state is-done";
      st.innerHTML = '<i class="ph-light ph-check-circle" aria-hidden="true"></i>Done';
      announce("Flat search finished");
    }
  }, 900);
  $("#retry").addEventListener("click", (e) => {
    const b = e.currentTarget;
    b.setAttribute("aria-busy", "true");
    setTimeout(() => {
      b.removeAttribute("aria-busy");
      const st = $("#run-3 .run-state");
      st.className = "run-state";
      st.innerHTML = `${THINK[thinkStyle()]}Running`;
      b.hidden = true;
    }, 1200);
  });
  // thinking indicator style: a product preference with live previews
  const group = $("#think-styles");
  $$("button", group).forEach((b) => {
    b.querySelector(".slot").innerHTML = THINK[b.dataset.style];
    b.setAttribute("aria-checked", String(b.dataset.style === thinkStyle()));
  });
  const items = $$("button", group);
  const pick = (btn, focus) => {
    items.forEach((x) => { x.setAttribute("aria-checked", String(x === btn)); x.tabIndex = x === btn ? 0 : -1; });
    if (focus) btn.focus();
    localStorage.setItem("orrery-think", btn.dataset.style);
    $$("#run-1 .think, #run-3 .think").forEach((t) => (t.outerHTML = THINK[btn.dataset.style]));
    announce(`${btn.textContent.trim()} indicator selected`);
  };
  items.forEach((btn) => {
    btn.tabIndex = btn.getAttribute("aria-checked") === "true" ? 0 : -1;
    btn.addEventListener("click", () => pick(btn));
    btn.addEventListener("keydown", (e) => {
      const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (!step) return;
      e.preventDefault();
      pick(items[(items.indexOf(btn) + step + items.length) % items.length], true);
    });
  });
  $$(".think[data-live]").forEach((t) => (t.outerHTML = THINK[thinkStyle()]));
}

const pages = { home, thread, runs };
pages[document.body.dataset.page]?.();
})();
