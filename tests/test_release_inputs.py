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


class TestFontWeight(unittest.TestCase):
    """Hold the small fonts to what the styles use, so that first visits stay light."""

    LIMIT = 80_000

    def test_small_fonts_stay_small(self):
        """Alternates or unused weights nearly double these files."""
        for font in sorted((ROOT / "fonts").glob("*-latin.woff2")):
            with self.subTest(font=font.name):
                self.assertLess(font.stat().st_size, self.LIMIT)

    def test_styles_use_only_the_weights_the_small_fonts_have(self):
        """A weight outside 400 to 800 would be drawn at the nearest end of the range."""
        css = "".join(path.read_text() for path in sorted((ROOT / "styles").glob("*.css")))
        rules = re.sub(r"@font-face\s*\{[^}]*\}", "", css)
        weights = {int(w) for w in re.findall(r"font(?:-weight)?:\s*(\d{3})\b", rules)}
        self.assertTrue(weights)
        self.assertEqual({w for w in weights if not 400 <= w <= 800}, set())


class TestStandInFont(unittest.TestCase):
    """Text must not move when Beonux Sans replaces the system font."""

    def test_scaled_stand_in_comes_before_the_system_font(self):
        """Both weights are scaled, and every text role falls back to them first."""
        css = (ROOT / "styles/1-foundation.css").read_text()
        faces = re.findall(r'@font-face \{\s*font-family: "Beonux Sans Fallback";[^}]+\}', css)
        self.assertEqual(len(faces), 2)
        for face in faces:
            for setting in ("size-adjust", "ascent-override", "descent-override", "line-gap-override"):
                self.assertIn(setting, face)
        for role in ("sans", "display"):
            self.assertIn(f'--font-{role}: "Beonux Sans", "Beonux Sans Fallback", system-ui', css)


class TestWallpaper(unittest.TestCase):
    """Phones load a wallpaper cut to their size."""

    def test_each_theme_names_the_phone_crop_of_its_own_wallpaper(self):
        """A theme without its crop would leave phones with a blank or mismatched background."""
        css = (ROOT / "styles/1-foundation.css").read_text()
        full = re.findall(r"--page-fold: url\(\"[^\"]+/beonux-fold-(\w+)-0\.0\.1\.webp\"\)", css)
        phone = re.findall(r"--page-fold-phone: url\(\"[^\"]+/beonux-fold-(\w+)-phone-0\.0\.1\.webp\"\)", css)
        self.assertEqual(full, ["light", "dark", "dark"])
        self.assertEqual(phone, full)
        self.assertIn("background-image: var(--page-fold-phone);", css)


class TestTables(unittest.TestCase):
    """A screen reader announces a table by its caption."""

    def test_every_table_has_a_name(self):
        """Markdown tables cannot have a caption, so pages write tables in HTML."""
        pages = sorted((ROOT / "public").rglob("index.html"))
        self.assertTrue(pages, "build the site first")
        for page in pages:
            for table in re.findall(r"<table.*?</table>", page.read_text(), re.DOTALL):
                with self.subTest(page=str(page.relative_to(ROOT))):
                    self.assertRegex(table, r"<caption[^>]*>\s*[^<\s]")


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
