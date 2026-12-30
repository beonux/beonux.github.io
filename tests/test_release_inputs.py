"""Tests for the files a release is built and published from."""

import html
import json
import re
import struct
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


def outlines(path, character):
    """Count the separate outlines of one character in a TrueType file."""
    data = path.read_bytes()
    tables = {}
    for i in range(struct.unpack_from(">H", data, 4)[0]):
        tag, _, offset, _ = struct.unpack_from(">4sIII", data, 12 + 16 * i)
        tables[tag] = offset
    cmap, glyph = tables[b"cmap"], None
    for i in range(struct.unpack_from(">H", data, cmap + 2)[0]):
        start = cmap + struct.unpack_from(">I", data, cmap + 8 + 8 * i)[0]
        if struct.unpack_from(">H", data, start)[0] == 12:
            groups = struct.iter_unpack(">III", data[start + 16 : start + 16 + 12 * struct.unpack_from(">I", data, start + 12)[0]])
            glyph = next(g + ord(character) - first for first, last, g in groups if first <= ord(character) <= last)
    wide = struct.unpack_from(">h", data, tables[b"head"] + 50)[0]
    place = struct.unpack_from(">I" if wide else ">H", data, tables[b"loca"] + glyph * (4 if wide else 2))[0]
    return struct.unpack_from(">h", data, tables[b"glyf"] + (place if wide else 2 * place))[0]


class TestTextLetters(unittest.TestCase):
    """The cut in the x belongs to titles, so text fonts draw it whole."""

    def test_x_is_one_piece_in_every_text_font(self):
        """The earlier drawing had a separate arm, so two outlines."""
        fonts = sorted((ROOT / "fonts").glob("beonux-sans*.ttf"))
        self.assertEqual(len(fonts), 6)
        for font in fonts:
            for letter in "xX":
                with self.subTest(font=font.name, letter=letter):
                    self.assertEqual(outlines(font, letter), 1)


class TestTitleLetters(unittest.TestCase):
    """Large titles take the cut x, and nothing else, from Beonux Display."""

    def test_title_font_holds_only_the_x_and_stays_tiny(self):
        """A full title font takes the homepage below the speed rule."""
        css = "".join(path.read_text() for path in sorted((ROOT / "styles").glob("*.css")))
        face = re.search(r'@font-face \{ font-family: "Beonux Display X";[^}]+\}', css).group()
        ranges = re.search(r"unicode-range: ([^;]+);", face).group(1)
        self.assertEqual(covered(ranges), set(map(ord, "XxẊẋẌẍ")))
        self.assertLess((ROOT / "fonts/beonux-display-x.woff2").stat().st_size, 2_000)

    def test_small_labels_keep_the_whole_x(self):
        """At 20 pixels the gaps in the x are too fine to see."""
        css = "".join(path.read_text() for path in sorted((ROOT / "styles").glob("*.css")))
        small = re.findall(r"font: 600 1\.25rem/1\.625rem var\(--font-(\w+)\)", css)
        self.assertEqual(sorted(small), ["display", "display", "display", "sans"])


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
        self.assertIn('--font-title: "Beonux Display X", "Beonux Sans", "Beonux Sans Fallback", system-ui', css)
        for role in ("sans", "display"):
            self.assertIn(f'--font-{role}: "Beonux Sans", "Beonux Sans Fallback", system-ui', css)


class TestWallpaper(unittest.TestCase):
    """Phones load a wallpaper cut to their size."""

    def test_each_theme_names_the_phone_crop_of_its_own_wallpaper(self):
        """A theme without its crop would leave phones with a blank or mismatched background."""
        css = (ROOT / "styles/1-foundation.css").read_text()
        full = re.findall(r"--page-fold: url\(\"[^\"]+/beonux-fold-(\w+)-1920-0\.0\.1\.webp\"\)", css)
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
        files = [
            p
            for folder, pattern in (
                ("styles", "*.css"),
                ("scripts", "*.py"),
                ("tests", "*.py"),
                ("_layouts", "*.js"),
                ("_layouts", "*.html"),
            )
            for p in (ROOT / folder).rglob(pattern)
        ]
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
