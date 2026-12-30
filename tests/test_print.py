"""Keep printed pages on A4, in the golden ratio, without the parts that only work on a screen."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "styles/z-print.css").read_text(encoding="utf-8")
SHEET = (210, 297)


class TestPaper(unittest.TestCase):
    """The sheet, its margins and what stays off it."""

    def test_text_and_margins_follow_the_golden_ratio(self) -> None:
        """Text block and margins follow the golden ratio on an A4 sheet."""
        found = re.search(r"@page \{\s*size: A4 portrait;\s*margin: ([\d.]+)mm ([\d.]+)mm ([\d.]+)mm;", CSS)
        self.assertIsNotNone(found)
        top, side, bottom = map(float, found.groups())
        width, height = SHEET[0] - 2 * side, SHEET[1] - top - bottom
        self.assertAlmostEqual(height / width, 1.618, places=2)
        self.assertAlmostEqual(bottom / top, 1.618, delta=0.01)

    def test_screen_parts_stay_off_the_paper(self) -> None:
        """Menus, buttons, forms and demonstrations are not printed."""
        hidden = re.search(r":is\(#paper,(.*?)\) \{ display: none !important; \}", CSS, re.DOTALL)
        self.assertIsNotNone(hidden)
        names = {name.strip() for name in hidden.group(1).split(",")}
        self.assertLessEqual({".site-footer", ".chapter-nav", ".movement", ".boot-study", ".btn", "main form", "main button"}, names)

    def test_nothing_is_cut(self) -> None:
        """Rows, figures and commands stay whole, and a title never ends a page."""
        for rule in (r"tr, figure[^}]*break-inside: avoid", r"h1, h2, h3, h4, caption[^}]*break-after: avoid", r"orphans: 3; widows: 3"):
            with self.subTest(rule=rule):
                self.assertRegex(CSS, rule)


if __name__ == "__main__":
    unittest.main()
