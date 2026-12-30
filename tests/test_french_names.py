"""System Settings has one French name, the one that the system shows."""

import re
import unittest
from pathlib import Path

PAGES = Path(__file__).resolve().parents[1] / "content/fr"
# "Réglages Système" is what a Mac calls it.
OTHER = re.compile(r"réglages\s+système", re.IGNORECASE)


class FrenchNames(unittest.TestCase):
    """The French pages use the words that a reader finds on the screen."""

    def test_french_pages_call_system_settings_as_the_system_does(self):
        """No French page calls Paramètres système by its name on a Mac."""
        pages = sorted(PAGES.glob("*.md"))
        self.assertTrue(pages)
        self.assertEqual([page.name for page in pages if OTHER.search(page.read_text(encoding="utf-8"))], [])


if __name__ == "__main__":
    unittest.main()
