# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Check the copyright line in the footer of every built page."""

import unittest
from pathlib import Path

PUBLIC = Path(__file__).resolve().parents[1] / "public"
AUTHOR = '<a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>'
LINES = {
    "en": f"© Copyright 2026 - 2027 - {AUTHOR}. Code under MIT or Apache-2.0.",
    "fr": f"© Copyright 2026 - 2027 - {AUTHOR}. Code sous licence MIT ou Apache-2.0.",
}


class FooterTest(unittest.TestCase):
    """The owner's wording, in the page's own language."""

    def test_every_page_carries_the_copyright_line(self) -> None:
        """Each page has the line once; the two typeface samples have no footer."""
        pages = [p for p in PUBLIC.rglob("*.html") if p.parent != PUBLIC / "fonts"]
        self.assertGreaterEqual(len(pages), 24)
        for page in pages:
            route = page.relative_to(PUBLIC)
            language = "fr" if route.parts[0] == "fr" else "en"
            with self.subTest(page=str(route)):
                self.assertEqual(page.read_text(encoding="utf-8").count(LINES[language]), 1)


if __name__ == "__main__":
    unittest.main()
