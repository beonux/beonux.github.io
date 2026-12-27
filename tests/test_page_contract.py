"""Tests for the page facts handed to Lean: each detector must find the mistake it is named after."""
import re
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import page_contract as contract
import page_rewrites

PROSE = "One plain sentence with more than eight words in it."


def main_of(inner):
    """Parse a page body and return its main landmark."""
    return contract.Tree(f"<html><body><main>{inner}</main></body></html>").root.find("main")[0]


class TestReader(unittest.TestCase):
    """Find what a reading mode would drop."""

    def test_clean_article_has_no_findings(self):
        """Prose inside one article is complete."""
        facts = contract.reader_facts(main_of(f"<article><img src=a alt=b><p>{PROSE}</p></article>"))
        self.assertEqual((facts["articles"], facts["paragraphs"], facts["outsideWords"]), (1, 1, 0))
        self.assertEqual((facts["linkHeavy"], facts["hiddenProse"]), ([], []))

    def test_text_outside_the_article_is_counted(self):
        """Words beside the article are lost in a reading mode."""
        self.assertEqual(contract.reader_facts(main_of(f"<article><p>{PROSE}</p></article><p>Two words</p>"))["outsideWords"], 2)

    def test_hidden_prose_is_reported(self):
        """Both ways of hiding an ancestor count."""
        for attribute in ("hidden", 'aria-hidden="true"'):
            facts = contract.reader_facts(main_of(f"<article><div {attribute}><p>{PROSE}</p></div></article>"))
            self.assertEqual(len(facts["hiddenProse"]), 1, attribute)

    def test_link_heavy_block_is_reported(self):
        """A block made of links is dropped, while a navigation list is meant to be."""
        block = f'<div class="routes"><p><a href="/x/">{PROSE}</a></p></div>'
        self.assertEqual(contract.reader_facts(main_of(f"<article>{block}</article>"))["linkHeavy"], ["routes 100%"])
        self.assertEqual(contract.reader_facts(main_of(f"<article><nav>{block}</nav></article>"))["linkHeavy"], [])


class TestVoice(unittest.TestCase):
    """Measure section names and taglines."""

    def test_section_and_tagline_are_paired(self):
        """The words and beats of a French tagline are counted without its spaced punctuation."""
        section = '<section class="guide-row"><h2>Vos questions</h2><div><p class="tagline">Une idée ? Écrivez.</p></div></section>'
        self.assertEqual(contract.story_sections(main_of(section)), [
            {"name": "Vos questions", "nameWords": 2, "tagline": "Une idée ? Écrivez.", "taglineWords": 3, "beats": 2}])

    def test_missing_tagline_is_visible_to_lean(self):
        """A section without a tagline is recorded with zero words."""
        self.assertEqual(contract.story_sections(main_of('<section class="guide-row"><h2>A</h2></section>'))[0]["taglineWords"], 0)


class TestTaglines(unittest.TestCase):
    """Wrap a tagline between its sentences."""

    def test_each_beat_stays_together(self):
        """The words are unchanged, and a French question mark ends a beat."""
        html = page_rewrites.rewrite_body('<p class="tagline">Une idée ? Écrivez. Zen 4.</p>', "contact", "/fr/contact/")
        self.assertEqual(html.count('class="beat"'), 3)
        self.assertEqual(contract.Tree(html).root.text(), "Une idée ? Écrivez. Zen 4.")


class TestLinks(unittest.TestCase):
    """Count links and find unusable ones."""

    def test_unnamed_links(self):
        """A link needs text, a label or a described image."""
        root = contract.Tree('<a href="/a/"><img src=x alt=""></a><a href="/b/"><img src=x alt="B"></a><a href="/c/" aria-label="C"></a><a href="/d/">D</a>').root
        self.assertEqual(contract.unnamed_links(root), ["/a/"])

    def test_inbound_links_ignore_the_page_itself(self):
        """Fragments and queries lead to the same page."""
        links = contract.page_links(contract.Tree('<a href="/b/#x"></a><a href="/b/?q"></a>').root, "https://beonux.com/")
        pages = {"https://beonux.com/": {"links": links}, "https://beonux.com/b/": {"links": {"https://beonux.com/b/"}}}
        self.assertEqual(contract.inbound_counts(pages), {"https://beonux.com/": 0, "https://beonux.com/b/": 1})


class TestSearchMetadata(unittest.TestCase):
    """Publish the trail and social language a visitor sees."""

    HEAD = '<script type="application/ld+json">{"@graph": []}</script>'

    def test_visible_trail_becomes_structured_data(self):
        """The current page name is read from the page. A page without a trail is unchanged."""
        trail = '<nav class="crumbs" aria-label="x"><a href="/">Beonux</a><span aria-current="page">Mac &amp; PC</span></nav>'
        head = page_rewrites.add_breadcrumbs(self.HEAD, trail, "https://beonux.com/", "https://beonux.com/a/")
        self.assertIn('"name": "Mac & PC", "item": "https://beonux.com/a/"', head)
        self.assertEqual(page_rewrites.add_breadcrumbs(self.HEAD, "", "h", "c"), self.HEAD)

    def test_social_metadata_replaces_the_generated_type(self):
        """One type and one locale remain."""
        head = page_rewrites.rewrite_social('<meta property="og:type" content="article"><meta property="og:locale" content="en_GB">', True)
        self.assertEqual(head.count('property="og:type"'), 1)
        self.assertNotIn("article", head)
        self.assertIn('property="og:locale" content="fr_FR"', head)


class TestReleaseNotice(unittest.TestCase):
    """Give a reader who likes Beonux one way to hear about the first image."""

    def test_opening_and_usb_pages_lead_to_the_notice(self):
        """Both languages offer the action, and it lands on the release feed."""
        self.assertIn('href="{{locale_path}}release/#notify"', (ROOT / "_layouts/index.html").read_text())
        for folder, prefix in (("content", ""), ("content/fr", "/fr")):
            self.assertIn(f"]({prefix}/release/#notify)", (ROOT / folder / "live-usb.md").read_text())
            notice = (ROOT / folder / "release.md").read_text().split('id="notify"')[1].split("</section>")[0]
            self.assertIn("releases.atom", notice)
            self.assertIn("beonux-iso/releases)", notice)


class TestEditorialSignOff(unittest.TestCase):
    """Keep a named person behind the text of each language."""

    def test_each_language_names_its_reviewer(self):
        """A page may drop its pending note only when the record names a reviewer and a day."""
        record = (ROOT / "docs/CONTENT-SCORECARD.md").read_text(encoding="utf-8")
        for language, page, pending in (("English", "content/press.md", "is pending before publication"),
                                        ("French", "content/fr/press.md", "reste à faire avant publication")):
            signed = re.search(rf"^\| {language} \| \w[^|]+ \| \d{{4}}-\d\d-\d\d \| `\w{{7}}` \|$", record, re.MULTILINE)
            self.assertNotEqual(bool(signed), pending in (ROOT / page).read_text(encoding="utf-8"), language)


class TestAccessibilityRecord(unittest.TestCase):
    """Keep a person's screen reader test recent."""

    def test_record_is_under_90_days_old(self):
        """The record names the day of the last test, which is neither old nor in the future."""
        record = (ROOT / "docs/ACCESSIBILITY-RECORD.md").read_text(encoding="utf-8")
        tested = date.fromisoformat(re.search(r"^Last tested: (\S+)$", record, re.MULTILINE)[1])
        self.assertIn((date.today() - tested).days, range(90), "Repeat docs/ACCESSIBILITY-RECORD.md")


if __name__ == "__main__":
    unittest.main()
