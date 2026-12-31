# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""scripts/check_form.py: a page has one title, words for its pictures, and tables that are whole."""

import contextlib
import importlib.util
import io
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_form.py"
SPEC = importlib.util.spec_from_file_location("check_form", SCRIPT)
form = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(form)


class TestForm(unittest.TestCase):
    """The form of a page, as a person with a screen reader needs it."""

    def test_a_page_in_good_form_has_no_faults(self):
        """What stands inside code is not part of the form."""
        page = "# One\n\n## Two\n\n| a | b |\n| :--- | --- |\n| `x\\|y` | 2 |\n\nA text | with a bar.\n\n"
        page += "```sh\n# not a title\n```\n\n![A lake](a.svg) `![](b)` <img src='c' alt='A hill'>\n"
        self.assertEqual(form.faults("a.md", page), [])

    def test_each_fault_of_form_is_named_with_its_line(self):
        """One page with everything that can be wrong."""
        page = "# One\n### Three\n# Again\n![](a.svg)\n<img src='b'>\n\n| a | b |\n|---|---|\n| 1 |\n\n```\ncode\n```\n"
        self.assertEqual(
            form.faults("a.md", page),
            [
                (2, "a heading of level 3 after one of level 1"),
                (3, "a second title"),
                (4, "a picture without words for it"),
                (5, "a picture without words for it"),
                (9, "1 cells in a table of 2"),
                (11, "a block of code without its language"),
            ],
        )

    def test_only_github_may_give_a_page_its_title(self):
        """A template begins with a heading of the second level."""
        self.assertEqual(form.faults(".github/a.md", "## What\n"), [])
        self.assertEqual([fault for _, fault in form.faults("a.md", "Text\n")], ["no title"])
        self.assertEqual(form.faults(".github/a.md", "### What\n"), [(1, "a heading of level 3 after one of level 1")])

    def test_a_question_form_that_github_cannot_read_is_named(self):
        """A colon and a space inside a bare value end the reading. Quotes and a block of text allow both."""
        good = "body:\n  - type: input\n    label: 'a: b'\n    value: |\n      c: d: e\n\n      f: g: h\n    id: x\n"
        self.assertEqual(form.faults(".github/ISSUE_TEMPLATE/a.yml", good), [])
        self.assertEqual(
            form.faults(".github/ISSUE_TEMPLATE/a.yml", good + "    description: Say where: here.\n"),
            [(9, "a value with a colon and no quotes, which GitHub cannot read")],
        )

    def test_the_form_of_each_page_is_told_and_a_fault_ends_it(self):
        """Git says which pages there are, and `--except` leaves some out."""
        with tempfile.TemporaryDirectory() as folder, contextlib.chdir(folder):
            for name, text in (("good.md", "# One\n"), ("bad.md", "Text\n")):
                Path(name).write_text(text, encoding="utf-8")
            said = subprocess.CompletedProcess([], 0, stdout="good.md\0bad.md\0")
            for words, code, last in (([], 1, "form: 2 pages, 1 faults"), (["--except", "bad.md"], 0, "form: 1 pages, 0 faults")):
                out = io.StringIO()
                with (
                    mock.patch.object(subprocess, "run", return_value=said),
                    mock.patch.object(sys, "argv", ["x", *words]),
                    contextlib.redirect_stdout(out),
                ):
                    self.assertEqual(form.main(), code)
                self.assertEqual(out.getvalue().splitlines()[-1], last)

    def test_it_runs_as_a_program(self):
        """With --help it says what it does."""
        asked = mock.patch.object(sys, "argv", ["check_form", "--help"])
        with asked, contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as stopped:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(stopped.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
