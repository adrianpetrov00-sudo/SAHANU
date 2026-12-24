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

It offers 19 tools. They are pieces of the engine: places and their order, walks, jumps, places in between, turns and projections in any number of dimensions, shapes, the rules. `sahanu_compute` runs a program of any content next to them, without files, network or imports. `sahanu_record` holds what has been calculated so far. The documents are available as resources, and the prompt `start_sahanu` opens with what SAHANU is.

Every answer repeats its inputs, gives the engine version and says whether it rests on the author's rule, an assumption or a calculation. It describes a virtual model, not physical universes.

License: AGPL-3.0-only with the attribution terms in NOTICE.md.
