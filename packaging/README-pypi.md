# SAHANU

A virtual mathematical world in which infinity is only the inside of a number. Created by Petrov Adrian-Marian.

One rule holds for numbers, dimensions, universes and multiverses: a whole position is full of parts that never run out, and only after all of them comes the next position. This package holds the original engine, a command line and an MCP server. It needs Python 3.10 or newer and nothing else. The MCP server is an optional extra and needs Python 3.11 or newer.

```sh
pip install sahanu
sahanu --help
sahanu walk "M1[0] U1[0] D3[0] N8[0]" 1000000     # a walk never reaches 9
sahanu jump "M1[0] U1[0] D3[0] N8[0]" --level D   # a jump reaches 4D at once
sahanu orbit 3                                    # an orbit between 3D and 4D
sahanu picture shape.html --part 1                # an offline page with a drawing
```

```python
import sahanu
sahanu.core.shape("1/3", points=False)["result"]
sahanu.ladder.parse("M1[0] U1[0] D3[0] N8[0.1]") < sahanu.ladder.parse("M1[0] U1[0] D3[0] N9[0]")
```

For AI clients that speak the Model Context Protocol: `uvx sahanu-mcp`.

Every answer says whether it rests on the author's rule, on a working definition or on a calculation. SAHANU describes a virtual model. It makes no claim about physical dimensions or universes.

- [Try it in the browser](https://adrianpetrov00-sudo.github.io/SAHANU/app/)
- [Rules, results and open questions](https://github.com/adrianpetrov00-sudo/SAHANU/blob/main/Creation.md)
- License: AGPL-3.0-only with the attribution terms in [NOTICE.md](https://github.com/adrianpetrov00-sudo/SAHANU/blob/main/NOTICE.md)
