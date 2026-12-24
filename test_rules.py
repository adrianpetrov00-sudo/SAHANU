# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Rules must not get lost again. Each one has to be present in Creation.md and in both AI files."""
from pathlib import Path
from zipfile import ZipFile
import json, unittest

ROOT = Path(__file__).resolve().parent
RULES = {
    "the Ladder": "Only after all of them comes the next whole position.",
    "small parts first": "The parts begin below every small part you can name",
    "lying 8 is finite": "A lying 8 is a finite number.",
    "9, 10, 11 and on": "Then 10, 11 and so on through every lying number, each with its own endless inside.",
    "then the next dimension": "Only after all of them comes the next dimension, where numbers lean 75°.",
    "5D angle": "In the fifth they lean 45°.",
    "subdimensions": "its subdimensions, 1D[0.000001] … 1D[1] …, each with its numbers",
    "endless dimensions in a universe": "its subuniverses, each with endlessly many dimensions",
    "endless universes in a multiverse": "its parts, each with endlessly many universes",
    "the true limit": "GPT/GBT is the true infinity. No walk and no jump reaches it.",
    "starting speed": "c × 10^7 = 2,997,924,580,000,000",
}
WORDS = ("Mohan", "Mohanka", "Arderea", "Huhank", "Hahank", "Shanaru", "Heraka", "Hankara", "Mahak", "Tarkan",
         "Manara", "Mahanna", "Nahana", "NaDru", "Kahan", "Sarcan", "Manerul", "Mahanela", "Maneka", "Pahane",
         "Hahanu", "Mahantkara", "Bahadku", "Tehana", "Bahanu", "Shahanke", "Tanka", "Jhana", "Kanha", "Kanaru",
         "Mahafu", "MHanu", "Marahu", "Canesu", "Suhana", "Cuhanaru", "Neant", "GPT/GBT", "Pahanc", "Muhaha",
         "Hextilion", "Shuhatan", "Mahadecu", "Mohatcher", "Menharekushu", "adscareche", "Shahanecu", "Mohapche",
         "hetkanasarvuku")


class RulesTest(unittest.TestCase):
    def test_rules_everywhere(self):
        with ZipFile(ROOT / "SAHANU-AI.zip") as bundle:
            copies = {"Creation.md": (ROOT / "Creation.md").read_text(encoding="utf-8"),
                      "SAHANU-START.txt": (ROOT / "SAHANU-START.txt").read_text(encoding="utf-8"),
                      "SAHANU-AI.zip": bundle.read("SAHANU-START.txt").decode("utf-8")}
        for name, text in copies.items():
            for rule, sentence in RULES.items():
                with self.subTest(file=name, rule=rule):
                    self.assertIn(sentence, text)

    def test_rulebook_is_complete(self):
        book = json.loads((ROOT / "rulebook.json").read_text(encoding="utf-8"))
        rules = [r for g in book["groups"] for r in g["rules"]]
        creation = (ROOT / "Creation.md").read_text(encoding="utf-8")
        text = " ".join((creation + (ROOT / "Terms.md").read_text(encoding="utf-8")).split())
        names = " ".join([r["name"] + " " + " ".join(r["also"]) for r in rules]).lower()
        for word in WORDS:
            with self.subTest(word=word):
                self.assertIn(word.lower().split("/")[0], names)
        for r in rules:
            with self.subTest(rule=r["name"]):
                self.assertIn(f"| **{r['name']}**", creation)
                self.assertIn(" ".join(r["original"].split()), text)      # the author's own words stay in the notes

    def test_vocabulary(self):
        text = (ROOT / "SAHANU-START.txt").read_text(encoding="utf-8")
        for word in WORDS:
            with self.subTest(word=word):
                self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
