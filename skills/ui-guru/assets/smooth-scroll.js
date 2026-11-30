/*
  UI Guru smooth-scroll.js
  Lenis smooth scroll for marketing, editorial and portfolio pages (never apps or dashboards).
  Lenis: MIT, darkroom.engineering, https://github.com/darkroomengineering/lenis

  Plain HTML:
    <link rel="stylesheet" href="https://unpkg.com/lenis@1.3.29/dist/lenis.css">
    <script src="https://unpkg.com/lenis@1.3.29/dist/lenis.min.js" defer></script>
    <script src="smooth-scroll.js" defer></script>
  Bundlers: import Lenis from "lenis"; window.Lenis = Lenis; then import this file,
  or copy the options below into your own setup (references/smooth-scroll.md).

  Options via attributes on <html>:
    data-lenis-lerp="0.08"      smoothing (0.06 luxury, 0.08 editorial, 0.1 default, 0.13 snappy)
    data-lenis-offset="-80"     anchor offset for a sticky header (default: minus header height)
    data-lenis="off"            disable on this page
*/
(function () {
  "use strict";
  var root = document.documentElement;
  if (root.getAttribute("data-lenis") === "off") return;
  if (typeof window.Lenis !== "function") {
    console.warn("[ui-guru] Lenis not loaded; native scroll kept.");
    return;
  }

  var header = document.querySelector("[data-sticky-header], header");
  var headerH = header ? Math.round(header.getBoundingClientRect().height) : 0;
  var lerp = parseFloat(root.getAttribute("data-lenis-lerp") || "0.1");
  var offset = parseFloat(root.getAttribute("data-lenis-offset") || String(-(headerH + 16)));

  var lenis = new window.Lenis({
    lerp: lerp,
    autoRaf: true,
    anchors: { offset: offset },
    allowNestedScroll: true,     // menus, selects, dialogs and code blocks scroll natively
    autoToggle: true,            // stops when html gets overflow:hidden (modal scroll lock)
    stopInertiaOnNavigate: true
    // prefers-reduced-motion is honoured by Lenis itself (smoothing off, jumps instant)
  });

  // Pause and resume helpers for menus and dialogs without a scroll lock
  window.uiGuruScroll = {
    lenis: lenis,
    stop: function () { lenis.stop(); },
    start: function () { lenis.start(); },
    to: function (target, opts) { lenis.scrollTo(target, Object.assign({ offset: offset }, opts || {})); }
  };

  // Elements that open overlays can declare data-scroll-lock to pause page scroll
  document.addEventListener("ui-guru:lock", function () { lenis.stop(); });
  document.addEventListener("ui-guru:unlock", function () { lenis.start(); });

  // Recalculate once fonts and images have settled
  var settled = document.fonts && document.fonts.ready;
  if (settled) settled.then(function () { lenis.resize(); });
  window.addEventListener("load", function () { lenis.resize(); });
})();
