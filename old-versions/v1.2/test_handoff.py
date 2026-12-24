"""Check packaging/consistency, not model compliance."""
from pathlib import Path
import tempfile
import sys
import zipfile
import unittest
import re
sys.path.insert(0,str(Path(__file__).resolve().parent))
import build
ROOT=build.root

class TestHandoff(unittest.TestCase):
    def test_build_reproducibility(self):
        with tempfile.TemporaryDirectory() as d:
            build.build(Path(d))
            for name in ("SAHANU-START.txt","GEM-INSTRUCTIONS.txt"):
                self.assertEqual((Path(d)/name).read_bytes(),(ROOT/name).read_bytes())
            with zipfile.ZipFile(Path(d)/"SAHANU-AI.zip") as expected, zipfile.ZipFile(ROOT/"SAHANU-AI.zip") as actual:
                self.assertEqual(expected.namelist(),actual.namelist())
                self.assertIsNone(actual.testzip())
                for name in actual.namelist():
                    self.assertEqual(expected.read(name),actual.read(name))

    def test_bootstrap_first(self):
        start=(ROOT/"SAHANU-START.txt").read_text()
        welcome=(ROOT/"Welcome.md").read_text().strip()
        self.assertTrue(start.startswith(welcome))
        self.assertNotIn("Petrov",welcome)
        self.assertIn("three NEW experiments", welcome)
        self.assertIn("Do not repeat previous experiments", welcome)
        self.assertIn("actual results", welcome)
        self.assertIn("secrets.randbits",welcome)
        self.assertIn("GPT/GBT",start)
        self.assertIn("Neant",start)
        self.assertIn("Heraka",start)
        self.assertIn((ROOT/"LICENSE").read_text().strip(),start)
        self.assertEqual((ROOT/"AGENTS.md").read_bytes(),(ROOT/"GEMINI.md").read_bytes())
        gem=(ROOT/"GEM-INSTRUCTIONS.txt").read_text()
        self.assertIn(welcome,gem)
        for doc in ("Creation.md","Terms.md"):
            for handoff in (gem,start):
                self.assertIn((ROOT/doc).read_text().strip(),handoff)
        for phrase in ("must materially affect", "ZIP listing", "data-derived view", "text with a legend", "initialization is incomplete", "three NEW experiments"):
            self.assertIn(phrase,gem)
        self.assertIn((ROOT/"observe.py").read_text().strip(),start)
        with zipfile.ZipFile(ROOT/"SAHANU-AI.zip") as z:
            for name in ("Creation.md","Terms.md","observe.py","lab.py","SAHANU-START.txt","GEM-INSTRUCTIONS.txt"):
                self.assertEqual(z.read(name),(ROOT/name).read_bytes())

    def test_readme_links(self):
        for file in ("README.md","README_RO.md"):
            for link in re.findall(r"\]\(([^)]+)\)",(ROOT/file).read_text()):
                if not "://" in link and not link.startswith("#"):
                    self.assertTrue((ROOT/link).exists(),(file,link))

if __name__=="__main__":
    unittest.main()
