/*
  UI Guru: mobile menu (references/components.md, Mobile menu)
  A 44px button opens a full-screen panel: aria-expanded and label kept in sync, page scroll
  locked (Lenis paused through window.uiGuruScroll), focus moved in and trapped, Escape and link
  clicks close it, focus returns to the button. Links get --i for a 40ms stagger in CSS.

  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu"
          aria-label="Open menu"><span></span><span></span></button>
  <div class="mobile-menu" id="mobile-menu" hidden data-lenis-prevent><nav>...links...</nav></div>

  import { initMobileMenu } from "./mobile-menu.js";
  const stop = initMobileMenu(document.querySelector(".menu-btn"));

  CSS it expects (copy and restyle):
    .menu-open, .menu-open body { overflow: hidden; }
    .mobile-menu a { animation: menu-in 300ms var(--ease-out) both; animation-delay: calc(var(--i) * 40ms); }
    @keyframes menu-in { from { opacity: 0; translate: 0 8px; } }
*/
export function initMobileMenu(button, options = {}) {
  if (!button) return () => {};
  const panel = document.getElementById(button.getAttribute("aria-controls"));
  if (!panel) return () => {};
  const o = Object.assign({ openLabel: "Open menu", closeLabel: "Close menu", breakpoint: 768 }, options);
  const focusables = () => [...panel.querySelectorAll('a[href], button:not([disabled]), input, select, textarea, [tabindex]:not([tabindex="-1"])')];
  focusables().forEach((el, i) => el.style.setProperty("--i", i));

  const isOpen = () => button.getAttribute("aria-expanded") === "true";
  function setOpen(open, { restoreFocus = true } = {}) {
    button.setAttribute("aria-expanded", String(open));
    button.setAttribute("aria-label", open ? o.closeLabel : o.openLabel);
    panel.hidden = !open;
    document.documentElement.classList.toggle("menu-open", open);
    window.uiGuruScroll?.[open ? "stop" : "start"]?.();
    if (open) focusables()[0]?.focus();
    else if (restoreFocus) button.focus();
  }

  const onClick = () => setOpen(!isOpen());
  const onPanelClick = (e) => { if (e.target.closest("a")) setOpen(false, { restoreFocus: false }); };
  const onKey = (e) => {
    if (!isOpen()) return;
    if (e.key === "Escape") { e.preventDefault(); setOpen(false); return; }
    if (e.key !== "Tab") return;
    // trap: cycle between the button (to close) and the panel's links
    const ring = [button, ...focusables()];
    const i = ring.indexOf(document.activeElement);
    const next = e.shiftKey ? (i <= 0 ? ring.length - 1 : i - 1) : (i === ring.length - 1 ? 0 : i + 1);
    e.preventDefault();
    ring[next].focus();
  };
  // close if the viewport grows past the breakpoint while open
  const mq = matchMedia(`(min-width: ${o.breakpoint + 1}px)`);
  const onMq = () => { if (mq.matches && isOpen()) setOpen(false, { restoreFocus: false }); };

  button.addEventListener("click", onClick);
  panel.addEventListener("click", onPanelClick);
  document.addEventListener("keydown", onKey);
  mq.addEventListener("change", onMq);
  return () => {
    button.removeEventListener("click", onClick);
    panel.removeEventListener("click", onPanelClick);
    document.removeEventListener("keydown", onKey);
    mq.removeEventListener("change", onMq);
  };
}
