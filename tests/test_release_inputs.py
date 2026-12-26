"""Tests for the files a release is built and published from."""
import html
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FACE = re.compile(r"@font-face\s*\{[^}]*?-latin\.woff2[^}]*?unicode-range:\s*([^;]+);")
LINE_LIMIT = 500


def covered(ranges):
    """Expand a CSS unicode-range into code points."""
    points = set()
    for part in ranges.split(","):
        first, _, last = part.strip().removeprefix("U+").partition("-")
        points.update(range(int(first, 16), int(last or first, 16) + 1))
    return points


def visible_text(page):
    """Drop scripts, styles and tags."""
    page = re.sub(r"<(script|style)\b.*?</\1>", " ", page, flags=re.DOTALL)
    return html.unescape(re.sub(r"<[^>]+>", " ", page))


class TestFonts(unittest.TestCase):
    """Keep every page on the small font files."""

    def test_every_character_on_the_site_is_in_the_small_fonts(self):
        """One missing arrow makes the browser fetch a 350 KB font."""
        faces = FACE.findall("".join(p.read_text() for p in sorted((ROOT / "styles").glob("*.css"))))
        self.assertEqual(len(faces), 5)
        small = set.intersection(*map(covered, faces))
        pages = [p for p in sorted((ROOT / "public").rglob("*.html")) if p.parent.name != "fonts"]
        self.assertTrue(pages, "build the site first")
        for page in pages:
            with self.subTest(page=str(page.relative_to(ROOT))):
                self.assertEqual({c for c in visible_text(page.read_text()) if ord(c) not in small}, set())


class TestSources(unittest.TestCase):
    """Hold the source files to the portfolio limits."""

    def test_no_stylesheet_script_or_template_is_over_the_limit(self):
        """A file past 500 lines is split by purpose."""
        files = [p for folder, pattern in (("styles", "*.css"), ("scripts", "*.py"), ("tests", "*.py"), ("_layouts", "*.js"), ("_layouts", "*.html"))
                 for p in (ROOT / folder).rglob(pattern)]
        self.assertGreater(len(files), 20)
        self.assertEqual([p.name for p in files if len(p.read_text().splitlines()) > LINE_LIMIT], [])

    def test_tools_are_locked_to_exact_versions(self):
        """The build never fetches a tool the lockfile does not name."""
        tools = json.loads((ROOT / "tools/package.json").read_text())["devDependencies"]
        lock = json.loads((ROOT / "tools/package-lock.json").read_text())["packages"]
        for name, version in tools.items():
            self.assertRegex(version, r"^\d+\.\d+\.\d+$")
            self.assertEqual(lock["node_modules/" + name]["version"], version)
        self.assertEqual([k for k, v in lock.items() if k and not v.get("integrity")], [])
        recipes = [ROOT / "Makefile", *(ROOT / ".github/workflows").glob("*.yml")]
        self.assertEqual([p.name for p in recipes if "npx" in p.read_text()], [])


if __name__ == "__main__":
    unittest.main()
