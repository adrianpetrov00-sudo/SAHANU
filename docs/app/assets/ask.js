// SPDX-License-Identifier: AGPL-3.0-only
// SAHANU was created by Petrov Adrian-Marian.
// Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
// Turns a question into a prompt for the visitor's own AI. Nothing is sent anywhere until the visitor sends it.
"use strict";
window.SAHANU_ASK = (() => {
  const SITE = "https://adrianpetrov00-sudo.github.io/SAHANU/";
  const prompt = (q) => `Start SAHANU. If you don't have it yet, read ${SITE}llms-full.txt or the SAHANU file I attached.\n\n${q.trim()}\n\nCalculate it with the SAHANU engine if you can run code or tools, and tell me if you can't. Show me a picture made from the result. Say what is calculated and what is imagined. Then tell me: how can we do this in real life?`;
  const copy = async (text, b) => {
    const old = b.dataset.label ??= b.textContent;
    try { await navigator.clipboard.writeText(text); b.textContent = "Copied. Paste it into your AI"; }
    catch { const t = document.createElement("textarea"); t.value = text; document.body.append(t); t.select(); b.textContent = document.execCommand("copy") ? "Copied. Paste it into your AI" : "Select and copy it by hand"; t.remove(); }
    setTimeout(() => { b.textContent = old; }, 3500);
  };
  const row = (get) => {
    const d = document.createElement("div"); d.className = "row take";
    const b = document.createElement("button"); b.type = "button"; b.className = "btn"; b.textContent = "Copy for your AI"; b.onclick = () => copy(prompt(get()), b); d.append(b);
    for (const [name, url] of [["Claude", "https://claude.ai/new?q="], ["ChatGPT", "https://chatgpt.com/?q="]]) {
      const a = document.createElement("a"); a.className = "btn quiet"; a.target = "_blank"; a.rel = "noopener"; a.textContent = `Open in ${name}`; a.href = url;
      a.onclick = a.onauxclick = () => { a.href = url + encodeURIComponent(prompt(get())); }; d.append(a);
    }
    return d;
  };
  const wire = () => {
    document.querySelectorAll("[data-ask]").forEach((e) => { e.after(row(() => e.value ?? e.dataset.ask ?? e.textContent)); e.removeAttribute("data-ask"); });
    document.querySelectorAll("button[data-copy]").forEach((b) => { b.onclick = () => copy(b.dataset.copy, b); });
    document.querySelectorAll(".further").forEach((f) => {
      const q = [...f.querySelectorAll("button[data-q]")], out = f.querySelector("textarea");
      q.forEach((b) => { b.onclick = () => { q.forEach((x) => x.setAttribute("aria-pressed", x === b)); out.value = b.dataset.q; out.focus({ preventScroll: true }); }; });
    });
  };
  if (document.readyState === "loading") addEventListener("DOMContentLoaded", wire); else wire();
  return { prompt, row, copy };
})();
