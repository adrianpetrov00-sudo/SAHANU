# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Release checks for attribution, the official license and the generated imports."""
from hashlib import sha256
from html import unescape
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
import unittest
import observe

ROOT = Path(__file__).resolve().parent
CREDIT = "SAHANU was created by Petrov Adrian-Marian."
LICENSE_HASH = "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0"

class ReleaseTest(unittest.TestCase):
    def test_license(self):
        raw = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertEqual(sha256(raw.encode()).hexdigest(), LICENSE_HASH)
        self.assertIn('"AS IS" WITHOUT WARRANTY', raw)
        notice = (ROOT / "NOTICE.md").read_text(encoding="utf-8")
        for value in (CREDIT, "AGPL-3.0-only", "section 7(b)", "section 7(c)", "Do not misrepresent"):
            self.assertIn(value, notice)
        start = (ROOT / "SAHANU-START.txt").read_text(encoding="utf-8")
        for value in (raw.strip(), notice.strip()):
            self.assertIn(value, start)
        self.assertNotIn("MIT "+"License", start)
        with ZipFile(ROOT / "SAHANU-AI.zip") as bundle:
            for file in ("SAHANU-START.txt","LICENSE","NOTICE.md","ladder.py"):
                self.assertEqual(bundle.read(file), (ROOT / file).read_bytes())

    def test_headers(self):
        for pattern in ("*.py", "*.cjs", "*.js.txt", "*.html", "*.json.license"):
            for path in ROOT.glob(pattern):
                header = path.read_text(encoding="utf-8")[:520]
                for label in (CREDIT, "AGPL-3.0-only", "NOTICE.md"):
                    self.assertIn(label, header, path.name)

    def test_offline_copy(self):
        import runpy
        with TemporaryDirectory() as d:
            folder = Path(d)
            script = folder / "observe.py"
            script.write_bytes((ROOT / "observe.py").read_bytes())
            writer = runpy.run_path(str(script))["write_view"]
            output = writer(folder/"isolated.html", [dict(label="A",points=[[0,1]])], ["x","y"], "A", "x y")
            self.assertIn((ROOT/"LICENSE").read_text().strip(), unescape(output.read_text()))

    def test_html(self):
        with TemporaryDirectory() as d:
            view = Path(d) / "view.html"
            observe.write_view(view,[dict(label="A",points=[[0,1]])],["x","y"],"A","x y")
            for p in (view,):
                page = unescape(p.read_text(encoding="utf-8"))
                for name in ("NOTICE.md","LICENSE"):
                    self.assertIn((ROOT / name).read_text(encoding="utf-8").strip(),page)
                self.assertIn(CREDIT,page)
if __name__ == "__main__":
    unittest.main()
