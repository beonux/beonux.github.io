"""Check the scores that decide whether a page is easy to read."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from support import load

readability = load("readability")
AUDIT = load("check-readability-and-layout")


def read(inner, lang="en"):
    """Extract the prose of one page."""
    parser = readability.PageTextExtractor()
    parser.feed(f'<html lang="{lang}"><body><p>Outside.</p><main>{inner}</main><p>After.</p></body></html>')
    return parser


class TestScores(unittest.TestCase):
    """Count syllables, sentences and passive verbs."""

    def test_silent_endings_add_no_syllable(self):
        """Silent endings do not count, and no word has fewer than one."""
        for count, words in (
            (
                readability.count_syllables_en,
                {"": 0, "42": 0, "the": 1, "table": 2, "gate": 1, "computer": 3, "started": 1, "yellow": 2, "area": 2, "eye": 1},
            ),
            (
                readability.count_syllables_fr,
                {
                    "": 0,
                    "42": 0,
                    "une": 1,
                    "duo": 1,
                    "parlent": 1,
                    "tables": 1,
                    "bureau": 2,
                    "système": 2,
                    "simple": 1,
                    "données": 2,
                    "cent": 1,
                    "idée": 2,
                    "amie": 2,
                    "duel": 1,
                    "essuient": 2,
                },
            ),
        ):
            for word, expected in words.items():
                with self.subTest(rule=count.__name__, word=word):
                    self.assertEqual(count(word), expected)

    def test_versions_and_addresses_do_not_end_a_sentence(self):
        """A dot inside a number or a domain name is not a full stop."""
        self.assertEqual(
            readability.split_sentences(" Get 0.0.1  from beonux.com. Then start! ... "), ["Get 0.0.1 from beonux.com.", "Then start!"]
        )
        self.assertEqual(readability.split_sentences("  "), [])

    def test_ease_follows_the_published_formulas(self):
        """Six one-syllable words score 206.835 - 1.015 x 6 - 84.6 in English, and 207 - 1.015 x 3 - 73.6 for three in French."""
        self.assertEqual(readability.reading_ease(["The cat sat on the mat."], "en"), (116.1, 6.0, 6, 0.0))
        self.assertEqual(readability.reading_ease(["Un bon vin."], "fr"), (130.4, 3.0, 3, 0.0))
        self.assertEqual(readability.reading_ease(["Ils parlent."], "fr"), (131.4, 2.0, 2, 0.0))
        self.assertEqual(readability.reading_ease([], "en"), (100.0, 0.0, 0, 0.0))

    def test_passive_sentences_are_counted_in_each_language(self):
        """Half of the sentences are passive. One without words is left out of the length."""
        self.assertEqual(readability.reading_ease(["The file is stored here.", "You keep it."], "en")[3], 50.0)
        self.assertEqual(readability.reading_ease(["Le fichier est installé ici.", "Vous le gardez."], "fr")[3], 50.0)
        self.assertEqual(readability.reading_ease(["Go now.", "..."], "en")[2], 2)


class TestExtraction(unittest.TestCase):
    """Read the prose inside the main landmark, and nothing else."""

    def test_only_prose_in_main_is_read(self):
        """Code, labels and empty blocks are left out."""
        page = read(
            '<h1>Title</h1><p class="lead">First <b>words</b>.</p><pre><b>code</b></pre>'
            '<p class="eyebrow">Label</p><h2> </h2><p> </p><p>Last.</p>',
            "fr-FR",
        )
        self.assertEqual(page.paragraphs, [("lead", "First words."), ("", "Last.")])
        self.assertEqual((page.lang, page.headings, page.h1_count, page.main_count), ("fr", ["Title"], 1, 1))

    def test_a_picture_in_skipped_content_does_not_hide_the_rest(self):
        """An image has no end tag, so it must not keep the reader skipping."""
        page = read('<nav><img src="a.svg" alt=""><p>Menu</p><a href="/">Home</a></nav><p>Read me.</p>')
        self.assertEqual(page.paragraphs, [("", "Read me.")])
        page = read('<p class="eyebrow">Label</p><h2 class="term">Term</h2><kbd><p>Key</p></kbd><p>Read me.</p></h2>loose')
        self.assertEqual((page.paragraphs, page.headings), ([("", "Read me.")], []))

    def test_the_template_to_blame_is_named(self):
        """The class of a block says which template made it."""
        for inner, layout in (('<div class="hero"></div>', "index"), ('<div class="error-code"></div>', "404"), ("<div></div>", "doc")):
            with self.subTest(layout=layout):
                self.assertEqual(read(inner).layout_hint, f"_layouts/{layout}.html")


class TestWritingBudget(unittest.TestCase):
    """Each limit of the writing budget is reported by name."""

    def test_plain_copy_passes(self):
        """Short sentences break no rule."""
        page = read("<h1>Start</h1><p>Plug in the stick. Turn on your laptop.</p>")
        self.assertEqual(AUDIT.copy_failures(AUDIT.measure_copy(page), page.lang), [])
        self.assertEqual(AUDIT.structure_failures(page), [])

    def test_each_limit_is_reported(self):
        """One text that breaks every rule, and one page without prose."""
        endless = "Organisational responsibilities are documented comprehensively " + "notwithstanding considerations " * 26 + ". "
        page = read(f"<p>{endless * 5}</p>")
        reported = " ".join(message for message, _source in AUDIT.copy_failures(AUDIT.measure_copy(page), "en"))
        for name in ("reading-ease", "max-sentence", "paragraph 5", "opening-answer", "passive-voice"):
            with self.subTest(rule=name):
                self.assertIn(name, reported)
        self.assertIn("opening-answer 0w", str(AUDIT.copy_failures(AUDIT.measure_copy(read("")), "en")))

    def test_copy_on_the_limit_passes_and_beyond_it_fails(self):
        """Each limit is tried on both sides."""
        copy = {"reading_ease": 60.0, "max_sentence": 19, "long_sents": [], "max_para_sents": 4, "opening_words": 50, "passive_pct": 15.0}
        self.assertEqual(AUDIT.copy_failures(copy | {"opening_words": 1}, "en") + AUDIT.copy_failures(copy, "en"), [])
        for name, value in (
            ("reading_ease", 59.9),
            ("max_sentence", 20),
            ("max_para_sents", 5),
            ("opening_words", 51),
            ("opening_words", 0),
            ("passive_pct", 15.1),
        ):
            with self.subTest(name=name, value=value):
                self.assertEqual(len(AUDIT.copy_failures(copy | {name: value}, "en")), 1)
        page = read(f"<p>{'go ' * 18}now. {'go ' * 19}now.</p>")
        self.assertEqual([words for words, _sentence in AUDIT.measure_copy(page)["long_sents"]], [20])

    def test_headings_and_landmarks_are_counted(self):
        """Two main headings and two main landmarks are two faults."""
        page = read("<h1>A</h1><h1>B</h1></main><main>")
        self.assertEqual([message for message, _source in AUDIT.structure_failures(page)], ["main-count=2", "h1-count=2"])

    def test_a_kept_report_that_is_out_of_date_fails(self):
        """The check used to write the report again itself, so nobody saw an old one. Pixels differ between computers, and do not count."""
        row = {"route": "/", "lang": "en", "layout": "a", "failures": [], "responsible": [], "long_sents": [], "browser": {}}
        row |= {"reading_ease": 80.1, "max_sentence": 9, "max_para_sents": 2, "opening_words": 5, "passive_pct": 0.0}
        with tempfile.TemporaryDirectory() as folder:
            report = Path(folder, "report.md")

            def answer(option, ease):
                """The status and the words of the command, for a page that is this easy to read."""
                said = io.StringIO()
                with (
                    mock.patch.object(AUDIT, "audit_pages", return_value=[row | {"reading_ease": ease}]),
                    mock.patch("sys.argv", ["check", "--public", folder, option, str(report)]),
                    contextlib.redirect_stdout(said),
                ):
                    return AUDIT.main(), said.getvalue()

            self.assertEqual(answer("--baseline", 80.1)[0], 0)
            report.write_text(report.read_text(encoding="utf-8").replace("| n/a |", "| y=1..2 |"), encoding="utf-8")
            self.assertEqual(answer("--kept", 80.1)[0], 0)
            status, said = answer("--kept", 79.0)
        self.assertEqual(status, 1)
        self.assertIn("report.md is out of date for: /. Run: make quality", said)


if __name__ == "__main__":
    unittest.main()
