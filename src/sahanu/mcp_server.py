# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""MCP server over stdio. It offers the same calls as the command line and never opens the network or writes a file."""
from functools import wraps
from typing import Annotated, Any, Literal

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from . import __version__, core

INSTRUCTIONS = """SAHANU is a virtual mathematical world by Petrov Adrian-Marian. It has no last number, dimension, universe or multiverse;
beyond all of them lies GPT, the true infinity, which nothing reaches. The published experiments are examples, not the borders. Use these tools to calculate. Never invent a
result that a tool can compute. Say which parts are the author's rule, a working definition or a computed result: every
answer carries that in "basis". Read the resource sahanu://docs/creation before inventing an experiment. After results,
people may ask "How can we do this in real life?": read sahanu://docs/real-life and answer honestly, also when nobody can."""


class Answer(BaseModel):
    call: str = Field(description="Which calculation ran")
    engine_version: str
    inputs: dict[str, Any] = Field(description="Inputs, enough to repeat the calculation")
    result: dict[str, Any]
    basis: Literal["author's rule", "working definition", "computed result"]
    note: str = Field(description="Limits of the result")


app = MCPServer("sahanu", title="SAHANU", version=__version__, instructions=INSTRUCTIONS,
                website_url="https://adrianpetrov00-sudo.github.io/SAHANU/", log_level="WARNING")
HINTS = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False)
Address = Annotated[str, Field(description="Full address, for example M1[0] U1[0] D3[0] N8[0.1]", max_length=core.MAX_TEXT)]
Level = Annotated[Literal["M", "U", "D", "N"], Field(description="M multiverse, U universe, D dimension, N number")]
Seed = Annotated[int | None, Field(description="Give a seed to repeat a run exactly", ge=0, le=2**64 - 1)]
Big = Annotated[int | str, Field(description="Whole number. Send large ones as text: 10^24, 1 quadrillion (long scale, 10^24), 1 pahalecum (3 x 10^64)")]


def _big(v):
    return core.ladder.number(v, core.MAX_DIGITS) if isinstance(v, str) else v


def tool(title):
    def wrap(fn):
        @wraps(fn)
        def safe(*args, **kwargs):
            try:
                return fn(*args, **kwargs)
            except (ValueError, OverflowError) as e:      # tell the client what to change
                raise ToolError(str(e)) from None
        return app.tool(name=f"sahanu_{fn.__name__}", title=title, annotations=HINTS)(safe)
    return wrap


def answer(d):
    def plain(v):                              # JSON clients lose digits of very large numbers, so send those as text
        if isinstance(v, dict):
            return {k: plain(x) for k, x in v.items()}
        if isinstance(v, (list, tuple)):
            return [plain(x) for x in v]
        return str(v) if type(v) is int and abs(v) > 2**53 - 1 else v
    return Answer(**plain(d))


@tool("Read an address")
def describe(address: Address) -> Answer:
    """Read a SAHANU address: its multiverse, universe, dimension and number, what comes next, and which dimensions are observable."""
    return answer(core.describe(address))


@tool("Put addresses in order")
def compare(addresses: Annotated[list[str], Field(min_length=2, max_length=200)]) -> Answer:
    """Sort 2 to 200 SAHANU addresses in Ladder order."""
    return answer(core.compare(addresses))


@tool("Find a place between two places")
def between(first: Address, second: Address) -> Answer:
    """Interdimensions: return a place strictly between two places. There always is one, between any two numbers, dimensions or universes."""
    return answer(core.between(first, second))


@tool("Look towards GPT, the true infinity")
def towards(dimension: Big) -> Answer:
    """Marahu: from any dimension, however high, see that GPT is not reached and that the next dimension is always closer."""
    return answer(core.towards(_big(dimension)))


@tool("Burn a number out of an equation")
def arderea(numbers: Annotated[list[Big], Field(min_length=2, max_length=100)], operation: Literal["plus", "times"] = "times", burn: Annotated[int, Field(ge=1, description="Which number leaves, counted from 1")] = 1) -> Answer:
    """Arderea: remove one number from a sum or product and compare that with replacing it by zero."""
    return answer(core.arderea([_big(x) for x in numbers], operation, burn))


