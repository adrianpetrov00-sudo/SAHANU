# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Exact checks of the Ladder and of the count."""
import unittest
from fractions import Fraction as F
import ladder as L


class LadderTest(unittest.TestCase):
    def test_exact_checks(self):
        out = L.selfcheck(addresses=2000, line_pairs=1000, seed=20261224)
        self.assertEqual((out["lost"], out["order_failures"], out["line_order_failures"]), (0, 0, 0))

    def test_what_comes_after_infinity(self):
        eight = L.parse("M1[0] U1[0] D3[0] N8[0]")
        for inside in (F(1, 10**6), F(1), F(10**6), F(10**1000)):
            self.assertTrue(eight < L.walk(eight, 1, inside) < L.jump(eight, "N"))
        nine, million = L.jump(eight, "N"), L.jump(eight, "N", 999_992)
        self.assertEqual((nine.N, million.N), (9, 1_000_000))
        self.assertLess(million, L.jump(eight, "D"))

    def test_every_level_obeys_the_same_rule(self):
        home = L.parse("M1[0] U1[0] D1[0] N1[0]")
        for level in L.LEVELS:
            self.assertLess(L.walk(home, 10**100, level=level), L.jump(home, level))

    def test_count(self):
        out = L.count_dimensions(1000)
        self.assertTrue(out["strictly_in_order"])
        self.assertEqual((out["dimensions_visited"], out["jumps"], out["stops"]), (1000, 999, 999 * 13 + 1))

    def test_recorded_count(self):
        import json
        from pathlib import Path
        saved = json.loads((Path(__file__).resolve().parent / "results/count-to-1000000D.json").read_text())
        now = L.count_dimensions(1_000_000)
        for key in ("stops", "jumps", "history_sha256", "model"):
            self.assertEqual(saved[key], now[key])

    def test_line_needs_a_fixed_step(self):
        with self.assertRaises(ValueError):
            L.to_line(L.parse("M1[0] U1[0] D1[1/3] N1[0]"), 1000)

    def test_bad_input(self):
        for bad in ("M0[0] U1[0] D1[0] N1[0]", "D3[0] N8[0]", "M1[-1] U1[0] D1[0] N1[0]"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                L.parse(bad)


if __name__ == "__main__":
    unittest.main()
