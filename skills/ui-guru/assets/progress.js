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
export function setProgress(el, value, { label } = {}) {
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
export function createTopBar({ el, delay = 160, minVisible = 450, creep = 0.09 } = {}) {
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
export function scrollProgress(el) {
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
export function blurUp(scope = document) {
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
export function simulateUpload(el, { duration = 4000, onDone } = {}) {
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
