# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Each number of a JavaScript function is what a person counts, and what cannot be read is named."""

import contextlib
import importlib.util
import io
import os
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_js.py"
SPEC = importlib.util.spec_from_file_location("check_js", SCRIPT)
JS = importlib.util.module_from_spec(SPEC)
# A dataclass looks for its own module here.
sys.modules[SPEC.name] = JS
SPEC.loader.exec_module(JS)


class CheckJsTests(unittest.TestCase):
    """Small pieces of code, each with its numbers counted by hand."""

    def numbers(self, source, name="f"):
        """Cyclomatic and cognitive complexity of one function."""
        found = {place.split(": ")[1]: numbers for place, numbers in JS.Reader(source).done}
        return found[name]["cyclomatic"], found[name]["cognitive"]

    def test_a_branch_costs_one_more_for_each_level_around_it(self):
        """An `else` costs one, and so does an `else if`, whatever its level."""
        self.assertEqual(self.numbers("function f(a) { return a; }"), (1, 0))
        self.assertEqual(self.numbers("function f(a) { if (a) { if (a.b) g(); } }"), (3, 3))
        self.assertEqual(self.numbers("function f(a) { if (a) g(); else if (b) h(); else i(); }"), (3, 3))
        self.assertEqual(self.numbers("function f(a) { for (const b of a) while (b.c) g(b); }"), (3, 3))
        self.assertEqual(self.numbers("async function f(a) { for await (const b of a) g(b); do g(); while (a()) }"), (3, 2))

    def test_a_choice_and_a_catch_are_counted(self):
        """The whole `switch` costs its reader one, but each case is a way through."""
        self.assertEqual(self.numbers("function f(a) { switch (a) { case 1: g(); break; case 2: { h(); } default: i(); } }"), (3, 1))
        self.assertEqual(self.numbers("function f() { try { g(); } catch { h(); } finally { i(); } }"), (2, 1))
        self.assertEqual(self.numbers("function f() { try { g(); } catch (e) { h(e); } }"), (2, 1))

    def test_a_row_of_the_same_mark_costs_its_reader_one(self):
        """Every one of them is a way through, and a choice inside a choice stands one level deeper."""
        self.assertEqual(self.numbers("function f(a, b, c) { return a && b && c; }"), (3, 1))
        self.assertEqual(self.numbers("function f(a, b, c) { return a && b || c ?? a; }"), (4, 3))
        self.assertEqual(self.numbers("function f(a, b) { return a ? 1 : b ? 2 : 3; }"), (3, 3))

    def test_a_default_value_is_a_way_through(self):
        """An equals sign in the body is not one."""
        self.assertEqual(self.numbers("const f = (a = 1, b = 2) => { const c = a; return c; };"), (3, 0))
        self.assertEqual(self.numbers("function f(a = 1) { let c = a; c = b; }"), (2, 0))

    def test_a_function_inside_another_costs_the_outer_one_too(self):
        """Its ways through stay its own."""
        source = "const f = a => a.map(b => { if (b) g(b); }); const o = {m(a) { return a ? 1 : 2; }, k: async () => 1};"
        self.assertEqual(self.numbers(source), (1, 2))
        self.assertEqual(self.numbers(source, "m"), (2, 1))
        self.assertEqual(self.numbers(source, "k"), (1, 0))

    def test_loose_statements_count_as_the_file_itself(self):
        """Also those in the function around the whole file, but not those in its functions."""
        for wrap in ("(function () { %s })();", "(() => { %s })();", "(async () => { %s })();", "%s"):
            with self.subTest(wrap=wrap):
                source = wrap % "if (a) b(); function f(a) { if (a) b(); }"
                self.assertEqual(self.numbers(source, "the file itself"), (2, 1))
                self.assertEqual(self.numbers(source), (2, 1))
        self.assertEqual(self.numbers("run(function () { if (a) b(); });", "without a name"), (2, 1))

    def test_a_slash_is_read_as_what_it_is(self):
        """A division, a regular expression, a comment, and both kinds of text."""
        source = """// if (a)
        function f(a) { /* if (a) */
          const t = `a ${a ? `b ${a.c}` : '?'} $ if (a) \\` c`;
          return /[/?]\\/"/u.test(a) + a / 2 / (a) + 'if (\\'a' + "?" + t;
        }"""
        self.assertEqual(self.numbers(source), (2, 1))

    def test_the_difficulty_follows_the_kinds_and_the_repeats(self):
        """Two kinds over two values that each come back once: 2 / 2 * 4 / 2."""
        for source, expected in (
            ("a . b + c [ 1 ] - a . b", 2 / 2 * 4 / 2),
            ("f ( a ) + f ( a )", 1 / 2 * 2 / 1),
            ("( a + b ) * c", 2 / 2 * 4 / 4),
            ("g ( ! a . b ( c ) )", 1 / 2),
            ("g ( a )", 0),
            ("g ( a ++ )", 1 / 2),
        ):
            with self.subTest(source=source):
                self.assertEqual(JS.difficulty(source.split(" ")), expected)

    def test_what_cannot_be_read_is_named_with_its_line(self):
        """So that a new kind of code never passes unmeasured."""
        ends = (("f(a", 1), ("a();\n}", 2), ("{ a();\n", 2), ("switch (a) { case 1: b();", 1), ("switch (a) { case 1 }", 1))
        for source, line in (("a();\nclass A {}", 2), ("a();\n\nb(#);", 3), *ends):
            with self.subTest(source=source):
                found, faults = JS.report("a.js", source)
                self.assertEqual(found, [])
                self.assertTrue(faults[0].startswith(f"a.js:{line}: cannot read"), faults)

    def run_check(self, files, *words):
        """The exit code and the report for a folder with these files."""
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()) as said:
            for name, text in files.items():
                Path(folder, name).write_text(text, encoding="utf-8")
            subprocess.run(["git", "init", "--quiet"], cwd=folder, check=True)
            subprocess.run(["git", "add", "."], cwd=folder, check=True)
            before = Path.cwd()
            os.chdir(folder)
            try:
                with mock.patch("sys.argv", ["check_js.py", *words]), self.assertRaises(SystemExit) as end:
                    runpy.run_path(str(SCRIPT), run_name="__main__")
            finally:
                os.chdir(before)
        return end.exception.code, said.getvalue()

    def test_a_function_over_a_limit_stops_the_check(self):
        """So does a file that is too long, and each is named with its number."""
        deep = "function f(a) { " + "if (a) { " * 6 + "}" * 6 + " }\n"
        code, said = self.run_check({"a.js": deep, "b.mjs": "a();\n" * 501, "c.txt": "class"}, "--all")
        self.assertEqual(code, 1)
        self.assertIn("a.js:1: f: cognitive 21, 15 at most", said)
        self.assertIn("b.mjs: 501 lines, 500 at most", said)
        self.assertIn("highest cognitive: 21 in a.js:1: f", said)
        self.assertIn("JavaScript: 3 functions, 2 faults", said)

    def test_small_functions_pass_the_check(self):
        """And the report says how many were read."""
        self.assertEqual(self.run_check({"a.js": "const f = a => a;\n"}), (0, "JavaScript: 2 functions, 0 faults\n"))


if __name__ == "__main__":
    unittest.main()
