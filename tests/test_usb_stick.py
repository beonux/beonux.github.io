"""Tests for the steps that start Beonux from a USB stick."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# The unpacked image of 0.0.1, measured by beonux-core on 31 December 2026.
IMAGE_BYTES = 10_285_535_232
STICK = re.compile(r"(?:USB stick|[Cc]lé USB)\D{0,40}?(\d+)\s*G[Bo]")


class TestUsbStick(unittest.TestCase):
    """Refuse a step that stops a person at the start."""

    def test_every_named_stick_holds_the_whole_image(self) -> None:
        """Each page that names a size for the stick names one that the image fits on."""
        named = 0
        for page in sorted((ROOT / "content").rglob("*.md")):
            for size in STICK.findall(page.read_text(encoding="utf-8")):
                named += 1
                self.assertGreater(int(size) * 10**9, IMAGE_BYTES, page)
        self.assertGreaterEqual(named, 2)

    def test_the_first_password_stands_on_the_page_in_both_languages(self) -> None:
        """A person who starts from the stick meets a password question, so the page answers it."""
        for folder in ("content", "content/fr"):
            text = (ROOT / folder / "live-usb.md").read_text(encoding="utf-8")
            self.assertTrue("`beonux`" in text, folder)

    def test_every_page_speaks_of_one_image_only(self):
        """A reader who looks for a second file finds none: 0.0.1 holds the image for x86-64-v3 and no other."""
        pages = sorted((ROOT / "content").rglob("*.md"))
        self.assertGreater(len(pages), 50)
        self.assertEqual([str(page.relative_to(ROOT)) for page in pages if "znver4" in page.read_text(encoding="utf-8")], [])
