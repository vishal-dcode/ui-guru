// Scale the fixed 1200x900 board to the window width (never above 1x).
const board = document.querySelector(".board");
const fit = () => {
  const k = Math.min(1, (window.innerWidth - 24) / 1200);
  board.style.zoom = k;
};
fit();
addEventListener("resize", fit);
