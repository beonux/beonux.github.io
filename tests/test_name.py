"""The check on how pages write the name Beonux."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from support import load

CHECK = Path(__file__).parents[1] / "scripts/check-name.py"


class NameTests(unittest.TestCase):
    """It names a page, a line and a spelling, and nothing that is right."""

    def answer(self, folder):
        """What the check says about a repository."""
        return subprocess.run([sys.executable, CHECK], cwd=folder, capture_output=True, text=True, check=False).stderr

    def test_every_page_here_writes_the_name_beonux(self):
        """Every page of this repository is right."""
        self.assertEqual(self.answer(CHECK.parents[1]), "")

    def test_a_page_with_the_name_in_small_letters_is_a_fault(self):
        """Code and rules for agents are left alone."""
        with tempfile.TemporaryDirectory() as folder:
            page = "Beonux\n`beonux` is a command.\n\nStart beonux now.\n"
            (Path(folder) / "README.md").write_text(page, encoding="utf-8")
            (Path(folder) / "AGENTS.md").write_text(page, encoding="utf-8")
            subprocess.run(["git", "init", "-q"], cwd=folder, check=True)
            subprocess.run(["git", "add", "."], cwd=folder, check=True)
            self.assertEqual(self.answer(folder), "Write the name Beonux:\nREADME.md:4: beonux\n")

    def test_the_name_check_stops_with_the_line_it_found(self):
        """The same answers without a second program, which the coverage gate cannot see."""
        check = load("check-name")
        with (
            tempfile.TemporaryDirectory() as folder,
            mock.patch.object(check.subprocess, "run") as run,
            mock.patch.object(check, "Path", lambda name: Path(folder, name)),
        ):
            for name in ("README.md", "AGENTS.md"):
                Path(folder, name).write_text("Start beonux now.\n", encoding="utf-8")
            run.return_value.stdout = "README.md\nAGENTS.md\ngone.md\n"
            with self.assertRaisesRegex(SystemExit, r"^Write the name Beonux:\nREADME.md:1: beonux$"):
                check.main()
            run.return_value.stdout = "AGENTS.md\n"
            with self.assertRaises(SystemExit) as end:
                check.main()
        self.assertEqual(end.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
