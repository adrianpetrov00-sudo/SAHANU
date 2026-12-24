# sahanu-mcp

<!-- mcp-name: io.github.adrianpetrov00-sudo/sahanu -->

MCP server for [SAHANU](https://github.com/adrianpetrov00-sudo/SAHANU), a virtual mathematical world created by Petrov Adrian-Marian. It runs on your computer over stdio. It needs no key, opens no network connection and writes no files.

```sh
uvx sahanu-mcp
```

Configuration for Claude Desktop, Cursor and other clients that read `mcpServers`:

```json
{ "mcpServers": { "sahanu": { "command": "uvx", "args": ["sahanu-mcp"] } } }
```

Claude Code: `claude mcp add sahanu -- uvx sahanu-mcp`

It offers 28 tools: read, compare, walk and jump between addresses however large, find a place between any two places, look towards GPT (the true infinity of this world), count through dimensions from any start, look up every rule, draw and measure subdimensions, turn points into hidden axes, slice balls from higher dimensions, fly orbits, clap in broken dimensions, and more. The rules are available as resources, and the prompt `start_sahanu` begins with three new experiments.

Every answer repeats its inputs, gives the engine version and says whether it rests on the author's rule, a working definition or a calculation. It describes a virtual model, not physical universes.

License: AGPL-3.0-only with the attribution terms in NOTICE.md.
