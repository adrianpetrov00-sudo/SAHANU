# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Tools for looking inside dimensions: nested boxes, turns into any axis, projections and slices.
Python 3.10+ standard library. ladder.py holds the order of numbers, dimensions, universes and multiverses."""
from math import cos, sin, sqrt, fsum, pi
import argparse, json


def box_of(point):
    """Heraka: smallest k >= 0 such that an integer point lies in the nested box [-2**k, 2**k]^n."""
    if not point or not all(type(a) is int for a in point):
        raise ValueError("Provide non-empty integer coordinates")
    return max(0, max(map(abs, point)) - 1).bit_length()


def rotate(v, i, j, angle):
    """Turn a sparse point {axis: value} from axis i towards axis j. Axes start at 1 and may be huge."""
    if i == j or any(type(a) is not int or a < 1 for a in [*v, i, j]):
        raise ValueError("Use distinct positive integer axes")
    x, y = v.get(i, 0.0), v.get(j, 0.0)
    c, s = cos(angle), sin(angle)
    return {**v, i: x * c - y * s, j: x * s + y * c}


def project(v, axes):
    """Nahana: what an observer limited to these axes can see."""
    return tuple(v.get(i, 0.0) for i in axes)


def norm2(v):
    return fsum(x * x for x in v.values())


def section(radius, height):
    """Radius of the slice of a ball at a given height in the hidden direction. None means nothing is visible."""
    if radius < 0:
        raise ValueError("Negative radius")
    return None if abs(height) > radius else sqrt((radius - height) * (radius + height))


def middle_ball(dimension):
    """Radius of the ball touching all unit balls in the corners of a box of half-width 2. Above 9D it sticks out."""
    if type(dimension) is not int or dimension < 1:
        raise ValueError("Dimensions start at 1")
    return sqrt(dimension) - 1


def selfcheck():
    big = 10**1000
    assert [box_of((2**k, 0, -1)) for k in range(4097)] == list(range(4097))
    assert box_of((0,)) == 0 and box_of((9, -2)) == 4
    for axis in (3, 4, 70, 4096, big, big + 1):
        v = rotate({1: 0, 2: 1}, 2, axis, pi / 2)
        assert abs(project(v, [1, 2])[1]) < 1e-14 and abs(norm2(v) - 1) < 1e-14
        assert project(v, [1, axis]) == (0, 1.0)
        mirrored = rotate({1: 0.3, 2: 0.8, 3 if axis != 3 else 4: 0.2}, 1, axis, pi)
        assert abs(mirrored[1] + 0.3) < 1e-14 and mirrored[2] == 0.8
    assert section(1, 2) is None and section(1, 1) == 0 and section(5, 3) == 4
    assert middle_ball(9) == 2 < middle_ball(10)
    return {"boxes_tested": 4097, "largest_axis": "10^1000 + 1", "half_turn_mirrors": True, "section": 4,
            "ball_leaves_its_box_from": "10D"}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="SAHANU lab. Import these functions to design your own expedition.")
    p.add_argument("--test", action="store_true", help="Run the numerical checks")
    if p.parse_args().test:
        if not __debug__:
            raise SystemExit("Run Python without -O so assertions are active.")
        print(json.dumps(selfcheck(), indent=2))
    else:
        p.print_help()
