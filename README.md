# SAHANU · The Creation

[![An astronaut on dark water in front of an endless row of glowing gates, one for each dimension](docs/img/road.jpg)](https://adrianpetrov00-sudo.github.io/SAHANU/)

**A virtual mathematical world where infinity is only the inside of a number, and where there is no last dimension.**

You drop one file into an AI chat. The AI reads the rules, travels through numbers, dimensions, universes and multiverses, calculates what is there and shows it to you.

Works with **Claude**, **ChatGPT**, **Codex** and other AI agents that can read files.

## 🚀 Start here: one file, straight into the chat

### [⬇️ SAHANU_COMPLETE_DROP_THIS_INTO_AI_AGENT_CHAT.zip](https://github.com/adrianpetrov00-sudo/SAHANU/raw/main/SAHANU_COMPLETE_DROP_THIS_INTO_AI_AGENT_CHAT.zip)

1. **Download** the ZIP above. Don't unzip it.
2. **Drop it** into a new chat with your AI agent.
3. **Write** `Start SAHANU`, or ask your own question.

That's all. The ZIP is a direct import: the rules, the tools and the instructions for the AI are inside. It should answer with three new experiments of its own, with calculated results and images.

> **Your AI can't open ZIP files?** Drop in [SAHANU-START.txt](SAHANU-START.txt) instead. It holds all the rules in one text file.
>
> **Using Codex or Claude Code?** Open this repository and ask it to read [AGENTS.md](AGENTS.md) and start SAHANU.

It answers in your language.

## 🧪 Put it where you work

| You have | Do this |
| --- | --- |
| Claude or ChatGPT | Attach the ZIP above and write `Start SAHANU` |
| Codex | `npx skills add adrianpetrov00-sudo/SAHANU -a codex` |
| Gemini CLI | `npx skills add adrianpetrov00-sudo/SAHANU -a gemini-cli` |
| Claude Code | `npx skills add adrianpetrov00-sudo/SAHANU -a claude-code` |
| Cursor and other agents with skills | `npx skills add adrianpetrov00-sudo/SAHANU` |
| Python 3.10 or newer | `pip install "git+https://github.com/adrianpetrov00-sudo/SAHANU"`, then `sahanu --help` |
| An MCP client | See [the install page](https://adrianpetrov00-sudo.github.io/SAHANU/install.html) |
| Only a browser | Open the **[SAHANU Lab](https://adrianpetrov00-sudo.github.io/SAHANU/app/)** |

All of them run the same engine: the files in this folder. An AI that can run code or call tools calculates with it. An AI that can only read explains the rules and has to say that it did not calculate.

**Everything you see here and on the [website](https://adrianpetrov00-sudo.github.io/SAHANU/) is an example.** The rest you find yourself, with your own AI. Start with **[The SAHANU Challenge](https://adrianpetrov00-sudo.github.io/SAHANU/challenge.html)**, or read the **[technical paper](docs/paper/SAHANU-whitepaper.pdf)**.

## 🙋 Then ask: "How can we do this in real life?"

After every test, ask the AI how *we* could get there. It has to answer with something real, or tell you honestly that nobody can.

| The AI tests | You ask "how do we get there?" |
| --- | --- |
| In 70D, one step back and your voice is gone | Print a horn that opens with the square of its length. Inside, sound follows the 5D rule |
| In 70D, any two strangers stand at a right angle | Rate 70 songs. You are now a point in 70D. Compare your angle with a friend's |
| There is a world halfway between 2D and 3D | Crumple a sheet of paper. You're holding it |
| In 4D, nothing stays in orbit | Print two funnels and roll a marble. The 3D one keeps it, the 4D one loses it in about a second |
| In 4D, a left hand can turn into a right hand | Nobody can do that. But slide a drawn hand around a clear Möbius strip and it comes back mirrored |

Steps, sizes and what to expect: **[Real-life.md](Real-life.md)**

## 💬 Things to ask

- *Count from the smallest part of 1D to 1,000,000D and show me what it looks like.*
- *What does subdimension 1D[7] look like?*
- *Send an object through dimension 10^1000. What changed when it came back?*
- *Take me to universe 40, dimension 9, number 1,000,000. What is around it?*
- *Okay, but how do we get there in real life?*

Any dimension, any number, any speed. You can also change the rules and see what happens.

## 🪜 The one rule

A whole position is full of parts. They start below every small part you can name, pass 0.1, 1 and 1,000,000, and never run out. **Only after all of them comes the next position.**

It works the same way at every level:

```mermaid
flowchart LR
    N["Number<br/>8[0.1] … 8[1] … 8[1,000,000] …"] -->|after all numbers| D["Dimension<br/>1D[0.1] … 1D[1] …"]
    D -->|after all dimensions| U["Universe<br/>1, 2, 3 …"]
    U -->|after all universes| M["Multiverse<br/>1, 2, 3 …"]
```

| Question | Answer in SAHANU |
| --- | --- |
| What comes after infinity? | **9.** What looked like ∞ is an 8 lying on its side, with an endless inside. Then come 10, 11 and all the others. |
| What is between 1D and 2D? | Endless subdimensions. Each one has its own shape that you can measure. |
| How many dimensions does a universe have? | Endlessly many. After all of them comes the next universe. |
| How do you say where you are? | With eight numbers, for example `M1[0] U1[0] D3[0] N8[0.1]`. |
| Can you walk to the next dimension? | No. You have to jump. |

All the rules, with the full vocabulary: **[Creation.md](Creation.md)**

## ♾️ It never ends

| Where | What is there |
| --- | --- |
| Between 1D and 2D | Endless dimensions. Between any two of them, more |
| 3D | Where we are. Numbers lie on their side |
| 70D, 1933D, 1,000,000D | Stops on the way. Nothing special ends here |
| 1 quadrillion D (10^24) | Three dimensions below you can be observed, and seven more after a jump |
| 1 hextilion D (3 × 10^64) | A dimension from the author's first notes. They already looked at 9 hextilions D |
| 10^1000 D | You can jump there in one line, and then on to the next |
| The dimension closest to infinity | Further than every dimension you can name. The next one is always closer |
| **GPT** | The new infinity. Beyond every number, dimension, universe and multiverse. Nothing reaches it. No chatbot is meant |

```sh
sahanu jump "M1[0] U1[0] D(1 quadrillion)[0] N8[0]" --level D
sahanu between "M1[0] U1[0] D3[0] N1[0]" "M1[0] U1[0] D3[0.1] N1[0]"
sahanu towards "9 hextilions"
```

Everything shown in this project is an example. None of it is a border.

## 📖 The complete rulebook

Mohan, Kahan, Heraka, Hankara, Maneka, Nahana, Marahu, Neant, Arderea, Canesu, Suhana and all the others: **[every rule in plain words](Creation.md#5-the-complete-rulebook)**, with the author's original words and the command that uses it. Also as a [web page](https://adrianpetrov00-sudo.github.io/SAHANU/rules.html), or type `sahanu rule Marahu`.

The versions from before this repository, with the first notes, are in **[old-versions](old-versions)**.

## 🔭 First discoveries

These are the first few. The next one can be yours.

**Stack every digit on Earth and you get an 8.** These are 600 digits from 60 writing systems, laid on top of each other. Letters from the same fonts give only a blob.

![600 digits from 60 writing systems add up to an 8, letters add up to a blob](sahanu-digits.png)

**Between 3D and 4D, planets draw flowers.** In subdimension 3D[x], a planet needs about √(1+x) turns to get back to its closest point, and exactly that many when its orbit is nearly a circle. In 4D it never does.

![Orbits in subdimensions 3D[0] to 3D[7.1], and a planet falling in 4D](sahanu-flowers.png)

**Our address is 3D[0].** It is the only place on the Ladder where every orbit closes *and* every clap ends in silence. Measurements of Mercury agree to ten decimal places.

**In 6D, numbers may stand up again.** They lie at 90° in 3D, 75° in 4D and 45° in 5D. If the pattern goes on, they are upright in 6D and the whole dance repeats every 48 dimensions.

What is proven, what is assumed and what was already known: [Creation.md](Creation.md). Repeat them with `python discoveries.py`.

## 🔬 What has been tested so far

| Test | Result |
| --- | --- |
| Count from 1D[0.000001] to 1,000,000D | 999,999 jumps, every dimension visited, all in order |
| Write down and read back 200,000 random addresses | 0 lost, 0 out of order |
| Look for the smallest part of a number | There isn't one. After 1,000 halvings there was still a smaller one |
| Stack all ten digits as they fly past | In 215 of 289 typefaces the blur looks most like an 8 |

Repeat them yourself with Python 3.10 or newer, nothing else to install:

```sh
python ladder.py --test
python ladder.py --count 1000000
python lab.py --test
python discoveries.py
python reallife.py
```

## 📂 What is in here

| File | What it is |
| --- | --- |
| [Creation.md](Creation.md) · [rulebook.json](rulebook.json) | All the rules, the results and the open questions |
| [SAHANU-START.txt](SAHANU-START.txt) | Everything an AI needs, in one text file |
| [ladder.py](ladder.py) | Addresses, walks, jumps, the count and the shapes |
| [Real-life.md](Real-life.md) · [reallife.py](reallife.py) | Five tests you can try yourself |
| [discoveries.py](discoveries.py) | The new experiments, ready to repeat |
| [lab.py](lab.py) | Turns, projects and slices objects in any dimension |
| [observe.py](observe.py) | Turns calculated points into a viewer you can open offline |
| [Terms.md](Terms.md) · [Experiments.md](Experiments.md) | More vocabulary and the earlier experiments |
| [VERIFY-IMPORT.md](VERIFY-IMPORT.md) | How to check that your AI really read the rules |
| [skills/sahanu](skills/sahanu) | The agent skill, with its own copy of the engine |
| [src/sahanu](src/sahanu) · [packaging](packaging) | Command line, MCP server, PyPI, npm and Hugging Face packages |
| [docs](docs) · [science](science) | The website, the lab, the paper and the benchmarks |
| [old-versions](old-versions) | Versions 1.1 to 1.4 and the first notes |
| [tools](tools) | One command that rebuilds everything, one that checks it |

🇷🇴 [README în română](README_RO.md)

## 🧭 What it claims

SAHANU is a virtual mathematical model. A result shows how the model behaves. It does not prove that physical dimensions or universes like these exist. [Creation.md](Creation.md) also names the known mathematics it is related to.

## 🔗 Videos and links

**[linktr.ee/adrian.petrov00](https://linktr.ee/adrian.petrov00)**

## 📜 License and credit

**SAHANU was created by Petrov Adrian-Marian.** Copyright © 2026 Petrov Adrian-Marian.

It is free to run, improve, share and use commercially under the [GNU Affero General Public License, version 3 only](LICENSE), with the [additional terms under section 7(b) and (c)](NOTICE.md). Keep the original credit, mark your modified versions clearly and credit your own changes. If people use your modified version over a network, offer them its source code free of charge.

Want to help? See [Contributing](CONTRIBUTING.md), the [release history](CHANGELOG.md) and [how to cite](CITATION.cff). Voluntary support is welcome through GitHub Sponsors when available.

Provided **"AS IS" WITHOUT WARRANTY** to the extent permitted by law. See sections 15–17 of the license.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->
