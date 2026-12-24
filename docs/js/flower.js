// SPDX-License-Identifier: AGPL-3.0-only
// SAHANU was created by Petrov Adrian-Marian.
// Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
// Draws the orbits in flowers.js. All points were calculated by the engine.
"use strict";
(() => {
  const c = document.getElementById("flower"), g = c.getContext("2d"), fr = document.getElementById("fr"), still = matchMedia("(prefers-reduced-motion: reduce)").matches; let raf;
  function draw(f) {
    cancelAnimationFrame(raf); const p = f.p, R = Math.max(...p.map((q) => Math.hypot(...q))), s = 425 / R; let i = 0;
    g.globalCompositeOperation = "source-over"; g.clearRect(0, 0, 900, 900); const z = g.createRadialGradient(450, 450, 0, 450, 450, 44); z.addColorStop(0, "#fff"); z.addColorStop(.35, "#ffc94d"); z.addColorStop(1, "rgba(255,180,60,0)"); g.fillStyle = z; g.fillRect(400, 400, 100, 100);
    g.globalCompositeOperation = "lighter"; g.lineJoin = "round";
    (function step() {
      const e = still ? p.length - 1 : Math.min(p.length - 1, i + Math.ceil(p.length / 75));
      while (i < e) { const m = Math.min(e, i + 12), t = i / p.length; for (const [w, a] of [[9, .07], [2, .7]]) { g.strokeStyle = `rgba(${70 + 185 * t},${160 + 20 * t},${255 - 195 * t},${a})`; g.lineWidth = w; g.beginPath(); for (let j = i; j <= m; j++) g.lineTo(450 + p[j][0] * s, 450 - p[j][1] * s); g.stroke(); } i = m; }
      if (i < p.length - 1) raf = requestAnimationFrame(step);
    })();
  }
  fr.oninput = () => { const f = FLOWERS[fr.value], n = `3D[${f.x.toLocaleString("en")}]`; document.getElementById("fx").textContent = n; fr.setAttribute("aria-valuetext", n); document.getElementById("ft").textContent = f.x ? `A nearly round orbit needs ${f.t.toLocaleString("en")} turns from one closest point to the next.` : "This is our space. The orbit closes after exactly one turn."; draw(f); };
  fr.oninput();
})();
