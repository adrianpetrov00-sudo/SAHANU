# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Renderer checks using synthetic data, not expedition demonstrations."""
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
import json, random, shutil, subprocess
import observe

class TestObserver(unittest.TestCase):
    def setUp(self):
        r=random.Random(93815)
        self.frames=[dict(label=str(j), points=[[r.uniform(-8,8),r.uniform(-8,8),r.uniform(-8,8)] for _ in range(32)], edges=[[i,i+1] for i in range(31)],values=list(range(32))) for j in range(4)]
    def test_roundtrip(self):
        with TemporaryDirectory() as d:
            p=observe.write_view(Path(d)/"view.html",self.frames,["x","y","z"],"Measurements","source XYZ")
            html=p.read_text()
            data=json.loads(html.split("const d=",1)[1].split(", $=s=>",1)[0])
            self.assertEqual(data["frames"],self.frames)
            self.assertEqual(data["value_range"],[0,31])
            self.assertEqual(data["lo"],[min(p[i] for f in self.frames for p in f["points"]) for i in range(3)])
            self.assertIn('value="3d"',html)
    def test_bad_coordinates(self):
        for bad in (float("nan"),float("inf"),2**100,"2"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                observe.prepare([dict(label="bad",points=[[bad,1]])],["x","y"],"x","y")
    def test_invalid_edges(self):
        with self.assertRaises(ValueError):
            observe.prepare([dict(label="bad",points=[[1,2]],edges=[[0,1]])],["x","y"],"x","y")
    def test_missing_values(self):
        with self.assertRaises(ValueError):
            observe.prepare([dict(label="bad",points=[[1,2]],values=[])],["x","y"],"x","y")
    @unittest.skipUnless(shutil.which("node"), "Node unavailable")
    def test_javascript_view_runtime(self):
        with TemporaryDirectory() as d:
            p=observe.write_view(Path(d)/"view.html",[
                dict(label="fixture A",points=[[1,2,3],[-1,-2,-3]],edges=[[0,1]]),
                dict(label="fixture B",points=[[3,1,1],[0,2,2]],edges=[[0,1]])],
                ["x","y","z"],"Fixture","Synthetic renderer test only")
            subprocess.run(["node",str(Path(__file__).with_name("test_view_runtime.cjs")),str(p)],check=True)
    def test_no_script_injection(self):
        with TemporaryDirectory() as d:
            p=observe.write_view(Path(d)/"view.html",self.frames,["x","y","z"],"</script><script>alert(1)</script>","source XYZ")
            self.assertNotIn("</script><script>alert",p.read_text())

if __name__=="__main__":
    unittest.main()
