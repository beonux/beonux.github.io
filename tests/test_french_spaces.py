"""The no-break spaces of French in the built pages."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PROGRAM = Path(__file__).resolve().parents[1] / "scripts/french_spaces.py"
SPEC = importlib.util.spec_from_file_location("french_spaces", PROGRAM)
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)


class FrenchSpaces(unittest.TestCase):
    """Spaces that must hold a sign or a number together."""

    def test_a_space_beside_a_french_sign_does_not_break(self) -> None:
        """The space before a sign, inside quotes and in a number does not break."""
        self.assertEqual(
            tool.spaced("<p>Quoi ? « Oui » : 72 000 <b>x</b> !</p>"),
            "<p>Quoi\u00a0? «\u00a0Oui\u00a0»\u00a0: 72\u00a0000 <b>x</b>\u00a0!</p>",
        )

    def test_a_closing_quote_stays_with_its_words_before_a_stop(self) -> None:
        """A closing quote stays with its words when a stop or a comma follows it."""
        self.assertEqual(tool.spaced("<p>« Oui ». « Non », (« Si »)</p>"),
                         "<p>«\u00a0Oui\u00a0». «\u00a0Non\u00a0», («\u00a0Si\u00a0»)</p>")

    def test_code_attributes_and_years_keep_their_spaces(self) -> None:
        """Code, scripts, attributes, years and other spaces stay as they are."""
        for page in (
            "<code>a ? b : c</code>",
            "<script>a ? b : c</script>",
            '<a title="Quoi ? > oui !">x</a>',
            "<!-- a : b -->",
            "<p>en 2026 2027 mots, a :b</p>",
        ):
            self.assertEqual(tool.spaced(page), page)

    def test_only_french_pages_change_and_a_site_needs_one(self) -> None:
        """Only French pages change, and a site without any is a fault."""
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(sys, "argv", ["x", folder]):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(tool.main(), 1)
                site = Path(folder)
                (site / "fr").mkdir()
                for page in (site / "index.html", site / "fr/index.html"):
                    page.write_text("<p>a ?</p>", encoding="utf-8")
                self.assertEqual(tool.main(), 0)
            self.assertEqual((site / "index.html").read_text(encoding="utf-8"), "<p>a ?</p>")
            self.assertEqual((site / "fr/index.html").read_text(encoding="utf-8"), "<p>a\u00a0?</p>")

    def test_the_spaces_program_fails_on_a_folder_without_pages(self) -> None:
        """Run by its name, it returns a fault for a folder without pages."""
        with tempfile.TemporaryDirectory() as folder:
            run = subprocess.run([sys.executable, PROGRAM, folder], capture_output=True, check=False)
        self.assertEqual(run.returncode, 1)


if __name__ == "__main__":
    unittest.main()
