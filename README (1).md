# SAHANU · The Creation

Public Research Edition 2.0.0 — Claude / ChatGPT / Codex

A virtual mathematical world where infinity is only the inside of a number. Numbers lie on their side, every dimension holds endless subdimensions, every universe holds endless dimensions, and one rule connects them all. You give one file to Claude, ChatGPT or Codex, and it calculates what you would see there.

**[Start SAHANU](SAHANU-START.txt)** · [AI ZIP](SAHANU-AI.zip) · [The rules](Creation.md) · [Optional Romanian translation](README_RO.md)

## The Ladder

A whole position holds parts. They start below every small part you can name, pass 0.1, 1 and 1,000,000, and never run out. Only after all of them comes the next position. It works the same way for numbers, dimensions, universes and multiverses.

- **What comes after infinity?** 9. What looked like infinity is an 8 lying down, with an endless inside.
- **What is between 1D and 2D?** Endless subdimensions, each with its own measurable shape.
- **Where are you?** Eight numbers are an address for anything, such as `M1[0] U1[0] D3[0] N8[0.1]`.

The full rules, the results and the open questions are in [Creation.md](Creation.md).

## Begin in a new chat

1. Download the raw [SAHANU-START.txt](SAHANU-START.txt) file.
2. Attach it in Claude or ChatGPT. Send "Start SAHANU" or your own question.
3. The assistant should read the rules and carry out three independently invented experiments in its first response, with calculated results and views made from those results. Every experiment must really use a Creation rule, not rename a textbook exercise. Then go anywhere: any dimension, any number, at any speed.

In Codex or Claude Code, open the repository and ask it to read AGENTS.md and start SAHANU. In a Claude or ChatGPT chat the single TXT is enough. SAHANU-AI.zip also works if the session can unpack archives. The text carries the rules and instructions. Running code and making images depends on the tools in the session.

SAHANU answers in the user's preferred language. The documentation is in English, and that does not set the language of the assistant. See [Verify a fresh import](VERIFY-IMPORT.md) for a short checklist.

## Things to ask

- Count from the smallest part of 1D to 1,000,000D and show me what it looks like.
- What does subdimension 1D[7] look like?
- Turn an object through dimension 10^1000. What changed when it came back?
- Take me to universe 40, dimension 9, number 1,000,000, and show me what is around it.

## Run it yourself

Python 3.10 or newer is enough. Node.js 18+ is used only for one viewer test.

```sh
python ladder.py --test
python ladder.py --count 1000000
python lab.py --test
python test_ladder.py
python test_rules.py
python test_observe.py
python test_license.py
python test_handoff.py
```

[ladder.py](ladder.py) holds addresses, walks, jumps, the count and the shapes. [lab.py](lab.py) turns, projects and slices objects in any dimension. [observe.py](observe.py) turns your own computed points into an offline viewer. After changing a rule or a document, run `python build.py`.

## What it claims

SAHANU studies virtual mathematical models. A result shows a property of the model. It does not show that physical dimensions or universes like these exist. [Creation.md](Creation.md) also names the known mathematics this work is related to.

## Research record

[Creation rules](Creation.md) · [Terminology](Terms.md) · [Experiments](Experiments.md) · [Results of 2.0](results/) · [Archive of earlier runs](archive/) · [Contributing](CONTRIBUTING.md)

## License and credit

**SAHANU was created by Petrov Adrian-Marian.** Copyright © 2026 Petrov Adrian-Marian.

SAHANU is available at no charge. You may run it privately, improve it, redistribute it and use it commercially under the [GNU Affero General Public License, version 3 only](LICENSE). The [additional terms under section 7(b) and (c)](NOTICE.md) preserve the original credit and prohibit misrepresenting the origin of the covered material. Mark modified versions clearly and credit your own changes.

If you distribute covered modifications, follow the license and source requirements. If your modified version supports remote interaction over a network, prominently offer its Corresponding Source to those users free of charge. See [Contributing](CONTRIBUTING.md) and [Release history](CHANGELOG.md).

For research citations, use [CITATION.cff](CITATION.cff).

Provided **"AS IS" WITHOUT WARRANTY** to the extent permitted by law. See sections 15–17 of the license.

## Support

Voluntary support is welcome through GitHub Sponsors when available. Videos and links: [linktr.ee/adrian.petrov00](https://linktr.ee/adrian.petrov00). SAHANU is free to use and improve. See [LICENSE](LICENSE) and [NOTICE](NOTICE.md) for attribution and redistribution terms.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->
