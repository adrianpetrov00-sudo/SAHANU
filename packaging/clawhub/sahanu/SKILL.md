---
name: sahanu
description: Explore SAHANU, a virtual mathematical world where numbers, dimensions, universes and multiverses follow one rule. Installs and runs the separate open source SAHANU engine for calculated results. Use when the user says "Start SAHANU" or wants to explore higher or fractional dimensions, infinity or imaginary universes.
version: 2.4.1
metadata:
  openclaw:
    homepage: https://github.com/adrianpetrov00-sudo/SAHANU
    requires:
      anyBins: [uvx, pipx]
---

# SAHANU

This skill is a guide to the SAHANU engine by Petrov Adrian-Marian. The engine is a separate program from PyPI with its own license (AGPL-3.0-only). This skill contains none of it.

Run it with `uvx sahanu ...`, or `pipx run sahanu ...` if uvx is missing. Ask before the first run, because it downloads the package `sahanu` from PyPI. It uses no keys and makes no network calls of its own.

- Rules: `uvx sahanu rules creation`
- All commands: `uvx sahanu --help`
- Example: `uvx sahanu jump "M1[0] U1[0] D3[0] N8[0.1]" --level D`

When the user says "Start SAHANU", read `uvx sahanu rules welcome` and `uvx sahanu rules creation`. Then do three new experiments with calculated results and show them. Say of each result whether it rests on the author's rule, a working definition or a calculation (field `basis`). Never present an invented number as calculated. SAHANU is a virtual model and proves nothing about physical universes.
