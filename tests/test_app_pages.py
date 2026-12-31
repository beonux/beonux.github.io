"""The pages of our apps: one for each, with facts from the list and nothing about the apps of others."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import app_pages
import parts_page

INVENTORY = parts_page.read_inventory(ROOT / "data/inventory.json")


def entries(language: str) -> list[dict]:
    """The parts as the website reads them."""
    return parts_page.make_list(INVENTORY, language)["parts"]


class TestAppPages(unittest.TestCase):
    """What an app needs before the website is built."""

    def test_only_what_we_make_has_a_page(self) -> None:
        """Files and Bazaar are apps of others: they are in the list of all parts, without a page."""
        joined = {part["id"]: part for part in app_pages.join(entries("en"), "")}
        self.assertEqual(joined["package/beonux-preview"]["page"], "/apps/preview/")
        for other in ("package/nautilus", "package/bazaar", "package/mise"):
            self.assertFalse({"page", "icon", "own"} & joined[other].keys(), other)
        self.assertTrue(joined["package/beonux-ctl"]["own"])
        self.assertNotIn("page", joined["package/beonux-ctl"])
        self.assertEqual(joined["package/beonux-shell"]["page"], "/made-of/shell/")

    def test_page_and_list_must_agree(self) -> None:
        """A missing app, another sentence or a missing translation stops the build."""
        whole = entries("fr")
        at = next(place for place, part in enumerate(whole) if part["id"] == "package/beonux-preview")
        for change, why in ((None, "do not match"), ({"what": "Autre chose."}, "the list says"), ({"foreign": True}, "both languages")):
            faulty = [*whole[:at], *([whole[at] | change] if change else []), *whole[at + 1 :]]
            with self.assertRaisesRegex(ValueError, why):
                app_pages.join(faulty, "fr/")

    def test_the_facts_count_the_work_of_others(self) -> None:
        """One, several and none are said differently, and a page without a place for them stops the build."""
        app = {"id": "a", "name": "Aperçu", "page": "/fr/apps/a/", "own": True, "inside": [], "source": "https://github.com/beonux/a"}
        app |= {"why": "", "version": "1 < 2", "licence": "MIT"}
        others = [{"id": str(at), "inside": ["Aperçu"], "name": str(at)} for at in range(2)]
        words = parts_page.read_words()["fr"]
        with tempfile.TemporaryDirectory() as room:
            page = Path(room, "fr/apps/a/index.html")
            page.parent.mkdir(parents=True)
            for count, said in ((0, None), (1, "1 travail d’une autre personne"), (2, "2 travaux d’autres personnes")):
                page.write_text(app_pages.PLACE + app_pages.OTHERS, encoding="utf-8")
                app_pages.fill(Path(room), [app, *others[:count]], words, "fr/")
                text = page.read_text(encoding="utf-8")
                self.assertIn("<dd>1 &lt; 2</dd>", text)
                self.assertNotIn(words["why"], text)
                self.assertEqual("#q=Aper%C3%A7u" in text, bool(count))
                self.assertIn(said or "github.com/beonux/a", text)
            with self.assertRaisesRegex(ValueError, "no place for the facts"):
                app_pages.fill(Path(room), [app], words, "fr/")

    def test_each_page_leads_to_the_others_of_its_kind(self) -> None:
        """A page that only the search can find is lost to a visitor without a script, and to a search engine."""
        pages = [{"page": f"/fr/{place}/", "name": place} for place in ("apps/a", "apps/b", "made-of/c")]
        said = app_pages.neighbours(pages[0], [*pages, {"name": "Files"}], "Applications")
        self.assertIn('<a href="/fr/apps/b/">apps/b</a>', said)
        self.assertEqual(said.count("<a "), 1)

    def test_an_address_without_a_safe_connection_is_plain_text(self) -> None:
        """A reader can still see and copy it."""
        self.assertEqual(app_pages.source_link("http://a.test/", "a.test/"), "a.test/")
        self.assertEqual(app_pages.source_link("https://a.test/", "a.test/"), '<a href="https://a.test/">a.test/</a>')

    def test_every_icon_has_its_drawing(self) -> None:
        """An icon without a file would be an empty square in the search."""
        for folder in ("", "fr/"):
            for page in app_pages.written_pages(folder).values():
                self.assertTrue((ROOT / "images/apps" / f"{page['app_slug']}.svg").is_file(), json.dumps(page))


if __name__ == "__main__":
    unittest.main()
