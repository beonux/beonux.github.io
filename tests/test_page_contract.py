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

    def test_a_short_linked_line_is_not_a_block_of_prose(self):
        """Eight words make a line that a reading mode should have kept."""
        for count, found in ((7, 0), (8, 1)):
            block = f'<ul><li><a href="/x/">{"word " * count}</a></li></ul>'
            self.assertEqual(len(contract.reader_facts(main_of(f"<article>{block}</article>"))["linkHeavy"]), found, count)

    def test_link_limits_follow_the_kind_of_block(self):
        """A plain block may be a fifth links, and one named as content half. A link within the page weighs less."""

        def share(kind, linked, href="/x/"):
            """Measure a block of 100 letters."""
            words = ("word " * 20)[:99] + "s"
            block = f'<div class="{kind}"><p><a href="{href}">{words[:linked]}</a>{words[linked:]}</p></div>'
            return contract.reader_facts(main_of(f"<article>{block}</article>"))["linkHeavy"]

        for kind, limit in (("routes", 20), ("content", 50)):
            found = [linked for linked in range(4, 100, 5) if share(kind, linked)]
            with self.subTest(kind=kind):
                self.assertTrue(limit <= found[0] <= limit + 5, found)
        self.assertEqual(share("routes", 100, "#top"), ["routes 30%"])

    def test_an_unclosed_element_ends_with_its_parent(self):
        """Text after the paragraph is not part of it."""
        main = main_of("<article><p>One <b>two</p>Three</article>")
        self.assertEqual((main.find("p")[0].text(), main.text()), ("One two", "One two Three"))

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


class TestBuiltPages(unittest.TestCase):
    """Hold the built pages to the reading rules of proofs/BeonuxSiteProofs/Website.lean, before Lean does."""

    @classmethod
    def setUpClass(cls):
        """Read every page that has a main landmark."""
        roots = {
            path.parent.relative_to(ROOT / "public").as_posix(): contract.Tree(path.read_text()).root
            for path in sorted((ROOT / "public").rglob("index.html"))
        }
        cls.pages = {name: root for name, root in roots.items() if root.find("main")}

    def test_reading_mode_keeps_every_page_whole(self):
        """One article holds all prose, and nothing in it is hidden or mostly links."""
        self.assertGreater(len(self.pages), 30)
        for name, root in self.pages.items():
            facts = contract.reader_facts(root.find("main")[0])
            with self.subTest(page=name):
                self.assertEqual([facts[key] for key in ("articles", "outsideWords", "linkHeavy", "hiddenProse")], [1, 0, [], []])

    def test_no_page_is_too_thin_for_a_reading_mode(self):
        """Pages of one app or part are short on purpose, and the list of parts is a list: docs/adr/0020."""
        for name, root in self.pages.items():
            route = name.removeprefix("fr/")
            if route != "404":
                facts = contract.reader_facts(root.find("main")[0])
                with self.subTest(page=name):
                    self.assertGreaterEqual(facts["paragraphs"], 4 if route == "made-of" else 5)
                    self.assertGreaterEqual(facts["articleWords"], 100 if route.startswith(("apps/", "made-of/")) else 150)

    def test_every_built_picture_has_a_description(self):
        """An empty one counts as missing."""
        self.assertEqual(
            {
                name: sources
                for name, root in self.pages.items()
                if (sources := [i.attributes.get("src") for i in root.find("img") if not i.attributes.get("alt")])
            },
            {},
        )

    def test_search_results_show_the_whole_description(self):
        """A shorter one says too little, and a longer one is cut."""
        for name, root in self.pages.items():
            with self.subTest(page=name):
                self.assertTrue(0 < len(root.find("title")[0].text()) <= 60)
                self.assertTrue(110 <= len(contract.contents(root, "description")[0]) <= 160)

    def test_every_link_says_where_it_leads(self):
        """Also those of the footer, on every page."""
        self.assertEqual({name: found for name, root in self.pages.items() if (found := contract.unnamed_links(root))}, {})

    def test_three_other_pages_lead_to_each_page(self):
        """Only the error page and the old address of a page stand alone."""
        home = "https://beonux.com/"
        links = {name: contract.page_links(root, f"{home}{name}/") for name, root in self.pages.items()}
        for name in self.pages:
            if name.split("/")[-1] not in ("404", "pricing"):
                address = home + (f"{name}/" if name != "." else "")
                with self.subTest(page=name):
                    self.assertGreaterEqual(sum(address in found for other, found in links.items() if other != name), 3)

    def test_section_names_stay_short(self):
        """A name has one to eight words, and its tagline one to fourteen in at most three beats."""
        for name, root in self.pages.items():
            for part in contract.story_sections(root.find("main")[0]):
                with self.subTest(page=name, section=part["name"]):
                    self.assertTrue(1 <= part["nameWords"] <= 8 and 1 <= part["taglineWords"] <= 14 and 1 <= part["beats"] <= 3)

    def test_the_contrast_check_finds_every_gallery_label(self):
        """The number that Lean expects is the number of headings and texts under the pictures."""
        expected = re.search(r'route == "/fr/" then (\d+) else 0', (ROOT / "proofs/BeonuxSiteProofs/Website.lean").read_text())
        for name in (".", "fr"):
            cards = [node for node in self.pages[name].find("figure") if "detail-card" in node.classes()]
            labels = [
                child
                for card in cards
                for child in card.find("figcaption")[0].children
                if isinstance(child, contract.Node) and child.tag in ("h3", "p")
            ]
            self.assertEqual(len(labels), int(expected[1]), name)


