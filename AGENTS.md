# SAHANU

[Welcome.md](Welcome.md) says what SAHANU is and which file holds what. [Creation.md](Creation.md) is the world itself. SAHANU-START.txt has both, the notes and the source of the engine in one file.

## Working on this repository

- The engine exists once, in the files of this folder. `python tools/build_all.py` builds every package from it, `python tools/verify.py` checks them.
- `rulebook.json` fills the table in Creation.md. Its field `original` holds the words of the notes, `meaning` holds a reading.
- `test_rules.py` compares both with the notes, so that no rule gets lost.
- `skills/sahanu`, `SAHANU-START.txt` and the ZIP files are generated.
- The license is AGPL-3.0-only with the terms in NOTICE.md.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->
