"""Tests for the site catalogues, image publication and homepage answers."""

import re
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import cdn_assets
import page_rewrites
import site_messages


class TestSiteMessages(unittest.TestCase):
    """Hold every template to the catalogues of the published languages."""

    def test_catalogues_match_the_site_languages(self):
        """Each configured locale has a catalogue, and no other exists."""
        locales = tomllib.loads((ROOT / "ssg.toml").read_text())["i18n"]["locales"]
        self.assertEqual(sorted(site_messages.load_messages()), sorted(locales))

    def test_templates_use_exactly_the_catalogued_keys(self):
        """No placeholder lacks text, no text is unused and no language branch is inline."""
        source = "".join(path.read_text() for path in sorted((ROOT / "_layouts").rglob("*.html")))
        used = {f"{section}.{key}" for section, key in site_messages.PLACEHOLDER.findall(source)}
        self.assertEqual(used, site_messages.message_keys(site_messages.load_messages()["en"]))
        self.assertNotIn("{{#if fr_current}}", source)

    def test_missing_translation_fails(self):
        """A key present in one language only is an error."""
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "en.toml").write_text('[a]\nb = "B"\nc = "C"\n')
            Path(folder, "fr.toml").write_text('[a]\nb = "B"\n')
            with self.assertRaisesRegex(ValueError, "a.c"):
                site_messages.load_messages(Path(folder))

    def test_unknown_placeholder_fails(self):
        """A misspelt key stops the build."""
        self.assertEqual(site_messages.fill_messages("<b>[[a.b]]</b>", {"a": {"b": "B"}}), "<b>B</b>")
        with self.assertRaises(KeyError):
            site_messages.fill_messages("[[a.x]]", {"a": {"b": "B"}})


class TestImages(unittest.TestCase):
    """Keep images on the CDN, each with a source."""

    def test_check_reports_self_hosted_and_unknown_images(self):
        """Both kinds of mistake are found in HTML and CSS."""
        with tempfile.TemporaryDirectory() as folder:
            public = Path(folder)
            (public / "good.html").write_text(f'<img src="{cdn_assets.BASE}system/desktop-dark-800-0.0.1.webp">')
            self.assertEqual(cdn_assets.check(public), [])
            (public / "a.html").write_text(f'<img src="{cdn_assets.BASE}absent-0.0.1.webp" srcset="/images/x.webp 1w, /images/y.webp 2w">')
            (public / "b.css").write_text('a{background:url("/images/z.svg")}')
            problems = "\n".join(cdn_assets.check(public))
            for expected in ("absent-0.0.1.webp: no source", "/images/x.webp", "/images/y.webp", "/images/z.svg"):
                self.assertIn(expected, problems)

    def test_stage_never_replaces_a_published_image(self):
        """A second run is harmless, while changed content needs a new version."""
        with tempfile.TemporaryDirectory() as folder:
            public, target = Path(folder, "public"), Path(folder, "cdn")
            public.mkdir()
            (public / "a.html").write_text(f'<img src="{cdn_assets.BASE}system/desktop-dark-800-0.0.1.webp">')
            cdn_assets.stage(public, target)
            cdn_assets.stage(public, target)
            published = target / "system/desktop-dark-800-0.0.1.webp"
            self.assertEqual(published.read_bytes(), (ROOT / "images/system/desktop-dark-800.webp").read_bytes())
            published.write_bytes(b"other")
            with self.assertRaises(SystemExit):
                cdn_assets.stage(public, target)


class TestAnswers(unittest.TestCase):
    """Publish only the answers a visitor can read."""

    HEAD = '<script type="application/ld+json">{"@graph": []}</script>'

    def test_visible_answer_becomes_structured_data(self):
        """The question text, its link and its answer are read from the page."""
        questions = page_rewrites.guide_questions(
            '<li><a data-guide-question="" href="/x/">Why <b>so</b>?</a><p>Because.</p></li><p>Later.</p>'
        )
        self.assertEqual(questions, [{"title": "Why so?", "url": "/x/", "answer": "Because."}])
        head = page_rewrites.add_questions(self.HEAD, questions, "https://beonux.com/")
        self.assertIn('"name": "Why so?"', head)
        self.assertIn('"text": "Because."', head)
        self.assertEqual(page_rewrites.add_questions(self.HEAD, [], "https://beonux.com/"), self.HEAD)

    def test_search_knows_each_guide_section(self):
        """A section is found by its heading and opened at its place on the page."""
        html = (
            '<section class="guide-row comparison" id="mini">\n<h2>iMac &amp; <b>mini</b></h2></section>'
            '<section class="other" id="x"><h2>Not a guide</h2></section>'
        )
        self.assertEqual(page_rewrites.guide_sections(html, "/mac/"), [{"title": "iMac & mini", "url": "/mac/#mini"}])

    def test_unanswered_question_fails(self):
        """A question without its answer stops the build."""
        with self.assertRaisesRegex(ValueError, "Why"):
            page_rewrites.guide_questions('<a data-guide-question="" href="/x/">Why?</a>')


class TestLinks(unittest.TestCase):
    """Avoid links that die when a release branch is deleted."""

    def test_pages_do_not_link_to_release_branches(self):
        """Guides link to main or to a fixed commit."""
        for folder in ("content", "_layouts", "i18n"):
            for path in sorted((ROOT / folder).rglob("[!.]*.*")):
                self.assertIsNone(re.search(r"github\.com/\S+/(?:blob|tree)/feat/", path.read_text()), path)


class TestLaptopScene(unittest.TestCase):
    """Let the laptop, the main picture of the Intel Mac pages, load before the hidden screens."""

    def test_only_the_hidden_screens_load_later(self):
        """The laptop and the first screen load at once. The two screens behind it wait, and so does the laptop of the other look."""
        scene = (ROOT / "_layouts/partials/device-scene.html").read_text()
        images = re.findall(r"<img [^>]*>", scene)
        lazy = re.findall(r'shot-(\w+)"[^>]*><img [^>]*loading="lazy"', scene)
        self.assertEqual((len(images), lazy), (5, ["desktop", "light"]))
        self.assertEqual(scene.count('loading="lazy"'), 3)


if __name__ == "__main__":
    unittest.main()