class TestVoice(unittest.TestCase):
    """Measure section names and taglines."""

    def test_section_and_tagline_are_paired(self):
        """The words and beats of a French tagline are counted without its spaced punctuation."""
        section = '<section class="guide-row"><h2>Vos questions</h2><div><p class="tagline">Une idée ? Écrivez.</p></div></section>'
        self.assertEqual(
            contract.story_sections(main_of(section)),
            [{"name": "Vos questions", "nameWords": 2, "tagline": "Une idée ? Écrivez.", "taglineWords": 3, "beats": 2}],
        )

    def test_other_blocks_with_a_heading_are_left_alone(self):
        """Only the story blocks carry a tagline."""
        self.assertEqual(contract.story_sections(main_of('<section class="other"><h2>A</h2></section>')), [])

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

    def test_links_without_a_name_are_found(self):
        """A link needs text, a label or a described image."""
        root = contract.Tree(
            '<a href="/a/"><img src=x alt=""></a><a href="/b/"><img src=x alt="B"></a><a href="/c/" aria-label="C"></a><a href="/d/">D</a>'
        ).root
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

    def test_each_step_of_the_trail_is_structured_data(self):
        """An app stands below the list of all parts, and a search result says so."""
        trail = '<nav class="crumbs"><a href="/">Beonux</a><a href="/m/#k=a&amp;b=c">Apps</a><span aria-current="page">Clock</span></nav>'
        head = page_rewrites.add_breadcrumbs(self.HEAD, trail, "https://beonux.com/", "https://beonux.com/a/")
        for step in ('"position": 2, "name": "Apps", "item": "https://beonux.com/m/#k=a&b=c"', '"position": 3, "name": "Clock"'):
            self.assertIn(step, head)

    def test_search_facts_name_each_mistake(self):
        """Read the tags by either attribute, and list plain http links and images without words."""
        root = contract.Tree(
            '<head><title>T</title><meta name="description" content="D"><meta property="og:type" content="website"><meta property="og:type"></head>'
            '<main><a href="http://a.test/">a</a><a href="https://b.test/">b</a><a>c</a><img src="x.png"><img><img src="y.png" alt="Y"></main>'
        ).root
        schema = {"@graph": [{"@type": "WebPage", "datePublished": "1", "dateModified": "2"}]}
        facts = contract.search_facts(root, schema, [])
        self.assertEqual((facts["ogTypes"], contract.contents(root, "description")), (["website", ""], ["D"]))
        self.assertEqual((facts["insecureLinks"], facts["imagesWithoutAlt"]), (["http://a.test/"], ["x.png", ""]))
        self.assertEqual((facts["titlesAgree"], facts["crumbs"], facts["visibleTrail"]), (False, [], ""))

    def test_social_metadata_replaces_the_generated_type(self):
        """One type and one locale remain."""
        head = page_rewrites.rewrite_social('<meta property="og:type" content="article"><meta property="og:locale" content="en_GB">', True)
        self.assertEqual(head.count('property="og:type"'), 1)
        self.assertNotIn("article", head)
        self.assertIn('property="og:locale" content="fr_FR"', head)


