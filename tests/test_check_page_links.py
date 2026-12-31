"""scripts/check_page_links.py: a link on a finished page that leads nowhere is found."""

import contextlib
import importlib.util
import io
import runpy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_page_links.py"
SPEC = importlib.util.spec_from_file_location("check_page_links", SCRIPT)
links = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(links)

HOME = """<h1 id="top">Home</h1><a href="/fr/">Good</a><a href="#top">Good</a><a href="fr/#suite">Good</a>
<img src="/a.png" srcset="/a.png 1x, /b.png 2x"><a href="https://example.org/x">Elsewhere</a><a href>Empty</a>
<a href="/gone/">Bad</a><a href="/fr/#nowhere">Bad</a><a href="#nowhere">Bad</a>"""


class TestPageLinks(unittest.TestCase):
    """A small website made for the test."""

    def setUp(self) -> None:
        """Two pages and one picture."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "fr").mkdir()
        (self.root / "index.html").write_text(HOME)
        (self.root / "fr" / "index.html").write_text('<h2 id="suite">Suite</h2><a href="/a.png#x">Good</a>')
        (self.root / "a.png").write_bytes(b"")

    def answer(self) -> tuple[int, list[str]]:
        """The result of the program, and what it says."""
        said = io.StringIO()
        asked = mock.patch.object(sys, "argv", ["check", str(self.root)])
        with asked, contextlib.redirect_stdout(said), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        return end.exception.code, said.getvalue().splitlines()

    def test_every_page_link_that_leads_nowhere_is_named(self) -> None:
        """A missing page, a missing part and a missing larger picture are three faults of one kind."""
        code, said = self.answer()
        self.assertEqual(code, 1)
        self.assertEqual(
            sorted(said[:-1]),
            [
                "index.html: #nowhere leads to a part that is not there",
                "index.html: /b.png leads to nothing",
                "index.html: /fr/#nowhere leads to a part that is not there",
                "index.html: /gone/ leads to nothing",
            ],
        )
        self.assertEqual(said[-1], "page links: 10 in 2 pages, 1 to other websites (not asked for), 4 broken")

    def test_a_link_into_a_search_names_a_real_choice(self) -> None:
        """A word may be anything. A kind must be one that the form of the page offers."""
        (self.root / "fr" / "index.html").write_text('<input name="q"><select name="kind"><option value="app"></select>')
        for link, code in (("#q=any+word&kind=app", 0), ("#kind=film", 1), ("#colour=red", 1)):
            (self.root / "index.html").write_text(f'<a href="fr/{link}">Search</a>')
            self.assertEqual(self.answer()[0], code, link)

    def test_a_website_without_broken_links_passes_and_an_empty_one_fails(self) -> None:
        """An empty folder means that nothing was built, and that is no success."""
        (self.root / "index.html").write_text('<a href="fr/">Good</a>')
        self.assertEqual(self.answer()[0], 0)
        for page in self.root.rglob("*.html"):
            page.unlink()
        self.assertEqual(self.answer()[0], 1)


if __name__ == "__main__":
    unittest.main()
