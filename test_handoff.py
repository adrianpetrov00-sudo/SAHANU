# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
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
            for name in ("SAHANU-START.txt",):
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
        for doc in ("Creation.md","Terms.md"):
            self.assertIn((ROOT/doc).read_text().strip(),start)
        for phrase in ("must materially affect", "ZIP listing", "data-derived view", "text with a legend", "initialization is incomplete", "three NEW experiments", "image generation", "last resort"):
            self.assertIn(phrase,start)
        self.assertIn((ROOT/"observe.py").read_text().strip(),start)
        with zipfile.ZipFile(ROOT/"SAHANU-AI.zip") as z:
            for name in ("Creation.md","Terms.md","observe.py","ladder.py","lab.py","SAHANU-START.txt"):
                self.assertEqual(z.read(name),(ROOT/name).read_bytes())

    def test_gpt_only_distribution(self):
        for name in ("GEMINI.md","GEM-INSTRUCTIONS.txt"):
            self.assertFalse((ROOT/name).exists())
        for name in ("Welcome.md","AGENTS.md","SAHANU-START.txt","README.md","README_RO.md","VERIFY-IMPORT.md"):
            txt=(ROOT/name).read_text().lower()
            self.assertNotRegex(txt,r"gemini\.md|gem-instructions")
        with zipfile.ZipFile(ROOT/"SAHANU-AI.zip") as z:
            self.assertNotIn("GEMINI.md",z.namelist())
            self.assertNotIn("GEM-INSTRUCTIONS.txt",z.namelist())

    def test_response_language_policy(self):
        start=(ROOT/"SAHANU-START.txt").read_text()
        policy=start.split("## Response language",1)[1].split("## Purpose",1)[0]
        self.assertIn("explicit language request",policy)
        self.assertIn("configured response language when it is available",policy)
        self.assertIn("conversation's substantive language",policy)
        self.assertIn("English as a neutral fallback",policy)
        self.assertIn("must not override an established language preference",policy)
        self.assertIn("visualization titles, captions, legends",policy)
        self.assertNotIn("**SAHANU initialized — your mathematical expedition begins.**",start)
        self.assertIn("configured response language of the app if exposed",(ROOT/"AGENTS.md").read_text())

    def test_readme_links(self):
        for file in ("README.md","README_RO.md"):
            for link in re.findall(r"\]\(([^)]+)\)",(ROOT/file).read_text()):
                if not "://" in link and not link.startswith("#"):
                    self.assertTrue((ROOT/link.split("#")[0]).exists(),(file,link))

if __name__=="__main__":
    unittest.main()
