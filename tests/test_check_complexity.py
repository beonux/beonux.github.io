"""The three numbers of a function are those that a person counts by hand."""

import ast
import contextlib
import importlib.util
import io
import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_complexity.py"
SPEC = importlib.util.spec_from_file_location("check_complexity", SCRIPT)
complexity = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(complexity)


def numbers(*lines: str) -> dict[str, float]:
    """What a function with these lines gets."""
    return next(complexity.functions(ast.parse("def f(a, b):\n" + "\n".join(f"    {line}" for line in lines))))[1]


class ComplexityTests(unittest.TestCase):
    """Small functions, counted by hand."""

    def test_each_branch_costs_its_level(self) -> None:
        """The comments say what each line adds."""
        for wanted, lines in {
            0: ["return a"],
            1: ["if a:", "    b()"],
            2: ["if a:", "    b()", "else:", "    a()"],
            3: ["if a:", "    b()", "elif b:", "    a()", "else:", "    pass"],
            4: ["for x in a:", "    if x:", "        b()", "    else:", "        a()"],  # 1, 2, 1
            6: ["while a:", "    try:", "        b()", "    except E:", "        a() if b else b()"],  # 1, 2, 3
        }.items():
            with self.subTest(lines=lines):
                self.assertEqual(numbers(*lines)["cognitive"], wanted)

    def test_a_row_of_conditions_a_recursion_and_an_inner_function_count(self) -> None:
        """A row of the same word is one. What stands in an inner function is one level deeper."""
        self.assertEqual(numbers("return a and b and a")["cognitive"], 1)
        self.assertEqual(numbers("return a and b or a")["cognitive"], 2)
        self.assertEqual(numbers("return f(a, f(b, a))")["cognitive"], 2)
        self.assertEqual(numbers("def g():", "    if a:", "        b()")["cognitive"], 2)
        self.assertEqual(numbers("return lambda: a if b else 1")["cognitive"], 2)

    def test_the_difficulty_grows_with_operators_and_repeated_operands(self) -> None:
        """Two kinds of operators, and four operands of which three differ: 2 / 2 * 4 / 3."""
        self.assertEqual(numbers("return a + b - a")["difficulty"], 1.3)
        self.assertEqual(numbers("a += b", "return not a < b and b")["difficulty"], 3.5)
        self.assertEqual(numbers("return a")["difficulty"], 0)

    def test_the_command_names_what_is_over_a_limit(self) -> None:
        """A long function in a long file has two faults, and a short one has none."""
        with tempfile.TemporaryDirectory() as name, contextlib.chdir(name):
            subprocess.run(["git", "init", "-q"], check=True)
            for text, status, said in (
                (
                    "def f():\n" + "    pass\n" * 500,
                    1,
                    ["long.py: 501 lines, 500 at most", "long.py:1: f: lines 501, 60 at most", "1 functions, 2 faults"],
                ),
                ("def f():\n    pass\n", 0, ["highest lines: 2 in long.py:1: f", "1 functions, 0 faults"]),
            ):
                Path("long.py").write_text(text, encoding="utf-8")
                subprocess.run(["git", "add", "long.py"], check=True)
                out = io.StringIO()
                with mock.patch("sys.argv", ["x", "--all"]), contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as end:
                    runpy.run_path(str(SCRIPT), run_name="__main__")
                self.assertEqual(end.exception.code, status)
                for line in said:
                    self.assertIn(line, out.getvalue())


if __name__ == "__main__":
    unittest.main()
