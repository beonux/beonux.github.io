"""Tables that scroll: each has a name of its own, in the language of its page."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROGRAM = Path(__file__).resolve().parents[1] / "scripts/name_tables.py"
WRAP = '<div role="region" aria-label="Table, scrollable horizontally" tabindex="0">'


class TestNameTables(unittest.TestCase):
    """The program, run on small pages as the build runs it."""

    def named(self, page: str) -> str:
        """The page after the program has run."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "index.html"
            path.write_text(page, encoding="utf-8")
            done = subprocess.run([sys.executable, str(PROGRAM), folder], capture_output=True, text=True, check=True)
            self.assertIn("[tables] named in", done.stdout)
            return path.read_text(encoding="utf-8")

    def test_a_caption_comes_first_then_the_heading_above(self) -> None:
        """Two tables under one heading are told apart by the caption."""
        page = self.named(
            f'<html lang="en"><h2>What <b>you</b> need</h2>{WRAP}<table><caption>Parts &amp; "ports"</caption></table></div>'
            f"{WRAP}<table><tr></tr></table></div>"
        )
        self.assertIn('aria-label="Table: Parts &amp; &quot;ports&quot;"', page)
        self.assertIn('aria-label="Table: What you need"', page)

    def test_the_same_name_twice_gets_a_number(self) -> None:
        """On a French page, with the French word."""
        page = self.named(f'<html lang="fr"><h2>Clavier</h2>{WRAP}<table></table></div>{WRAP}<table></table></div>')
        self.assertIn('aria-label="Tableau\u00a0: Clavier"', page)
        self.assertIn('aria-label="Tableau\u00a0: Clavier (2)"', page)

    def test_the_build_runs_it(self) -> None:
        """Else every table keeps the English name that ssg gives it."""
        makefile = (PROGRAM.parents[1] / "Makefile").read_text(encoding="utf-8")
        self.assertIn("python3 scripts/name_tables.py public", makefile)

    def test_a_page_without_such_a_table_stays_as_it_is(self) -> None:
        """Nothing else is touched."""
        self.assertEqual(self.named("<p>Words</p>"), "<p>Words</p>")


if __name__ == "__main__":
    unittest.main()
