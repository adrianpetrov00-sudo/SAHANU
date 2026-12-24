# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Repeat the discoveries and compare them with the record."""
from pathlib import Path
import json
import unittest
import discoveries as D


class DiscoveriesTest(unittest.TestCase):
    def test_against_record(self):
        saved = json.loads((Path(__file__).resolve().parent / "discoveries.json").read_text(encoding="utf-8"))
        now = D.run()
        for key in ("turns_between_closest_points", "upright_again", "upside_down", "angles_used", "repeats_after",
                    "our_subdimension_is_below_about", "subdimension_that_would_explain_43_arcsec"):
            self.assertEqual(saved[key], now[key])
        self.assertLess(now["left_after_a_clap"]["3D"], 1e-6)
        self.assertGreater(now["left_after_a_clap"]["2D"], 0.1)


if __name__ == "__main__":
    unittest.main()
