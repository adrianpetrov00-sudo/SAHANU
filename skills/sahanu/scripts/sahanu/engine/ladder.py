# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""The Ladder: numbers, dimensions, universes and multiverses under one rule.

Rule. A whole position p holds parts p[x]. They start below every small part you
can name, pass [1], [2], [3] and never run out. Only after all of them comes p+1.
The same rule holds for numbers, dimensions, universes and multiverses.

An address is four positions, each with its part: M1[0.2] U3[7] D4[0.5] N8[0.1].
Exact arithmetic, Python 3.10+ standard library. See Creation.md for the rule
text and for what is the author's rule, a working definition or an open question.
"""
from dataclasses import dataclass, astuple, replace
from fractions import Fraction
from hashlib import sha256
from math import acos, cos, log, log10, pi
import argparse, cmath, json, random, re, secrets, time

LEVELS = ("M", "U", "D", "N")            # multiverse, universe, dimension, number
START_SPEED = 2_997_924_580_000_000      # c x 10^7, the author's starting speed, read as steps per second
GROWTH_ZEROS = 30                        # Tarkan example T(d): 10^30 times faster in each next dimension


@dataclass(frozen=True, order=True)      # order=True compares left to right: that is the rule
class Address:
    M: int = 1
    m: Fraction = Fraction(0)
    U: int = 1
    u: Fraction = Fraction(0)
    D: int = 1
    d: Fraction = Fraction(0)
    N: int = 1
    n: Fraction = Fraction(0)

    def __post_init__(self):
        for whole, part in zip(astuple(self)[::2], astuple(self)[1::2]):
            if type(whole) is not int or whole < 1:
                raise ValueError("Positions are whole numbers from 1")
            if type(part) is not Fraction or part < 0:
                raise ValueError("Parts are exact fractions, never negative. [0] is the position itself")

    def __str__(self):
        v = astuple(self)
        return " ".join(f"{k}{v[2*i]}[{v[2*i+1]}]" for i, k in enumerate(LEVELS))


# Names of very large numbers. The author's notes use the long scale: a quintilion is 10^30.
NAMES = {"million": 10**6, "quadrillion": 10**24, "quintilion": 10**30, "zilion": 10**31, "hextilion": 3 * 10**64}
SPELLED = {"milion": "million", "milioane": "million", "quatrilion": "quadrillion", "quadrilion": "quadrillion", "quadrilioane": "quadrillion",
           "quintillion": "quintilion", "quintilioane": "quintilion", "zillion": "zilion", "zilioane": "zilion",
           "hextilions": "hextilion", "hextillion": "hextilion", "hextillions": "hextilion", "hextilioane": "hextilion"}


def number(text, digits=4000):
    """Read a whole number the way people write it: 1000000, 1,000,000, 10^1000, 1 quadrillion, 9 hextilions.

    A computer has to stop somewhere, so one number may have at most `digits` digits. SAHANU itself has no largest number.
    """
    t = str(text).strip().lower().strip("()").strip()
    hit = re.fullmatch(r"(?:(\d{1,3}(?:,\d{3})+|\d+)(?:\s*\^\s*(\d+))?)?\s*([a-z]+)?", t)
    if not hit or not t:
        raise ValueError(f"Cannot read {str(text)[:60]!r} as a whole number. Write 1000000, 10^24, 1 quadrillion or 9 hextilions")
    base, power, name = hit.groups()
    if name and (name := SPELLED.get(name, name)) not in NAMES:
        raise ValueError(f"The name {name[:40]!r} has no fixed size. Known names: {', '.join(NAMES)}")
    base, power = int((base or "1").replace(",", "")) if len(base or "") <= digits * 2 else 10**digits, int((power or "1")[:9])
    if base > 1 and power * log10(base) + log10(NAMES.get(name, 1)) >= digits:
        raise ValueError(f"One call can hold a number of at most {digits} digits. That is a limit of the computer. SAHANU has no largest number")
    return base**power * NAMES.get(name, 1)


def short(n):
    """Write a very large number so that people can read it: 10^24 instead of 25 digits, 10^24 + 1 for the one after it."""
    s = str(n)
    if len(s) <= 15:
        return s
    power = len(s) - 1
    unit = 10 ** (power - 5)
    near = (n + unit // 2) // unit * unit      # the closest number with six leading digits
    rest = n - near
    if abs(rest) < 10**12:
        head = str(near).rstrip("0")
        lead, power = head[0] + ("." + head[1:] if head[1:] else ""), len(str(near)) - 1
        return (f"10^{power}" if lead == "1" else f"{lead} × 10^{power}") + (f" + {rest}" if rest > 0 else f" - {-rest}" if rest else "")
    return f"about {s[0]}.{s[1:4]} × 10^{power}"


def short_address(a):
    v = astuple(a)
    part = [f"{short(p.numerator)}" + ("" if p.denominator == 1 else f"/{short(p.denominator)}") for p in v[1::2]]
    return " ".join(f"{k}{short(w) if len(short(w)) == len(str(w)) else '(' + short(w) + ')'}[{q}]" for k, w, q in zip(LEVELS, v[::2], part))


def parse(text):
    """Read 'M1[0.2] U3[7] D4[1/2] N8[0.1]'. Every level must be present, in order."""
    hit = re.fullmatch(r"\s*" + r"\s+".join(k + r"(\d+)\[([0-9./]+)\]" for k in LEVELS) + r"\s*", text)
    if not hit:
        raise ValueError("Use M1[0] U1[0] D3[0.5] N8[0.1]")
    g = hit.groups()
    return Address(*(x for i in range(4) for x in (int(g[2*i]), Fraction(g[2*i+1]))))


def walk(a, steps, size=Fraction(1), level="N"):
    """Finite steps inside one position. However many you take, you stay inside it."""
    if type(steps) is not int or steps < 0 or size <= 0:
        raise ValueError("Take a whole, nonnegative number of positive steps")
    k = level.lower()
    return replace(a, **{k: getattr(a, k) + steps * Fraction(size)})


def jump(a, level, by=1):
    """Hankara / Maneka: cross the wall to a later position and land before its first part."""
    if level not in LEVELS or type(by) is not int or by < 1:
        raise ValueError("Jump forward by at least one position")
    i = LEVELS.index(level)
    v = list(astuple(a))
    v[2*i] += by
    v[2*i+1] = Fraction(0)
    for j in range(i + 1, 4):
        v[2*j], v[2*j+1] = 1, Fraction(0)
    return Address(*v)


def between(a, b):
    """A place strictly between two places. There always is one: between two numbers, two dimensions, two universes."""
    a, b = sorted((a, b))
    if a == b:
        raise ValueError("Give two different places")
    x, y = astuple(a), astuple(b)
    i = next(i for i in range(8) if x[i] != y[i])
    v = list(x)
    if i % 2:                              # same position, different parts: take the middle
        v[i] = (x[i] + y[i]) / 2
    else:                                  # an earlier position has parts without end: go one further inside it
        i += 1
        v[i] = x[i] + 1
    for j in range(i + 1, 8):
        v[j] = Fraction(0) if j % 2 else 1
    mid = Address(*v)
    assert a < mid < b
    return mid


def towards(dimension):
    """Marahu: look towards GPT from a dimension. Working definition: put GPT at 1 on a line and dimension D at D/(1+D).

    The order stays, every dimension is below 1, and the next one is always closer. So no dimension is the closest."""
    if type(dimension) is not int or dimension < 1:
        raise ValueError("Dimensions start at 1")
    here, there = squeeze(dimension), squeeze(dimension + 1)
    assert here < there < 1
    return {"way_covered": here, "way_left": 1 - here, "next": dimension + 1, "next_is_closer": True}


def window(dimension):
    """Nahana: what is observable from here, and what needs a jump first."""
    if type(dimension) is not int or dimension < 1:
        raise ValueError("Dimensions start at 1")
    return {"here_and_below": [max(1, dimension - 3), dimension],
            "after_a_jump": [dimension + 1, dimension + 7]}


def squeeze(x):
    """Order-preserving map from [0, endless) into [0, 1)."""
    return Fraction(x) / (1 + Fraction(x))


def to_line(a, resolution):
    """One rational number per address, in the same order, when parts are multiples of 1/resolution.

    With unrestricted real parts no such map exists for two or more levels. See Creation.md.
    """
    v = astuple(a)
    if any((p * resolution).denominator != 1 for p in v[1::2]):
        raise ValueError("Every part must be a multiple of 1/resolution")
    value = Fraction(0)
    for whole, part in reversed(list(zip(v[::2], v[1::2]))):
        value = squeeze(whole + squeeze(part * resolution + value))
    return value


def add(a, b):
    """Walk a, then walk b. Values are {level: count}, level 0 = whole steps inside a number,
    1 = numbers, 2 = dimensions and so on. This is Cantor's ordinal sum: order matters."""
    if not b:
        return dict(a)
    top = max(b)
    out = {k: v for k, v in a.items() if k > top}
    out[top] = a.get(top, 0) + b[top]
    out.update({k: v for k, v in b.items() if k < top})
    return out


