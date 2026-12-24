# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""Command line. Every command prints JSON, so people and AI agents can both read it."""
import argparse
import json
import sys
from pathlib import Path

from . import __version__, core


def main(argv=None):
    p = argparse.ArgumentParser(prog="sahanu", description="Explore SAHANU: numbers, dimensions, universes and multiverses under one rule.",
                                epilog='Example: sahanu jump "M1[0] U1[0] D3[0] N8[0.1]" --level D')
    p.add_argument("--version", action="version", version=f"sahanu {__version__}")
    s = p.add_subparsers(dest="cmd", metavar="command")

    def cmd(name, fn, *args):
        doc = fn.__doc__ or core.compute.__doc__
        listed = {} if name.replace("-", "_") in core.RECORD else {"help": doc.strip().split("\n")[0]}
        q = s.add_parser(name, description=doc, **listed)
        for flags, kw in args:
            q.add_argument(*flags.split(), **kw)
        q.set_defaults(fn=fn)
    A, seed = ("address", {}), ("--seed", {"type": int})
    cmd("describe", core.describe, A)
    cmd("compare", core.compare, ("addresses", {"nargs": "+"}))
    cmd("walk", core.walk, A, ("steps", {}), ("--size", {"default": "1"}), ("--level", {"default": "N", "choices": list("MUDN")}))
    cmd("jump", core.jump, A, ("--level", {"default": "D", "choices": list("MUDN")}), ("--by", {"default": 1}))
    cmd("add", core.add, ("first", {"type": json.loads, "help": "JSON, for example '{\"steps\": 1}'"}), ("second", {"type": json.loads}))
    cmd("between", core.between, ("first", {}), ("second", {}))
    cmd("towards", core.towards, ("dimension", {}))
    cmd("window", core.window, ("dimension", {}))
    cmd("count", core.count, ("target", {}), ("--start", {"default": 1}), ("--finest", {"type": int, "default": -6}), ("--limit", {"type": int, "default": 6}))
    cmd("shape", core.shape, ("part", {}), ("--depth", {"type": int, "default": 6}), ("--no-points", {"dest": "points", "action": "store_false"}))
    cmd("turn", core.turn, ("point", {"type": json.loads, "help": "JSON, for example '{\"1\": 0, \"2\": 1}'"}), ("from_axis", {}), ("to_axis", {}),
        ("degrees", {"type": float}), ("--see", {"type": int, "nargs": "+", "default": [1, 2, 3]}))
    cmd("compute", lambda file: core.compute(sys.stdin.read() if file == "-" else Path(file).read_text(encoding="utf-8")), ("file", {"help": "a program in a file, or - to read it from standard input"}))
    cmd("record", core.record, ("name", {"nargs": "?"}), ("inputs", {"nargs": "?", "type": json.loads, "help": "JSON with the inputs"}))
    cmd("slice-ball", core.slice_ball, ("radius", {"type": float}), ("--steps", {"type": int, "default": 21}))
    cmd("middle-ball", core.middle_ball, ("dimension", {"type": int}))
    cmd("nested-box", core.nested_box, ("point", {"type": int, "nargs": "+"}))
    cmd("lean", core.lean, ("dimension", {}))
    cmd("arderea", core.arderea, ("numbers", {"nargs": "+"}), ("--operation", {"default": "times", "choices": ["plus", "times"]}), ("--burn", {"type": int, "default": 1, "help": "which number leaves, counted from 1"}))
    cmd("orbit", core.orbit, ("part", {}))
    cmd("orbit-path", core.orbit_path, ("part", {}), ("--push", {"type": float, "default": .35}), ("--turns", {"type": int, "default": 6}))
    cmd("clap", core.clap, ("dimension", {"type": float}))
    cmd("voice", core.voice, ("dimension", {"type": float}), ("--near", {"type": float, "default": 1.}), ("--far", {"type": float, "default": 2.}))
    cmd("horn", core.horn, ("dimension", {"type": float}), ("--length-cm", {"type": float, "default": 30.}), ("--throat-mm", {"type": float, "default": 8.}),
        ("--start-cm", {"type": float, "default": 10.}), ("--rows", {"type": int, "default": 9}))
    cmd("strangers", core.strangers, ("dimension", {"type": int, "nargs": "?", "default": 70}), ("--pairs", {"type": int, "default": 4000}), seed)
    cmd("marble", core.marble, ("dimension", {"type": float}), ("--push", {"type": float, "default": 1.}))
    cmd("way-back", core.way_back, ("--walks", {"type": int, "default": 300}), seed)
    cmd("discover", core.discover)
    cmd("check", core.check, ("--addresses", {"type": int, "default": 2000}), seed)
    cmd("rule", core.rule, ("name", {"nargs": "?"}))
    cmd("rules", core.rules, ("topic", {"nargs": "?", "default": "creation", "choices": list(core.DOCS)}), ("--search", {}))
    cmd("picture", core.picture, ("path", {}), ("--part", {"default": "1"}), ("--depth", {"type": int, "default": 6}))
    s.add_parser("start", help="Print the complete import text for an AI chat")
    s.add_parser("mcp", help="Run the MCP server over stdio (needs the extra: pip install 'sahanu[mcp]')")
    o = vars(p.parse_args(argv))
    name, fn = o.pop("cmd"), o.pop("fn", None)
    if name is None:
        p.print_help()
        return 0
    if name == "mcp":
        try:
            from .mcp_server import main as serve
        except ModuleNotFoundError as e:
            print(f"Missing {e.name}. Install the server with: pip install 'sahanu[mcp]'", file=sys.stderr)
            return 1
        serve()
        return 0
    try:
        if name in ("start", "rules"):
            sys.stdout.reconfigure(encoding="utf-8")
            print(core.rules("start")["result"]["text"] if name == "start" else fn(**o)["result"]["text"])
        else:
            utf8 = (sys.stdout.encoding or "").lower().replace("-", "") == "utf8"
            print(json.dumps(fn(**o), indent=2, ensure_ascii=not utf8))
    except (ValueError, OverflowError, OSError) as e:
        print(f"sahanu: {e}", file=sys.stderr)
        return 2
    except BrokenPipeError:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
