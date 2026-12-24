# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""The numbers in Real-life.md must come out of reallife.py, and the question must stay in the instructions."""
from pathlib import Path
import unittest
import reallife as R

ROOT = Path(__file__).resolve().parent


class RealLifeTest(unittest.TestCase):
    def test_numbers(self):
        out = R.run()
        self.assertEqual(out["voice_from_1m_to_2m_dB"]["70D"], 207.7)
        self.assertEqual(out["horn_inside_width_mm"]["5D"], [8.0, 18.0, 32.0, 50.0, 72.0])
        self.assertEqual(out["paper_ball_growth_when_side_doubles"], {"flat": 2.0, "2D[1]": 1.74, "solid": 1.59})
        self.assertLess(out["marble_seconds"]["4D"]["longest"], 6)
        self.assertGreater(out["marble_seconds"]["3D"]["shortest"], 20)

    def test_people_are_told_they_can_ask(self):
        for name in ("Welcome.md", "SAHANU-START.txt", "README.md", "Real-life.md"):
            self.assertIn("How can we do this in real life?", (ROOT / name).read_text(encoding="utf-8"), name)
        start = (ROOT / "SAHANU-START.txt").read_text(encoding="utf-8")
        for phrase in ("At home", "In a lab", "In nature", "Only in the model", "never invent"):
            self.assertIn(phrase, start)


if __name__ == "__main__":
    unittest.main()