class TestDownloadCheck(unittest.TestCase):
    """Send a reader only to files that the release has."""

    def test_the_download_steps_name_the_files_of_the_release(self):
        """Both languages use the final names, and no page speaks of the old ISO or its script."""
        for folder in ("content", "content/fr"):
            steps = (ROOT / folder / "release.md").read_text()
            for name in ("SHA256SUMS.asc", "beonux-release.pub", "gpg --verify", "`beonux-v0.0.1.iso.xz`"):
                self.assertIn(name, steps)
        for page in (ROOT / "content").rglob("*.md"):
            self.assertNotRegex(page.read_text(), r"verify-iso|beonux-iso|(?<!beonux-v0\.0\.1)(?<!\s)\.iso\b|\bISO\b(?! \d)", page)


class TestReleaseNotice(unittest.TestCase):
    """Give a reader who likes Beonux one way to hear about the first image."""

    def test_opening_and_usb_pages_lead_to_the_notice(self):
        """Both languages offer the action, and it lands on the release feed."""
        self.assertIn('href="{{locale_path}}release/#notify"', (ROOT / "_layouts/index.html").read_text())
        for folder, prefix in (("content", ""), ("content/fr", "/fr")):
            self.assertIn(f'<a href="{prefix}/release/#notify">', (ROOT / folder / "live-usb.md").read_text())
            notice = (ROOT / folder / "release.md").read_text().split('id="notify"')[1].split("</section>")[0]
            self.assertIn("releases.atom", notice)
            self.assertIn("beonux-core/releases)", notice)


class TestEditorialSignOff(unittest.TestCase):
    """Keep a named person behind the text of each language."""

    def test_each_language_names_its_reviewer(self):
        """A page may drop its pending note only when the record names a reviewer and a day."""
        record = (ROOT / "docs/CONTENT-SCORECARD.md").read_text(encoding="utf-8")
        for language, page, pending in (
            ("English", "content/press.md", "is pending before publication"),
            ("French", "content/fr/press.md", "reste à faire avant publication"),
        ):
            signed = re.search(rf"^\| {language} \| \w[^|]+ \| \d{{4}}-\d\d-\d\d \| `\w{{7}}` \|$", record, re.MULTILINE)
            self.assertNotEqual(bool(signed), pending in (ROOT / page).read_text(encoding="utf-8"), language)


class TestAccessibilityRecord(unittest.TestCase):
    """Keep a person's screen reader test recent."""

    def test_the_accessibility_record_is_under_90_days_old(self):
        """The record names the day of the last test, which is neither old nor in the future."""
        record = (ROOT / "docs/ACCESSIBILITY-RECORD.md").read_text(encoding="utf-8")
        tested = date.fromisoformat(re.search(r"^Last tested: (\S+)$", record, re.MULTILINE)[1])
        self.assertIn((date.today() - tested).days, range(90), "Repeat docs/ACCESSIBILITY-RECORD.md")


if __name__ == "__main__":
    unittest.main()
