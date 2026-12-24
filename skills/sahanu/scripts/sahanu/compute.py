# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Runs a program written in a small part of Python, with the pieces of the engine in reach.

It is for places where an agent can call a tool but cannot run code. The program defines what it needs: its own
functions, relations, spaces and quantities. Nothing is handed to Python's own exec: this file walks through the
program itself, so a program cannot open files, reach the network or import anything.
"""
import ast
import cmath
from dataclasses import astuple
from fractions import Fraction
import math
import operator as op
import random
import re
import time

from . import lab, ladder

STEPS, SECONDS, BITS, SOURCE, DEPTH, OUTPUT = 5_000_000, 20, 200_000, 40_000, 60, 60_000


class Reach(ValueError):
    """The program is fine, but this call cannot carry it."""


class _Leave(Exception):
    def __init__(self, kind, value=None):
        self.kind, self.value = kind, value


class _Function:
    def __init__(self, name, args, body, scope, run):
        self.name, self.args, self.body, self.scope, self.run = name, args, body, scope, run

    def __call__(self, *a, **k):
        return self.run.call(self, a, k)


def _fraction(x=0, y=1):
    if isinstance(x, str):
        if len(x) > 4000 or not re.fullmatch(r"\s*[+-]?\d+(\.\d+|/\d+)?\s*", x):
            raise ValueError("Write a fraction as 3, 0.25 or 1/4")
        x = Fraction(x)
    return Fraction(x) / Fraction(y) if y != 1 else Fraction(x)


def _place(*v):
    """place(M, m, U, u, D, d, N, n), or place("M1[0] U1[0] D3[0] N8[0.1]")"""
    if len(v) == 1 and isinstance(v[0], str):
        from . import core
        return core._address(v[0])
    if len(v) != 8:
        raise ValueError("place needs an address as text, or its eight numbers")
    return ladder.Address(*(int(x) if i % 2 == 0 else _fraction(x) for i, x in enumerate(v)))


def _small(name, f, top):
    def g(*a):
        if any(isinstance(x, int) and abs(x) > top for x in a):
            raise Reach(f"{name} is calculated up to {top:,} here")
        return f(*a)
    return g


ENGINE = {
    "place": _place, "numbers": lambda a: tuple(astuple(a)), "short": lambda x: ladder.short_address(x) if isinstance(x, ladder.Address) else ladder.short(x),
    "walk": lambda a, steps, size=1, level="N": ladder.walk(a, steps, _fraction(size), level),
    "jump": ladder.jump, "between": ladder.between, "squeeze": ladder.squeeze, "add_in_order": ladder.add,
    "rotate": lambda v, i, j, angle: lab.rotate(v, i, j, angle), "project": lab.project, "norm2": lab.norm2, "slice": lab.section, "box": lab.box_of,
    "number": lambda text: ladder.number(text, 4000), "fraction": _fraction,
}
MATH = {k: getattr(math, k) for k in "sin cos tan asin acos atan atan2 sinh cosh tanh exp log log2 log10 sqrt hypot floor ceil gcd lcm isqrt isfinite gamma lgamma erf".split()}
MATH |= {"pi": math.pi, "e": math.e, "inf": math.inf, "i": 1j, "cexp": cmath.exp, "clog": cmath.log, "csqrt": cmath.sqrt, "phase": cmath.phase,
         "factorial": _small("factorial", math.factorial, 5000), "comb": _small("comb", math.comb, 5000)}
BINARY = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv, ast.FloorDiv: op.floordiv, ast.Mod: op.mod, ast.Pow: op.pow,
          ast.BitAnd: op.and_, ast.BitOr: op.or_, ast.BitXor: op.xor, ast.LShift: op.lshift, ast.RShift: op.rshift}
UNARY = {ast.UAdd: op.pos, ast.USub: op.neg, ast.Not: op.not_, ast.Invert: op.invert}
COMPARE = {ast.Eq: op.eq, ast.NotEq: op.ne, ast.Lt: op.lt, ast.LtE: op.le, ast.Gt: op.gt, ast.GtE: op.ge, ast.Is: op.is_, ast.IsNot: op.is_not,
           ast.In: lambda a, b: a in b, ast.NotIn: lambda a, b: a not in b}
METHODS = {list: {"append", "extend", "pop", "insert", "reverse", "index", "count", "copy"}, dict: {"get", "keys", "values", "items", "pop", "update", "copy", "setdefault"},
           set: {"add", "discard", "remove", "union", "intersection", "difference", "copy"}, str: {"split", "strip", "upper", "lower", "startswith", "endswith", "index", "count"}, tuple: {"index", "count"}}
MANY = (list, tuple, dict, set, str)


class _Run:
    def __init__(self):
        self.steps, self.end, self.depth, self.said, self.size = 0, time.monotonic() + SECONDS, 0, [], 0
        t = self.take
        self.world = {**MATH, **ENGINE, "abs": abs, "round": self.near, "bool": bool, "int": self.whole, "float": float, "complex": complex, "str": self.text, "len": len,
                      "range": range, "min": lambda *a, **k: min(*map(t, a), **k) if len(a) == 1 else min(*a, **k), "max": lambda *a, **k: max(*map(t, a), **k) if len(a) == 1 else max(*a, **k),
                      "sum": self.total, "sorted": lambda x, key=None, reverse=False: sorted(t(x), key=key, reverse=reverse), "list": lambda x=(): list(t(x)), "tuple": lambda x=(): tuple(t(x)),
                      "set": lambda x=(): set(t(x)), "dict": lambda x=(), **k: dict(t(x) if not isinstance(x, dict) else x, **k), "enumerate": lambda x, start=0: list(enumerate(t(x), start)),
                      "zip": lambda *a: list(zip(*map(t, a))), "reversed": lambda x: t(x)[::-1], "map": lambda f, *a: [f(*v) for v in zip(*map(t, a))], "filter": lambda f, x: [v for v in t(x) if f(v)],
                      "any": lambda x: any(t(x)), "all": lambda x: all(t(x)), "join": lambda x, by="": self.paid(by.join(map(self.text, t(x)))),
                      "print": self.say, "random": self.dice}

    def tick(self, n=1):
        self.steps += n
        if self.steps > STEPS:
            raise Reach(f"One call takes {STEPS:,} steps. Split the program, or run it with Python and import sahanu")
        if self.steps & 1023 < n and time.monotonic() > self.end:
            raise Reach(f"One call takes {SECONDS} seconds. Split the program, or run it with Python and import sahanu")

    def paid(self, v):
        """Count what a value costs, so that no program can fill the memory."""
        if type(v) is int:
            b = v.bit_length()
        elif type(v) is Fraction:
            b = v.numerator.bit_length() + v.denominator.bit_length()
        else:
            if isinstance(v, MANY):
                self.tick(len(v))
            return v
        if b > BITS:
            raise Reach(f"One number holds {BITS:,} binary digits in this call. SAHANU has no largest number: write it as an address, or work with its exponent")
        if b > 256:
            self.tick(b // 256)
            if time.monotonic() > self.end:
                self.tick(1024)
        return v

    def take(self, x):
        if isinstance(x, range) and len(x) > STEPS:
            raise Reach(f"One call takes {STEPS:,} steps")
        if not isinstance(x, (*MANY, range, type({}.keys()), type({}.values()), type({}.items()))):
            raise ValueError("This is not a collection")
        self.tick(len(x))
        return x if isinstance(x, (list, tuple, str, range)) else list(x)

    def near(self, x, digits=None):
        if digits is not None and not -400 <= digits <= 400:
            raise ValueError("round takes up to 400 digits")
        return round(x, digits)

    def total(self, x, start=0):
        for v in self.take(x):
            start = self.paid(start + v)
        return start

    def whole(self, x=0):
        return ladder.number(x, 4000) if isinstance(x, str) else int(x)

    def text(self, v):
        if type(v) is int:
            return str(v) if v.bit_length() < 13_000 else f"{'-' * (v < 0)}about 10^{int(math.log10(2) * v.bit_length())}"
        if isinstance(v, (ladder.Address, float, complex, bool, str)) or v is None:
            return str(v)
        if type(v) is Fraction:
            return self.text(v.numerator) + ("" if v.denominator == 1 else "/" + self.text(v.denominator))
        return str(self.plain(v))

    def say(self, *a):
        line = " ".join(map(self.text, a))
        self.tick(len(line))
        self.size += len(line)
        if self.size > OUTPUT:
            raise Reach(f"One answer carries {OUTPUT:,} characters")
        self.said.append(line)

    def dice(self, seed, n=1):
        """random(seed, n): n numbers from 0 to 1, the same ones for the same seed."""
        self.tick(n)
        r = random.Random(self.text(seed))
        return [r.random() for _ in range(n)]

    def plain(self, v):
        self.tick()
        if v is None or type(v) in (bool, str):
            return v
        if type(v) is int:
            return v if abs(v) < 2**53 else self.text(v)
        if type(v) is float:
            return v if math.isfinite(v) else str(v)
        if type(v) is Fraction:
            return self.text(v)
        if type(v) is complex:
            return {"re": self.plain(v.real), "im": self.plain(v.imag)}
        if isinstance(v, dict):
            return {k if isinstance(k, str) else self.text(k): self.plain(x) for k, x in v.items()}
        if isinstance(v, set):
            return [self.plain(x) for x in v]
        if isinstance(v, (list, tuple, range)):
            return [self.plain(x) for x in self.take(v)]
        return str(v) if isinstance(v, ladder.Address) else f"function {getattr(v, 'name', '')}".strip()

    # ---- the program -------------------------------------------------------------------------
    def call(self, f, a, k):
        if self.depth >= DEPTH:
            raise Reach(f"Functions call each other up to {DEPTH} deep in one call. A loop goes further")
        g, names, scope = f.args, [x.arg for x in f.args.args], {}
        if len(a) > len(names):
            raise ValueError(f"{f.name} takes {len(names)} values")
        scope.update(zip(names, a))
        for n, v in k.items():
            if n not in names or n in scope:
                raise ValueError(f"{f.name} has no free value called {n}")
            scope[n] = v
        for n, v in zip(names[::-1], g.defaults[::-1]):
            if n not in scope:
                scope[n] = v
        if len(scope) < len(names):
            raise ValueError(f"{f.name} needs {', '.join(n for n in names if n not in scope)}")
        self.depth += 1
        try:
            if isinstance(f.body, list):
                self.block(f.body, [scope, *f.scope])
                return None
            return self.ev(f.body, [scope, *f.scope])
        except _Leave as e:
            if e.kind != "return":
                raise
            return e.value
        finally:
            self.depth -= 1

    def define(self, name, args, body, s):
        if args.vararg or args.kwarg or args.kwonlyargs or args.posonlyargs:
            raise ValueError("Functions take plain names here")
        kept = ast.arguments(posonlyargs=[], args=args.args, kwonlyargs=[], kw_defaults=[], defaults=[self.ev(d, s) for d in args.defaults])
        return _Function(name, kept, body, s, self)

    def block(self, body, s):
        last = None
        for n in body:
            last = self.do(n, s)
        return last

    def loop(self, n, s):
        try:
            self.block(n.body, s)
        except _Leave as e:
            if e.kind == "return":
                raise
            return e.kind == "break"

    def do(self, n, s):
        self.tick()
        t = type(n)
        if t is ast.Expr:
            return self.ev(n.value, s)
        if t is ast.Assign:
            v = self.ev(n.value, s)
            for x in n.targets:
                self.put(x, v, s)
        elif t is ast.AugAssign:
            self.put(n.target, self.binary(n.op, self.ev(n.target, s), self.ev(n.value, s)), s)
        elif t is ast.If:
            self.block(n.body if self.ev(n.test, s) else n.orelse, s)
        elif t is ast.While:
            while self.ev(n.test, s):
                self.tick()
                if self.loop(n, s):
                    return
            self.block(n.orelse, s)
        elif t is ast.For:
            for v in self.each(self.ev(n.iter, s)):
                self.put(n.target, v, s)
                if self.loop(n, s):
                    return
            self.block(n.orelse, s)
        elif t is ast.FunctionDef:
            if n.decorator_list:
                raise ValueError("Decorators are not read here")
            s[0][n.name] = self.define(n.name, n.args, n.body, s)
        elif t is ast.Return:
            raise _Leave("return", self.ev(n.value, s) if n.value else None)
        elif t in (ast.Break, ast.Continue):
            raise _Leave("break" if t is ast.Break else "continue")
        elif t is ast.Assert:
            if not self.ev(n.test, s):
                raise ValueError("The program's own check failed" + (f": {self.text(self.ev(n.msg, s))}" if n.msg else "") + f" (line {n.lineno})")
        elif t is not ast.Pass:
            raise ValueError(f"Line {n.lineno}: {t.__name__} is not read here. Python with import sahanu reads all of it")

    def each(self, x):
        for v in x if isinstance(x, range) else list(self.take(x)):
            self.tick()
            yield v

    def put(self, x, v, s):
        t = type(x)
        if t is ast.Name:
            s[0][x.id] = v
        elif t in (ast.Tuple, ast.List):
            v = self.take(v)
            if len(v) != len(x.elts):
                raise ValueError(f"Line {x.lineno}: {len(x.elts)} names for {len(v)} values")
            for a, b in zip(x.elts, v):
                self.put(a, b, s)
        elif t is ast.Subscript:
            into, k = self.ev(x.value, s), self.ev(x.slice, s)
            if type(into) not in (list, dict) or isinstance(k, slice):
                raise ValueError(f"Line {x.lineno}: only lists and dictionaries can be changed, one entry at a time")
            into[k] = v
        else:
            raise ValueError(f"Line {x.lineno}: cannot assign to this")

    def binary(self, o, a, b):
        o = type(o)
        if o not in BINARY:
            raise ValueError("This operation is not read here")
        if o is ast.Pow and isinstance(b, (int, Fraction)) and b == int(b) and isinstance(a, (int, Fraction)):
            size = max(a.numerator.bit_length(), a.denominator.bit_length()) if type(a) is Fraction else abs(a).bit_length()
            if abs(b) * max(0, size - (abs(a) in (0, 1))) > BITS and abs(a) not in (0, 1):
                raise Reach(f"One number holds {BITS:,} binary digits in this call. SAHANU has no largest number: write it as an address, or work with its exponent")
        if o is ast.LShift and (not isinstance(b, int) or b > BITS):
            raise Reach("The shift is too long for this call")
        if o is ast.Mod and isinstance(a, str):
            raise ValueError("Use str and + to build text")
        if o is ast.Mult:
            for x, y in ((a, b), (b, a)):
                if isinstance(x, MANY) and isinstance(y, int):
                    self.tick(max(0, len(x) * y))
        return self.paid(BINARY[o](a, b))

    def ev(self, n, s):
        self.tick()
        t = type(n)
        if t is ast.Constant:
            if type(n.value) in (int, float, complex, str, bool, type(None)):
                return n.value
            raise ValueError("This value is not read here")
        if t is ast.Name:
            for scope in s:
                if n.id in scope:
                    return scope[n.id]
            raise ValueError(f"Line {n.lineno}: {n.id} has not been defined")
        if t is ast.BinOp:
            return self.binary(n.op, self.ev(n.left, s), self.ev(n.right, s))
        if t is ast.UnaryOp:
            return UNARY[type(n.op)](self.ev(n.operand, s))
        if t is ast.BoolOp:
            for x in n.values:
                v = self.ev(x, s)
                if bool(v) == isinstance(n.op, ast.Or):
                    return v
            return v
        if t is ast.Compare:
            a = self.ev(n.left, s)
            for o, x in zip(n.ops, n.comparators):
                b = self.ev(x, s)
                if isinstance(o, (ast.In, ast.NotIn)) and isinstance(b, MANY):
                    self.tick(len(b) if not isinstance(b, (dict, set)) else 1)
                if not COMPARE[type(o)](a, b):
                    return False
                a = b
            return True
        if t is ast.IfExp:
            return self.ev(n.body if self.ev(n.test, s) else n.orelse, s)
        if t is ast.Call:
            return self.apply(n, s)
        if t is ast.Subscript:
            v = self.ev(n.value, s)
            if not isinstance(v, (*MANY, range)):
                raise ValueError(f"Line {n.lineno}: this has no entries")
            return self.paid(v[self.ev(n.slice, s)])
        if t is ast.Slice:
            return slice(*(self.ev(x, s) if x else None for x in (n.lower, n.upper, n.step)))
        if t in (ast.Tuple, ast.List, ast.Set):
            return {ast.Tuple: tuple, ast.List: list, ast.Set: set}[t](self.ev(x, s) for x in n.elts)
        if t is ast.Dict:
            return {self.ev(k, s): self.ev(v, s) for k, v in zip(n.keys, n.values) if k is not None}
        if t is ast.Lambda:
            return self.define("lambda", n.args, n.body, s)
        if t in (ast.ListComp, ast.GeneratorExp, ast.SetComp, ast.DictComp):
            out = []
            self.comprehend(n, n.generators, [{}, *s], out)
            return dict(out) if t is ast.DictComp else set(out) if t is ast.SetComp else out
        if t is ast.JoinedStr:
            return self.paid("".join(x.value if isinstance(x, ast.Constant) else self.ev(x, s) for x in n.values))
        if t is ast.FormattedValue:
            if n.format_spec:
                raise ValueError("Use round(x, 3) instead of a format")
            return self.text(self.ev(n.value, s))
        raise ValueError(f"Line {getattr(n, 'lineno', '?')}: {t.__name__} is not read here. Python with import sahanu reads all of it")

    def comprehend(self, n, gens, s, out):
        if not gens:
            out.append((self.ev(n.key, s), self.ev(n.value, s)) if isinstance(n, ast.DictComp) else self.ev(n.elt, s))
            return
        g = gens[0]
        for v in self.each(self.ev(g.iter, s)):
            self.put(g.target, v, s)
            if all(self.ev(c, s) for c in g.ifs):
                self.comprehend(n, gens[1:], s, out)

    def apply(self, n, s):
        if any(isinstance(a, ast.Starred) for a in n.args) or any(k.arg is None for k in n.keywords):
            raise ValueError(f"Line {n.lineno}: pass the values one by one")
        a, k = [self.ev(x, s) for x in n.args], {x.arg: self.ev(x.value, s) for x in n.keywords}
        if isinstance(n.func, ast.Attribute):
            v = self.ev(n.func.value, s)
            if n.func.attr not in METHODS.get(type(v), ()):
                raise ValueError(f"Line {n.lineno}: .{n.func.attr} is not read here")
            self.tick(len(v) + sum(len(x) for x in a if isinstance(x, MANY)))
            return getattr(v, n.func.attr)(*a, **k)
        f = self.ev(n.func, s)
        if not callable(f):
            raise ValueError(f"Line {n.lineno}: this is not a function")
        return self.paid(f(*a, **k))


def run(program):
    """Run a program and return what it printed, and the value of its last line."""
    if not isinstance(program, str) or not program.strip():
        raise ValueError("Give a program as text")
    if len(program) > SOURCE:
        raise Reach(f"One call reads a program of up to {SOURCE:,} characters")
    r = _Run()
    try:
        tree = ast.parse(program)
        value = r.block(tree.body, [{}, r.world])
        out = {"value": r.plain(value), "printed": r.said, "steps": r.steps}
        if len(repr(out)) > 4 * OUTPUT:
            raise Reach("The answer is too long for one call. Return a part of it")
        return out
    except SyntaxError as e:
        raise ValueError(f"Line {e.lineno}: {e.msg}") from None
    except (RecursionError, MemoryError):
        raise Reach("The program is nested too deeply for one call") from None
    except _Leave as e:
        raise ValueError(f"{e.kind} stands outside its place") from None
    except ValueError:
        raise
    except (TypeError, ArithmeticError, LookupError, AttributeError) as e:
        raise ValueError(f"{type(e).__name__}: {e}") from None
