# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
"""One command that rebuilds every package from the one engine in the root of the repository.

    python tools/build_all.py            build everything into dist/
    python tools/build_all.py --version 2.4.0   write a new version everywhere, then build
    python tools/build_all.py --check    fail if generated files in the repository are out of date
"""
from pathlib import Path
import argparse, hashlib, json, re, shutil, subprocess, sys, zipfile

ROOT, DIST = Path(__file__).resolve().parents[1], Path(__file__).resolve().parents[1] / "dist"
ENGINE = ["ladder.py", "lab.py", "discoveries.py", "reallife.py", "observe.py", "rulebook.json"]
DOCS = ["Creation.md", "Terms.md", "Real-life.md", "Experiments.md", "Welcome.md"]
IMPORT = "SAHANU_COMPLETE_DROP_THIS_INTO_AI_AGENT_CHAT.zip"
IN_IMPORT = """AGENTS.md README.md SAHANU-START.txt Welcome.md Creation.md Real-life.md CHANGELOG.md CITATION.cff CONTRIBUTING.md Experiments.md
LICENSE NOTICE.md README_RO.md SAHANU-AI.zip Terms.md VERIFY-IMPORT.md build.py count-to-1000000D.json discoveries.json discoveries.py film-tests.json
film-tests.json.license historical-sources.json historical-sources.json.license horn-air.c lab-1.5.py lab.py ladder-check.json ladder.py observe.py
reallife.py records.json records.json.license rulebook.json sahanu-digits.png sahanu-flowers.png test_discoveries.py test_handoff.py test_ladder.py test_license.py
test_observe.py test_reallife.py test_rules.py test_view_runtime.cjs""".split()
STAMP = (2026, 12, 24, 0, 0, 0)
VERSIONED = {                                  # file: pattern with the version as group 2
    "src/sahanu/__init__.py": r'(__version__ = ")([^"]+)(")',
    "packaging/mcp/pyproject.toml": r'(\nversion = "|sahanu\[mcp\]==)([^"]+)(")',
    "packaging/npm/package.json": r'("version": ")([^"]+)(")',
    "packaging/skill/SKILL.md": r'(\n  version: ")([^"]+)(")',
    "packaging/clawhub/sahanu/SKILL.md": r'(\nversion: )(\S+)(\n)',
    "server.json": r'("version": ")([^"]+)(")',
    "CITATION.cff": r'(\nversion: ")([^"]+)(")',
    ".zenodo.json": r'("version": ")([^"]+)(")',
}


def version():
    return re.search(VERSIONED["src/sahanu/__init__.py"], (ROOT / "src/sahanu/__init__.py").read_text("utf-8"))[2]


def set_version(new):
    if not re.fullmatch(r"\d+\.\d+\.\d+", new):
        raise SystemExit("Use a version such as 2.4.0")
    for name, pattern in VERSIONED.items():
        f = ROOT / name
        text, n = re.subn(pattern, lambda m: m[1] + new + m[3], f.read_text("utf-8"))
        assert n, f"No version found in {name}"
        f.write_text(text, "utf-8", newline="\n")


def rulebook():
    """Write rulebook.json into Creation.md as tables, so that the rules exist once."""
    book = json.loads((ROOT / "rulebook.json").read_text("utf-8"))
    out = []
    for g in book["groups"]:
        out += [f"### {g['title']}", "", g["intro"], "", "| Name | In the notes | A reading | In the engine |", "| --- | --- | --- | --- |"]
        mark = {"works": "One reading", "defined": "No", "partly": "In part open", "open": "Open"}
        for r in g["rules"]:
            also = f" ({', '.join(r['also'])})" if r["also"] else ""
            out.append(f"| **{r['name']}**{also} | {r['original']} | {r['meaning']} | {mark[r['status']]} |")
        out.append("")
    f = ROOT / "Creation.md"
    head, rest = f.read_text("utf-8").split("<!-- rulebook -->", 1)
    return head + "<!-- rulebook -->\n\n" + "\n".join(out) + "\n<!-- /rulebook -->" + rest.split("<!-- /rulebook -->", 1)[1]


def copy(names, target):
    target.mkdir(parents=True, exist_ok=True)
    for n in names:
        shutil.copyfile(ROOT / n, target / Path(n).name)


