"""Check the README check, the diagram check, the font scripts and the image commands."""

import contextlib
import io
import os
import runpy
import sys
import types
import unittest
import urllib.error
from typing import ClassVar
from unittest import mock

from support import ROOT, folder, load, write

cdn_assets = load("cdn_assets")
README = (ROOT / "README.md").read_text()


class TestReadme(unittest.TestCase):
    """The README follows the template and links to files that exist."""

    def check(self, old="", new="", guide=""):
        """Run the check on a copy of the README with one change."""
        self.assertIn(old, README)
        copy = folder(self)
        for entry in ROOT.iterdir():
            if entry.name not in ("README.md", "docs"):
                (copy / entry.name).symlink_to(entry)
        (copy / "docs").mkdir()
        for entry in (ROOT / "docs").iterdir():
            (copy / "docs" / entry.name).symlink_to(entry)
        for name in ("BENCHMARKS.md", "COMPARISON.md"):
            (copy / "docs" / name).unlink()
            write(copy / "docs" / name, (ROOT / "docs" / name).read_text() + guide)
        write(copy / "README.md", README.replace(old, new, 1) if old else README)
        before = os.getcwd()
        self.addCleanup(os.chdir, before)
        os.chdir(copy)
        runpy.run_path(str(ROOT / "scripts/check-readme.py"))
        os.chdir(before)

    def test_the_readme_passes(self):
        """The copy without a change has no fault."""
        self.check()

    def test_each_mistake_is_named(self):
        """One mistake at a time."""
        for old, new, message in (
            ("## Install", "## Setup", "heading order"),
            ("## Install\n", "## Install\n{{PROJECT}}\n", "Unfilled template field"),
            ("## Install\n", "## Install\n[x](docs/NONE.md)\n", "Missing README target docs/NONE.md"),
            ("## Install\n", "## Install\n[x](#none)\n", "Missing README target #none"),
            ("## Install\n", '## Install\n<img src="x">\n', "Check logo"),
            ("## Install\n", '## Install\n<img src="https://example.com/x.png" alt="Odd">\n', "Unexpected image source for Odd"),
            ('demo-1200-0.0.1.webp"', 'demo.webp"', "desktop tour belongs above"),
        ):
            with self.subTest(message=message), self.assertRaisesRegex(SystemExit, message):
                self.check(old, new)

    def test_the_guides_behind_it_are_checked(self):
        """A dead link in the benchmarks is found, and a heading or web address is left alone."""
        self.check(guide="\n[a](#x) [b](https://example.com)\n")
        with self.assertRaisesRegex(SystemExit, "Missing link in docs/BENCHMARKS.md to NONE.md"):
            self.check(guide="\n[a](NONE.md#x)\n")


class TestDiagramCheck(unittest.TestCase):
    """The check reads every page of the repository."""

    def run_check(self, version="v1.2.3\n" + "a" * 40 + "\n", **files):
        """Run the check on a repository with these pages."""
        script, root = load("check-diagrams"), folder(self)
        write(root / ".standards-version", version)
        write(root / "content/fr/page.md", files.get("french", "Rien."))
        write(root / "node_modules/x/README.md", "```mermaid\nbad\n")
        with mock.patch.object(script, "ROOT", root):
            script.main()

    def test_tools_are_left_out(self):
        """A bad diagram in an installed package is not ours."""
        self.run_check()

    def test_french_pages_need_french_captions(self):
        """The English parts are not enough, and the page is named."""
        with self.assertRaisesRegex(SystemExit, "content/fr/page.md: diagram 1 lacks 'Légende :'"):
            self.run_check(french="```mermaid\nflowchart TB\n A\n```\nFigure 1. A\nLegend: Terms & units:\n")

    def test_other_mistakes_are_named(self):
        """Dashes, a missing end, boxes made of characters and a loose version."""
        for text, message in (
            ("```mermaid\nflowchart TB\nstroke-dasharray\n```\n", "dashed border"),
            ("```mermaid\nflowchart TB\n", "no end"),
            ("┌──┐", "drawn with characters"),
        ):
            with self.subTest(message=message), self.assertRaisesRegex(SystemExit, message):
                self.run_check(french=text)
        with self.assertRaisesRegex(SystemExit, "needs a release and its commit"):
            self.run_check(version="main\n")


class FakeFont(dict):
    """Record what a script does to a font."""

    opened: ClassVar[list] = []

    def __init__(self, path, recalcTimestamp):
        """Open a font. The Mono font has one weight only."""
        super().__init__({} if "mono" in str(path) else {"fvar": 1})
        self.path, self.kept_time, self.steps, self.saved = path, not recalcTimestamp, {}, None
        FakeFont.opened.append(self)

    def save(self, path):
        """Record where it goes."""
        self.saved = path


class FakeSubsetter:
    """Record which letters are kept."""

    def __init__(self, options):
        """Keep the options."""
        self.options = options

    def populate(self, unicodes):
        """Keep the letters."""
        self.letters = unicodes

    def subset(self, font):
        """Apply both to the font."""
        font.steps.update(letters=set(self.letters), features=self.options.layout_features)


