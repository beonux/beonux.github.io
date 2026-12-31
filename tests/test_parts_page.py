"""The page "What Beonux is made of": filled from one list, with copies that nobody changed here."""

import hashlib
import json
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import app_pages
import parts_page

ORIGIN = tomllib.loads((ROOT / "parts/origin.toml").read_text(encoding="utf-8"))


def git_number(path: Path) -> str:
    """Return the number that Git gives to a file with this content."""
    content = path.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(content) + content, usedforsecurity=False).hexdigest()


class TestPartsPage(unittest.TestCase):
    """What the build writes into both pages."""

    def setUp(self) -> None:
        """Make an empty site with the two pages."""
        room = tempfile.TemporaryDirectory()
        self.addCleanup(room.cleanup)
        self.public = Path(room.name)
        for folder in ("made-of", "fr/made-of"):
            (self.public / folder).mkdir(parents=True)
            (self.public / folder / "index.html").write_text(f'{parts_page.PLACE}<script src="/parts/parts.js" defer></script>')
        for source in [*(ROOT / "content").rglob("apps/*.md"), *(ROOT / "content").rglob("made-of/*.md")]:
            page = self.public / source.relative_to(ROOT / "content").with_suffix("") / "index.html"
            page.parent.mkdir(parents=True)
            page.write_text(app_pages.PLACE + app_pages.OTHERS)

    def run_main(self) -> None:
        """Fill the site as the build does."""
        with mock.patch("sys.argv", ["parts_page.py", str(self.public), str(ROOT / "data/inventory.json")]), mock.patch("builtins.print"):
            self.assertEqual(parts_page.main(), 0)

    def test_both_pages_hold_the_parts_without_a_script(self) -> None:
        """Someone without scripts reads the parts we chose, in their language."""
        self.run_main()
        for folder, sentence in (("made-of", "Shows pictures and PDF files."), ("fr/made-of", "Affiche les images et les fichiers PDF.")):
            page = (self.public / folder / "index.html").read_text(encoding="utf-8")
            self.assertIn(sentence, page)
            self.assertIn(f'data-list="/{folder}/parts.json"', page)
            self.assertIn('<form class="parts-search" role="search" hidden>', page)
            listed = json.loads((self.public / folder / "parts.json").read_text(encoding="utf-8"))["parts"]
            self.assertEqual(page.count("<li>"), sum(part["direct"] for part in listed))

    def test_the_whole_list_can_be_taken_away(self) -> None:
        """The file on the website is the inventory itself, byte for byte."""
        self.run_main()
        self.assertEqual((self.public / "parts/latest.json").read_bytes(), (ROOT / "data/inventory.json").read_bytes())

    def test_a_script_carries_its_fingerprint_in_its_name(self) -> None:
        """A browser keeps these files for a year, so a changed file needs another name."""
        self.run_main()
        page = (self.public / "made-of/index.html").read_text(encoding="utf-8")
        content = (ROOT / "parts/parts.js").read_bytes()
        name = f"parts.{hashlib.sha256(content).hexdigest()[:8]}.js"
        self.assertIn(f'src="/parts/{name}"', page)
        self.assertEqual((self.public / "parts" / name).read_bytes(), content)

    def test_a_page_without_a_place_for_the_parts_stops_the_build(self) -> None:
        """A second filling, or a page that lost its place, must not pass unseen."""
        self.run_main()
        with self.assertRaisesRegex(ValueError, "no place for the parts"):
            self.run_main()

    def test_markup_inside_a_part_is_shown_and_never_run(self) -> None:
        """The words of other projects are words, whatever they hold."""
        words = parts_page.read_words()["en"]
        part = dict.fromkeys(("why", "what", "licence", "version", "source"), '"><script>') | {"name": "<b>", "foreign": True}
        row = parts_page.fallback(part, words, "Read more")
        self.assertNotIn("<script>", row)
        self.assertNotIn("<b>", row)

    def test_a_list_with_a_fault_is_refused(self) -> None:
        """A list of another format, or a part with a hole, stops the build instead of the reader."""
        whole = json.loads((ROOT / "data/inventory.json").read_text(encoding="utf-8"))
        first = whole["parts"][0]
        for change, why in (
            ({"format": 2}, "format 2"),
            ({"parts": [first | {"licence": ""}]}, "incomplete"),
            ({"parts": [first, first]}, "occurs twice"),
            ({"parts": [first | {"source": "javascript:run()"}]}, "an address that is none"),
        ):
            path = self.public / "list.json"
            path.write_text(json.dumps(whole | change), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, why):
                parts_page.read_inventory(path)

    def test_both_programs_run_from_the_command_line(self) -> None:
        """The build starts them this way."""
        listed = ROOT / "data/inventory.json"
        said = subprocess.run(
            [sys.executable, ROOT / "parts/parts_list.py", listed, "fr"], check=True, capture_output=True, text=True, encoding="utf-8"
        )
        self.assertIn("Lecteur audio", {part["name"] for part in json.loads(said.stdout)["parts"]})
        subprocess.run([sys.executable, ROOT / "scripts/parts_page.py", self.public, listed], check=True, capture_output=True)
        self.assertTrue((self.public / "parts/latest.json").is_file())

    def test_copied_files_are_what_their_repository_holds(self) -> None:
        """The search is made in beonux-inventory. A change here would be lost, or make the two differ."""
        for name, number in ORIGIN["files"].items():
            self.assertEqual(git_number(ROOT / "parts" / name), number, f"change {name} in {ORIGIN['repository']}")

    def test_a_list_that_no_release_wrote_is_the_known_test_list(self) -> None:
        """Until a release brings its list, the page holds the test list of the same commit."""
        path = ROOT / "data/inventory.json"
        if "-" in json.loads(path.read_text(encoding="utf-8"))["version"]:
            self.assertEqual(git_number(path), ORIGIN["inventory"]["inventory.json"])


if __name__ == "__main__":
    unittest.main()
