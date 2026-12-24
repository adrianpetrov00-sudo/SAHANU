# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
import io, json, sys, unittest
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

    def test_bad_input_is_refused(self):
        bad = [lambda: core.describe("8"), lambda: core.describe("M1[1/0] U1[0] D3[0] N8[0]"), lambda: core.describe("M1[0]" * 5000),
               lambda: core.walk(A, -1), lambda: core.walk(A, 1, "1e999999"), lambda: core.walk(A, 1, "0"), lambda: core.walk(A, 1, "1/0"),
               lambda: core.walk(A, 1, "1", "X"), lambda: core.jump(A, "X"), lambda: core.jump(A, "D", 0), lambda: core.jump(A, "D", True),
               lambda: core.count(10**7), lambda: core.shape("1", 12), lambda: core.shape("-1"), lambda: core.turn({}, 1, 2, 3),
               lambda: core.turn({"a": 1}, 1, 2, 3), lambda: core.turn({"1": 1}, 1, 1, 3), lambda: core.turn({"1": float("nan")}, 1, 2, 3),
               lambda: core.orbit(float("inf")), lambda: core.clap(99), lambda: core.marble(1), lambda: core.lean(2), lambda: core.nested_box([1.5]),
               lambda: core.strangers(2000, 20000), lambda: core.rules("../../etc/passwd"), lambda: core.compare([A]), lambda: core.add({"x": 1}, {})]
        for f in bad:
            with self.assertRaises(ValueError):
                f()

    def test_command_line(self):
        for args in (["describe", A], ["walk", A, "5"], ["jump", A], ["add", '{"steps":1}', '{"numbers":8}'], ["window", "10"], ["count", "100"],
                     ["shape", "1/3", "--depth", "4"], ["turn", '{"1":0,"2":1}', "2", "70", "90"], ["slice-ball", "1"], ["middle-ball", "10"],
                     ["nested-box", "9", "-2"], ["lean", "4"], ["orbit", "3"], ["orbit-path", "3"], ["clap", "3"], ["voice", "70"], ["horn", "5"],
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
