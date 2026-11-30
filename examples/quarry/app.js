/* Quarry preview script.
   A classic script (not a module) so the page also works when opened straight from disk.
   It holds the kit helpers it uses, each in its own scope, then the app itself. */
(() => {
"use strict";
  /* ---------- from ui-guru/assets/interactions.js (unchanged apart from the wrapper) ---------- */
  const { swapText, segmented, insertRow, removeRow, scrollFade, rollNumber, undoToast, themeReveal, announce } = (() => {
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

  return { swapText, segmented, insertRow, removeRow, scrollFade, rollNumber, undoToast, themeReveal, announce };
  })();

  /* ---------- the app ---------- */
/* Quarry preview: one script for every screen. Sample data only. */

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const CASCADE = [0, 60, 140, 240, 370, 540];
const ROW = { tag: "div", className: "trow", role: "listitem" };
const TICK = '<svg viewBox="0 0 12 12" class="tick" aria-hidden="true"><path d="M2.5 6.2 5 8.6l4.6-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg>';

const PEOPLE = {
  priya: { name: "Priya Raman", role: "Ops lead, Kestrel Freight" },
  tomas: { name: "Tomás Ibarra", role: "Founder, Lumo Bikes" },
  halima: { name: "Halima Osei", role: "Finance manager, Tern Health" },
  jonah: { name: "Jonah Feld", role: "Store owner, Ferngate" },
  mei: { name: "Mei Tanaka", role: "Designer, Saltbox Studio" },
  arturo: { name: "Arturo Vela", role: "Dispatcher, Kestrel Freight" },
  sade: { name: "Sade Bello", role: "Product manager, Orla" },
  kenji: { name: "Kenji Mori", role: "Bookkeeper, self-employed" },
};
const INTERVIEWS = [
  { id: 1, who: "priya", study: "Onboarding", date: "Nov 26", len: "42:10", tags: 9 },
  { id: 2, who: "tomas", study: "Pricing", date: "Nov 25", len: "36:48", tags: 6 },
  { id: 3, who: "halima", study: "Pricing", date: "Nov 24", len: "51:02", tags: 12 },
  { id: 4, who: "jonah", study: "Mobile beta", date: "Nov 21", len: "28:15", tags: 4 },
  { id: 5, who: "mei", study: "Onboarding", date: "Nov 20", len: "47:33", tags: 8 },
  { id: 6, who: "arturo", study: "Mobile beta", date: "Nov 19", len: "33:40", tags: 5 },
  { id: 7, who: "sade", study: "Onboarding", date: "Nov 18", len: "39:05", tags: 7 },
];
const EXTRA = { id: 8, who: "kenji", study: "Pricing", date: "Nov 28", len: "44:21", tags: 0 };

/* ---------- theme (every screen) ---------- */
const THEME_KEY = "quarry-theme";
function applyTheme(choice) {
  const dark = choice === "dark" || (choice === "system" && matchMedia("(prefers-color-scheme: dark)").matches);
  document.documentElement.dataset.theme = dark ? "dark" : "light";
  document.documentElement.style.colorScheme = dark ? "dark" : "light";
}

/* ---------- overview ---------- */
const PERIODS = {
  "7": { interviews: 6, highlights: 48, insights: 2, hours: 4, bars: [11, 8, 7, 5, 3] },
  "30": { interviews: 24, highlights: 212, insights: 6, hours: 17, bars: [38, 29, 22, 17, 9] },
  "90": { interviews: 61, highlights: 587, insights: 14, hours: 44, bars: [96, 71, 64, 40, 31] },
};
function overview() {
  const show = (key) => {
    const p = PERIODS[key];
    ["interviews", "highlights", "insights", "hours"].forEach((k) => rollNumber($(`#st-${k}`), p[k]));
    const max = Math.max(...p.bars);
    $$(".bar-row").forEach((row, i) => {
      row.querySelector(".bar-fill").style.setProperty("--v", (p.bars[i] / max).toFixed(3));
      row.querySelector("b").textContent = p.bars[i];
    });
  };
  segmented($("#period"), { onChange: (b) => show(b.dataset.period) });
  show("30");
}

/* ---------- interviews ---------- */
function rowEl(d) {
  const p = PEOPLE[d.who];
  const el = document.createElement("div");
  el.className = "tr";
  el.dataset.id = d.id;
  el.innerHTML = `
    <span class="check-hit"><span class="check" role="checkbox" aria-checked="false" tabindex="0" aria-label="Select ${p.name}">${TICK}</span></span>
    <span class="cell-person"><img class="av" src="avatars/${d.who}.svg" alt="" width="28" height="28"><span><b>${p.name}</b><small>${p.role}</small></span></span>
    <span class="col-study"><span class="chip${d.study === "Pricing" ? " is-accent" : ""}"><span class="dot"></span>${d.study}</span></span>
    <span class="muted col-date">${d.date}</span>
    <span class="muted num col-len">${d.len}</span>
    <span class="muted num col-tags">${d.tags ? d.tags + " tags" : "Not tagged"}</span>
    <button class="btn btn-ghost btn-square" type="button" data-remove aria-label="Remove ${p.name}"><i class="ph ph-trash" aria-hidden="true"></i></button>`;
  return el;
}
function interviews() {
  const body = $("#rows");
  const ctx = $("#ctx");
  const toasts = $("#toasts");
  let filter = "All";
  let data = [...INTERVIEWS];
  const selected = new Set();

  const updateCtx = () => {
    const n = selected.size;
    ctx.dataset.open = String(n > 0);
    if (n > 0) swapText($("#ctx-label"), `${n} selected`, { say: `${n} selected` });
  };
  const render = async (animate) => {
    body.replaceChildren();
    const list = data.filter((d) => filter === "All" || d.study === filter);
    $("#empty").hidden = list.length > 0;
    for (const [i, d] of list.entries()) {
      if (animate && !reduced() && i < CASCADE.length) {
        setTimeout(() => insertRow(body, rowEl(d), ROW), CASCADE[i]);
      } else {
        const r = insertRow(body, rowEl(d), ROW);
        if (!animate) r.removeAttribute("data-state");
      }
    }
  };
  const removeIds = async (ids) => {
    const gone = data.filter((d) => ids.includes(d.id)).map((d) => ({ d, at: data.indexOf(d) }));
    data = data.filter((d) => !ids.includes(d.id));
    ids.forEach((id) => selected.delete(id));
    updateCtx();
    await Promise.all(ids.map((id) => { const r = body.querySelector(`.tr[data-id="${id}"]`); return r ? removeRow(r) : null; }));
    const label = gone.length === 1 ? `Removed ${PEOPLE[gone[0].d.who].name}` : `Removed ${gone.length} interviews`;
    undoToast(toasts, label, {
      onUndo: () => {
        gone.sort((a, b) => a.at - b.at).forEach(({ d, at }) => data.splice(at, 0, d));
        gone.forEach(({ d }) => {
          if (filter !== "All" && d.study !== filter) return;
          const visible = data.filter((x) => filter === "All" || x.study === filter);
          const next = visible[visible.indexOf(d) + 1];
          const before = next ? body.querySelector(`.tr[data-id="${next.id}"]`)?.closest(".trow") : null;
          insertRow(body, rowEl(d), { ...ROW, before, fresh: true });
        });
        $("#empty").hidden = true;
        announce("Restored");
      },
    });
    if (!data.some((d) => filter === "All" || d.study === filter)) $("#empty").hidden = false;
  };

  body.addEventListener("click", (e) => {
    const rm = e.target.closest("[data-remove]");
    if (rm) return removeIds([Number(rm.closest(".tr").dataset.id)]);
    const box = e.target.closest(".check-hit")?.querySelector(".check");
    if (box) toggle(box);
  });
  body.addEventListener("keydown", (e) => {
    if ((e.key === " " || e.key === "Enter") && e.target.matches(".check")) { e.preventDefault(); toggle(e.target); }
  });
  function toggle(box) {
    const row = box.closest(".tr");
    const id = Number(row.dataset.id);
    const on = box.getAttribute("aria-checked") !== "true";
    box.setAttribute("aria-checked", String(on));
    row.closest(".trow").classList.toggle("is-selected", on);
    on ? selected.add(id) : selected.delete(id);
    updateCtx();
  }
  $("#ctx-remove").addEventListener("click", () => removeIds([...selected]));
  $("#ctx-clear").addEventListener("click", () => {
    $$(".check[aria-checked='true']", body).forEach((b) => toggle(b));
  });
  $("#add").addEventListener("click", (e) => {
    if (data.some((d) => d.id === EXTRA.id)) return announce("Already added");
    data.unshift(EXTRA);
    if (filter !== "All" && filter !== EXTRA.study) segTabs.select(0);
    insertRow(body, rowEl(EXTRA), { ...ROW, before: body.firstElementChild, fresh: true });
    $("#empty").hidden = true;
    e.currentTarget.disabled = true;
    announce(`Added ${PEOPLE[EXTRA.who].name}`);
  });
  const segTabs = segmented($("#filters"), { line: true, onChange: (b) => { filter = b.dataset.filter; render(true); } });
  scrollFade(body);

  // first paint: skeleton rows, then the data arrives
  setTimeout(() => { $("#sk").remove(); body.hidden = false; render(true); }, reduced() ? 0 : 650);
  if (location.hash === "#new") $("#add").focus();
}

/* ---------- insights: dialog stack ---------- */
function insights() {
  const host = $("#layers");
  const l1 = $("#layer-insight");
  const l2 = $("#layer-link");
  let opener = null;
  let card = null;
  const trap = (e, layer) => {
    if (e.key !== "Tab") return;
    const f = $$("button, input, [href]", layer).filter((n) => !n.disabled);
    if (!f.length) return;
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f.at(-1).focus(); }
    else if (!e.shiftKey && document.activeElement === f.at(-1)) { e.preventDefault(); f[0].focus(); }
  };
  const leave = (layer) => new Promise((done) => {
    if (reduced()) { layer.hidden = true; return done(); }
    layer.classList.add("is-leaving");
    layer.addEventListener("animationend", () => { layer.classList.remove("is-leaving"); layer.hidden = true; done(); }, { once: true });
  });
  const openInsight = (c) => {
    card = c;
    opener = c;
    $("#li-title").textContent = c.querySelector("p").textContent;
    rollNumber($("#li-count"), c.dataset.evidence);
    host.hidden = false;
    l1.hidden = false;
    document.body.style.overflow = "hidden";
    $("#li-close").focus();
  };
  const closeAll = async () => {
    if (!l2.hidden) await leave(l2);
    l1.classList.remove("is-under");
    await leave(l1);
    host.hidden = true;
    document.body.style.overflow = "";
    opener?.focus();
  };
  const openLink = () => {
    l1.classList.add("is-under");
    l1.setAttribute("aria-hidden", "true");
    l2.hidden = false;
    $$("input", l2).forEach((i) => (i.checked = false));
    $("input", l2).focus();
  };
  const closeLink = async (commit) => {
    const n = $$("input:checked", l2).length;
    await leave(l2);
    l1.classList.remove("is-under");
    l1.removeAttribute("aria-hidden");
    $("#li-link").focus();
    if (commit && n) {
      const total = Number(card.dataset.evidence) + n;
      card.dataset.evidence = total;
      card.querySelector("[data-ev]").textContent = total;
      rollNumber($("#li-count"), total);
      announce(`${n} interview${n > 1 ? "s" : ""} linked`);
    }
  };
  $$(".card").forEach((c) => c.addEventListener("click", () => openInsight(c)));
  $("#li-close").addEventListener("click", closeAll);
  $("#li-done").addEventListener("click", closeAll);
  $("#li-link").addEventListener("click", openLink);
  $("#ll-cancel").addEventListener("click", () => closeLink(false));
  $("#ll-back").addEventListener("click", () => closeLink(false));
  $("#ll-confirm").addEventListener("click", () => closeLink(true));
  $(".scrim", host).addEventListener("click", () => (l2.hidden ? closeAll() : closeLink(false)));
  host.addEventListener("keydown", (e) => {
    const top = l2.hidden ? l1 : l2;
    if (e.key === "Escape") { e.preventDefault(); l2.hidden ? closeAll() : closeLink(false); }
    trap(e, top);
  });
}

/* ---------- settings ---------- */
function settings() {
  segmented($("#set-tabs"), { line: true, onChange: (b) => {
    $$("[data-panel]").forEach((p) => (p.hidden = p.dataset.panel !== b.dataset.tab));
  } });
  // copy invite link: morph
  const copy = $("#copy");
  copy.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText($("#invite").value); } catch { /* preview: clipboard may be blocked */ }
    const label = $(".swap", copy);
    swapText(label, "Copied", { say: "Invite link copied" });
    copy.querySelector("i").className = "ph ph-check";
    clearTimeout(copy._t);
    copy._t = setTimeout(() => { swapText(label, "Copy link"); copy.querySelector("i").className = "ph ph-copy"; }, 1600);
  });
  // theme picker with the circular reveal from the chosen option
  const current = localStorage.getItem(THEME_KEY) || "light";
  $$("#theme-pick button").forEach((b) => {
    b.setAttribute("aria-checked", String(b.dataset.theme === current));
    b.tabIndex = b.dataset.theme === current ? 0 : -1;
  });
  $$("#theme-pick button").forEach((b) => b.addEventListener("click", () => {
    const choice = b.dataset.theme;
    localStorage.setItem(THEME_KEY, choice);
    $$("#theme-pick button").forEach((x) => { x.setAttribute("aria-checked", String(x === b)); x.tabIndex = x === b ? 0 : -1; });
    themeReveal(b, () => applyTheme(choice));
  }));
  $("#theme-pick").addEventListener("keydown", (e) => {
    const items = $$("#theme-pick button");
    const i = items.indexOf(document.activeElement);
    const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (i < 0 || !step) return;
    e.preventDefault();
    const next = items[(i + step + items.length) % items.length];
    next.focus(); next.click();
  });
  // switches
  $$(".switch").forEach((s) => s.addEventListener("click", () => s.setAttribute("aria-checked", String(s.getAttribute("aria-checked") !== "true"))));
  // save: busy, then a morph to "Saved"
  const save = $("#save");
  save.addEventListener("click", async () => {
    if (save.getAttribute("aria-busy") === "true") return;
    save.setAttribute("aria-busy", "true");
    await wait(900);
    save.removeAttribute("aria-busy");
    const label = $(".swap", save);
    swapText(label, "Saved", { say: "Settings saved" });
    save.querySelector(".btn-icon").className = "ph ph-check btn-icon";
    await wait(1600);
    swapText(label, "Save changes");
    save.querySelector(".btn-icon").className = "ph ph-floppy-disk btn-icon";
  });
}

const pages = { overview, interviews, insights, settings };
pages[document.body.dataset.page]?.();
})();
