// SPDX-License-Identifier: AGPL-3.0-only
// SAHANU was created by Petrov Adrian-Marian.
// Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
// Page around the engine: builds the same command you could type in a terminal, runs it, and draws the points it returns.
"use strict";
const $ = (s) => document.querySelector(s);
const HERE = "M1[0] U1[0] D3[0] N8[0]";
const LEVELS = [["N", "number"], ["D", "dimension"], ["U", "universe"], ["M", "multiverse"]];
const n = (x, d = 4) => Number(x).toLocaleString("en", { maximumFractionDigits: d });
const short = (s) => String(s).replace(/\d{40,}/g, (m) => /^10*$/.test(m) ? `10^${m.length - 1}` : `${m.slice(0, 6)}…${m.slice(-4)} (${m.length} digits)`);
// f: [label, value, flag or null, choices]
const TOOLS = [
  { id: "flower", name: "Grow your flower", ask: "Every number bends gravity a little differently. Type yours and see how a planet moves there. 1 quadrillion works too.",
    f: [["Your number", "19.87"], ["Turns to draw, 1 to 40", "40", "--turns"]], cmd: "orbit-path", also: (a) => [["orbit", a[1]]], draw: flower,
    say: (r, i, [o]) => `This is a planet in subdimension <strong>3D[${esc(i.part)}]</strong>, which ${i.part > 5000 || !/^[\d.]+$/.test(i.part) ? `falls short of 4D by only ${o.result.short_of_4D_by.toPrecision(3)}` : `has dimension ${n(o.result.dimension)}`}. When its orbit is nearly a circle, it needs <strong>${n(o.result.turns_flown ?? o.result.turns_by_formula)} turns</strong> from one closest point to the next. In our space that is exactly 1.${o.result.turns_flown == null ? " So in 40 turns you hardly see it move." : ""}` },
  { id: "towards", name: "Look towards GPT", ask: "Stand in any dimension, however high. How far is it to the new infinity?", f: [["Dimension", "9 hextilions"]], cmd: "towards",
    say: (r) => `You stand in dimension <strong>${esc(r.dimension)}</strong>. Ahead of you there are dimensions without end. The next one, ${esc(r.next_dimension)}, is closer to GPT, and so is every one after it. None is the closest, and none arrives.` },
  { id: "between", name: "Find a place between two", ask: "Two numbers, two dimensions, two universes. There is always something between them.", f: [["First place", "M1[0] U1[0] D3[0] N1[0]"], ["Second place", "M1[0] U1[0] D3[0.1] N1[0]"]], cmd: "between",
    say: (r) => `Between them lies <strong>${esc(r.short)}</strong>. Put it in one of the fields and look again. You will never be finished.` },
  { id: "jump", name: "Jump to another place", ask: "Cross the wall to the next number, dimension, universe or multiverse.",
    f: [["Start address", HERE], ["What to cross", "D", "--level", LEVELS], ["How many positions", "1", "--by"]], cmd: "jump", say: (r) => `You land at <strong>${esc(r.short)}</strong>, before its first part.` },
  { id: "walk", name: "Walk inside a number", ask: "Take as many steps as you like. You can write 10^1000.",
    f: [["Start address", HERE], ["Steps", "10^1000"], ["Size of one step", "1", "--size"], ["Walk inside a", "N", "--level", LEVELS]], cmd: "walk",
    say: (r) => `You are at <strong>${esc(r.short)}</strong>. The next position is still ${esc(short(r.next_position))}, and you have ${r.reached_next_position ? "" : "not "}reached it.` },
  { id: "compare", name: "Put places in order", ask: "Write one address per field.", f: [["First", "M1[0] U1[0] D3[0] N9[0]"], ["Second", "M1[0] U1[0] D3[0] N8[1000000]"], ["Third", "M1[0] U1[0] D4[0] N1[0]"]], cmd: "compare",
    say: (r) => `In Ladder order: <strong>${r.in_order.map((x) => esc(short(x))).join("</strong>, then <strong>")}</strong>.` },
  { id: "count", name: "Count through dimensions", ask: "The engine visits every one of them. Start anywhere, also in 1 quadrillion. One run in the browser goes up to a million dimensions further.", f: [["Start in dimension", "1", "--start"], ["Count to dimension", "100000"]], cmd: "count",
    say: (r) => `${n(r.dimensions_visited)} dimensions visited, ${n(r.jumps)} jumps, ${n(r.stops)} stops, <strong>${r.strictly_in_order ? "all in order" : "order broken"}</strong>.` },
  { id: "shape", name: "Shape of a subdimension", ask: "Between a line and a plane there are endless shapes. Try 0.33, 1 or 50.", f: [["Part x of 1D[x]", "1/3"], ["Level of detail, 1 to 7", "6", "--depth"]], cmd: "shape", draw: curve,
    say: (r) => `<strong>${esc(r.subdimension)}</strong> is defined with dimension ${n(r.defined_dimension)}. Measuring this drawing gives ${r.measured_dimension == null ? "no value at this level of detail" : n(r.measured_dimension)}.` },
  { id: "lean", name: "How numbers lean", ask: "In 3D numbers lie on their side. What do they do further up?", f: [["Dimension, 3 or more", "6"]], cmd: "lean", draw: leaning, say: (r, i) => `In dimension ${esc(typed())} numbers stand at <strong>${n(r.degrees)}°</strong>.` },
  { id: "arderea", name: "Burn a number", ask: "Arderea takes a number out of an equation. That is not the same as zero.", f: [["Numbers, with spaces", "8 3 2", "many"], ["Operation", "times", "--operation", [["times", "times"], ["plus", "plus"]]], ["Burn which one, counted from 1", "2", "--burn"]], cmd: "arderea",
    say: (r) => `Before: ${esc(r.before.equation)} = ${r.before.value}. Burned: <strong>${esc(r.burned.equation)} = ${r.burned.value}</strong>. With a zero in its place: ${r.with_zero_instead.value}.` },
  { id: "rule", name: "Look up a rule", ask: "Mohan, Marahu, Neant, hextilion. Type a name.", f: [["Name", "Marahu"]], cmd: "rule", say: (r) => r.rules.map((x) => `<strong>${esc(x.name)}</strong>: ${esc(x.meaning)}`).join("<br>") },
  { id: "clap", name: "A clap in another dimension", ask: "Does it end in silence? Whole and broken dimensions from 1 to 12.", f: [["Dimension", "4"]], cmd: "clap",
    say: (r, i) => `After the clap has passed, <strong>${n(100 * r.left_relative_to_peak, 6)}%</strong> of its peak is left in ${n(i.dimension)}D.` },
  { id: "voice", name: "One step back", ask: "How much quieter is a voice when you step from 1 m to 2 m?", f: [["Dimension", "70"], ["From distance", "1", "--near"], ["To distance", "2", "--far"]], cmd: "voice", say: (r) => `The voice gets <strong>${n(r.quieter_by_dB, 1)} dB</strong> quieter.` },
  { id: "horn", name: "Horn you can print", ask: "Inside this horn sound spreads as it would in that dimension.", f: [["Dimension", "5"], ["Length in cm", "30", "--length-cm"], ["Throat in mm", "8", "--throat-mm"]], cmd: "horn", draw: horn,
    say: (r) => `It opens from ${n(r.rows[0].inside_width_mm, 1)} mm to <strong>${n(r.rows.at(-1).inside_width_mm, 1)} mm</strong> inside.` },
  { id: "strangers", name: "Two strangers in 70D", ask: "Each person rates that many songs at random. What is the angle between two people?", f: [["Songs", "70"], ["Pairs of people", "2000", "--pairs"]], cmd: "strangers",
    say: (r) => `On average <strong>${n(r.mean, 1)}°</strong>, give or take ${n(r.spread, 1)}°. ${n(100 * r.share_below_70_degrees, 2)}% of the pairs come below 70°.` },
  { id: "marble", name: "Marble in a 4D funnel", ask: "Roll a marble in a funnel shaped like gravity in that dimension.", f: [["Dimension, 2.1 to 8", "4"], ["Push", "1", "--push"]], cmd: "marble", say: (r) => `After <strong>${n(r.seconds, 1)} seconds</strong> the marble is at the ${esc(r.ends_at)}.` },
  { id: "slice", name: "A 4D ball passes by", ask: "It enters our space as a point, grows, shrinks and is gone.", f: [["Radius", "1"], ["Slices", "9", "--steps"]], cmd: "slice-ball", draw: slices, say: (r) => `You would see <strong>${r.slices.length} balls</strong>, one after another, with these sizes.` },
  { id: "middle", name: "The ball that escapes its box", ask: "Put a unit ball in every corner of a box and one in the middle that touches them all.", f: [["Dimension", "10"]], cmd: "middle-ball",
    say: (r) => `The middle ball has radius <strong>${n(r.radius)}</strong>. The walls are ${n(r.box_half_width)} away, so it ${r.sticks_out ? "sticks out" : "stays inside"}.` },
  { id: "turn", name: "Turn into another axis", ask: "Turn a point away from what you can see.", f: [["Point as JSON", '{"1": 0, "2": 1}'], ["From axis", "2"], ["Towards axis", "70"], ["Degrees", "90"]], cmd: "turn",
    say: (r) => `You saw (${r.seen_before.map((x) => n(x)).join(", ")}). Now you see <strong>(${r.seen_after.map((x) => n(x)).join(", ")})</strong>. Its length went from ${n(r.length_before)} to ${n(r.length_after)}, so nothing was lost.` },
  { id: "check", name: "Check the engine", ask: "Writes random addresses, reads them back and tests the order.", f: [["Addresses", "2000", "--addresses"]], cmd: "check", say: (r) => `<strong>${r.passed ? "Every check passed" : "A check failed"}</strong>.` },
  { id: "python", name: "The empty tool", ask: "Whatever is missing above, write it here. Python with the SAHANU engine, running only in this browser.", code: `from sahanu import ladder, core

# Walk a long way, then jump. Change anything.
a = ladder.parse("M1[0] U40[0] D9[0] N1000000[0]")
b = ladder.walk(a, 10**6)
c = ladder.jump(b, "D")
print(a, "<", b, "<", c, a < b < c)

for d in (3, 4, 5, 70):
    print(d, core.voice(d)["result"])
` },
];
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const typed = () => $("[name=f0]").value.trim().replace(/\s*D$/i, "").slice(0, 40);
const quote = (s) => /^[\w.,/:=^-]+$/.test(s) ? s : `'${s.replaceAll("'", "'\\''")}'`;