def weigh(font, limits):
    """Record the weights."""
    font.steps["weights"] = limits["wght"]
    return font


class TestFontScripts(unittest.TestCase):
    """The scripts ask fontTools for the right letters and weights. fontTools itself is not run here."""

    def run_script(self, name, *arguments):
        """Run a script with recorded fonts in place of fontTools."""
        options = types.SimpleNamespace
        subset = types.SimpleNamespace(Options=lambda: options(layout_features=["kern"]), Subsetter=FakeSubsetter)
        modules = {
            "fontTools": types.SimpleNamespace(subset=subset),
            "fontTools.ttLib": types.SimpleNamespace(TTFont=FakeFont),
            "fontTools.varLib": types.SimpleNamespace(),
            "fontTools.varLib.instancer": types.SimpleNamespace(instantiateVariableFont=weigh),
        }
        FakeFont.opened = []
        with mock.patch.dict(sys.modules, modules), mock.patch.object(sys, "argv", [name, *arguments]):
            runpy.run_path(str(ROOT / f"scripts/{name}.py"))
        return FakeFont.opened

    def test_the_small_fonts_keep_what_the_site_writes(self):
        """Five fonts, with French, the new x and fixed-width figures, saved beside the full ones."""
        fonts = self.run_script("subset-fonts")
        self.assertEqual(len(fonts), 5)
        for font in fonts:
            with self.subTest(font=font.path.name):
                self.assertLessEqual({ord(letter) for letter in "Aéœ€→ẋ"}, font.steps["letters"])
                self.assertEqual((font.steps["features"], font.flavor, font.kept_time), (["kern", "tnum"], "woff2", True))
                self.assertEqual(font.saved, font.path.with_name(font.path.stem + "-latin.woff2"))
                self.assertEqual(font.steps.get("weights"), None if "mono" in font.path.name else (400, 800))

    def test_the_title_font_holds_only_the_x(self):
        """Six letters at the weight of the titles."""
        font = self.run_script("title-x", "display.woff2")[0]
        self.assertEqual("".join(map(chr, sorted(font.steps["letters"]))), "XxẊẋẌẍ")
        self.assertEqual((font.path, font.steps["weights"], font.saved), ("display.woff2", 600, ROOT / "fonts/beonux-display-x.woff2"))


class TestImageCommands(unittest.TestCase):
    """Run the three image commands on a site with one picture."""

    def setUp(self):
        """Write a page with one picture, and its source."""
        self.root = folder(self)
        write(self.root / "public/index.html", f'<img src="{cdn_assets.BASE}logo-0.0.1.svg">')
        self.source = write(self.root / "images/logo.svg", "<svg/>")
        patch = mock.patch.object(cdn_assets, "ROOT", self.root)
        patch.start()
        self.addCleanup(patch.stop)

    def run_command(self, *arguments, answer=b"<svg/>"):
        """Run a command, with an answer from the image host."""
        out, reply = io.StringIO(), {"side_effect": answer} if isinstance(answer, Exception) else {"return_value": io.BytesIO(answer)}
        with mock.patch.object(cdn_assets.urllib.request, "urlopen", **reply), contextlib.redirect_stdout(out):
            return cdn_assets.main(list(arguments)), out.getvalue().strip()

    def test_published_pictures_are_compared(self):
        """The same bytes pass. Other bytes or no answer do not."""
        self.assertEqual(self.run_command("verify"), (0, "[cdn] 1 images: verify passed."))
        self.assertEqual(self.run_command("verify", answer=b"other"), (1, "logo-0.0.1.svg: differs from its source"))
        code, printed = self.run_command("verify", answer=urllib.error.URLError("no answer"))
        self.assertEqual((code, "no answer" in printed), (1, True))

    def test_a_site_in_another_folder_is_compared(self):
        """The daily check keeps the site apart. A folder without pictures is a mistake, not a pass."""
        (self.root / "public").rename(self.root / "tested")
        self.assertEqual(self.run_command("verify", str(self.root / "tested")), (0, "[cdn] 1 images: verify passed."))
        code, printed = self.run_command("verify")
        self.assertEqual((code, "no published image is used there" in printed), (1, True))

    def test_pictures_are_staged_only_when_the_site_is_right(self):
        """The copy gets its published name. A missing source stages nothing."""
        self.assertEqual(self.run_command("stage", str(self.root / "cdn"))[0], 0)
        self.assertEqual((self.root / "cdn/logo-0.0.1.svg").read_text(), "<svg/>")
        self.source.unlink()
        self.assertEqual(self.run_command("stage", str(self.root / "other"))[0], 1)
        self.assertFalse((self.root / "other").exists())
        self.assertEqual(self.run_command("check"), (1, "logo-0.0.1.svg: no source at images/logo.svg"))

    def test_an_unknown_command_prints_the_help(self):
        """Nothing is done by mistake."""
        with self.assertRaisesRegex(SystemExit, "cdn_assets.py stage DIR"):
            self.run_command("publish")


if __name__ == "__main__":
    unittest.main()
