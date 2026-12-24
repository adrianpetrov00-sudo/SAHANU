// SPDX-License-Identifier: AGPL-3.0-only
// SAHANU was created by Petrov Adrian-Marian.
// Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
"use strict";
(() => {
  const out = document.getElementById("mix"), one = (a) => a[Math.floor(Math.random() * a.length)], el = (i) => document.getElementById(i);
  const go = () => { const r = one(MIX.rules), p = one(MIX.places), t = one(MIX.things); el("m1").textContent = r[0]; el("m2").textContent = p; el("m3").textContent = t; out.value = r[1].replaceAll("{place}", p).replaceAll("{thing}", t); };
  el("again").onclick = go; go();
})();
