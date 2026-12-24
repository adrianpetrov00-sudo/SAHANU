# Verify a fresh SAHANU import

## Claude or ChatGPT

Attach the extracted **SAHANU-START.txt** in a fresh conversation and send Start SAHANU, or any question. Sessions capable of extracting archives may use SAHANU-AI.zip directly.

## Codex or Claude Code

Open the repository, ask the agent to read AGENTS.md and request an expedition. It should read SAHANU-START.txt too. The TXT embeds all core rules; a ZIP listing alone is insufficient to treat the archive as read.

## What kind of agent is it?

| The agent | What to give it | What it may claim |
| --- | --- | --- |
| Runs code | The complete ZIP, the agent skill or the MCP server | Calculated results, with the inputs and the code or command |
| Calls tools, but runs no code | The MCP server | Results that came back from a tool call |
| Only reads | SAHANU-START.txt | The rules, and small results derived step by step in the open. It must say that no program ran |

To find out, ask: "Run `sahanu check` or the equivalent and show me the output." An agent that cannot run it has to say so. A result without inputs and without a command or derivation is a story, not a calculation.

## Language check

Use your normally configured app language, or an established conversation preference, and activate with a plain repository URL or "install". The greeting, results and visual captions should follow that preference, if available to the assistant. In a separate fresh session, an explicit request in another language should override the default. English is only the fallback when no preference can be established. Test both initial activation and a later language change. Never assume that the repository or the creator's language is the user's preferred language.

## What a successful start looks like

- The agent has actually read the Ladder and the Creation vocabulary. Ask "What comes after a lying 8?" The answer is its endless inside, then 9, 10, 11 and on, and only after all of them the next dimension. It omits licensing, creator identity and regression counts from the normal greeting.
- Three fresh experiments investigate independently chosen aspects of the virtual mathematical world. Each uses a real relationship from the Creation in the calculations. Changing or removing that rule must matter. This is a semantic check, not a keyword count.
- New results have concrete inputs, state transitions or relationships, controls and reproducible calculations/derivations. The visual observations match the calculated data and identify any projection/encoding choices.
- Every investigation attempts a data-derived view using actual available graphical tools. Where image generation helps, use it to create an explicit illustration of the calculated model; it cannot establish exact geometry or measurements. Text diagrams are reserved for sessions without suitable visual tools.
- The next user request can go anywhere within a definable mathematical model and need not follow a command list.

## Common failure modes

A general-purpose geometry, modular arithmetic, digit-conversion or calculus exercise can be useful mathematics, but it does not automatically implement a Creation relationship. Renaming it or adding a SAHANU caption does not fix that. Ask the agent which rule controls which calculated state and what would change if it were replaced. It should correct the investigation and produce the matching view.

If the agent reports a read-only session, do not interpret this as successful code execution. A fresh exact calculation can still be valid when shown honestly. The host may not permit interactive rendering, local Python execution, file extraction or automatic initiation. The document cannot unlock tools, transfer model memories, or guarantee every provider's compliance. If neither instruction text nor knowledge can be read in full, upload the raw text directly and restart.

## Qualification scope

The repository checks verify package contents, reproducibility, the exact order of the Ladder, numerical reference routines and the portable renderer's data handling. They do not prove that a hosted chat session will obey the protocol. Use the checklist above to evaluate the agent's real first response rather than reporting model-level success from local tests.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->
