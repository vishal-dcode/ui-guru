/*
  UI Guru reveal.js
  Adds .js to <html> and toggles .is-in on .reveal, .rise, .clip-reveal, .draw-in, .track-in
  and .cut elements once, when 18% visible. Pairs with assets/motion.css.
  Groups with data-cascade get widening follower delays from motion.css (a lead, then a cascade).
  Children of [data-stagger] get --i = 0,1,2... (capped at 8) for a natural stagger.
  Content is never hidden without JS (the hidden state needs the .js class).

  In <head>, before any CSS paints (stops a flash of content before it hides):
    <script>document.documentElement.classList.add("js")</script>
  Then at the end of <head>:
    <script src="reveal.js" defer></script>   or   import "./reveal.js";
*/
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.add("js");

  var SELECTOR = ".reveal, .rise, .clip-reveal, .draw-in, .track-in, .cut";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function setIndices(scope) {
    (scope || document).querySelectorAll("[data-stagger]").forEach(function (group) {
      var i = 0;
      Array.prototype.forEach.call(group.children, function (child) {
        child.style.setProperty("--i", String(Math.min(i++, 8)));
      });
    });
    (scope || document).querySelectorAll(".rise").forEach(function (el) {
      el.querySelectorAll(".line > span").forEach(function (span, i) {
        span.style.setProperty("--i", String(i));
      });
    });
    (scope || document).querySelectorAll(".draw-in").forEach(function (svg) {
      svg.querySelectorAll("path, line, polyline, rect, circle").forEach(function (p, i) {
        if (!p.hasAttribute("pathLength")) p.setAttribute("pathLength", "1");
        p.style.setProperty("--i", String(Math.min(i, 12)));
      });
    });
  }

  function init() {
    setIndices();
    var items = document.querySelectorAll(SELECTOR);
    if (reduce || !("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("is-in"); });
      return;
    }
    // In when 18% of it shows, or when it fills a quarter of the screen (very tall elements
    // can never reach an 18% ratio).
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var enough = e.intersectionRatio >= 0.18 || e.intersectionRect.height >= window.innerHeight * 0.25;
        if (e.isIntersecting && enough) {
          e.target.classList.add("is-in");
          io.unobserve(e.target);
        }
      });
    }, { threshold: [0, 0.05, 0.1, 0.18], rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (el) { io.observe(el); });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
