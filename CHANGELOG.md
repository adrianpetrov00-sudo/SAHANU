# SAHANU release history

## 2.5.0 · 2026-12-24

SAHANU was created by Petrov Adrian-Marian. Modified on 2026-12-24 at the author's direction, with AI assistance.

Over time, explanations, examples and suggestions had turned into instructions for AI agents: three experiments at every start, each with pictures, each in a fixed form, with a fixed last sentence. The author never meant them as rules of SAHANU.

- The texts that agents read say what SAHANU is, and no longer how to begin, what to test or how to answer. The earlier instructions are in `old-versions/v2.4-agent-texts`.
- Creation.md keeps apart what the world is, what follows from it, what assistants assumed so that the engine could calculate, and what is open. Every rule stands next to the words of the notes.
- New: `compute`, on the command line and as an MCP tool, runs a program of any content next to the engine.
- The earlier experiments are all still there. They moved into the record (`record`, Experiments.md) and no longer stand between an agent and the world. The MCP server offers 19 tools instead of 28.
- A refused input now says that the function ends there, not SAHANU.
- `strangers` works in small dimensions too.
- No rule and no calculation of the engine was changed.

## 2.4.1 · 2026-12-24

SAHANU was created by Petrov Adrian-Marian. Modified on 2026-12-24 at the author's direction, with AI assistance.

- The number 3 × 10^64 is called hextilion, at the author's wish.

## 2.4.0 · 2026-12-24

SAHANU was created by Petrov Adrian-Marian. Modified on 2026-12-24 at the author's direction, with AI assistance.

**The rules are in front again.** The author's notes were still in the project, but as one dense block at the end, and the website and README showed only a few rules. That made SAHANU look small.

- `rulebook.json`: every rule with the author's words, a plain explanation, its status and the command that uses it. It fills Creation.md, the website, `sahanu rule` and the MCP server. `test_rules.py` fails if one is missing.
- No end: the engine reads 1 quadrillion, 7 quintilion, 1 zilion, 9 hextilions and 10^1000 in every address. A test jumps past each of them.
- New calls: `between` (there is always a dimension between two dimensions), `towards` (Marahu: look towards GPT, which nothing reaches), `arderea` (burn a number out of an equation), `rule`.
- `count` can start in any dimension. Orbits accept any subdimension, not only 0 to 100.
- Limits of a call are now described as limits of the computer, not of SAHANU.
- New design for the website, with an endless flight through the dimensions.
- `old-versions`: versions 1.1 to 1.4 and the first notes of 9 December.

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