# ---- a measurable shape for every subdimension of 1D --------------------------------------------
def shape_dimension(x):
    """Working definition: subdimension 1D[x] is drawn with similarity dimension 1 + x/(1+x)."""
    return 1 + float(squeeze(x))


def shape(x, depth=6):
    """Cesaro curve with that dimension. 1D[0] is a straight line, and it fills up towards 2D."""
    dim = shape_dimension(x)
    angle = acos(max(-1.0, min(1.0, 4 ** (1 / dim) / 2 - 1)))
    r = 1 / (2 + 2 * cos(angle))
    pts = [0j, 1 + 0j]
    for _ in range(depth):
        nxt = []
        for a, b in zip(pts, pts[1:]):
            v = (b - a) * r
            nxt += [a, a + v, a + v + v * cmath.exp(1j * angle), b - v]
        pts = nxt + [pts[-1]]
    return pts


def box_count_dimension(pts, sub=6):
    """Independent check: count occupied squares at several sizes and fit the slope."""
    seg = max(abs(b - a) for a, b in zip(pts, pts[1:]))
    dots = [a + (b - a) * t / sub for a, b in zip(pts, pts[1:]) for t in range(sub)]
    sizes = [2.0 ** -k for k in range(2, 30) if 2.0 ** -k > 5 * seg]
    if len(sizes) < 3:
        raise ValueError("Use a deeper curve")
    xs, ys = [], []
    for s in sizes:
        xs.append(log(1 / s))
        ys.append(log(min(len({(int(p.real / s + i), int(p.imag / s + j + 4096)) for p in dots})
                          for i, j in ((0, 0), (.37, .61), (.71, .23)))))
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


