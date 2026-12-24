"""Build the portable imports. GEM-INSTRUCTIONS is independently usable."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent

def read(name):
    return (root / name).read_text(encoding="utf-8").strip()

def build(directory=root):
    directory.mkdir(parents=True, exist_ok=True)
    core = [read("Welcome.md"), "## Embedded Creation rules — read before beginning any expedition\nThe full core rule text follows. It is included directly here so a locked Gem can initialize even if attached ZIPs cannot be unpacked.", read("Creation.md"), read("Terms.md")]
    docs = core + ["## Reference instruments and historical evidence\nExtend or replace these methods as appropriate. Do not choose your activation experiments from a historical list.", read("CURRENT_ATLAS.md"), read("Experiments.md"), "## Reusable Python reference source — lab.py", read("lab.py"), "## Optional data-derived visual renderer — observe.py",read("observe.py"), "## Distribution metadata (retain with copies; omit from normal welcome)", read("LICENSE"), read("NOTICE.md")]
    start = directory / "SAHANU-START.txt"
    start.write_text("\n\n".join(docs) + "\n", encoding="utf-8")
    gem = directory / "GEM-INSTRUCTIONS.txt"
    gem.write_text("\n\n".join(core) + "\n\nIf SAHANU-START.txt is also readable, use its complete research context, optional source code and historical references. The embedded Creation rules are sufficient for fresh core-model expeditions even when ZIP extraction is unavailable. Do not claim to have read material beyond what was accessible.\n", encoding="utf-8")
    with ZipFile(directory / "SAHANU-AI.zip", "w", ZIP_DEFLATED, compresslevel=9) as z:
        z.write(start, start.name)
        z.write(gem, gem.name)
        for name in ["AGENTS.md", "GEMINI.md", "Creation.md", "Terms.md", "lab.py", "observe.py", "SAHANU-Open-Atlas.html", "LICENSE", "NOTICE.md"]:
            z.write(root / name, name)
    with ZipFile(directory / "SAHANU-AI.zip") as z:
        assert z.testzip() is None
        assert z.namelist()[0] == start.name

if __name__ == "__main__":
    build()
