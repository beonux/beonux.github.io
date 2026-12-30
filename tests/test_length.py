# SPDX-License-Identifier: MIT
"""No program and no function is too long to read in one go."""

import ast
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE, FUNCTION = 500, 60


def functions(text: str) -> list[tuple[str, int]]:
    """Each function of a program, with its number of lines."""
    kinds = (ast.FunctionDef, ast.AsyncFunctionDef)
    return [(node.name, node.end_lineno - node.lineno + 1) for node in ast.walk(ast.parse(text)) if isinstance(node, kinds)]


def too_long(name: str, text: str) -> list[str]:
    """What is over a limit in one program."""
    found = [f"{name}: {len(text.splitlines())} lines"] if len(text.splitlines()) > FILE else []
    if name.endswith(".py"):
        found += [f"{name}, {function}: {lines} lines" for function, lines in functions(text) if lines > FUNCTION]
    return found


class TestLength(unittest.TestCase):
    """Every program that git knows, against 500 lines a file and 60 lines a function."""

    def test_programs_and_functions_stay_within_their_length(self) -> None:
        """No program has over 500 lines, and no Python function over 60."""
        names = subprocess.run(
            ["git", "ls-files", "*.py", "*.js", "*.sh"], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout.split()
        self.assertTrue(names)
        self.assertEqual([line for name in names for line in too_long(name, (ROOT / name).read_text(encoding="utf-8"))], [])

    def test_one_line_too_many_is_reported(self) -> None:
        """The limit itself passes, and one line more is named."""
        body = "def long():\n" + "    x = 1\n" * 59
        self.assertEqual(too_long("a.py", body), [])
        self.assertEqual(too_long("a.py", body + "    x = 1\n"), ["a.py, long: 61 lines"])
        self.assertEqual(too_long("a.js", "x\n" * 500), [])
        self.assertEqual(too_long("a.js", "x\n" * 501), ["a.js: 501 lines"])


if __name__ == "__main__":
    unittest.main()
