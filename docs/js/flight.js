// SPDX-License-Identifier: AGPL-3.0-only
// SAHANU was created by Petrov Adrian-Marian.
// Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
// The endless flight. STOPS comes from the engine. After its last entry the road goes on, because there is no last dimension.
"use strict";
(() => {
  const cv = document.getElementById("flight"), g = cv.getContext("2d"), now = document.getElementById("now"), next = document.getElementById("next"), seen = document.getElementById("seen");
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches, GAP = 13, R = 7.2, N = 26;
  const load = (s) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = s; });
  let view, plate, man, ring, tints = [], W, H, z = 0, speed = 0, wish = 1, first = 0, names = STOPS, seenNo = 0, passed = -1, visible = true, last = 0, S, ox, oy, dpr = 1;

  function label(k) {                                   // the name of gate number k, without end
    if (k < names.length) return names[k];
    let n = k - names.length, t = `10^${4 + n % 6}`;
    for (let i = 0; i <= Math.floor(n / 6); i++) t = `10^(${t})`;
    return t.length < 34 ? `${t} D` : `a tower of ${Math.floor(n / 6) + 2} tens D`;
  }
  const tint = (t) => { const a = [66, 150, 255], b = [214, 132, 255], c = [255, 196, 96], m = (p, q, u) => p.map((v, i) => v + (q[i] - v) * u); return t < .5 ? m(a, b, t * 2) : m(b, c, t * 2 - 1); };
  function size() {
    const tall = innerWidth / innerHeight < .95; view = tall ? VIEW.tall : VIEW.wide; const d = dpr = Math.min(devicePixelRatio || 1, 1.6);
    W = cv.width = Math.round(cv.clientWidth * d); H = cv.height = Math.round(cv.clientHeight * d); S = Math.max(W / view.w, H / view.h);
    const horizon = view.man[1] + view.man[3] * .18, mid = view.man[0] + view.man[2] / 2;
    ox = Math.min(0, Math.max(W - view.w * S, W * (tall ? .5 : .62) - mid * view.w * S)); oy = Math.min(0, Math.max(H - view.h * S, H * (tall ? .33 : .47) - horizon * view.h * S));
    return tall ? "tall" : "wide";
  }
  const V = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  function at(p) {
    const { F, U, cam, w, h, fov } = view, d = [p[0] - cam[0], p[1] - cam[1], p[2] - cam[2]], X = [U[1] * F[2] - U[2] * F[1], U[2] * F[0] - U[0] * F[2], U[0] * F[1] - U[1] * F[0]], depth = V(d, F), k = h / (2 * Math.tan(fov / 2));
    return [ox + S * (w / 2 + V(d, X) / depth * k), oy + S * (h / 2 - V(d, U) / depth * k), S * k / depth, depth];
  }
  function draw() {
    g.globalCompositeOperation = "source-over"; g.globalAlpha = 1; g.drawImage(plate, ox, oy, view.w * S, view.h * S); g.globalCompositeOperation = "lighter";
    const base = Math.floor(z / GAP);
    for (let i = N; i >= 0; i--) {
      const k = base + i, zz = k * GAP - z - 5.6 + GAP; if (zz < -5.4) continue;
      const [x, y, s, depth] = at([0, R * .52, zz]), [, wy] = at([0, 0, zz]), r = R * s * 1.12, t = Math.min(1, i / 9), half = /\[/.test(label(first + k)) ? .5 : 1;
      const a = Math.min(1, (zz + 5.4) / 4) * Math.min(1, (N - i) / 6) * half * Math.min(1, .55 + 9 / depth), im = tints[Math.round(t * (tints.length - 1))]; if (r < 1.5 || a <= 0) continue;
      g.save(); g.beginPath(); g.rect(0, 0, W, wy); g.clip(); g.globalAlpha = a; g.drawImage(im, x - r, y - r, 2 * r, 2 * r); g.restore();
      g.save(); g.beginPath(); g.rect(0, wy, W, H - wy); g.clip(); g.globalAlpha = a * .26; g.translate(0, wy); g.scale(1, -1); g.drawImage(im, x - r, y - r - wy, 2 * r, 2 * r); g.restore();
    }
    g.globalCompositeOperation = "source-over"; g.globalAlpha = 1; const m = view.man; g.drawImage(man, ox + m[0] * view.w * S, oy + m[1] * view.h * S, m[2] * view.w * S, m[3] * view.h * S);
    g.textAlign = "center"; g.shadowColor = "#050d22"; g.shadowBlur = 14; const roof = (view === VIEW.tall ? 128 : 74) * dpr; let below = Infinity;
    for (let i = 5; i >= 0; i--) {
      const k = base + i, zz = k * GAP - z - 5.6 + GAP; if (zz < 1) continue;
      const [x, , s] = at([0, 0, zz]), [, top] = at([0, R * 1.52, zz]), f = Math.min(R * s * .19, H * .05), a = Math.min(1, (zz - 1) / 6) * Math.min(1, (6 - i) / 3); if (f < 9) continue;
      const want = top - f * .45, y = Math.max(want, roof + f), a2 = a * Math.max(0, 1 - (y - want) / (f * 2.2)); if (a2 <= .02 || y > below - f * 1.05) continue; below = y; g.globalAlpha = a2; g.font = `600 ${f}px Besley, Georgia, serif`; g.fillStyle = "#fff"; g.fillText(label(first + k), x, y);
    }
    g.shadowBlur = 0; g.globalAlpha = 1;
    if (base !== passed) { passed = base; if (base > 0) seenNo++; now.textContent = label(first + base); next.textContent = label(first + base + 1); seen.textContent = seenNo === 1 ? "1 gate" : `${seenNo} gates`; }
  }
  function frame(t) {
    if (!visible) return; const dt = Math.min(.05, (t - last) / 1000 || 0); last = t; speed += (wish - speed) * Math.min(1, dt * 2.6); z += speed * dt * 3.2; draw(); requestAnimationFrame(frame);
  }
  window.SAHANU_FLY = (list) => { names = list; first = 0; z = 0; passed = -1; seenNo = 0; if (still) draw(); };
  Promise.all([load("img/plate.webp"), load("img/plate-man.webp"), load("img/plate-tall.webp"), load("img/plate-tall-man.webp"), load("img/ring.webp"), document.fonts.load("600 40px Besley")]).then(([a, b, c, d, r]) => {
    ring = r; const pick = () => { const m = size(); plate = m === "tall" ? c : a; man = m === "tall" ? d : b; draw(); };
    for (let i = 0; i < 10; i++) { const o = document.createElement("canvas"); o.width = o.height = ring.width; const q = o.getContext("2d"); q.drawImage(ring, 0, 0); q.globalCompositeOperation = "multiply"; q.fillStyle = `rgb(${tint(i / 9).map(Math.round)})`; q.fillRect(0, 0, o.width, o.height); tints.push(o); }
    pick(); let w0 = innerWidth; addEventListener("resize", () => { if (innerWidth !== w0 || matchMedia("(pointer: fine)").matches) { w0 = innerWidth; pick(); } }); cv.parentElement.classList.add("live");
    const b2 = document.getElementById("faster");
    if (still) { b2.textContent = "Next dimension"; b2.onclick = () => { z += GAP; draw(); }; return; }
    const on = (e) => { wish = 16; b2.setPointerCapture?.(e.pointerId); }, off = () => { wish = 1; };
    b2.addEventListener("pointerdown", on); for (const e of ["pointerup", "pointercancel", "lostpointercapture", "blur"]) b2.addEventListener(e, off);
    b2.addEventListener("keydown", (e) => { if (e.key === " " || e.key === "Enter") { e.preventDefault(); wish = 16; } }); b2.addEventListener("keyup", off); b2.addEventListener("contextmenu", (e) => e.preventDefault());
    new IntersectionObserver(([e]) => { const was = visible; visible = e.isIntersecting; if (visible && !was) { last = performance.now(); requestAnimationFrame(frame); } }).observe(cv); requestAnimationFrame(frame);
  }).catch(() => {});

  // ---- name any dimension ----
  const f = document.getElementById("name-it"), inp = f.querySelector("input"), msg = document.getElementById("name-say"), box = document.getElementById("name-ask");
  const known = /^(\d[\d,. ]*(\^\d+)?|\d+\^\d+)?\s*(million|milion|milioane|quadrillion|quatrilion|quadrilion|quintilion|quintillion|quintilioane|zilion|zillion|hextilions?|hextillions?|hextilioane)?$/i;
  f.onsubmit = (e) => {
    e.preventDefault(); const v = inp.value.trim().replace(/\s*D$/i, "").replace(/\s+/g, " ");
    if (!v || !known.test(v) || /^0+([.,]0+)?$/.test(v)) { msg.textContent = "Write it as a number: 7.5, 1 quadrillion, 9 hextilions or 10^1000."; box.hidden = true; return; }
    if (/^gpt$/i.test(v)) return;
    const plain = /^\d{1,15}$/.test(v.replaceAll(",", "")) ? Number(v.replaceAll(",", "")) : null, part = v.match(/^(\d+)[.,](\d+)$/) && !/,\d{3}$/.test(v), on = [];
    if (part) { const [w, p] = v.split(/[.,]/); on.push(`${w}D[0.${p}]`, `${w}D[1]`, `${w}D[1,000,000]`, `${+w + 1}D`, `${+w + 1}D[0.${p}]`, `${+w + 2}D`); }
    else for (let i = 0; i < 6; i++) { on.push(plain ? `${(plain + i).toLocaleString("en")}D` : i ? `(${v} + ${i}) D` : `${v} D`); if (i < 2) on.push(plain ? `${(plain + i).toLocaleString("en")}D[0.5]` : `(${v}${i ? ` + ${i}` : ""}) D[0.5]`); }
    SAHANU_FLY(on); msg.innerHTML = ""; const s = document.createElement("strong"); s.textContent = on[0]; msg.append(s, " exists. This website has no page about it. Your AI can make one."); box.hidden = false;
    box.querySelector("textarea").value = `Take me to ${on[0]}. Give me its full SAHANU address, tell me what can be observed from there and how numbers lean, and invent one experiment that only makes sense in that place.`;
    box.scrollIntoView({ behavior: still ? "auto" : "smooth", block: "nearest" });
  };
})();