let worker, ids = 0, waiting = new Map(), tool, busy = false;
function start() {
  worker = new Worker("worker.js", { type: "module" });
  worker.onmessage = ({ data }) => { waiting.get(data.id)?.(data); waiting.delete(data.id); };
  worker.onerror = () => { waiting.forEach((f) => f({ failed: "The engine could not start." })); waiting.clear(); };
}
const ask = (m) => new Promise((ok) => { const id = ++ids; waiting.set(id, ok); worker.postMessage({ ...m, id, base: window.SAHANU_PYODIDE }); });

function choose(id, values) {
  tool = TOOLS.find((t) => t.id === id) || TOOLS[0];
  document.querySelectorAll(".pick button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.id === tool.id));
  $("#pickm").value = tool.id;
  $("#name").textContent = tool.name; $("#ask").textContent = tool.ask;
  $("#fields").innerHTML = tool.code ? `<label>Your code<textarea name="code" spellcheck="false" autocapitalize="off"></textarea></label>`
    : tool.f.map(([l, v, , c], i) => `<label>${esc(l)}${c ? `<select name="f${i}">${c.map(([k, t]) => `<option value="${k}">${t}</option>`).join("")}</select>` : `<input type="text" name="f${i}" autocomplete="off" autocapitalize="off" spellcheck="false">`}</label>`).join("");
  if (tool.code) $("[name=code]").value = tool.code;
  else tool.f.forEach(([, v], i) => { $(`[name=f${i}]`).value = values?.[i] ?? v; });
  $("#fields").style.display = tool.code ? "block" : ""; $("#out").hidden = true;
}
async function go() {
  if (busy) { worker.terminate(); waiting.forEach((f) => f({ stopped: true })); waiting.clear(); start(); return; }
  busy = true; $("#go").textContent = "Stop"; $("#out").hidden = true;
  $("#state").textContent = "Calculating…";
  const t = tool, vals = t.code ? [$("[name=code]").value] : t.f.map((_, i) => $(`[name=f${i}]`).value);
  let argv, a, more = [];
  if (t.code) a = await ask({ type: "script", text: vals[0] });
  else {
    const flags = [], places = [];
    t.f.forEach(([, , flag], i) => { const v = vals[i].trim(); if (flag === "many") places.push(...v.split(/[\s,]+/).filter(Boolean)); else if (flag) flags.push(flag, v); else places.push(v); });
    argv = [t.cmd, ...flags, ...(places.length ? ["--", ...places] : [])];
    a = await ask({ type: "run", argv });
    if (a.answer?.[0] === 0 && t.also) for (const x of t.also([t.cmd, ...places])) { const y = await ask({ type: "run", argv: x }); if (y.answer?.[0] === 0) more.push(JSON.parse(y.answer[1])); }
  }
  busy = false; $("#go").textContent = t.code ? "Run" : "Calculate"; $("#state").textContent = "";
  if (a.stopped) { $("#state").textContent = "Stopped. The engine starts again with your next calculation."; return; }
  $("#out").hidden = false; $("#pic").hidden = true; $("#save").hidden = true; $("#basis").textContent = ""; $("#raw").parentElement.parentElement.hidden = false; $("#cmdbox").hidden = !!t.code;
  if (a.failed) { $("#say").textContent = `The engine did not load: ${a.failed} Check your connection and press Calculate again.`; $("#raw").parentElement.parentElement.hidden = true; return; }
  const [code, out, err] = a.answer;
  $("#goon").value = t.code ? "I wrote this for SAHANU:\n\n" + vals[0].trim() + "\n\nImprove it, run it, and take it one step further than I did." : `In the SAHANU lab I ran: sahanu ${[argv[0], ...argv.slice(1).filter((x) => x !== "--")].map((x) => quote(short(x))).join(" ")}\n\nThat was only an example. Repeat it, then change it into something that nobody would expect, and show me what comes out.`;
  if (t.code) { $("#say").textContent = code ? "Python stopped with an error:" : "Your code printed:"; $("#raw").textContent = out || "(nothing)"; $("#raw").parentElement.parentElement.open = true; return; }
  $("#cmd").textContent = `sahanu ${[argv[0], ...argv.slice(1).filter((x) => x !== "--")].map((x) => quote(short(x) === x ? x : x)).join(" ")}`;
  if (code) { $("#say").textContent = (err.trim().split("\n").pop() || "The engine refused this input.").replace(/^sahanu[^:]*: (error: )?/, ""); $("#raw").parentElement.parentElement.hidden = true; return; }
  const got = JSON.parse(out);
  $("#say").innerHTML = t.say(got.result, got.inputs, more);
  $("#basis").textContent = `This is ${{ "author's rule": "a rule of SAHANU, applied by the engine", "working definition": "based on a working definition that can be changed", "computed result": "a computed result" }[got.basis] || got.basis}. ${got.note}`;
  $("#raw").textContent = out.length > 60000 ? out.slice(0, 60000) + "\n… shortened here" : out;
  if (t.draw) { const c = $("#pic"); c.hidden = false; t.draw(c, got.result, got.inputs); $("#save").hidden = false; }
  history.replaceState(null, "", "#" + new URLSearchParams([["t", t.id], ...vals.map((v) => ["v", v])]));
}

// ---- drawing: only points and numbers that came from the engine ----
function board(c, w = 1080, h = 1080) { c.width = w; c.height = h; const g = c.getContext("2d"); g.fillStyle = "#0a1838"; g.fillRect(0, 0, w, h); return g; }
function sign(g, w, h, left, right) { g.textAlign = "left"; g.fillStyle = "#fff"; g.font = "600 40px Besley, serif"; g.fillText(left, 48, h - 48); g.textAlign = "right"; g.fillStyle = "#b9c5e4"; g.font = "500 28px Hanken, sans-serif"; g.fillText(right, w - 48, h - 50); }
function glow(g, pts, X, Y, k = 1) {
  const m = pts.length, part = 40;
  g.globalCompositeOperation = "lighter"; g.lineJoin = "round";
  for (const [wide, al] of [[7 * k, .05], [1.6 * k, .55]]) for (let i = 0; i + 1 < m; i += part) {
    const t = i / m, a = [70, 160, 255], b = [255, 180, 60];
    g.strokeStyle = `rgba(${a.map((v, j) => Math.round(v + (b[j] - v) * t)).join()},${al})`; g.lineWidth = wide; g.beginPath();
    for (let j = i; j <= Math.min(i + part, m - 1); j++) g.lineTo(X(pts[j]), Y(pts[j]));
    g.stroke();
  }
  g.globalCompositeOperation = "source-over";
}
function flower(c, r, i) {
  const g = board(c), R = r.farthest || 1, s = 440 / Math.min(R, 12);
  glow(g, r.points, (p) => 540 + p[0] * s, (p) => 500 - p[1] * s, 1.2);
  const q = g.createRadialGradient(540, 500, 0, 540, 500, 46); q.addColorStop(0, "#fff"); q.addColorStop(.35, "#ffc94d"); q.addColorStop(1, "rgba(255,180,60,0)"); g.fillStyle = q; g.fillRect(480, 440, 120, 120);
  sign(g, 1080, 1080, `3D[${i.part}]`, "SAHANU by Petrov Adrian-Marian");
}
function curve(c, r) {
  const g = board(c, 1080, 720), p = r.points, xs = p.map((q) => q[0]), ys = p.map((q) => q[1]), a = Math.min(...xs), b = Math.max(...xs), lo = Math.min(...ys), hi = Math.max(...ys), s = Math.min(980 / (b - a || 1), 540 / (hi - lo || 1));
  glow(g, p, (q) => 540 + (q[0] - (a + b) / 2) * s, (q) => 330 - (q[1] - (lo + hi) / 2) * s, 1); sign(g, 1080, 720, r.subdimension, "SAHANU by Petrov Adrian-Marian");
}
function leaning(c, r, i) {
  const g = board(c, 1080, 720); g.save(); g.translate(540, 320); g.rotate(r.degrees * Math.PI / 180); g.font = "800 440px Besley, serif"; g.textAlign = "center"; g.textBaseline = "middle";
  const q = g.createLinearGradient(0, 200, 0, -200); q.addColorStop(0, "#ffc94d"); q.addColorStop(.5, "#fff"); q.addColorStop(1, "#79c1ff"); g.fillStyle = q; g.fillText("8", 0, 20); g.restore(); g.textBaseline = "alphabetic"; sign(g, 1080, 720, `Dimension ${typed()}`, "SAHANU by Petrov Adrian-Marian");
}
function slices(c, r) {
  const g = board(c, 1080, 420), m = r.slices.length, top = Math.max(...r.slices.map((s) => s.radius)) || 1, u = Math.min(150, 500 / Math.sqrt(m));
  r.slices.forEach((s, i) => { const x = 90 + i * 900 / (m - 1), R = Math.max(1.5, s.radius / top * u), q = g.createRadialGradient(x - R / 3, 170 - R / 3, 0, x, 170, R); q.addColorStop(0, "#fff"); q.addColorStop(1, "rgba(70,130,235,.75)"); g.fillStyle = q; g.beginPath(); g.arc(x, 170, R, 0, 7); g.fill(); });
  sign(g, 1080, 420, "First slice to last", "SAHANU by Petrov Adrian-Marian");
}
function horn(c, r) {
  const g = board(c, 1080, 620), w = r.rows, a = w[0].at_cm, b = w.at(-1).at_cm, s = Math.min(900 / (b - a), 4400 / w.at(-1).inside_width_mm), X = (q) => 540 + (q.at_cm - (a + b) / 2) * s, Y = (q, k) => 270 + k * q.inside_width_mm / 20 * s;
  g.beginPath(); w.forEach((q) => g.lineTo(X(q), Y(q, -1))); [...w].reverse().forEach((q) => g.lineTo(X(q), Y(q, 1))); g.closePath(); g.fillStyle = "rgba(121,193,255,.22)"; g.fill(); g.lineWidth = 5; g.strokeStyle = "#ffc94d";
  for (const k of [-1, 1]) { g.beginPath(); w.forEach((q) => g.lineTo(X(q), Y(q, k))); g.stroke(); } sign(g, 1080, 620, "Inside of the horn, to scale", "SAHANU by Petrov Adrian-Marian");
}

addEventListener("DOMContentLoaded", async () => {
  $(".pick").innerHTML = TOOLS.map((t) => `<button type="button" data-id="${t.id}">${t.name}</button>`).join("");
  $("#pickm").innerHTML = TOOLS.map((t) => `<option value="${t.id}">${t.name}</option>`).join("");
  $(".pick").onclick = (e) => { if (e.target.dataset.id && !busy) { choose(e.target.dataset.id); $("#go").textContent = tool.code ? "Run" : "Calculate"; } };
  $("#pickm").onchange = (e) => { choose(e.target.value); $("#go").textContent = tool.code ? "Run" : "Calculate"; };
  $("form").onsubmit = (e) => { e.preventDefault(); go(); };
  $("#save").onclick = () => $("#pic").toBlob((b) => { const a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = `sahanu-${tool.id}.png`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 9e3); });
  $("#link").onclick = async () => { try { await navigator.clipboard.writeText(location.href); $("#link").textContent = "Link copied"; } catch { prompt("Copy this link", location.href); } setTimeout(() => { $("#link").textContent = "Copy link"; }, 2000); };
  const h = new URLSearchParams(location.hash.slice(1)), given = h.get("t");
  choose(given, h.getAll("v"));
  start();
  $("#state").textContent = "Loading Python and the engine. The first time takes up to a minute.";
  const a = await ask({ type: "boot" });
  $("#state").textContent = a.failed ? `The engine did not load: ${a.failed} Check your connection and reload.` : "";
  $("#version").textContent = a.version ? `Engine ${a.version} is running in your browser.` : "";
  if (!a.failed && !tool.code && !(given && h.getAll("v").length === 0)) go();      // code from a link never runs by itself
});