def skill(target):
    """The Agent Skill: instructions, references and the engine itself."""
    shutil.rmtree(target, ignore_errors=True)
    copy(["packaging/skill/SKILL.md", "LICENSE", "NOTICE.md"], target)
    copy(DOCS, target / "references")
    copy([f"src/sahanu/{n}" for n in ("__init__.py", "__main__.py", "cli.py", "core.py", "compute.py")], target / "scripts/sahanu")
    copy(ENGINE, target / "scripts/sahanu/engine")
    (target / "scripts/run.py").write_text(
        "# SPDX-License-Identifier: AGPL-3.0-only\n# SAHANU was created by Petrov Adrian-Marian.\n"
        "import sys\nsys.dont_write_bytecode = True\nfrom sahanu.cli import main\nraise SystemExit(main())\n", "utf-8", newline="\n")


def pack(folder, archive, prefix="", names=None):
    archive.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive, "w") as z:
        for f in [folder / n for n in names] if names else sorted(p for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
            e = zipfile.ZipInfo(prefix + f.relative_to(folder).as_posix(), STAMP)
            e.create_system, e.external_attr = 3, 0o100644 << 16
            z.writestr(e, f.read_bytes(), zipfile.ZIP_DEFLATED, 9)


def run(*cmd, cwd=ROOT):
    subprocess.run([str(c) for c in cmd], cwd=cwd, check=True)


def build():
    shutil.rmtree(DIST, ignore_errors=True)
    (ROOT / "Creation.md").write_text(rulebook(), "utf-8", newline="\n")
    run(sys.executable, "build.py")
    pack(ROOT, ROOT / IMPORT, names=IN_IMPORT)
    skill(ROOT / "skills/sahanu")
    env = dict(__import__("os").environ, SOURCE_DATE_EPOCH="1798099200")
    # the root holds a build.py of its own, so the builder is started from another folder
    for src in (ROOT, ROOT / "packaging/mcp"):
        subprocess.run([sys.executable, "-m", "build", "--outdir", str(DIST / "pypi"), str(src)], cwd=ROOT / "tools", check=True, env=env, stdout=subprocess.DEVNULL)
    v = version()
    wheel = DIST / f"pypi/sahanu-{v}-py3-none-any.whl"
    npm = ROOT / "packaging/npm"
    shutil.rmtree(npm / "wheel", ignore_errors=True)
    copy([wheel.relative_to(ROOT)], npm / "wheel")
    copy(["LICENSE", "NOTICE.md"], npm), copy(["LICENSE", "NOTICE.md"], ROOT / "packaging/mcp")
    (DIST / "npm").mkdir()
    run("npm", "pack", "--silent", "--pack-destination", DIST / "npm", cwd=npm)
    app = ROOT / "docs/app"
    if app.exists():
        for old in app.glob("*.whl"):
            old.unlink()
        shutil.copyfile(wheel, app / wheel.name)
        (app / "engine.json").write_text(json.dumps({"wheel": wheel.name, "version": v, "sha256": hashlib.sha256(wheel.read_bytes()).hexdigest()}), "utf-8")
        run(sys.executable, "tools/site.py")
        space = DIST / "huggingface"
        shutil.copytree(app, space)
        copy(["packaging/huggingface/README.md", "LICENSE", "NOTICE.md"], space)
    pack(ROOT / "skills/sahanu", DIST / "sahanu-skill.zip", "sahanu/")
    shutil.copytree(ROOT / "packaging/clawhub", DIST / "clawhub")
    copy([IMPORT, "SAHANU-START.txt", "SAHANU-AI.zip"], DIST / "ai-import")
    sums = sorted(p for p in DIST.rglob("*") if p.is_file())
    (DIST / "SHA256SUMS.txt").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(DIST).as_posix()}\n" for p in sums), "utf-8", newline="\n")
    print(f"SAHANU {v}: {len(sums)} files in dist/")


def check():
    """Compare what is committed with what the engine gives now."""
    temp = ROOT / "tools/.check"
    skill(temp)
    a = {p.relative_to(temp): p.read_bytes() for p in temp.rglob("*") if p.is_file()}
    b = {p.relative_to(ROOT / "skills/sahanu"): p.read_bytes() for p in (ROOT / "skills/sahanu").rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    shutil.rmtree(temp)
    problems = [str(k) for k in a.keys() | b.keys() if a.get(k) != b.get(k)]
    if (ROOT / "Creation.md").read_text("utf-8") != rulebook():
        problems.append("Creation.md does not match rulebook.json")
    v = version()
    for name, pattern in VERSIONED.items():
        problems += [f"{name} has version {m[2]}" for m in re.finditer(pattern, (ROOT / name).read_text("utf-8")) if m[2] != v]
    if problems:
        raise SystemExit("Out of date, run python tools/build_all.py:\n" + "\n".join(problems))
    print(f"All generated files match version {v}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--version")
    p.add_argument("--check", action="store_true")
    o = p.parse_args()
    if o.version:
        set_version(o.version)
    check() if o.check else build()
