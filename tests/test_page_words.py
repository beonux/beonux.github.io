"""The same words on every page: NVIDIA cards, and the apostrophe."""

# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAID = {"en": "NVIDIA cards are not supported yet.", "fr": "Les cartes NVIDIA ne sont pas encore prises en charge."}
# What a computer reads and not a person: code, tags, addresses and the names of places on a page.
QUIET = re.compile(
    r"```.*?```|`[^`\n]*`|</?[a-z][^>\n]*>|\]\([^)\n]*\)|https?://[^\s)]+|^(?:\w+_id|slug\w*|url|canonical) *:[^\n]*$",
    re.DOTALL | re.MULTILINE,
)
STRAIGHT = re.compile(r"[^\W\d_]'[^\W\d_]")


def pages():
    """Give each page of ours with its language and text. A copied manual keeps the words of its own repository."""
    for path in sorted((ROOT / "content").rglob("*.md")):
        if "manuals" not in path.parent.parts:
            yield path.relative_to(ROOT), "fr" if "fr" in path.parent.parts else "en", path.read_text(encoding="utf-8")


class TestPageWords(unittest.TestCase):
    """What every page says in the same way."""

    def test_a_page_that_names_nvidia_says_that_its_cards_are_not_supported(self):
        """One sentence, decided by the owner on 1 January 2027, in both languages."""
        seen = {"en": 0, "fr": 0}
        for name, language, text in pages():
            if "NVIDIA" in text:
                seen[language] += 1
                self.assertIn(SAID[language], text, name)
                self.assertNotRegex(text, r"NVIDIA.s own driver|pilote de NVIDIA", name)
        self.assertGreater(seen["en"], 0)
        self.assertEqual(seen["en"], seen["fr"])

    def test_no_sentence_holds_a_straight_apostrophe(self):
        """A straight one belongs in code. In a sentence it is the curved one."""
        for name, _, text in pages():
            with self.subTest(page=name):
                self.assertEqual(STRAIGHT.findall(QUIET.sub("", text)), [])


if __name__ == "__main__":
    unittest.main()
