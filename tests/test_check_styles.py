# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""A style rule that no page can use is named, and one that a page uses is not."""

import contextlib
import importlib.util
import io
import runpy
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_styles.py"
SPEC = importlib.util.spec_from_file_location("check_styles", SCRIPT)
STYLES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(STYLES)

PAGE = '<main class="card" id="top" data-open style="color:var(--ink)">'


class CheckStylesTests(unittest.TestCase):
    """Each test writes one style sheet and one page, and reads what the check says."""

    def report(self, css, page=PAGE, name="1-own.css"):
        """The answer of the check for one style sheet and one page."""
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "styles").mkdir()
            (root / "styles" / name).write_text(css, encoding="utf-8")
            (root / "public").mkdir()
            (root / "public" / "index.html").write_text(page, encoding="utf-8")
            (root / "public" / "styles.abc.css").write_text(css, encoding="utf-8")
            said = io.StringIO()
            with (
                mock.patch.object(STYLES, "ROOT", root),
                mock.patch("sys.argv", ["check_styles.py"]),
                contextlib.redirect_stdout(said),
            ):
                return STYLES.main(), said.getvalue()

    def test_a_rule_that_fits_a_page_passes(self):
        """A name inside :not() need not be on the page."""
        css = ":root { --ink: #000; }\n.card:not(.gone), #top[data-open] { color: red; }"
        self.assertEqual(self.report(css), (0, "styles: 1 files, every rule fits a page\n"))

    def test_a_rule_without_a_page_is_named_with_its_line(self):
        """A note above it must not move the line, and of two selectors only the unused one is named."""
        code, said = self.report("/* two\nlines */\n.card, main .gone { color: red; }\n[data-gone] { color: red; }")
        self.assertEqual(code, 1)
        self.assertIn("styles/1-own.css:3: no page has main .gone", said)
        self.assertIn("styles/1-own.css:4: no page has [data-gone]", said)

    def test_a_variable_that_nobody_asks_for_is_named(self):
        """A longer name that begins with a used one is not taken for it."""
        code, said = self.report(":root { --ink: #000; --ink-soft: #111; }")
        self.assertEqual((code, said), (1, "styles/: nobody uses --ink-soft\n"))

    def test_a_movement_that_nobody_asks_for_is_named(self):
        """Its own @keyframes line does not count as a use."""
        css = "@keyframes rise { to { top: 0; } } @keyframes fall { to { top: 9px; } } main { animation: rise 1s; }"
        self.assertEqual(self.report(css), (1, "styles/: nobody uses @keyframes fall\n"))

    def test_the_sheet_of_all_our_websites_is_not_judged(self):
        """A control may be used on another of the four websites only."""
        self.assertEqual(self.report(".gone { color: red; }", name="a-controls.css")[0], 0)

    def test_a_website_without_pages_never_passes(self):
        """A wrong folder would otherwise look like a clean result."""
        self.assertEqual(self.report("main { color: red; }", page="")[0], 1)

    def test_the_check_styles_program_ends_without_a_fault(self):
        """The Makefile reads only its exit code."""
        with (
            mock.patch("sys.argv", ["check_styles.py"]),
            contextlib.redirect_stdout(io.StringIO()),
            self.assertRaises(SystemExit) as end,
        ):
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(end.exception.code, 0)
