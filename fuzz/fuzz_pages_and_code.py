#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""ClusterFuzzLite Atheris fuzz target for the programs that read our pages, our forms and our JavaScript."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_form
import check_spelling

try:
    import check_js
except ImportError:  # A repository without JavaScript has no reader for it.
    check_js = None

try:
    import atheris
except ImportError:
    atheris = None


def check(data: bytes) -> None:
    """Any text is read to its end, and each fault stands on a line that the text has."""
    text = data.decode("utf-8", errors="replace")
    last = len(text.splitlines()) + 1
    found = [*check_form.faults("page.md", text), *check_form.faults("form.yml", text), *check_spelling.faults(text)]
    for line, fault in found:
        if not 1 <= line <= last or not fault:
            raise ValueError(f"a fault on line {line} of {last}: {fault}")
    if check_js:
        functions, faults = check_js.report("code.js", text)
        if not functions and not faults:
            raise ValueError("the code was neither counted nor refused")


def main() -> None:
    """Run Atheris fuzz loop when invoked under ClusterFuzzLite."""
    if atheris is None:
        return
    atheris.Setup(sys.argv, check)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
