# SAHANU · The Creation

Public Research Edition 1.2

Explore a virtual mathematical world through AI-guided experiments. Follow numbers across dimensions, compare alternate mathematical universes, investigate transitions between their rules, and invent your own models. Ask in ordinary language and let the agent design and carry out the investigation.

**[Start SAHANU](SAHANU-START.txt)** · [AI ZIP](SAHANU-AI.zip) · [Open Atlas](SAHANU-Open-Atlas.html) · [Română](README_RO.md)

## Begin in a new chat

1. Download the raw [SAHANU-START.txt](SAHANU-START.txt) file.
2. Attach it in ChatGPT, Gemini, Claude or another assistant that reads documents. Send "Start SAHANU" or your own question.
3. The assistant should initialize the research context and carry out three independently invented experiments in its first response, with actual calculated results and views derived from those results. Every activation experiment must materially use a Creation relationship, not merely rename a textbook exercise. Each new start is an opportunity to discover something different. Continue by asking anything you wish.

For a Gemini Gem, paste [GEM-INSTRUCTIONS.txt](GEM-INSTRUCTIONS.txt) into its Instructions, add the raw SAHANU-START.txt as its knowledge file, and start a conversation. Do not upload only an archive as Gem knowledge. The Gem instructions embed the complete core Creation rules, so an expedition can begin even if the knowledge attachment is unreadable. The standalone START text includes more context, historical results and reference source. No need to upload every document separately. For clients that can read archives, use SAHANU-AI.zip. File access, calculation tools and automatic execution depend on the host. A file cannot start a turn by itself or guarantee that every assistant will follow its instructions.

See [Verify a fresh import](VERIFY-IMPORT.md) for a short acceptance checklist and troubleshooting.

## What can you explore?

The Creation includes a vocabulary for nested boxes and universes, dimensional number representations, jumps, transitions, mathematical speeds, interdimensions and the conceptual limit GPT/GBT. These ideas provide the starting point for open-ended mathematical modeling. The agent can design experiments outside every existing script and visualizer. It can derive relationships, test a new model, compare different rules, generate a view from calculated data, and investigate unexpected results. Huge finite indices may be handled symbolically. The available numerical precision and time determine the size of concrete simulations.

The offline Atlas is a separate instrument for exploring mathematical functions in 2D and 3D. Download the repository ZIP, extract it, and open SAHANU-Open-Atlas.html in a browser. Enter the mirror, move across the atlas or wander, zoom, inspect values and export observations. It runs locally. No account or API key is required.

The project studies virtual mathematical models. A computed result can demonstrate a property of a model; physical claims require independent evidence.

## Observing results

Every activation experiment should include a calculated view. The optional [observe.py](observe.py) helper turns arbitrary numerical points, connected structures and scalar data into an offline HTML viewer with a state slider, fixed scale across states, 2D views, a rotatable orthographic 3D camera (when 3D coordinates exist), and raw JSON export. The agent chooses the data, projection and encoding; the helper contains no predefined expedition. Agents without execution or rendering tools may instead derive small exact experiments and show honest visual diagrams with the relevant coordinates. A text-only host cannot be forced to render interactive graphics.

## Developer verification

Python 3.10+ and Node.js 18+ are sufficient for the numerical checks:
```sh
python lab.py --test
node atlas_math.cjs
python build.py
python test_handoff.py
python test_observe.py
```
For a historical baseline dataset, run `python lab.py --out my-first-run` with a fresh output directory. With Playwright and Chromium installed, run `python atlas_browser.py`. These regression checks are separate from the new user-facing experiments.

## Research record

[Creation rules](Creation.md) · [Terminology](Terms.md) · [Historical experiments](Experiments.md) · [Atlas implementation](CURRENT_ATLAS.md) · [Contributing](CONTRIBUTING.md)

The historical sources and results are preserved for verification and inspiration. They do not define a fixed itinerary or a complete list of capabilities. New experimental code is welcome.

## Support and distribution

Voluntary support is welcome through GitHub Sponsors when available. SAHANU is free to use and improve. See [LICENSE](LICENSE) and [NOTICE](NOTICE.md) for attribution and redistribution terms.
