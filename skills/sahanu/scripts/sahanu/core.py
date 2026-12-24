# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""One set of checked calls into the engine. The command line, the MCP server and the web page all use this file.

Every call returns the same envelope: what was asked, what came out, and how sure we are of it.
Input is limited so that no single call can run away. Nothing here changes a rule of the engine.
"""
from fractions import Fraction
from inspect import signature
import json
import math
import re

from . import ENGINE, __version__, compute as _compute, discoveries, lab, ladder, observe, reallife

RULE, WORKING, RESULT = "author's rule", "working definition", "computed result"
MODEL = "Virtual mathematical model. Not a claim about physical dimensions or universes."
DOCS = {"creation": "Creation.md", "terms": "Terms.md", "real-life": "Real-life.md", "experiments": "Experiments.md",
        "welcome": "Welcome.md", "license": "LICENSE", "notice": "NOTICE.md", "start": "SAHANU-START.txt"}
LEVEL = {"M": "multiverse", "U": "universe", "D": "dimension", "N": "number"}
REACH = "That is as far as this function calculates, not a border of SAHANU"
MAX_TEXT, MAX_DIGITS = 40_000, 4000                # what one call can hold. SAHANU itself has no largest number


def _out(call, inputs, result, basis, note=MODEL):
    return {"call": call, "engine_version": __version__, "inputs": inputs, "result": result, "basis": basis, "note": note}


def _int(name, v, lo, hi):
    if isinstance(v, str):                                   # "10^24", "1 quadrillion", "9 hextilions"
        v = ladder.number(v, MAX_DIGITS)
    if type(v) is not int or not lo <= v <= hi:
        raise ValueError(f"{name} goes from {lo} to {hi} in this function, in whole numbers. {REACH}" if hi < 10**9 else f"{name} must be a whole number{'' if lo < -10**9 else f' of {lo} or more'}. One call can hold {MAX_DIGITS} digits, SAHANU has no largest number")
    return v


def _num(name, v, lo, hi):
    if type(v) not in (int, float) or not math.isfinite(v) or not lo <= v <= hi:
        raise ValueError(f"{name} goes from {lo:g} to {hi:g} in this function. {REACH}")
    return float(v)


def _part(name, text, positive=False):
    text = str(text).strip()
    if re.search(r"\^|[A-Za-z]", text):                      # 10^1000 or 1 hextilion
        v = Fraction(ladder.number(text, MAX_DIGITS))
    elif len(text) > MAX_DIGITS or not re.fullmatch(r"\d+(\.\d+|/\d+)?", text):
        raise ValueError(f"{name} must look like 3, 0.25, 1/4 or 10^24. One call can hold {MAX_DIGITS} digits")
    else:
        try:
            v = Fraction(text)
        except ZeroDivisionError:
            raise ValueError(f"{name} cannot be divided by zero") from None
    if positive and v <= 0:
        raise ValueError(f"{name} must be above 0")
    return v


def _address(text):
    hit = isinstance(text, str) and len(text) <= MAX_TEXT and re.fullmatch(r"\s*" + r"\s*".join(k + r"([^\[\]]+)\[([^\[\]]+)\]" for k in ladder.LEVELS) + r"\s*", text)
    if not hit:
        raise ValueError("Write a full address, for example M1[0] U1[0] D3[0] N8[0.1] or M1[0] U1[0] D(1 quadrillion)[0] N8[0]")
    g = hit.groups()
    return ladder.Address(*(x for i in range(4) for x in (_int(LEVEL[ladder.LEVELS[i]], g[2 * i], 1, 10**MAX_DIGITS), _part("The part in brackets", g[2 * i + 1]))))


def _seed(seed):
    return None if seed is None else _int("seed", seed, 0, 2**64 - 1)


# ---- the Ladder ---------------------------------------------------------------------------------
def describe(address):
    """Read an address: where it is, what comes next and what can be observed from there."""
    a = _address(address)
    v = {k: {"level": LEVEL[k], "position": getattr(a, k), "part": str(getattr(a, k.lower()))} for k in ladder.LEVELS}
    return _out("describe", {"address": address},
                {"address": str(a), "short": ladder.short_address(a), "levels": v, "next_position": {LEVEL[k]: str(ladder.jump(a, k)) for k in ladder.LEVELS},
                 "observable_dimensions": ladder.window(a.D)}, RULE)


def compare(addresses):
    """Put addresses in Ladder order, from the first to the last."""
    if not isinstance(addresses, (list, tuple)) or not 2 <= len(addresses) <= 200:
        raise ValueError("Give 2 to 200 addresses")
    return _out("compare", {"addresses": list(addresses)}, {"in_order": [str(a) for a in sorted(map(_address, addresses))]}, RULE)


def between(first, second):
    """Interdimensions: a place strictly between two places. There always is one."""
    a, b = _address(first), _address(second)
    m = ladder.between(a, b)
    return _out("between", {"first": first, "second": second}, {"between": str(m), "short": ladder.short_address(m), "in_order": min(a, b) < m < max(a, b)}, RULE,
                "You can ask again for a place between this one and either end, without end.")


def walk(address, steps, size="1", level="N"):
    """Take steps inside one position. However many you take, you stay inside it."""
    a = _address(address)
    if level not in ladder.LEVELS:
        raise ValueError("level must be M, U, D or N")
    b = ladder.walk(a, _int("steps", steps, 0, 10**MAX_DIGITS), _part("size", size, True), level)
    wall = ladder.jump(a, level)
    return _out("walk", {"address": address, "steps": steps, "size": str(size), "level": level},
                {"from": str(a), "to": str(b), "short": ladder.short_address(b), "next_position": str(wall), "reached_next_position": not b < wall}, RULE)


def jump(address, level="D", by=1):
    """Cross the wall to a later position and land before its first part."""
    a = _address(address)
    b = ladder.jump(a, level, _int("by", by, 1, 10**MAX_DIGITS))
    return _out("jump", {"address": address, "level": level, "by": by}, {"from": str(a), "to": str(b), "short": ladder.short_address(b), "in_order": a < b}, RULE)


def add(first, second):
    """Walk the first, then the second. Order matters: 1 + 8 is 8, while 8 + 1 is 8[1]."""
    names = ("steps", "numbers", "dimensions", "universes", "multiverses")

    def read(x):
        if not isinstance(x, dict) or not set(x) <= set(names):
            raise ValueError(f"Use a mapping with any of {', '.join(names)}")
        return {names.index(k): _int(k, v, 0, 10**MAX_DIGITS) for k, v in x.items() if v}

    def show(d):
        return {names[k]: d[k] for k in sorted(d, reverse=True)}
    a, b = read(first), read(second)
    ab, ba = ladder.add(a, b), ladder.add(b, a)
    return _out("add", {"first": first, "second": second},
                {"first_then_second": show(ab), "second_then_first": show(ba), "order_matters": ab != ba}, RULE,
                "This is Cantor's ordinal addition, written in Ladder levels.")


def window(dimension):
    """Nahana: which dimensions are observable, and which need a jump first."""
    return _out("window", {"dimension": dimension}, ladder.window(_int("dimension", dimension, 1, 10**MAX_DIGITS)), RULE,
                "The notes speak of three behind and seven ahead. Whether that is a law of seeing or one way of exploring is not settled.")


def count(target, finest=-6, limit=6, start=1):
    """Visit every dimension from a start, usually 1D, to the target, with a fixed set of stops in each."""
    start, target = _int("start", start, 1, 10**MAX_DIGITS), _int("target", target, 2, 10**MAX_DIGITS)
    _int("finest", finest, -30, 0), _int("limit", limit, 0, 30)
    if target <= start:
        raise ValueError("The target must lie above the start")
    if target - start >= 1_000_000 or (target - start + 1) * (limit - finest + 1) > 20_000_000:
        raise ValueError("One call visits up to 1,000,000 dimensions one by one. Go on from there with start, or use jump to cross any number of them at once")
    return _out("count", {"target": target, "finest": finest, "limit": limit, "start": start}, ladder.count_dimensions(target, finest, limit, start), RESULT,
                "The visits are real. Times under 'model' follow from stated speeds, and the growth factor is not fixed by the author.")


def towards(dimension):
    """Marahu: look towards GPT, the true infinity, from any dimension. The next dimension is always closer, and none is the closest."""
    d = _int("dimension", dimension, 1, 10**MAX_DIGITS)
    t = ladder.towards(d)
    return _out("towards", {"dimension": dimension},
                {"dimension": ladder.short(d), "digits": len(str(d)), "reached_GPT": False, "dimensions_ahead": "without end", "next_dimension": ladder.short(d + 1),
                 "next_is_closer": t["next_is_closer"], "way_left": f"1/({ladder.short(d + 1)})", "closest_dimension": "always further than the one you name"}, WORKING,
                "Working definition: put GPT at 1 on a line and dimension D at D/(1+D). Every dimension then lies before GPT and the next one always lies closer.")


def arderea(numbers, operation="times", burn=1):
    """Arderea: burn one number out of an equation, and compare that with putting a zero in its place."""
    if not isinstance(numbers, (list, tuple)) or not 2 <= len(numbers) <= 100:
        raise ValueError("Give 2 to 100 whole numbers")
    v = [_int("number", x, 0, 10**100) for x in numbers]
    if operation not in ("plus", "times"):
        raise ValueError("operation must be plus or times")
    i = _int("burn", burn, 1, len(v)) - 1
    sign, work = (" + ", sum) if operation == "plus" else (" × ", math.prod)

    def show(x):
        return {"equation": sign.join(map(str, x)), "value": work(x)}
    return _out("arderea", {"numbers": v, "operation": operation, "burn": burn},
                {"before": show(v), "burned": show(v[:i] + v[i + 1:]), "with_zero_instead": show(v[:i] + [0] + v[i + 1:])}, WORKING,
                "The author's rule says that the number leaves the equation and does not become zero. Leaving out its sign as well is a working definition.")


# ---- shapes and views ---------------------------------------------------------------------------
def shape(part, depth=6, points=True):
    """Draw subdimension 1D[part] as a self-similar curve and measure its dimension independently."""
    p = _part("part", part)
    _int("depth", depth, 1, 7)
    pts = ladder.shape(p, depth)
    try:
        seen = round(ladder.box_count_dimension(pts), 4)
    except ValueError:
        seen = None
    r = {"subdimension": f"1D[{p}]", "defined_dimension": round(ladder.shape_dimension(p), 6), "measured_dimension": seen,
         "point_count": len(pts)}
    if points:
        r["points"] = [[round(z.real, 6), round(z.imag, 6)] for z in pts]
    return _out("shape", {"part": str(part), "depth": depth, "points": points}, r, WORKING,
                "Box counting on a finite drawing is usually off by a few hundredths." + ("" if seen else " This depth is too small to measure."))


def turn(point, from_axis, to_axis, degrees, see=(1, 2, 3)):
    """Turn a point from one axis towards another in any dimension, and project it on the axes you can see."""
    if not isinstance(point, dict) or not 1 <= len(point) <= 1000:
        raise ValueError("Give 1 to 1000 coordinates, for example {\"1\": 0.5, \"70\": 1}")
    try:
        v = {_int("axis", int(k), 1, 10**MAX_DIGITS): _num("coordinate", x, -1e100, 1e100) for k, x in point.items()}
        see = [_int("axis", int(a), 1, 10**MAX_DIGITS) for a in see]
    except TypeError:
        raise ValueError("Axes are whole numbers from 1") from None
    if not 1 <= len(see) <= 100:
        raise ValueError("Look along 1 to 100 axes")
    w = lab.rotate(v, _int("from_axis", from_axis, 1, 10**MAX_DIGITS), _int("to_axis", to_axis, 1, 10**MAX_DIGITS),
                   math.radians(_num("degrees", degrees, -1e6, 1e6)))
    return _out("turn", {"point": point, "from_axis": from_axis, "to_axis": to_axis, "degrees": degrees, "see": see},
                {"seen_before": list(lab.project(v, see)), "seen_after": list(lab.project(w, see)),
                 "coordinates": {str(k): x for k, x in w.items()},
                 "length_before": math.sqrt(lab.norm2(v)), "length_after": math.sqrt(lab.norm2(w))}, RESULT)


def slice_ball(radius, steps=21):
    """Pass a ball from one dimension higher through our space and return the radius of each slice."""
    r = _num("radius", radius, 0, 1e100)
    _int("steps", steps, 2, 2001)
    hs = [r * (2 * i / (steps - 1) - 1) for i in range(steps)]
    return _out("slice_ball", {"radius": radius, "steps": steps}, {"slices": [{"height": h, "radius": lab.section(r, h)} for h in hs]}, RESULT)


def middle_ball(dimension):
    """The ball that touches all unit balls in the corners of a box. Above 9D it sticks out of the box."""
    r = lab.middle_ball(_int("dimension", dimension, 1, 10**300))
    return _out("middle_ball", {"dimension": dimension}, {"radius": r, "box_half_width": 2, "sticks_out": r > 2}, RESULT, "A known result of geometry.")


def nested_box(point):
    """Heraka: the smallest nested box [-2^k, 2^k] that holds a point with whole coordinates."""
    if not isinstance(point, (list, tuple)) or not 1 <= len(point) <= 10_000:
        raise ValueError("Give 1 to 10,000 whole coordinates")
    for v in point:
        _int("coordinate", v, -10**MAX_DIGITS, 10**MAX_DIGITS)
    return _out("nested_box", {"point": list(point)}, {"box": lab.box_of(tuple(point))}, WORKING)


def lean(dimension):
    """The angle at which numbers lean in a dimension from 3D up."""
    d = _int("dimension", dimension, 3, 10**MAX_DIGITS)
    return _out("lean", {"dimension": d}, {"degrees": discoveries.lean(d)}, RULE if d <= 5 else WORKING,
                "The notes give 90 degrees for 3D and name 75 (4D) and 45 (5D) as examples of how numbers look different in each dimension." if d <= 5 else "The notes give no angle above 5D. This assumes that the drops go on as 45, 60 and so on. Another pattern is just as possible.")


def compute(program):
    """Run a program of your own next to the engine. It can define any function, relation, space or quantity it needs."""
    return _out("compute", {"program": program}, _compute.run(program), RESULT,
                "Calculated from the definitions in the program. " + MODEL)


# ---- the research record: calculations from earlier investigations, kept so that they can be repeated ----------
def _orbit_part(part):
    x = float(_part("part", part)) if not isinstance(part, float) else _num("part", part, 0, 1e300)
    if not x <= 1e300:
        raise ValueError("The orbit is flown with numbers up to 10^300. Subdimensions go on without end")
    return x


def orbit(part):
    """Fly a nearly circular orbit in subdimension 3D[part] and count turns between two closest points."""
    x = _orbit_part(part)
    flown = round(discoveries.turns(x), 6) if x <= 5000 else None
    return _out("orbit", {"part": part}, {"subdimension": f"3D[{part}]", "dimension": round(discoveries.dimension(3, x), 6),
                "short_of_4D_by": 1 / (1 + x), "turns_by_formula": math.sqrt(1 + x), "turns_flown": flown}, RESULT,
                "Model: gravity falls as 1/r^(d-1) and the orbit is almost a circle." + ("" if x <= 5000 else " Above 3D[5000] one lap takes too many turns to fly here, so only the law is given."))


def orbit_path(part, push=0.35, turns=6):
    """Points of an orbit in subdimension 3D[part], for drawing."""
    x, push, turns = _orbit_part(part), _num("push", push, 0.001, 0.8), _int("turns", turns, 1, 40)
    d, h = discoveries.dimension(3, x), 0.004
    L, r, v, angle, pts, low, high = math.sqrt(1 + push / (1 + x)), 1.0, 0.0, 0.0, [], 1.0, 1.0

    def pull(r):
        return L * L / r**3 - r ** (1 - d)
    for i in range(400_000):
        if i % 6 == 0:
            pts.append([round(r * math.cos(angle), 5), round(r * math.sin(angle), 5)])
        k1, l1 = v, pull(r)
        k2, l2 = v + h / 2 * l1, pull(r + h / 2 * k1)
        k3, l3 = v + h / 2 * l2, pull(r + h / 2 * k2)
        k4, l4 = v + h * l3, pull(r + h * k3)
        r2 = r + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        v += h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
        angle += L * h * 2 / (r * r + r2 * r2)
        r = r2
        low, high = min(low, r), max(high, r)
        if angle > 2 * math.pi * turns or r > 30 or r < 0.02:
            break
    return _out("orbit_path", {"part": part, "push": push, "turns": turns},
                {"points": pts, "turns_drawn": round(angle / (2 * math.pi), 3), "closest": low, "farthest": high, "left": r > 30}, RESULT,
                "Model: gravity falls as 1/r^(d-1). Drawn with a fixed step, so it is a picture, not a precision result.")


def clap(dimension):
    """How much of a clap is left after it has passed, in a whole or broken dimension."""
    d = _num("dimension", dimension, 1, 12)
    return _out("clap", {"dimension": dimension}, {"left_relative_to_peak": discoveries.clap_tail(d)}, RESULT,
                "In 3D, 5D and 7D the exact answer is silence. Small values there are the error of the grid.")


def voice(dimension, near=1.0, far=2.0):
    """Decibels lost between two distances from a voice."""
    n, f = _num("near", near, 1e-9, 1e9), _num("far", far, 1e-9, 1e9)
    return _out("voice", {"dimension": dimension, "near": near, "far": far},
                {"quieter_by_dB": reallife.quieter(_num("dimension", dimension, 1, 1e6), n, f)}, RESULT)


def horn(dimension, length_cm=30.0, throat_mm=8.0, start_cm=10.0, rows=9):
    """Inside widths of a horn you can build, in which sound spreads as it would in that dimension."""
    d, z0, z1 = _num("dimension", dimension, 1, 12), _num("start_cm", start_cm, 0.1, 1000), _num("length_cm", length_cm, 0.1, 10_000)
    t = _num("throat_mm", throat_mm, 0.1, 1000)
    _int("rows", rows, 2, 200)
    if z1 <= z0:
        raise ValueError("length_cm must be larger than start_cm")
    zs = [z0 + (z1 - z0) * i / (rows - 1) for i in range(rows)]
    return _out("horn", {"dimension": dimension, "length_cm": length_cm, "throat_mm": throat_mm, "start_cm": start_cm, "rows": rows},
                {"rows": [{"at_cm": round(z, 3), "inside_width_mm": round(reallife.horn_width(d, z, t, z0), 2)} for z in zs]}, RESULT,
                "See Real-life.md for how to build it and what to expect.")


def strangers(dimension=70, pairs=4000, seed=None):
    """Angle between two random people who each rated that many songs."""
    d, p = _int("dimension", dimension, 2, 2000), _int("pairs", pairs, 10, 20_000)
    if d * p > 1_000_000:
        raise ValueError("Keep dimension times pairs at or below 1,000,000")
    return _out("strangers", {"dimension": d, "pairs": p, "seed": seed}, reallife.strangers(d, p, _seed(seed)), RESULT)


def marble(dimension, push=1.0):
    """Roll a marble in a funnel shaped like gravity in that dimension."""
    t, end = reallife.marble(_num("dimension", dimension, 2.1, 8), _num("push", push, 0.5, 1.5))
    return _out("marble", {"dimension": dimension, "push": push}, {"seconds": round(t, 3), "ends_at": end}, RESULT)


def way_back(walks=300, seed=None):
    """Go down the Ladder at random with whole steps. Every way down ends."""
    return _out("way_back", {"walks": walks, "seed": seed}, discoveries.way_back(_int("walks", walks, 1, 5000), _seed(seed)), RESULT,
                "Known: this is Cantor's well-ordering.")


def discover():
    """Repeat the published discoveries."""
    return _out("discover", {}, discoveries.run(), RESULT, "See Creation.md for what was already known.")


def check(addresses=2000, seed=None):
    """Run the exact checks of the engine."""
    r = ladder.selfcheck(_int("addresses", addresses, 10, 200_000), min(addresses, 5000), _seed(seed))
    lab.selfcheck()
    return _out("check", {"addresses": addresses, "seed": seed}, {"passed": True, **r}, RESULT)


RECORD = {f.__name__: f for f in (orbit, orbit_path, clap, voice, horn, strangers, marble, way_back, slice_ball, middle_ball, discover)}


def record(name=None, inputs=None):
    """Earlier investigations. Without a name: what is in the record. With one: calculate it again."""
    if name is None:
        return _out("record", {"name": None}, {"entries": {k: (f.__doc__ or "").split("\n")[0] for k, f in RECORD.items()}}, RESULT,
                    "What people and agents have calculated so far.")
    f = RECORD.get(str(name).replace("-", "_"))
    if not f:
        raise ValueError(f"The record holds: {', '.join(RECORD)}")
    if not isinstance(inputs or {}, dict):
        raise ValueError("Give the inputs as names with values")
    try:
        signature(f).bind(**(inputs or {}))
    except TypeError as e:
        raise ValueError(f"{name}: {e}. Inputs: {', '.join(signature(f).parameters) or 'none'}") from None
    return f(**(inputs or {}))


# ---- rules and pictures -------------------------------------------------------------------------
def rules(topic="creation", search=None):
    """Read the SAHANU rules and documents, or only the paragraphs that hold a word."""
    if topic not in DOCS:
        raise ValueError(f"topic must be one of {', '.join(DOCS)}")
    places = [ENGINE / DOCS[topic], ENGINE.parent.parent.parent / "references" / DOCS[topic]]      # second: inside an agent skill
    found = next((f for f in places if f.is_file()), None)
    if not found:
        raise ValueError(f"{DOCS[topic]} is not part of this copy. Read it at https://github.com/adrianpetrov00-sudo/SAHANU")
    text = found.read_text(encoding="utf-8")
    if search:
        if len(search) > 200:
            raise ValueError("Search for at most 200 characters")
        text = "\n\n".join(p for p in re.split(r"\n\s*\n|\n(?=- )", text) if search.lower() in p.lower()) or "Nothing found."
    return _out("rules", {"topic": topic, "search": search}, {"text": text}, RULE,
                "The text marks what comes from the notes, what was assumed for the engine and what is open.")


def rulebook():
    """Every rule of SAHANU: the words of the notes, a reading of them, and whether the engine has a function for that reading."""
    return json.loads((ENGINE / "rulebook.json").read_text(encoding="utf-8"))


def rule(name=None):
    """Look up a rule by its name, for example Marahu or hextilion. Without a name: list all of them."""
    book = rulebook()
    if name is None:
        return _out("rule", {"name": None}, {"count": sum(len(g["rules"]) for g in book["groups"]), "groups": {g["title"]: [r["name"] for r in g["rules"]] for g in book["groups"]},
                    "status": book["status"]}, RULE, "Ask for one name to read the rule.")
    want = str(name).strip().casefold()
    if not 1 <= len(want) <= 100:
        raise ValueError("Give the name of a rule")
    every = [(g["title"], r) for g in book["groups"] for r in g["rules"]]
    hit = [x for x in every if want in [n.casefold() for n in (x[1]["name"], *x[1]["also"])]] or [x for x in every if want in x[1]["name"].casefold()]
    if not hit:
        raise ValueError(f"No rule is called {str(name)[:40]!r}. Names: {', '.join(r['name'] for _, r in every)}")
    return _out("rule", {"name": name}, {"rules": [{"group": t, **{k: r[k] for k in ("name", "also", "original", "meaning", "status", "how")}} for t, r in hit]}, RULE,
                "original holds the words of the notes. meaning is a reading of them by the people and assistants who worked on this edition, and other readings are possible.")


def picture(path, part="1", depth=6):
    """Write an offline page with the shape of a subdimension, drawn by the original viewer."""
    r = shape(part, depth)["result"]
    pts = r["points"]
    return str(observe.write_view(path, [{"label": r["subdimension"], "points": pts, "edges": [[i, i + 1] for i in range(len(pts) - 1)]}],
                                  ["x", "y"], f"{r['subdimension']} · dimension {r['defined_dimension']}",
                                  "Cesaro curve with the dimension of the subdimension (working definition)"))
