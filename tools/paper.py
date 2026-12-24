# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
"""Fills the tables of the whitepaper from the engine and prints it as PDF. Needs: pip install markdown, and Chrome or Chromium."""
from pathlib import Path
import json, shutil, subprocess, sys, tempfile
import markdown

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from sahanu import core  # noqa: E402

R = lambda n, *a: getattr(core, n)(*a)["result"]
b = json.loads((ROOT / "science/benchmarks.json").read_text("utf-8"))
fill = {
    "SHAPES": [(r["subdimension"], f"{r['defined_dimension']:.3f}", f"{r['measured_dimension']:.3f}") for r in (R("shape", p, 6) for p in ("1/3", "1", "3"))],
    "ORBITS": [(f"3D[{x}]", f"{o['turns_by_formula']:.4f}", f"{o['turns_flown']:.4f}") for x in (0, 0.5625, 1.25, 3, 8, 15) for o in (R("orbit", x),)],
    "CLAPS": [(f"{d}D", f"{100 * R('clap', d)['left_relative_to_peak']:.2g}%") for d in (2, 2.5, 3, 3.5, 4, 5, 6, 7)],
    "BENCH": [(k, v["median_seconds"] if v["median_seconds"] >= .001 else "below 0.001") for k, v in b["results"].items()],
}
text = (ROOT / "science/whitepaper.md").read_text("utf-8")
for k, rows in fill.items():
    text = text.replace(f"@{k}", "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows))
text = text.replace("@MACHINE", f"Python {b['python']} on {b['system']}, {b['processor']}, {b['logical_cores']} logical cores.")
css = """@page{size:A4;margin:22mm 21mm 20mm}body{font:10.8pt/1.5 'Source Serif 4','Noto Serif',Georgia,serif;color:#111}h1{font-size:21pt;line-height:1.2;margin:0 0 8pt}h2{font-size:14pt;margin:20pt 0 6pt;break-after:avoid}h3{font-size:11.5pt;margin:13pt 0 4pt;break-after:avoid}p{margin:0 0 7pt}table{border-collapse:collapse;margin:6pt 0 10pt;font-size:9.8pt;break-inside:avoid}th,td{border-bottom:.6pt solid #999;padding:3.5pt 14pt 3.5pt 0;text-align:left}code{font:9.3pt 'DejaVu Sans Mono',monospace}pre{background:#f2f4f8;padding:7pt 9pt;break-inside:avoid}li{margin-bottom:3pt}"""
page = f'<!doctype html><html lang="en"><meta charset="utf-8"><title>SAHANU whitepaper 2.3.0</title><style>{css}</style>{markdown.markdown(text, extensions=["tables", "fenced_code"])}</html>'
out = ROOT / "docs/paper/SAHANU-whitepaper.pdf"
out.parent.mkdir(parents=True, exist_ok=True)
chrome = next(filter(None, map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome"))))
with tempfile.TemporaryDirectory() as t:
    f = Path(t, "p.html")
    f.write_text(page, "utf-8")
    subprocess.run([chrome, "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={out}", f.as_uri()], check=True, stderr=subprocess.DEVNULL)
print(out.relative_to(ROOT))
