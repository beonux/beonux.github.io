"""Keep printed pages on A4, in the golden ratio, without the parts that only work on a screen."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "styles/z-print.css").read_text(encoding="utf-8")
SHEET = (210, 297)


def light(colour: str) -> float:
    """Return the relative luminance of a colour, as WCAG 2.2 defines it."""
    parts = [int(colour[at : at + 2], 16) / 255 for at in (0, 2, 4)]
    red, green, blue = (part / 12.92 if part <= 0.04045 else ((part + 0.055) / 1.055) ** 2.4 for part in parts)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(one: str, two: str) -> float:
    """Return the contrast of two colours."""
    low, high = sorted((light(one), light(two)))
    return (high + 0.05) / (low + 0.05)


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

    def test_every_ink_of_a_printed_page_reaches_seven_to_one(self) -> None:
        """The printed page is white. The lines between rows are no text."""
        for colour in set(re.findall(r"[ {]color: #([0-9a-f]{6}|[0-9a-f]{3})\b", CSS)):
            whole = colour if len(colour) == 6 else "".join(2 * digit for digit in colour)
            with self.subTest(colour=colour):
                self.assertGreaterEqual(contrast(whole, "ffffff"), 7)


if __name__ == "__main__":
    unittest.main()
