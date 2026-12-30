"""Tests for where the pictures of the site come from: cloudcdn.pro, and nowhere else."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOWN = re.compile(
    r"""<(?:img|source|video|link)\b[^>]*?\s(?:src|srcset|poster|imagesrcset)="([^"]+)"|:image" content="([^"]+)"|url\(["']?([^"')]+)""",
    re.IGNORECASE,
)
PICTURE = re.compile(r"\.(?:png|jpe?g|webp|gif|avif|svg)\b", re.IGNORECASE)


def shown(text: str) -> list[str]:
    """Return the addresses of the pictures that a page or a style sheet shows."""
    found = ("".join(parts) for parts in SHOWN.findall(text))
    return [address for one in found for address in re.split(r",\s+", one) if PICTURE.search(address) and not address.startswith("data:")]


class TestPictureHosts(unittest.TestCase):
    """A picture on the address of a site itself is a fault."""

    def test_every_picture_shown_comes_from_cloudcdn(self) -> None:
        """Until 30 December 2026 the handbook showed three of its own, and an old one whenever a page was shared."""
        files = [*(ROOT / "public").rglob("*.html"), *(ROOT / "public").rglob("*.css")]
        self.assertTrue(files, "build the site first")
        wrong = {address for file in files for address in shown(file.read_text(encoding="utf-8"))}
        self.assertEqual(sorted(address for address in wrong if not address.startswith("https://cloudcdn.pro/")), [])

    def test_a_picture_is_seen_in_each_place_that_shows_one(self) -> None:
        """A place that the search above misses would never be checked."""
        text = """<img alt="" src="/a.png"><source srcset="/b.webp 1x, /c.webp 2x"><meta property="og:image" content="/d.jpg">
        body { background: url('/e.svg') } <img src="data:image/svg+xml,.svg"><a href="/f.svg">file</a>"""
        self.assertEqual(shown(text), ["/a.png", "/b.webp 1x", "/c.webp 2x", "/d.jpg", "/e.svg"])


if __name__ == "__main__":
    unittest.main()