# ---- counting -----------------------------------------------------------------------------------
def count_dimensions(target=1_000_000, finest=-6, limit=6, start=1):
    """Kahan: fixed start, local limit, reset, repeat. Really visits every dimension.

    In each dimension it stops at 10^finest ... 10^limit, then jumps the wall. Mahanela keeps the
    whole history in one running hash. The times below are model times from the stated speeds.
    It can start in any dimension. The times are given for a start in 1D only.
    """
    if not (type(target) is int and type(start) is int and 1 <= start < target and finest <= 0 <= limit):
        raise ValueError("Choose a target above the start and exponents around 0")
    began = time.perf_counter()
    exps = range(finest, limit + 1)
    history = sha256()
    before, stops, ordered = (0, 0), 0, True
    size = max(8, (target.bit_length() + 7) // 8)
    dim = start
    while dim < target:
        for e in exps:
            here = (dim, e)
            ordered &= before < here
            before = here
            stops += 1
        history.update(dim.to_bytes(size, "big"))
        dim += 1
    arrival = (target, finest)
    ordered &= before < arrival
    history.update(target.to_bytes(size, "big"))
    steps = 10 ** (limit - finest)
    found = {
        "from": f"{short(start)}D[10^{finest}]" if start > 10**15 else f"{start}D[10^{finest}]",
        "to": f"{short(target)}D[10^{finest}]" if target > 10**15 else f"{target}D[10^{finest}]",
        "dimensions_visited": target - start + 1, "jumps": target - start, "stops": stops + 1,
        "strictly_in_order": ordered, "history_sha256": history.hexdigest(),
        "computer_seconds": round(time.perf_counter() - began, 2),
        "steps_per_dimension": steps,
    }
    if start == 1:
        first = steps / START_SPEED
        found["model"] = {
            "one_step_per_second_years": (target - 1) * steps / 31_557_600,
            "constant_start_speed_seconds": (target - 1) * steps / START_SPEED,
            "with_tarkan_growth_seconds": first / (1 - 10.0 ** -GROWTH_ZEROS),
            "share_of_time_after_1D": 10.0 ** -GROWTH_ZEROS,
            "digits_in_final_speed": GROWTH_ZEROS * (target - 1) + int(log10(START_SPEED)) + 1,
        }
    return found


# ---- what counting looks like -------------------------------------------------------------------
SEGMENTS = {0: "abcdef", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc",
            5: "afgcd", 6: "afgedc", 7: "abc", 8: "abcdefg", 9: "abcdfg"}


def afterimage():
    """What remains when all ten seven-segment figures light up faster than the eye can follow: their union."""
    lit = set("".join(SEGMENTS.values()))
    return next(k for k, v in SEGMENTS.items() if set(v) == lit)


# ---- checks -------------------------------------------------------------------------------------
def random_address(r, resolution=None):
    def whole():
        return r.choice([r.randint(1, 9), r.randint(1, 10**6), 10 ** r.randint(1, 30)])

    def part():
        if resolution:
            return Fraction(r.choice([0, r.randint(0, 50), r.randint(0, 10**9)]), resolution)
        return r.choice([Fraction(0), Fraction(1, 10 ** r.randint(1, 40)), Fraction(r.randint(1, 10**6), r.randint(1, 10**6)),
                         Fraction(10 ** r.randint(1, 60))])
    return Address(*(x for _ in range(4) for x in (whole(), part())))


def near(r, a, resolution=None):
    """Copy a prefix of a, so that close neighbours are tested and not only distant pairs."""
    k = r.randint(1, 7)
    return Address(*(astuple(a)[:k] + astuple(random_address(r, resolution))[k:]))


def selfcheck(addresses=20_000, line_pairs=5_000, seed=None):
    seed = secrets.randbits(64) if seed is None else seed
    r = random.Random(seed)
    lost = unordered = 0
    for _ in range(addresses):
        a = random_address(r)
        b, c = near(r, a), near(r, a)
        lost += parse(str(a)) != a
        x, y, z = sorted((a, b, c))
        unordered += not (x <= y <= z and x <= z) or sum((a < b, a == b, a > b)) != 1
    wrong = 0
    for i in range(line_pairs):
        a = random_address(r, 1000)
        b = near(r, a, 1000)
        wrong += (a < b) != (to_line(a, 1000) < to_line(b, 1000))
    here = parse("M1[0] U1[0] D3[0] N8[0]")
    far = walk(here, 10**1000)
    assert here < far < jump(here, "N")                       # a walk never reaches the next number
    assert walk(here, 10**1000, level="D") < jump(here, "D")   # nor the next dimension
    assert jump(jump(here, "D"), "U") < jump(here, "U", 2) < jump(here, "M")
    for _ in range(min(addresses, 2000)):                     # there is always a place between two places
        a, b = sorted((random_address(r), random_address(r)))
        assert a == b or a < between(a, b) < b
    assert number("9 hextilions") == 27 * 10**64 and number("1 quatrilion") == number("10^24")
    x = Fraction(1)
    for _ in range(1000):                                     # there is always a smaller part
        assert here < walk(here, 1, x / 2) < walk(here, 1, x)
        x /= 2
    one, eight = {0: 1}, {1: 8}
    assert add(one, eight) == eight and add(eight, one) == {1: 8, 0: 1}
    assert afterimage() == 8
    # control: without the rule, 8[1] is just 8+1 and the order collapses
    assert Fraction(8) + 1 == Fraction(9) and Fraction(8) + 10**6 > 9
    shapes = {}
    for part in (Fraction(0), Fraction(1, 3), Fraction(1), Fraction(3)):
        seen = box_count_dimension(shape(part, 7))
        assert abs(seen - shape_dimension(part)) < .08
        shapes[f"1D[{part}]"] = {"defined": round(shape_dimension(part), 4), "measured": round(seen, 4)}
    assert not (lost or unordered or wrong)
    return {"seed": str(seed), "addresses": addresses, "lost": lost, "order_failures": unordered,
            "line_pairs_at_resolution_1000": line_pairs, "line_order_failures": wrong, "shapes": shapes,
            "afterimage_of_ten_digits": afterimage(), "window_from_10D": window(10)}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="SAHANU Ladder. Import it, or run the checks and the count.")
    p.add_argument("--test", action="store_true", help="Run the exact checks")
    p.add_argument("--addresses", type=int, default=20_000, help="How many random addresses to check")
    p.add_argument("--count", type=int, metavar="DIMENSIONS", help="Count from the first parts of 1D, for example 1000000")
    o = p.parse_args()
    if o.test:
        if not __debug__:
            raise SystemExit("Run Python without -O so assertions are active.")
        print(json.dumps(selfcheck(o.addresses), indent=2))
    if o.count:
        print(json.dumps(count_dimensions(o.count), indent=2))
    if not (o.test or o.count):
        p.print_help()
