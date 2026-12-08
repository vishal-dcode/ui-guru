// The dial and the curve follow one number: minutes since high water.
const CYCLE = 745; // 12 h 25 min between two high waters
const turn = document.getElementById("turn");
const hand = document.getElementById("hand");
const wave = turn.closest(".wave");
const say = document.getElementById("say");

const span = (min) => {
  const m = Math.round(min / 5) * 5;
  return [m >= 60 && `${Math.floor(m / 60)} h`, m % 60 && `${m % 60} min`].filter(Boolean).join(" ");
};

function show() {
  const now = Number(turn.value), x = now / CYCLE, half = CYCLE / 2;
  hand.style.transform = `rotate(${x * 360}deg)`;
  wave.style.setProperty("--x", x);
  wave.style.setProperty("--y", 0.5 - 0.406 * Math.cos(2 * Math.PI * x));
  const left = now < half ? half - now : CYCLE - now;
  const text = now === 0 || left < 5
    ? (now > half || now === 0 ? "High water" : "Low water")
    : now < half ? `Falling. Low water in ${span(left)}` : `Rising. High water in ${span(left)}`;
  say.textContent = text;
  turn.setAttribute("aria-valuetext", text);
}
turn.addEventListener("input", show);
show();

// One row open at a time; the open row lights its part.
const buttons = [...document.querySelectorAll(".row button")];
function open(button) {
  for (const b of buttons) {
    const on = b === button;
    b.setAttribute("aria-expanded", on);
    document.querySelector(`[data-part="${b.dataset.for}"]`).classList.toggle("is-on", on);
  }
}
buttons.forEach((b) => b.addEventListener("click", () => open(b.getAttribute("aria-expanded") === "true" ? null : b)));
open(buttons[0]);

document.getElementById("form").addEventListener("submit", (e) => {
  e.preventDefault();
  const email = document.getElementById("email"), msg = document.getElementById("msg"), ok = email.value && email.checkValidity();
  email.setAttribute("aria-invalid", !ok);
  msg.classList.toggle("is-bad", !ok);
  msg.textContent = ok ? "Reserved. (This is a demo, so nothing was sent.)" : "Enter an email address, like you@example.com.";
  if (!ok) email.focus();
});
