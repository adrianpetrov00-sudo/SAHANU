"""Rebuild self-contained AI imports, preserving the flat GitHub layout."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json

root = Path(__file__).resolve().parent
def read(name):
    return (root / name).read_text(encoding="utf-8").strip()

def build(directory=root):
    directory.mkdir(parents=True, exist_ok=True)
    docs = ["Welcome.md", "Creation.md", "Terms.md", "CURRENT_ATLAS.md", "Experiments.md"]
    parts = [read(name) for name in docs]
    parts.insert(1, "## Reference material below\nThese definitions and historical examples are for context only. Do not select activation experiments from them.")
    parts.extend(["## Reusable Python reference source — lab.py", read("lab.py"),
                  "## Distribution metadata (retain with copies; omit from normal welcome)",
                  read("LICENSE"), read("NOTICE.md")])
    start = directory / "SAHANU-START.txt"
    start.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    gem = directory / "GEM-INSTRUCTIONS.txt"
    protocol = read("Welcome.md")
    gem.write_text(protocol + "\n\nUse SAHANU-START.txt from Gem knowledge as the research reference.\n", encoding="utf-8")
    with ZipFile(directory / "SAHANU-AI.zip", "w", ZIP_DEFLATED, compresslevel=9) as z:
        z.write(start, start.name)
        z.write(gem, gem.name)
        for name in ["AGENTS.md", "GEMINI.md", "lab.py", "SAHANU-Open-Atlas.html", "LICENSE", "NOTICE.md"]:
            z.write(root / name, name)
    with ZipFile(directory / "SAHANU-AI.zip") as z:
        assert z.testzip() is None
        assert z.namelist()[0] == start.name

if __name__ == "__main__":
    build()
