# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
"""Starts the MCP server as a real client would, over stdio. Set SAHANU_MCP to the command to test, default: sahanu-mcp."""
import asyncio, os, shlex

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

A = "M1[0] U1[0] D3[0] N8[0]"
CALLS = {"describe": {"address": A}, "compare": {"addresses": [A, "M1[0] U1[0] D2[7] N9[0]"]}, "between": {"first": A, "second": "M1[0] U1[0] D4[0] N1[0]"}, "towards": {"dimension": "1 quadrillion"}, "arderea": {"numbers": [8, 3, "10^30"], "burn": 2},
         "rule": {"name": "hextilion"}, "walk": {"address": A, "steps": "1" + "0" * 900},
         "jump": {"address": A}, "add": {"first": {"steps": 1}, "second": {"numbers": 8}}, "window": {"dimension": 10}, "count": {"target": 1000},
         "shape": {"part": "1", "points": True}, "turn": {"point": {"1": 0, "2": 1}, "from_axis": 2, "to_axis": 70, "degrees": 90},
         "slice_ball": {"radius": 1}, "middle_ball": {"dimension": 10}, "nested_box": {"point": [9, -2]}, "lean": {"dimension": 5}, "orbit": {"part": 3},
         "orbit_path": {"part": 3}, "clap": {"dimension": 3}, "voice": {"dimension": 70}, "horn": {"dimension": 5}, "strangers": {"seed": 1, "pairs": 100},
         "marble": {"dimension": 4}, "way_back": {"walks": 5, "seed": 1}, "discover": {}, "check": {"addresses": 50, "seed": 1}, "rules": {"search": "Kahan"}}
BAD = [("describe", {"address": "8"}), ("count", {"target": 10**9}), ("towards", {"dimension": "pinilion"}), ("rules", {"topic": "../LICENSE"}), ("shape", {"part": "x"}), ("jump", {"address": A, "by": "-1"})]


async def main():
    cmd = shlex.split(os.environ.get("SAHANU_MCP", "sahanu-mcp"))
    async with stdio_client(StdioServerParameters(command=cmd[0], args=cmd[1:], env=dict(os.environ))) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            tools = {t.name: t for t in (await s.list_tools()).tools}
            assert set(tools) == {f"sahanu_{k}" for k in CALLS}, set(tools) ^ {f"sahanu_{k}" for k in CALLS}
            for t in tools.values():
                assert t.description and t.input_schema and t.output_schema, t.name
            for k, a in CALLS.items():
                got = await s.call_tool(f"sahanu_{k}", a)
                assert not got.is_error, (k, got.content)
                assert got.structured_content["call"] == k and got.structured_content["result"], k
            for k, a in BAD:
                got = await s.call_tool(f"sahanu_{k}", a)
                assert got.is_error and len(got.content[0].text) > 15 and 'Traceback' not in got.content[0].text, (k, got.content)
            docs = (await s.list_resources()).resources
            text = (await s.read_resource("sahanu://docs/creation")).contents[0].text
            assert len(docs) == 7 and "The Ladder" in text
            assert "Start SAHANU" in (await s.get_prompt("start_sahanu")).messages[0].content.text
            print(f"MCP: {len(tools)} tools called, {len(BAD)} bad requests refused, {len(docs)} documents, prompt read")


if __name__ == "__main__":
    asyncio.run(main())
