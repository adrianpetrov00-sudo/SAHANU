# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
"""Measures the engine on this computer and writes science/benchmarks.json. Median of five runs."""
from pathlib import Path
from statistics import median
from time import perf_counter
import json, os, platform, sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from sahanu import __version__, core  # noqa: E402

H = "M1[0] U1[0] D3[0] N8[0]"
CASES = {
    "jump to the next dimension": lambda: core.jump(H),
    "walk 10^1000 steps": lambda: core.walk(H, 10**1000),
    "write, read and sort 2,000 random addresses": lambda: core.check(2000, 1),
    "count to 10,000D": lambda: core.count(10_000),
    "count to 1,000,000D": lambda: core.count(1_000_000),
    "shape 1D[1/3], 4,097 points, with box counting": lambda: core.shape("1/3", 6),
    "turn a point into axis 10^1000": lambda: core.turn({1: 0.0, 2: 1.0}, 2, 10**1000, 90.0),
    "orbit in 3D[3], turns counted": lambda: core.orbit(3),
    "clap in 4D": lambda: core.clap(4),
    "4,000 pairs of strangers in 70D": lambda: core.strangers(70, 4000, 1),
}


def cpu():
    try:
        return next(x.split(":")[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name"))
    except (OSError, StopIteration):
        return platform.processor() or "unknown"


out = {}
for name, f in CASES.items():
    t = []
    for _ in range(5):
        a = perf_counter()
        f()
        t.append(perf_counter() - a)
    out[name] = {"median_seconds": float(f"{median(t):.3g}"), "slowest_seconds": float(f"{max(t):.3g}")}
    print(f"{median(t):10.5f} s  {name}")
(ROOT / "science/benchmarks.json").write_text(json.dumps({"engine_version": __version__, "python": platform.python_version(), "system": f"{platform.system()} {platform.machine()}",
    "processor": cpu(), "logical_cores": os.cpu_count(), "runs": 5, "results": out}, indent=2) + "\n", "utf-8")
