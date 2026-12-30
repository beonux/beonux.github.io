"""Keep the diagrams to the standard, and acceptable to cloudcdn.pro."""

import importlib.util
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import diagram_art as art

FIGURE = re.compile(r'<figure class="mermaid-figure">.*?</figure>', re.DOTALL)
TINT = re.compile(r"\.mermaid-figure \{ --tint:(#\w{6})")


def load(name):
    """Import a script by its file name."""
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / f"scripts/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def luminance(colour):
    """Measure how bright a colour looks, after WCAG."""
    parts = [int(colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(one, other):
    """Compare two colours, after WCAG."""
    low, high = sorted((luminance(one), luminance(other)))
    return (high + 0.05) / (low + 0.05)


class TestDrawings(unittest.TestCase):
    """The files hold plain SVG with readable colours."""

    def test_colours_are_readable_in_both_themes(self):
        """Words reach 7:1, and lines, borders and icons 4.5:1."""
        css = (ROOT / "styles/6-product-stage.css").read_text()
        tints = dict(zip(("light", "dark"), dict.fromkeys(TINT.findall(css)), strict=True))
        for theme, colours in art.THEMES.items():
            roles = {name: value for name, value in colours.items() if isinstance(value, tuple)}
            self.assertGreaterEqual(contrast(colours["ink"], tints[theme]), 7)
            self.assertGreaterEqual(contrast(colours["ink"], colours["paper"]), 7)
            self.assertGreaterEqual(contrast(colours["line"], tints[theme]), 4.5)
            for role, (surface, border, *tile) in roles.items():
                with self.subTest(theme=theme, role=role):
                    self.assertGreaterEqual(min(contrast(colours[word], surface) for word in ("ink", "soft")), 7)
                    self.assertGreaterEqual(contrast(border, tints[theme]), 4.5)
                    self.assertGreaterEqual(min(contrast("#FFFFFF", colour) for colour in tile), 4.5)

    def test_every_drawing_is_used_and_plain(self):
        """Each page diagram has two files without embedded HTML, and none is left over."""
        drawings = sorted((ROOT / "images/diagrams").glob("*.svg"))
        pages = "".join(page.read_text() for page in (ROOT / "public").rglob("index.html"))
        self.assertEqual(len(drawings), 32)
        for drawing in drawings:
            with self.subTest(drawing=drawing.name):
                self.assertIn(drawing.name, pages)
                self.assertNotRegex(drawing.read_text(), r"foreignObject|<script|<style")

    def test_embedded_html_is_reported(self):
        """The image check names an SVG that carries HTML."""
        assets = load("cdn_assets")
        with tempfile.TemporaryDirectory() as temp:
            public = Path(temp)
            (public / "index.html").write_text(f'<img src="{assets.BASE}diagrams/a.svg">')
            source = public / "a.svg"
            with mock.patch.object(assets, "source_of", return_value=source):
                source.write_text("<svg><foreignObject/></svg>")
                self.assertEqual(len(assets.check(public)), 1)
                source.write_text("<svg><text>Boot</text></svg>")
                self.assertEqual(assets.check(public), [])


class TestFigures(unittest.TestCase):
    """Each guide shows its diagram with a caption, a legend and terms."""

    def test_guides_carry_complete_figures(self):
        """Both languages have the same figures, and the text alternative holds words only."""
        for guide in ("release", "privacy", "live-usb", "intel-mac", "platform", "solutions", "press", "tour"):
            for language, terms in (("", "Terms &amp; units:"), ("fr/", "Termes et unités")):
                with self.subTest(page=language + guide):
                    figures = FIGURE.findall((ROOT / "public" / language / guide / "index.html").read_text())
                    self.assertEqual(len(figures), 1)
                    self.assertIn("Figure 1. ", figures[0])
                    self.assertIn(terms, figures[0])
                    self.assertGreaterEqual(figures[0].count('class="swatch'), 3)
                    alternatives = set(re.findall(r'alt="([^"]+)"', figures[0]))
                    self.assertEqual(len(alternatives), 1)
                    self.assertNotRegex(alternatives.pop(), r"-->|--&gt;|classDef|:::|&quot;")

    def test_a_bare_diagram_is_refused(self):
        """The check names each missing part."""
        check = load("check-diagrams")
        bare = "```mermaid\nflowchart TD\n    A --> B\n```\n"
        self.assertEqual(len(list(check.faults(bare))), 4)
        whole = bare.replace("TD", "TB") + "\nFigure 1. A - b.\n\n**Legend:** c.\n\n**Terms & units:** d.\n"
        self.assertEqual(list(check.faults(whole)), [])


if __name__ == "__main__":
    unittest.main()
