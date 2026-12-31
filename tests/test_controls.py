"""Tests for the controls: they follow docs/CONTROLS.md of beonux-common, as every window of Beonux does."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def light(colour: str) -> float:
    """Return how light a colour such as #0D0D18 is, as WCAG reckons it."""
    parts = [int(colour[at : at + 2], 16) / 255 for at in (1, 3, 5)]
    red, green, blue = (part / 12.92 if part <= 0.03928 else ((part + 0.055) / 1.055) ** 2.4 for part in parts)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(one: str, other: str) -> float:
    """Return the contrast of two colours, from 1 to 21."""
    dark, bright = sorted((light(one), light(other)))
    return (bright + 0.05) / (dark + 0.05)


class TestControls(unittest.TestCase):
    """The three rules that a program can judge."""

    def test_the_line_of_a_control_can_be_seen_on_every_ground(self) -> None:
        """WCAG 1.4.11 asks for 3 to 1. The light website had 2.75 until 30 December 2026."""
        css = (ROOT / "styles/1-foundation.css").read_text(encoding="utf-8")
        found = {name: re.findall(rf"--{name}: (#[0-9A-Fa-f]{{6}});", css) for name in ("line", "bg", "surface")}
        self.assertEqual([len(colours) for colours in found.values()], [3, 3, 3], "light, dark, and dark by the system")
        for line, *grounds in zip(*found.values(), strict=True):
            for ground in grounds:
                self.assertGreaterEqual(contrast(line, ground), 3, f"{line} on {ground}")

    def test_every_colour_of_text_reaches_seven_to_one(self) -> None:
        """WCAG 1.4.6, level AAA, in each look. The quiet text of the light one had 5.49 until 31 December 2026."""
        css = (ROOT / "styles/1-foundation.css").read_text(encoding="utf-8")
        looks = [dict(re.findall(r"--([a-z-]+): (#[0-9A-Fa-f]{6});", part)) for part in css.split("--bg:")[1:4]]
        grounds = re.findall(r"--bg: (#[0-9A-Fa-f]{6});", css)
        self.assertEqual(len(grounds), 3, "light, dark, and dark by the system")
        for ground, look in zip(grounds, looks, strict=True):
            for name in ("ink", "ink-soft", "ink-muted", "accent"):
                for under in (ground, look["bg-soft"], look["surface"], look["surface-soft"]):
                    self.assertGreaterEqual(contrast(look[name], under), 7, f"--{name} {look[name]} on {under}")
            self.assertGreaterEqual(contrast(look["accent-ink"], look["accent-fill"]), 7, "the words on the main button")

    def test_no_page_has_two_main_buttons(self) -> None:
        """One button at the most says what to do next."""
        pages = sorted((ROOT / "public").rglob("index.html"))
        self.assertTrue(pages, "build the site first")
        for page in pages:
            with self.subTest(page.parent.name):
                main = re.findall(r'class="[^"]*\bbtn-primary\b', page.read_text(encoding="utf-8"))
                self.assertLessEqual(len(main), 1)

    def test_a_control_shows_a_press_and_does_not_fade_when_it_is_off(self) -> None:
        """Both states change the ground and the line, never the opacity."""
        css = (ROOT / "styles/a-controls.css").read_text(encoding="utf-8")
        self.assertRegex(css, r":active \{ border-color: var\(--accent\)")
        self.assertRegex(css, r"button:disabled[^{]*\{ border-color: [^}]*background: none;")
        every = "".join(path.read_text(encoding="utf-8") for path in (ROOT / "styles").glob("*.css"))
        self.assertNotRegex(every, r":disabled[^{]*\{[^}]*opacity")


if __name__ == "__main__":
    unittest.main()
