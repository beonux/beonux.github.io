# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""The row of the opening glides without a jump, and every window is whole where it should be."""

import contextlib
import importlib.util
import io
import runpy
import tempfile
import unittest
from itertools import pairwise
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "make_opening.py"
SPEC = importlib.util.spec_from_file_location("make_opening", SCRIPT)
OPENING = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(OPENING)
END = OPENING.RIGHT - OPENING.GAP - OPENING.places()["settings"] - OPENING.ROW["settings"]


class MakeOpeningTests(unittest.TestCase):
    """The numbers of the row, and the file that comes from them."""

    def run_script(self, sheet, *words):
        """The answer of the script for this file."""
        with (
            mock.patch.object(OPENING, "SHEET", sheet),
            mock.patch("sys.argv", ["make_opening.py", *words]),
            contextlib.redirect_stdout(io.StringIO()) as said,
        ):
            return OPENING.main(), said.getvalue()

    def test_the_committed_file_is_what_the_script_writes(self):
        """Someone may have changed the script and not run it."""
        self.assertEqual(self.run_script(OPENING.SHEET, "check"), (0, ""))

    def test_a_file_changed_by_hand_is_refused(self):
        """The next run of the script would lose that change."""
        with tempfile.TemporaryDirectory() as folder:
            sheet = Path(folder) / "r-row.css"
            self.assertEqual(self.run_script(sheet)[0], 0)
            self.assertEqual(self.run_script(sheet, "check")[0], 0)
            sheet.write_text(sheet.read_text(encoding="utf-8").replace("845", "846"), encoding="utf-8")
            code, said = self.run_script(sheet, "check")
        self.assertEqual(code, 1)
        self.assertIn("run the script", said)

    def test_the_speed_of_the_row_never_jumps(self):
        """A jump is what the eye takes for a jerk. The row also never turns back on its way."""
        steps = [after - before for before, after in pairwise(OPENING.glide())]
        self.assertLess(max(abs(after - before) for before, after in pairwise(steps)), max(steps) / 50)
        self.assertGreaterEqual(min(steps), 0)

    def test_the_first_screen_cuts_the_film_in_half(self):
        """So the first picture already shows that one row runs through both screens."""
        left = OPENING.places()["film"]
        self.assertLess(left, 1728)
        self.assertAlmostEqual((1728 - left) / OPENING.ROW["film"], 0.5, delta=0.02)

    def test_the_calendar_stands_whole_on_the_display_at_rest(self):
        """The first picture needs a window that can be read."""
        left = OPENING.places()["calendar"]
        self.assertGreaterEqual(left, OPENING.EDGE)
        self.assertLessEqual(left + OPENING.ROW["calendar"], OPENING.RIGHT)

    def test_each_hidden_window_opens_once_on_the_way(self):
        """Five windows open on the display. The six that had left the laptop open there as the row comes back."""
        there, back = OPENING.pops(END)
        self.assertEqual(list(there), ["plan", "calculator", "balloon", "files", "settings"])
        self.assertEqual(sorted(there.values()), list(there.values()))
        self.assertLess(there["settings"], OPENING.ARRIVES)
        self.assertEqual(list(back), ["notes", "songs", "film", "calendar", "photo", "plan"])
        self.assertLessEqual(max(back.values()) + OPENING.POP, OPENING.LENGTH)

    def test_the_make_opening_program_ends_without_a_fault(self):
        """The Makefile reads only its exit code."""
        with (
            mock.patch("sys.argv", ["make_opening.py", "check"]),
            contextlib.redirect_stdout(io.StringIO()),
            self.assertRaises(SystemExit) as end,
        ):
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(end.exception.code, 0)
