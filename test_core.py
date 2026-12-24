# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
import io, json, shlex, sys, unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

try:
    import sahanu
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
    import sahanu
from sahanu import cli, core

A = "M1[0] U1[0] D3[0] N8[0]"


class CoreTest(unittest.TestCase):
    def test_rule_holds_through_every_door(self):
        r = core.walk(A, 10**1000)["result"]
        self.assertFalse(r["reached_next_position"])
        self.assertEqual(core.jump(A, "N")["result"]["to"], "M1[0] U1[0] D3[0] N9[0]")
        self.assertEqual(core.jump(A, "D")["result"]["to"], "M1[0] U1[0] D4[0] N1[0]")
        self.assertEqual(core.add({"steps": 1}, {"numbers": 8})["result"]["first_then_second"], {"numbers": 8})
        self.assertTrue(core.add({"steps": 1}, {"numbers": 8})["result"]["order_matters"])

    def test_results(self):
        self.assertAlmostEqual(core.orbit(3)["result"]["turns_flown"], 2, 3)
        s = core.shape("1", 7, False)["result"]
        self.assertAlmostEqual(s["defined_dimension"], s["measured_dimension"], delta=.08)
        self.assertTrue(core.middle_ball(10)["result"]["sticks_out"])
        self.assertEqual(core.lean(6)["basis"], core.WORKING)
        self.assertEqual(core.lean(5)["basis"], core.RULE)
        self.assertEqual(core.strangers(70, 100, 5), core.strangers(70, 100, 5))
        self.assertEqual(core.count(1000)["result"]["jumps"], 999)

    def test_there_is_no_end(self):
        for d in ("70", "1,000,000", "1 quadrillion", "7 quintilioane", "1 zilion", "9 hextilions", "10^1000", "10^3998"):
            here = f"M1[0] U1[0] D({d})[0] N8[0]"
            n = core.describe(here)["result"]["levels"]["D"]["position"]
            self.assertEqual(n, core.ladder.number(d))
            r = core.jump(here, "D")["result"]
            self.assertTrue(r["in_order"])                       # there is always a next dimension
            t = core.towards(d)["result"]
            self.assertTrue(t["next_is_closer"] and not t["reached_GPT"])
            m = core.between(here, r["to"])["result"]             # and always a place in between
            self.assertTrue(m["in_order"])
            self.assertTrue(core.between(here, m["between"])["result"]["in_order"])
        self.assertEqual(core.count("10^24", start="999999999999999999999000")["result"]["jumps"], 1000)
        self.assertEqual(core.ladder.short(3 * 10**64 + 1), "3 × 10^64 + 1")
        self.assertEqual(core.ladder.short(10**24 - 3), "10^24 - 3")

    def test_after_nine_comes_ten(self):
        a = A
        for n in range(9, 40):
            a = core.jump(a, "N")["result"]["to"]
            self.assertIn(f"D3[0] N{n}[0]", a)                     # 9, 10, 11 ... in the same dimension
        self.assertIn("D3[0]", core.jump(a, "N", 10**1000)["result"]["to"])

    def test_burning_is_not_zero(self):
        r = core.arderea([8, 3, 2], "times", 2)["result"]
        self.assertEqual([r[k]["value"] for k in ("before", "burned", "with_zero_instead")], [48, 16, 0])

    def test_compute_carries_other_laws(self):
        # a space the author never described: its dimension depends on the place, and so does its pull
        r = core.compute("""
def dim(r): return 2 + r
def pull(r): return r ** (1 - dim(r))
here, wall = place("M1[0] U1[0] D3[0] N8[0]"), place("M1[0] U1[0] D4[0] N1[0]")
path = [here]
for k in range(20): path.append(between(path[-1], wall))
[all(a < b < wall for a, b in zip(path, path[1:])), round(pull(2), 4), fraction("1/3") * 3, 10**24 + 1 > 10**24, jump(here, "D") == wall]
""")["result"]
        self.assertEqual(r["value"], [True, 0.125, "1", True, True])
        with self.assertRaises(ValueError):
            core.compute("x = 1\nassert x == 2")

    def test_compute_stays_inside(self):
        for p in ("import os", "open('x')", "().__class__", "'a'.__class__.__mro__", "2 ** 10 ** 9", "1 << 10 ** 9", "'a' * 10 ** 10", "x = [1]\nwhile True: x = x + x", "x = 3\nwhile True: x = x * x",
                  "list(range(10 ** 12))", "f = lambda n: f(n + 1)\nf(0)", "round(5, -10 ** 9)", "'%999999999d' % 1", "f'{1:999999999}'", "factorial(10 ** 8)", "while True: pass", "(" * 3000, "", "class A: pass", "x = []\nx.append(x)\nx"):
            with self.subTest(program=p[:40]), self.assertRaises(ValueError):
                core.compute(p)

    def test_record_keeps_every_earlier_calculation(self):
        names = set(core.record()["result"]["entries"])
        self.assertEqual(names, {"orbit", "orbit_path", "clap", "voice", "horn", "strangers", "marble", "way_back", "slice_ball", "middle_ball", "discover"})
        self.assertEqual(core.record("orbit", {"part": 3}), core.orbit(3))
        self.assertEqual(core.strangers(2, 200, 1)["result"]["mean"], core.strangers(2, 200, 1)["result"]["mean"])

    def test_rulebook(self):
        book = core.rulebook()
        for g in book["groups"]:
            for r in g["rules"]:
                self.assertIn(r["status"], book["status"])
                self.assertEqual(core.rule(r["name"])["result"]["rules"][0]["name"], r["name"])
                if r["status"] == "works":                         # a rule that works needs a command that runs
                    args = shlex.split(r["how"])[1:]
                    with redirect_stdout(io.StringIO()):
                        self.assertEqual(cli.main(args), 0, r["how"])

    def test_bad_input_is_refused(self):
        bad = [lambda: core.describe("8"), lambda: core.describe("M1[1/0] U1[0] D3[0] N8[0]"), lambda: core.describe("M1[0]" * 5000),
               lambda: core.walk(A, -1), lambda: core.walk(A, 1, "1e999999"), lambda: core.walk(A, 1, "0"), lambda: core.walk(A, 1, "1/0"),
               lambda: core.walk(A, 1, "1", "X"), lambda: core.jump(A, "X"), lambda: core.jump(A, "D", 0), lambda: core.jump(A, "D", True),
               lambda: core.count(10**7), lambda: core.count(5, start=5), lambda: core.towards("pinilion"), lambda: core.towards("10^9999"), lambda: core.between(A, A),
               lambda: core.arderea([1]), lambda: core.arderea([1, 2], "minus"), lambda: core.rule("no such rule"), lambda: core.rule(""), lambda: core.shape("1", 12), lambda: core.shape("-1"), lambda: core.turn({}, 1, 2, 3),
               lambda: core.turn({"a": 1}, 1, 2, 3), lambda: core.turn({"1": 1}, 1, 1, 3), lambda: core.turn({"1": float("nan")}, 1, 2, 3),
               lambda: core.orbit(float("inf")), lambda: core.clap(99), lambda: core.marble(1), lambda: core.lean(2), lambda: core.nested_box([1.5]),
               lambda: core.strangers(2000, 20000), lambda: core.rules("../../etc/passwd"), lambda: core.compare([A]), lambda: core.add({"x": 1}, {})]
        for f in bad:
            with self.assertRaises(ValueError):
                f()

    def test_command_line(self):
        for args in (["describe", A], ["walk", A, "5"], ["jump", A], ["add", '{"steps":1}', '{"numbers":8}'], ["window", "10"], ["count", "100"], ["between", A, "M1[0] U1[0] D4[0] N1[0]"], ["towards", "1 hextilion"], ["arderea", "8", "3"], ["rule"], ["rule", "Marahu"],
                     ["shape", "1/3", "--depth", "4"], ["turn", '{"1":0,"2":1}', "2", "70", "90"], ["slice-ball", "1"], ["middle-ball", "10"],
                     ["nested-box", "9", "-2"], ["lean", "4"], ["record"], ["record", "orbit", '{"part":3}'], ["orbit", "3"], ["orbit-path", "3"], ["clap", "3"], ["voice", "70"], ["horn", "5"],
                     ["strangers", "--pairs", "50"], ["marble", "4"], ["way-back", "--walks", "5"], ["check", "--addresses", "50"], ["compare", A, A]):
            out = io.StringIO()
            with redirect_stdout(out):
                self.assertEqual(cli.main(args), 0, args)
            r = json.loads(out.getvalue())
            self.assertEqual(r["engine_version"], sahanu.__version__)
        with redirect_stderr(io.StringIO()):
            self.assertEqual(cli.main(["lean", "1"]), 2)

    def test_documents_are_present(self):
        for k in core.DOCS:
            self.assertGreater(len(core.rules(k)["result"]["text"]), 500)
        self.assertIn("LICENSE", " ".join(core.DOCS.values()))


if __name__ == "__main__":
    unittest.main()
