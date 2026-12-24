# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Numbers behind Real-life.md. Standard library only. Run: python reallife.py"""
from math import acos, cos, degrees, hypot, log10, pi, sin, sqrt
import json, random, secrets


def quieter(d, near=1.0, far=2.0):
    """Decibels lost between two distances from a voice in dimension d."""
    return 10 * (d - 1) * log10(far / near)


def horn_width(d, z_cm, throat_mm=8.0, throat_at_cm=10.0):
    """Inside width of a horn that opens like dimension d: cross-section grows as z^(d-1)."""
    return throat_mm * (z_cm / throat_at_cm) ** ((d - 1) / 2)


def angle(a, b):
    """Angle between two people's ratings, after subtracting each person's own average."""
    a, b = [x - sum(a) / len(a) for x in a], [x - sum(b) / len(b) for x in b]
    top, size = sum(x * y for x, y in zip(a, b)), sqrt(sum(x * x for x in a) * sum(x * x for x in b))
    if not size:
        raise ValueError("Someone gave every song the same rating")
    return degrees(acos(max(-1.0, min(1.0, top / size))))


def strangers(d=70, pairs=4000, seed=None):
    r = random.Random(secrets.randbits(64) if seed is None else seed)
    def person():
        while len(set(v := [r.randint(1, 10) for _ in range(d)])) == 1:      # the same rating for every song has no direction
            pass
        return v
    got = [angle(person(), person()) for _ in range(pairs)]
    mean = sum(got) / pairs
    return {"mean": round(mean, 2), "spread": round(sqrt(sum((g - mean) ** 2 for g in got) / pairs), 2),
            "share_below_70_degrees": sum(g < 70 for g in got) / pairs}


def paper_growth(dimension, side=2.0):
    """How much wider a crumpled ball gets when the side of the sheet grows."""
    return side ** (2 / dimension)


def marble(d, push=1.0, friction=0.001, rim=0.125, hole=0.020, start=0.085, rim_depth=0.005, h=0.0005, limit=120.0):
    """Roll a ball on the funnel z = -A/r^(d-2). Returns seconds until it reaches the hole or the rim."""
    n, g = d - 2, 9.81
    A = rim_depth * rim**n
    speed = sqrt(5 / 7 * g * A * n / start**n) * push
    r, v, w, t = start, 0.0, speed / start, 0.0

    def rate(r, v, w):
        slope, bend = A * n / r ** (n + 1), -A * n * (n + 1) / r ** (n + 2)
        pace = hypot(v * hypot(1, slope), r * w) + 1e-9
        drag = 5 / 7 * friction * g / sqrt(1 + slope * slope) / pace
        return ((r * w * w - slope * bend * v * v - 5 / 7 * g * slope) / (1 + slope * slope) - drag * v,
                -2 * v * w / r - drag * w)
    while hole < r < rim and t < limit:
        a1, b1 = rate(r, v, w)
        rm, vm, wm = r + h / 2 * v, v + h / 2 * a1, w + h / 2 * b1
        a2, b2 = rate(rm, vm, wm)
        r, v, w, t = r + h * vm, v + h * a2, w + h * b2, t + h
    return t, "hole" if r <= hole else "rim" if r >= rim else "still rolling"


def strip_point(u, w, radius=1.0):
    """A point on a strip with half a twist. u goes around, w goes across."""
    return ((radius + w * cos(u / 2)) * cos(u), (radius + w * cos(u / 2)) * sin(u), w * sin(u / 2))


def run():
    pushes = [0.93 + 0.02 * i for i in range(8)]
    rolls = {f"{d}D": sorted(marble(d, p)[0] for p in pushes) for d in (3, 4)}
    assert rolls["3D"][0] > 4 * rolls["4D"][-1]
    # after one lap the point at height w lies where -w was: the drawing is mirrored
    for u, w in ((0.3, 0.2), (2.0, -0.4), (5.1, 0.1)):
        assert all(abs(a - b) < 1e-12 for a, b in zip(strip_point(u + 2 * pi, w), strip_point(u, -w)))
    pairs = strangers()
    assert abs(pairs["mean"] - 90) < 1 and pairs["share_below_70_degrees"] < 0.01
    return {"voice_from_1m_to_2m_dB": {f"{d}D": round(quieter(d), 1) for d in (3, 4, 5, 70)},
            "horn_inside_width_mm": {f"{d}D": [round(horn_width(d, z), 1) for z in (10, 15, 20, 25, 30)] for d in (3, 5)},
            "strangers_in_70D_degrees": pairs,
            "paper_ball_growth_when_side_doubles": {k: round(paper_growth(v), 2) for k, v in (("flat", 2), ("2D[1]", 2.5), ("solid", 3))},
            "marble_seconds": {k: {"shortest": round(v[0], 1), "longest": round(v[-1], 1)} for k, v in rolls.items()},
            "hand_mirrored_after_one_lap": True}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without -O so assertions are active.")
    print(json.dumps(run(), indent=2))
