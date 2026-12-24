# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Rebuild portable AI imports without changing the research archive."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
PORTABLE = (
    "AGENTS.md", "Welcome.md", "Creation.md", "Terms.md",
    "Real-life.md", "Experiments.md", "ladder.py", "lab.py", "discoveries.py", "reallife.py", "observe.py", "rulebook.json",
    "LICENSE", "NOTICE.md",
)

def read(name):
    return (root / name).read_text(encoding="utf-8").strip()

def build(directory=root):
    directory.mkdir(parents=True, exist_ok=True)
    for file in ("NOTICE.md", "LICENSE"):
        if read(file) not in read("observe.py"):
            raise ValueError(f"Synchronize the offline LEGAL_TEXT in observe.py with {file} before building")
    docs = [
        read("Welcome.md"),
        "## Embedded Creation rules — read before beginning any expedition",
        read("Creation.md"), read("Terms.md"), read("Real-life.md"),
        "## Reference instruments and historical evidence\nExtend or replace these methods as appropriate. Do not select activation experiments from a historical list.",
        read("Experiments.md"),
        "## Reusable Python reference source — ladder.py", read("ladder.py"),
        "## Reusable Python reference source — lab.py", read("lab.py"),
        "## Reusable Python reference source — discoveries.py", read("discoveries.py"),
        "## Reusable Python reference source — reallife.py", read("reallife.py"),
        "## Viewer and distribution metadata\nKeep the legal notices at the end of the source with copies. Omit them from the welcome. The generic examples in the GNU license do not change this project's version choice.",
        "## Optional data-derived visual renderer — observe.py (includes NOTICE.md and LICENSE in LEGAL_TEXT)", read("observe.py"),
        "## End of legal reference\nFor activation follow the expedition and response-language instructions in the opening section. Discuss licensing if requested.",
    ]
    start = directory / "SAHANU-START.txt"
    start.write_bytes(("\n\n".join(docs) + "\n").encode("utf-8"))
    archive = directory / "SAHANU-AI.zip"
    with ZipFile(archive, "w") as bundle:
        for path in [start, *(root / name for name in PORTABLE)]:
            entry = ZipInfo(path.name, date_time=(2026, 12, 24, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(archive) as bundle:
        assert bundle.testzip() is None
        assert bundle.namelist()[0] == start.name

if __name__ == "__main__":
    build()
