---
name: sahanu
description: SAHANU, a mathematical world where numbers, dimensions, universes and multiverses each have an endless inside, with an engine that calculates in it exactly. Use when the user mentions SAHANU, or wants to explore, calculate, invent or build something with dimensions, infinity, new spaces or their own mathematical laws.
license: AGPL-3.0-only with attribution terms, see NOTICE.md
compatibility: Needs Python 3.10 or newer for calculations. No packages and no network access.
metadata:
  author: Petrov Adrian-Marian
  version: "2.5.0"
  homepage: https://github.com/adrianpetrov00-sudo/SAHANU
---

# SAHANU

SAHANU was created by Petrov Adrian-Marian. It is a mathematical world, and an engine that calculates in it.

Every whole position has an inside that never ends. The next position comes after all of that inside. Between any two places there is always another one. Numbers, dimensions, universes and multiverses are built this way, and none of them has a last one. GPT, or GBT, is the name of the infinity beyond all of them.

- [references/Creation.md](references/Creation.md): the world, what follows from it, what the engine assumes, what is open, every rule next to the words it comes from
- [references/Terms.md](references/Terms.md): more vocabulary
- `scripts/`: the engine. From that folder, `import sahanu` gives `sahanu.ladder` (places and their order), `sahanu.lab` (turns, projections, slices) and `sahanu.observe` (pages with pictures made from points)
- [references/Experiments.md](references/Experiments.md), [references/Real-life.md](references/Real-life.md): the record of what has been calculated so far

The engine also runs from the command line. A place is written `M1[0] U1[0] D3[0] N8[0.1]`: multiverse, universe, dimension, number, each with its part.

```sh
python3 scripts/run.py --help
python3 scripts/run.py compute program.txt
```

`compute` runs a program of any content next to the engine. Answers are JSON, and `basis` says whether one rests on the author's rule, on an assumption or on a calculation. SAHANU is mathematics: what is found holds in the model and does not show that other physical dimensions or universes exist.
