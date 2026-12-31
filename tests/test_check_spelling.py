"""The spelling check finds a wrong word and a doubled one, and leaves code and links alone."""

import contextlib
import importlib.util
import io
import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_spelling.py"
SPEC = importlib.util.spec_from_file_location("check_spelling", SCRIPT)
spelling = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(spelling)


class SpellingTests(unittest.TestCase):
    """Pages of a few words."""

    def test_a_wrong_word_and_a_doubled_one_are_named_with_their_line(self) -> None:
        """Also at the end of a line, and with a large letter."""
        text = "Fine.\n\nTeh files we recieve in the\nthe folder.\n"
        wanted = [(3, "Teh: write the"), (3, "recieve: write receive"), (4, "the stands twice")]
        self.assertEqual(spelling.faults(text), wanted)

    def test_a_heading_may_end_with_the_first_word_of_its_text(self) -> None:
        """An empty line stands between them."""
        self.assertEqual(spelling.faults("## Terminal\n\nTerminal opens.\n"), [])

    def test_code_and_links_are_left_alone(self) -> None:
        """The number of a line stays right behind them."""
        text = "```sh\ngit commit teh teh\n```\n`teh` [here](teh.md) the `x` the, the end. https://a.example/teh\n\nwich\n"
        self.assertEqual(spelling.faults(text), [(6, "wich: write which")])

    def test_no_right_word_is_on_the_list_of_wrong_ones(self) -> None:
        """Else each repair would be a new fault."""
        self.assertEqual({right for right in spelling.WRONG.values() if right in spelling.WRONG}, set())

    def test_the_command_reads_the_pages_that_git_knows(self) -> None:
        """A folder can be left out."""
        with tempfile.TemporaryDirectory() as name, contextlib.chdir(name):
            for page, text in {"a.md": "Good.", "old/b.md": "Wich?"}.items():
                Path(page).parent.mkdir(exist_ok=True)
                Path(page).write_text(text, encoding="utf-8")
            subprocess.run("git init -q && git add -A", shell=True, check=True)
            for words, status, said in (
                ([], 1, "old/b.md:1: Wich: write which\nspelling: 2 pages, 1 faults\n"),
                (["--except", "old"], 0, "spelling: 1 pages, 0 faults\n"),
            ):
                out = io.StringIO()
                with self.subTest(words=words), mock.patch("sys.argv", ["x", *words]), contextlib.redirect_stdout(out):
                    with self.assertRaises(SystemExit) as end:
                        runpy.run_path(str(SCRIPT), run_name="__main__")
                    self.assertEqual((end.exception.code, out.getvalue()), (status, said))


if __name__ == "__main__":
    unittest.main()
