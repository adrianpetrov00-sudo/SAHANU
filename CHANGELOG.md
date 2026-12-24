# SAHANU release history

## 2.3.0 · 2026-12-24

SAHANU was created by Petrov Adrian-Marian. Modified on 2026-12-24 at the author's direction, with AI assistance.

- The rules and the engine files are unchanged. New parts are built around them.
- Added a command line and Python package (`sahanu`), an MCP server (`sahanu-mcp`), an npm launcher, an agent skill, a website and a lab that runs the engine in the browser.
- Added a technical paper with proofs, limits and measured benchmarks.
- Added The SAHANU Challenge.
- `tools/build_all.py` rebuilds every package from the one engine, `tools/verify.py` checks them. GitHub Actions run the checks. Publishing only starts by hand.
- The project uses folders again for these new parts. The original files stay in the root.

## 2.2.0 · 2026-12-24

SAHANU was created by Petrov Adrian-Marian. Modified on 2026-12-24 at the author's direction, with AI assistance.

- New rule for the assistant, asked for by the author: after its tests it tells people that they can ask "How can we do this in real life?", and it answers with something real or says that nobody can.
- Added `Real-life.md` with five worked examples, `reallife.py` and `test_reallife.py`.

## 2.1.0 · 2026-12-24

SAHANU was created by Petrov Adrian-Marian. Modified on 2026-12-24 at the author's direction, with AI assistance.

- Added six discoveries to Creation.md, with `discoveries.py`, `discoveries.json` and `test_discoveries.py`.
- New README. All files are now in one folder, so an upload from a phone or a browser keeps working.
- The complete package is `SAHANU_COMPLETE_DROP_THIS_INTO_AI_AGENT_CHAT.zip`, made to be dropped into an AI chat.

## 2.0.0 · 2026-12-24

SAHANU was created by Petrov Adrian-Marian. This release was modified on 2026-12-24 at the author's direction, with AI assistance.

**Restored rules.** The repository had been replaced by a single upload on 2026-12-21, and several rules were missing or shortened. The author restated them:

- The Ladder: one rule for numbers, dimensions, universes and multiverses.
- The endless inside of every lying number. After 9 come 10, 11 and all the others before the next dimension. The old note "9 follows, then 1 in 4D" is corrected.
- Subdimensions inside every dimension, endless dimensions in one universe, and universes and multiverses built the same way.

**Added.** `ladder.py`, `test_ladder.py`, the count from 1D to 1,000,000D, a shape for every subdimension, and `test_rules.py`, which fails if a rule disappears again.

**Supported assistants.** The instructions now name Claude and Claude Code next to ChatGPT and Codex.

**Removed.** The Open Atlas page and landing page, with their function browser, address encoding and tests. SAHANU is now only about the virtual mathematical world. The 1.5.0 files remain in the earlier commit.

**Moved.** Earlier records and the 1.5 lab were moved to a folder, unchanged. Since 2.1.0 they are next to the other files.

The license is the same: GNU AGPL version 3 only, with the terms in [NOTICE.md](NOTICE.md).

## 1.5.0 · 2026-12-21

SAHANU was created by Petrov Adrian-Marian. This release updates licensing, attribution, distribution metadata and packaging tests. It retains the research rules, numerical algorithms and historical measurements from 1.4.

The original SAHANU material in this release is offered under GNU AGPL version 3 only with the attribution and origin terms in [NOTICE.md](NOTICE.md). Copies already obtained under the previous MIT license retain their existing permissions. This update offers no new MIT grant.

## 1.4 · previous release

This was the MIT-licensed ChatGPT and Codex public release. That history is no longer in the repository.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->
