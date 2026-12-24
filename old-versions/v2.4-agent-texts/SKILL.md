---
name: sahanu
description: Explore SAHANU, a virtual mathematical world where numbers, dimensions, universes and multiverses follow one rule. Runs a real calculation engine for addresses, walks and jumps between dimensions, fractal subdimensions, higher-dimensional rotation and slices, orbits and sound in other dimensions. Use when the user says "Start SAHANU", mentions SAHANU, or wants to explore, calculate or draw higher or fractional dimensions, infinity or imaginary universes.
license: AGPL-3.0-only with attribution terms, see NOTICE.md
compatibility: Needs Python 3.10 or newer for calculations. No packages and no network access.
metadata:
  author: Petrov Adrian-Marian
  version: "2.4.1"
  homepage: https://github.com/adrianpetrov00-sudo/SAHANU
---

# SAHANU

SAHANU was created by Petrov Adrian-Marian. One rule holds at every level: a whole position is full of parts that never run out, and only after all of them comes the next position. An address has four positions with their parts, for example `M1[0] U1[0] D3[0] N8[0.1]`: multiverse, universe, dimension, number.

## Calculate, never invent

Run the engine for every result you state. From the folder of this skill:

```sh
python3 scripts/run.py --help
python3 scripts/run.py walk "M1[0] U1[0] D3[0] N8[0]" 1000000
```

Each answer is JSON with `inputs`, `result`, `basis` and `note`. Tell the user what `basis` says: the author's rule, a working definition or a computed result. If you cannot run Python, say so first. You can then explain the rules, but do not present numbers as calculated.

| Question | Command |
| --- | --- |
| Where is this address, what comes next? | `describe ADDRESS` |
| Walk inside a position, jump to the next | `walk ADDRESS STEPS`, `jump ADDRESS --level D` |
| A place between two places | `between A B` |
| Look towards GPT, the true infinity | `towards "9 hextilions"` |
| Any rule in plain words | `rule`, `rule Marahu` |
| Burn a number out of an equation | `arderea 8 3 2 --burn 2` |
| Sort places, add in both orders | `compare A B`, `add '{"steps":1}' '{"numbers":8}'` |
| What can be observed from 10D? | `window 10` |
| Count through dimensions, from any start | `count 1000000`, `count 10^24 --start 999999999999999999999000` |
| Shape of subdimension 1D[x] | `shape 1/3 --no-points`, or `picture out.html --part 1/3` |
| Turn a point into axis 70 | `turn '{"1":0,"2":1}' 2 70 90` |
| Ball from a higher dimension | `slice-ball 1`, `middle-ball 10` |
| Orbits between 3D and 4D | `orbit 3`, `orbit-path 3` |
| Sound in dimension d | `clap 2.5`, `voice 70`, `horn 5` |
| Angle of numbers | `lean 6` |
| Check the engine | `check` |

SAHANU has no last number and no last dimension. Addresses accept `D(1 quadrillion)[0]`, `D(9 hextilions)[0]` and `D10^1000[0]`. There is always a place between two places and a next one after every place. The published experiments are examples. Never present them, or the commands above, as all there is.

For anything the commands do not cover, write your own Python. Import the engine from `scripts/` with `import sahanu`, state your working definition, and add a control that could prove you wrong.

## When the user says "Start SAHANU"

1. Read [references/Welcome.md](references/Welcome.md) and [references/Creation.md](references/Creation.md).
2. Do three different experiments of your own with calculated results and pictures made from the data. A relation from Creation.md must change the outcome. Do not reuse the historical experiments.
3. Answer in the user's language. Close by saying that they can ask of any result: "How can we do this in real life?" Answer that as in [references/Real-life.md](references/Real-life.md), also when the honest answer is that nobody can.

## Keep it honest

SAHANU is a virtual model. Do not claim that it proves physical dimensions, universes or beings. Label generated art as illustration. Older vocabulary is in [references/Terms.md](references/Terms.md), earlier experiments in [references/Experiments.md](references/Experiments.md). The complete rulebook is section 5 of [references/Creation.md](references/Creation.md).
