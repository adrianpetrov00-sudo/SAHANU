# sahanu

Launcher for [SAHANU](https://github.com/adrianpetrov00-sudo/SAHANU), a virtual mathematical world created by Petrov Adrian-Marian.

```sh
npx sahanu --help
npx sahanu jump "M1[0] U1[0] D3[0] N8[0]" --level D
```

As an MCP server for AI clients:

```json
{ "mcpServers": { "sahanu": { "command": "npx", "args": ["-y", "sahanu", "mcp"] } } }
```

This package contains no second version of the mathematics. It carries the original Python engine and runs it with [uv](https://docs.astral.sh/uv/) if you have it. Otherwise it uses Python 3.10 or newer (3.11 for the MCP server) and prepares a private environment in your cache folder on the first run.

License: AGPL-3.0-only with the attribution terms in NOTICE.md.
