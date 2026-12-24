# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
"""Checks the project. --engine needs only Python. --packages needs a finished build in dist/."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib, json, os, re, subprocess, sys, tempfile, venv, zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", "old-versions", "dist", "node_modules", "__pycache__", ".check"}
done = []


def files():
    return [p for p in ROOT.rglob("*") if p.is_file() and not SKIP & set(p.relative_to(ROOT).parts)]


def ok(text):
    done.append(text)
    print(f"ok  {text}", flush=True)


def run(*cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", **kw)
    if r.returncode:
        raise SystemExit(f"FAILED: {' '.join(map(str, cmd))}\n{r.stdout}\n{r.stderr}")
    return r.stdout + r.stderr


def engine():
    tests = sorted(p for p in ROOT.glob("test_*.py") if p.name != "test_mcp.py")
    for t in tests:
        run(sys.executable, t, cwd=ROOT)
    ok(f"{len(tests)} test files")
    run(sys.executable, "tools/build_all.py", "--check", cwd=ROOT)
    ok("versions and generated files agree")
    bad = [p for p in files() if p.suffix in {".py", ".js", ".cjs", ".css"} and p.name != "flowers.js" and "SPDX-License-Identifier: AGPL-3.0-only" not in p.read_text("utf-8")[:900]]
    assert not bad, f"No license header: {bad}"
    legal = [(ROOT / n).read_bytes().replace(b"\r\n", b"\n") for n in ("LICENSE", "NOTICE.md")]
    for d in (ROOT / "packaging/npm", ROOT / "packaging/mcp", ROOT / "skills/sahanu"):
        assert [(d / n).read_bytes().replace(b"\r\n", b"\n") for n in ("LICENSE", "NOTICE.md")] == legal, f"License text differs in {d}"
    ok("license headers and license texts")
    secret = re.compile(rb"ghp_[A-Za-z0-9]{36}|github_pat_\w{40,}|npm_[A-Za-z0-9]{36}|hf_[A-Za-z0-9]{30,}|pypi-[A-Za-z0-9_-]{60,}|sk-[A-Za-z0-9_-]{40,}|-----BEGIN [A-Z ]*PRIVATE KEY")
    assert not [p for p in files() if secret.search(p.read_bytes())], "A key or token is in the files"
    ok("no keys or tokens in the files")
    website()


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.h1, self.images = [], set(), 0, []

    def handle_starttag(self, tag, a):
        a = dict(a)
        self.links += [a[k] for k in ("href", "src", "srcset", "poster") if a.get(k)]
        self.ids |= {a["id"]} if "id" in a else set()
        self.h1 += tag == "h1"
        if tag == "img":
            assert a.get("alt") is not None, "An image has no alt text. Use an empty one if it is only decoration"


def website():
    docs, site = ROOT / "docs", "https://adrianpetrov00-sudo.github.io/SAHANU/"
    pages = {}
    for p in docs.rglob("*.html"):
        pages[p] = Page()
        text = p.read_text("utf-8")
        pages[p].feed(text)
        assert pages[p].h1 == 1 and '<meta name="description"' in text, p
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
            json.loads(block)
    for p, page in pages.items():
        for link in page.links:
            if link.startswith(site):
                target, base = link[len(site):], docs
            elif re.match(r"[a-z]+:", link):
                continue
            else:
                target, base = link, (docs if p.name == "404.html" else p.parent)
            path, _, mark = target.partition("#")
            f = (base / path).resolve() if path else p if not link.startswith(site) else docs
            f = f / "index.html" if f.is_dir() else f
            assert f.is_file(), f"{p.name} links to {link}, which does not exist"
            assert not mark or f.suffix != ".html" or "=" in mark or mark in pages[f].ids, f"{p.name} links to {link}, but the section is missing"
    for js in (docs / "js").glob("*.js"):
        for link in re.findall(r'"(img/[^"]+)"', js.read_text("utf-8")):
            assert (docs / link).is_file(), f"{js.name} loads {link}, which does not exist"
    for loc in ET.parse(docs / "sitemap.xml").getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
        f = docs / loc.text[len(site):]
        assert (f / "index.html" if f.is_dir() else f).is_file(), loc.text
    ok(f"website: {len(pages)} pages, all inner links work")


def packages():
    dist = ROOT / "dist"
    lines = (dist / "SHA256SUMS.txt").read_text("utf-8").splitlines()
    for line in lines:
        digest, name = line.split("  ", 1)
        assert hashlib.sha256((dist / name).read_bytes()).hexdigest() == digest, name
    ok(f"SHA-256 of {len(lines)} files")
    archives = [p for p in dist.rglob("*") if p.suffix in {".zip", ".whl"}]
    for a in archives:
        with zipfile.ZipFile(a) as z:
            assert z.testzip() is None and not [n for n in z.namelist() if n.startswith("/") or ".." in Path(n).parts], a
    ok(f"{len(archives)} archives are intact")
    run(sys.executable, "-m", "twine", "check", "--strict", *(dist / "pypi").iterdir())
    ok("PyPI metadata")
    wheel = next((dist / "pypi").glob("sahanu-*.whl"))
    with zipfile.ZipFile(wheel) as z, zipfile.ZipFile(dist / "sahanu-skill.zip") as s:
        for n in ("ladder.py", "lab.py", "discoveries.py", "reallife.py", "observe.py", "rulebook.json"):
            assert (ROOT / n).read_bytes() == z.read(f"sahanu/engine/{n}") == s.read(f"sahanu/scripts/sahanu/engine/{n}"), n
    assert wheel.read_bytes() == next((dist / "huggingface").glob("*.whl")).read_bytes()
    ok("one engine: root, wheel, skill and browser app are identical")
    with tempfile.TemporaryDirectory() as t:
        venv.create(t, with_pip=True)
        b = Path(t, "Scripts" if os.name == "nt" else "bin")
        run(b / "python", "-m", "pip", "install", "--quiet", "--find-links", dist / "pypi", next((dist / "pypi").glob("sahanu_mcp-*.whl")))
        run(b / "python", ROOT / "test_core.py", cwd=t)
        print("    " + run(b / "python", ROOT / "test_mcp.py", cwd=t, env={**os.environ, "SAHANU_MCP": str(b / "sahanu-mcp")}).strip().splitlines()[-1])
        ok("wheels work in a clean environment")
        run("npm", "init", "-y", cwd=t)
        run("npm", "install", "--silent", next((dist / "npm").glob("*.tgz")), cwd=t)
        assert "75" in run("npx", "sahanu", "lean", "4", cwd=t, env={**os.environ, "SAHANU_NO_UV": "1", "SAHANU_HOME": str(Path(t, "home"))})
        ok("npm launcher works in a clean folder")
    run("agentskills", "validate", ROOT / "skills/sahanu")
    assert '"M1[0] U1[0] D4[0] N1[0]"' in run(sys.executable, ROOT / "skills/sahanu/scripts/run.py", "jump", "M1[0] U1[0] D3[0] N8[0]")
    ok("agent skill is valid and calculates")
    s = json.loads((ROOT / "server.json").read_text("utf-8"))
    readme = (ROOT / "packaging/mcp/README.md").read_text("utf-8")
    assert f"mcp-name: {s['name']}" in readme and len(s["description"]) <= 100
    ok("MCP registry entry matches the package")


if __name__ == "__main__":
    want = sys.argv[1:] or ["--engine", "--packages"]
    if "--engine" in want:
        engine()
    if "--packages" in want:
        packages()
    print(f"\n{len(done)} checks passed")