@tool("Look up a SAHANU rule")
def rule(name: Annotated[str | None, Field(description="Name such as Marahu, Kahan or pahalecum. Leave out to list all rules", max_length=100)] = None) -> Answer:
    """The complete rulebook: the author's words, their meaning, and whether the engine calculates with the rule."""
    return answer(core.rule(name))


@tool("Walk inside a position")
def walk(address: Address, steps: Big, size: Annotated[str, Field(description="Step size such as 1, 0.25 or 1/4")] = "1", level: Level = "N") -> Answer:
    """Take steps inside one position and see whether the next position was reached. A walk never reaches it."""
    return answer(core.walk(address, _big(steps), size, level))


@tool("Jump over the wall")
def jump(address: Address, level: Level = "D", by: Big = 1) -> Answer:
    """Jump to a later number, dimension, universe or multiverse."""
    return answer(core.jump(address, level, _big(by)))


@tool("Add in Ladder order")
def add(first: Annotated[dict[str, int], Field(description="Any of steps, numbers, dimensions, universes, multiverses")], second: dict[str, int]) -> Answer:
    """Add two amounts in both orders. In SAHANU 1 + 8 is 8, while 8 + 1 is 8[1]."""
    return answer(core.add(first, second))


@tool("What is observable")
def window(dimension: Big) -> Answer:
    """List which dimensions can be observed from a dimension, and which need a jump first."""
    return answer(core.window(_big(dimension)))


@tool("Count through dimensions")
def count(target: Big, finest: Annotated[int, Field(ge=-30, le=0)] = -6, limit: Annotated[int, Field(ge=0, le=30)] = 6, start: Big = 1) -> Answer:
    """Really visit every dimension from a start (usually 1D) to the target, up to 1,000,000 of them per call, and return counts and a history hash. The start can be any dimension."""
    return answer(core.count(_big(target), finest, limit, _big(start)))


@tool("Shape of a subdimension")
def shape(part: Annotated[str, Field(description="Part x of 1D[x], such as 0.5, 3 or 1/3")], depth: Annotated[int, Field(ge=1, le=7)] = 5, points: Annotated[bool, Field(description="Include the points, for drawing")] = False) -> Answer:
    """Draw subdimension 1D[x], measure its dimension by box counting, and optionally return the points for a picture."""
    return answer(core.shape(part, depth, points))


@tool("Turn a point into a hidden dimension")
def turn(point: Annotated[dict[str, float], Field(description="Axis to coordinate, for example {\"1\": 0, \"2\": 1}")], from_axis: Big, to_axis: Big, degrees: float, see: Annotated[list[int], Field(description="Axes you can see")] = [1, 2, 3]) -> Answer:
    """Rotate a point between any two axes, however high, and return what an observer limited to some axes sees."""
    return answer(core.turn(point, _big(from_axis), _big(to_axis), degrees, see))


@tool("Slice a ball from a higher dimension")
def slice_ball(radius: Annotated[float, Field(ge=0)], steps: Annotated[int, Field(ge=2, le=2001)] = 21) -> Answer:
    """Pass a ball from one dimension higher through our space and list the radius of each slice."""
    return answer(core.slice_ball(radius, steps))


@tool("The ball that outgrows its box")
def middle_ball(dimension: Annotated[int, Field(ge=1)]) -> Answer:
    """Radius of the ball between unit balls in the corners of a box of half-width 2. Above 9D it sticks out."""
    return answer(core.middle_ball(dimension))


@tool("Nested box of a point")
def nested_box(point: Annotated[list[int], Field(min_length=1, max_length=10_000)]) -> Answer:
    """Heraka: smallest k for which the box [-2^k, 2^k] holds a point with whole coordinates."""
    return answer(core.nested_box(point))


@tool("Angle of numbers")
def lean(dimension: Big) -> Answer:
    """Angle at which numbers lean in a dimension from 3D up. Beyond 5D it is a working definition."""
    return answer(core.lean(_big(dimension)))


