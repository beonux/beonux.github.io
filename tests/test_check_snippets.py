"""The check of the pages names each command that a program does not know, and runs none of them."""

import contextlib
import importlib.util
import io
import runpy
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_snippets", ROOT / "scripts/check_snippets.py")
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)

PAGE = """Use `thing look` often.

```sh
sudo thing look --deep=3 /tmp   # a word
thing -e other --flag
make build PREFIX=/usr
git clone somewhere
```

```text
thing is text here
```
"""


class SnippetTests(unittest.TestCase):
    """One program with one command, on pages at the root and in docs."""

    def run_check(self, page: str = PAGE, more: dict[str, str] | None = None):
        """The check for this README, with what it said."""
        said = io.StringIO()
        with tempfile.TemporaryDirectory() as name, contextlib.redirect_stdout(said):
            folder = Path(name)
            (folder / "docs").mkdir()
            (folder / "README.md").write_text(page, encoding="utf-8")
            for path, text in ({"docs/USER-MANUAL.md": "Nothing here.\n"} | (more or {})).items():
                (folder / path).write_text(text, encoding="utf-8")
            (folder / "Makefile").write_text("build:\n\ttrue\n", encoding="utf-8")
            words = ["check", "thing=echo look -e", "thing=echo --deep"]
            with mock.patch.object(CHECK, "ROOT", folder), mock.patch("sys.argv", words):
                return CHECK.main(), said.getvalue()

    def test_known_commands_are_counted(self):
        """Two outputs of one program are read together, and other programs are left alone."""
        self.assertEqual(self.run_check(), (0, "commands on the pages: 5 looked at, all known\n"))

    def test_each_unknown_command_is_named_with_its_line(self):
        """A command, an option, a target of make, and a line that is not whole."""
        for good, bad, said in (
            ("`thing look`", "`thing see`", "README.md:1: thing does not know see"),
            ("--deep=3", "--far=3", "README.md:4: thing does not know --far"),
            ("make build", "make all", "README.md:6: make does not know all"),
            ("git clone", "git 'clone", "README.md:7: is not a whole command"),
        ):
            self.assertIn(good, PAGE)
            self.assertEqual(self.run_check(PAGE.replace(good, bad)), (1, said + "\n"))

    def test_every_page_is_read_but_the_list_of_changes(self):
        """A slip in the runbook was not seen while only four pages were read."""
        slip = "Run `make biuld`.\n"
        self.assertEqual(self.run_check(more={"docs/RUNBOOK.md": slip}), (1, "docs/RUNBOOK.md:1: make does not know biuld\n"))
        self.assertEqual(self.run_check(more={"CHANGELOG.md": slip})[0], 0)

    def test_a_program_that_takes_any_word_is_asked_for_its_options_only(self):
        """A search takes every word, and still has no option that nobody wrote."""
        programs = {"seek": {CHECK.FREE, "--most"}}
        self.assertEqual(CHECK.fault("seek wifi --most 3", programs), "")
        self.assertEqual(CHECK.fault("seek wifi --least 3", programs), "seek does not know --least")

    def test_a_failure_reaches_whoever_called_the_program(self):
        """This repository's own pages are whole, so the program ends with 0."""
        with (
            contextlib.redirect_stdout(io.StringIO()),
            mock.patch("sys.argv", ["check"]),
            self.assertRaises(SystemExit) as end,
        ):
            runpy.run_path(str(ROOT / "scripts/check_snippets.py"), run_name="__main__")
        self.assertEqual(end.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
