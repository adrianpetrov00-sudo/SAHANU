# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""SAHANU: a virtual mathematical world. The package wraps the original engine files without changing them.

    import sahanu
    a = sahanu.ladder.parse("M1[0] U1[0] D3[0] N8[0.1]")
    sahanu.core.jump("M1[0] U1[0] D3[0] N8[0.1]", "D")
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

__version__ = "2.4.0"
ENGINE = Path(__file__).resolve().parent / "engine"
if not (ENGINE / "ladder.py").exists():                 # running from a source checkout
    ENGINE = Path(__file__).resolve().parents[2]


def _load(name):
    full = f"sahanu.{name}"
    if full not in sys.modules:
        spec = spec_from_file_location(full, ENGINE / f"{name}.py")
        module = module_from_spec(spec)
        sys.modules[full] = module
        spec.loader.exec_module(module)
    return sys.modules[full]


ladder, lab, discoveries, reallife, observe = map(_load, ("ladder", "lab", "discoveries", "reallife", "observe"))
from . import core  # noqa: E402

__all__ = ["ladder", "lab", "discoveries", "reallife", "observe", "core", "ENGINE", "__version__"]