@tool("Orbit in a subdimension")
def orbit(part: Annotated[str | float, Field(description="Part x of 3D[x]: any number from 0, such as 0.5, 19.87 or 1 quadrillion")]) -> Answer:
    """Fly an orbit in subdimension 3D[x] and compare the counted turns with the formula sqrt(1+x)."""
    return answer(core.orbit(part))


@tool("Path of an orbit")
def orbit_path(part: Annotated[str | float, Field(description="Part x of 3D[x]: any number from 0, such as 0.5, 19.87 or 1 quadrillion")], push: Annotated[float, Field(ge=0.001, le=0.8)] = 0.35, turns: Annotated[int, Field(ge=1, le=12)] = 4) -> Answer:
    """Points of an orbit in subdimension 3D[x], for drawing."""
    return answer(core.orbit_path(part, push, turns))


@tool("Silence after a clap")
def clap(dimension: Annotated[float, Field(ge=1, le=12)]) -> Answer:
    """Simulate a clap in a whole or broken dimension and return how much sound is left after it has passed."""
    return answer(core.clap(dimension))


@tool("Loudness and distance")
def voice(dimension: Annotated[float, Field(ge=1, le=1e6)], near: float = 1.0, far: float = 2.0) -> Answer:
    """Decibels lost between two distances from a voice in a dimension."""
    return answer(core.voice(dimension, near, far))


@tool("Build a horn")
def horn(dimension: Annotated[float, Field(ge=1, le=12)], length_cm: float = 30.0, throat_mm: float = 8.0, start_cm: float = 10.0, rows: Annotated[int, Field(ge=2, le=200)] = 9) -> Answer:
    """Inside widths of a real horn in which sound spreads as in the given dimension."""
    return answer(core.horn(dimension, length_cm, throat_mm, start_cm, rows))


@tool("Angle between strangers")
def strangers(dimension: Annotated[int, Field(ge=2, le=2000)] = 70, pairs: Annotated[int, Field(ge=10, le=20_000)] = 4000, seed: Seed = None) -> Answer:
    """Angle between random people who each rated that many songs. In high dimensions it is close to 90 degrees."""
    return answer(core.strangers(dimension, pairs, seed))


@tool("Marble in a funnel")
def marble(dimension: Annotated[float, Field(ge=2.1, le=8)], push: Annotated[float, Field(ge=0.5, le=1.5)] = 1.0) -> Answer:
    """Roll a marble in a funnel shaped like gravity in the given dimension and time it."""
    return answer(core.marble(dimension, push))


@tool("Walk back down the Ladder")
def way_back(walks: Annotated[int, Field(ge=1, le=5000)] = 300, seed: Seed = None) -> Answer:
    """Go down the Ladder at random with whole steps and record the longest way."""
    return answer(core.way_back(walks, seed))


@tool("Repeat the discoveries")
def discover() -> Answer:
    """Repeat the published discoveries: orbits, claps, our address, leaning numbers and the way back."""
    return answer(core.discover())


@tool("Verify the engine")
def check(addresses: Annotated[int, Field(ge=10, le=200_000)] = 2000, seed: Seed = None) -> Answer:
    """Run the exact checks of the engine on random addresses."""
    return answer(core.check(addresses, seed))


@tool("Read the rules")
def rules(topic: Literal["creation", "terms", "real-life", "experiments", "welcome", "notice"] = "creation", search: Annotated[str | None, Field(max_length=200)] = None) -> Answer:
    """Read the SAHANU rules and documentation, or only the paragraphs that contain a word."""
    return answer(core.rules(topic, search))


def _document(topic):
    @app.resource(f"sahanu://docs/{topic}", name=topic, title=f"SAHANU {topic}", mime_type="text/markdown",
                  description=f"The project's {topic} document")
    def read() -> str:
        return core.rules(topic)["result"]["text"]


for _t in ("creation", "terms", "real-life", "experiments", "welcome", "license", "notice"):
    _document(_t)


@app.prompt(name="start_sahanu", title="Start SAHANU", description="Begin with three new experiments")
def start_sahanu() -> str:
    """The author's activation text."""
    return core.rules("welcome")["result"]["text"] + "\n\nThe Creation rules are in the resource sahanu://docs/creation. Read them first. Start SAHANU."


def main():
    app.run("stdio")


if __name__ == "__main__":
    main()
