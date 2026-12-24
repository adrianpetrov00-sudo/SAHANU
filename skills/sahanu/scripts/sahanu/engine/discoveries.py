# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Five experiments on the Ladder, repeatable with the standard library. Run: python discoveries.py

1 orbits    Planets inside subdimension 3D[x] need sqrt(1+x) turns from one closest point to the next.
2 sound     A clap ends in silence in 3D and 5D. In 2D, 4D and in between it leaves a tail.
3 home      Mercury limits how far our own space can be from 3D[0].
4 lean      If 90, 75, 45 degrees continues, numbers stand up again in 6D and repeat every 48 dimensions.
5 way back  With whole steps, every way down the Ladder ends.
The digit experiment needs fonts for 60 scripts. Its result is recorded in discoveries.json.
"""
from math import sqrt, pi, exp
import json, random, secrets


def dimension(n, x):
    """Working definition from Creation.md: subdimension nD[x] has dimension n + x/(1+x)."""
    return n + x / (1 + x)


def turns(x, push=1e-4, h=0.004):
    """Fly a nearly circular orbit with gravity 1/r^(d-1) and count turns between two closest points."""
    d = dimension(3, x)
    L = sqrt(1 + push / (1 + x))
    r, v, angle = 1.0, 0.0, 0.0

    def pull(r):
        return L * L / r**3 - r ** (1 - d)
    started = False
    while True:
        k1, l1 = v, pull(r)
        k2, l2 = v + h / 2 * l1, pull(r + h / 2 * k1)
        k3, l3 = v + h / 2 * l2, pull(r + h / 2 * k2)
        k4, l4 = v + h * l3, pull(r + h * k3)
        r2, v2 = r + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), v + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
        swept = L * h / 6 * (1 / r**2 + 16 / (r + r2 + h / 4 * (v - v2)) ** 2 + 1 / r2**2)
        if started and v < 0 <= v2:
            return (angle + swept * (-v / (v2 - v))) / (2 * pi)
        started = started or v2 < 0
        r, v, angle = r2, v2, angle + swept


def clap_tail(d, h=0.02):
    """Radial wave in real dimension d. Returns what is left after the clap has passed, relative to its peak."""
    n = 400
    edge = [i * h for i in range(n + 1)]
    volume = [(b**d - a**d) / d for a, b in zip(edge, edge[1:])]
    area = [0.0] + [e ** (d - 1) for e in edge[1:]]
    u, before = [0.0] * n, [0.0] * n
    dt, spot, heard = h / 2, 100, []
    for step in range(560):
        push = exp(-(((step * dt - 0.6) / 0.15) ** 2))
        flow = [0.0] + [area[i] * (u[i] - u[i - 1]) / h for i in range(1, n)] + [0.0]
        now = [2 * u[i] - before[i] + dt * dt * (flow[i + 1] - flow[i]) / volume[i] for i in range(n)]
        now[0] += dt * dt * push / volume[0]
        before, u = u, now
        heard.append(u[spot])
    late = heard[430:]
    return max(map(abs, late)) / max(map(abs, heard))


def mercury_limit(uncertainty_arcsec=0.0015):
    """Turning of Mercury's orbit per century that is still free, read as a subdimension of our space.

    0.0015 arcseconds is the uncertainty of the total rate in Park et al. 2017, doi 10.3847/1538-3881/aa5be2.
    """
    arcsec = 36525 / 87.9691 * 360 * 3600
    return (1 + uncertainty_arcsec / arcsec) ** 2 - 1, (1 + 43 / arcsec) ** 2 - 1


def lean(d):
    """Working definition: the drops 15, 30 go on as 45, 60, ... The author fixed only 3D, 4D and 5D."""
    return (90 - 15 * ((d - 3) * (d - 2) // 2)) % 360


def way_back(walks=300, seed=None):
    seed = secrets.randbits(64) if seed is None else seed
    r, longest = random.Random(seed), 0
    for _ in range(walks):
        a, steps = (2, 0, 5, 0, 1_000_000, 0, 8, 0), 0
        while any(a):
            i = r.choice([i for i, v in enumerate(a) if v])
            b = a[:i] + (r.choice([a[i] - 1, r.randrange(a[i])]),) + tuple(
                r.choice([r.randrange(10), r.randrange(10**18)]) for _ in a[i + 1:])
            assert b < a
            a, steps = b, steps + 1
        longest = max(longest, steps)
    return {"seed": str(seed), "walks": walks, "reached_the_start": walks, "longest": longest}


def run():
    orbit = {f"3D[{x}]": {"law": round(sqrt(1 + x), 5), "flown": round(turns(x), 5)} for x in (0, 0.5625, 1.25, 3, 8, 15)}
    assert all(abs(o["law"] - o["flown"]) < 5e-4 * o["law"] for o in orbit.values())
    tails = {f"{d}D": float(f"{clap_tail(d):.3g}") for d in (2, 2.5, 3, 3.5, 4, 5)}
    assert max(tails["3D"], tails["5D"]) < 1e-2 * min(tails[k] for k in ("2D", "2.5D"))
    now, hall = mercury_limit()
    angles = [lean(d) for d in range(3, 3 + 96)]
    assert angles[:4] == [90, 75, 45, 0] and angles[:48] == angles[48:]
    return {"turns_between_closest_points": orbit, "left_after_a_clap": tails,
            "our_subdimension_is_below_about": float(f"{2 * now:.1e}"),
            "subdimension_that_would_explain_43_arcsec": float(f"{hall:.2e}"),
            "upright_again": [d for d in range(3, 51) if lean(d) == 0],
            "upside_down": [d for d in range(3, 51) if lean(d) == 180],
            "angles_used": len(set(angles)), "repeats_after": 48, "way_back": way_back()}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without -O so assertions are active.")
    print(json.dumps(run(), indent=2))
