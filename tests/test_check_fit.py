"""Check that a picture cut off by the window is found and named."""

import contextlib
import io
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

from support import folder, write

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import check_fit

HEAD = '<header class="site-header" style="height:60px"></header>'


def page(body):
    """Wrap a body in a page without margins."""
    return f'<!doctype html><html lang="en"><meta name="viewport" content="width=device-width"><title>T</title><body style="margin:0">{HEAD}{body}</body></html>'


def box(name, height):
    """A part with a class and a height."""
    return f'<div class="{name}" style="height:{height}"></div>'


class TestFit(unittest.TestCase):
    """Run the check on small pages."""

    def run_check(self, pages):
        """Build a site from the pages and return the exit code and the report."""
        public = folder(self)
        for name, body in pages.items():
            write(public / name / "index.html", page(body))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check_fit.check(public)
        return code, out.getvalue()

    def test_pictures_inside_every_window_pass(self):
        """A page without a picture is left out, and a card may be tall on a phone on its side."""
        code, report = self.run_check(
            {
                "": box("machines", "calc(100vh - 60px)"),
                "film": box("tour-film", "200px"),
                "cards": box("reel-card", "max(300px, 50vh)"),
                "words": "<p>Words</p>",
            }
        )
        self.assertEqual((code, "3 pages in 18 windows, 0 faults" in report), (0, True), report)

    def test_a_cut_off_picture_is_named_with_its_window(self):
        """Its page, the window and by how much."""
        code, report = self.run_check({"": box("machines", "600px"), "tour": box("capture", "100vh")})
        self.assertEqual(code, 1)
        self.assertIn("/ at 1366 by 625: the opening picture ends 35 px below the window", report)
        self.assertNotIn("[fit] / at 1440 by 789", report)
        self.assertIn("/tour/ at 390 by 664: capture is 60 px too tall", report)

    def test_a_picture_is_measured_once_it_stands_still(self):
        """A slow computer changes the page some time after the window."""
        slow = "<style>.machines {transition: height .3s linear}</style>" + box("machines", "calc(100vh - 60px)")
        with mock.patch.object(check_fit, "WINDOWS", ((2560, 1300), (1366, 625))), mock.patch.object(check_fit, "PLACES", {}):
            code, report = self.run_check({"": slow})
        self.assertEqual((code, "0 faults" in report), (0, True), report)

    def test_an_opening_out_of_place_is_named(self):
        """A title that starts lower than on the other sites, and nothing else, is a fault. A scroll bar is not."""

        def opening(title):
            """An opening whose title starts at this height."""
            return (
                '<style>::-webkit-scrollbar {width:15px} body {height:3000px} .opening > * {position:absolute;margin:0;line-height:1}</style><div class="opening">'
                f'<h1 style="top:{title}px;font-size:20px">Title</h1><a class="btn" style="top:344px">Go</a>'
                '<div class="machines" style="left:calc(50% - 600px);top:412px;width:1200px;height:100px"></div></div>'
            )

        header = '<header class="site-header" style="height:65px"><a class="brand" style="position:absolute;left:79px">B</a></header>'
        places = {(1440, 900): check_fit.PLACES[1440, 900]}
        with (
            mock.patch.object(check_fit, "PLACES", places),
            mock.patch.object(check_fit, "WINDOWS", ()),
            mock.patch(f"{__name__}.HEAD", header),
        ):
            self.assertEqual(self.run_check({"": opening(126)})[0], 0)
            code, report = self.run_check({"": opening(160)})
        self.assertEqual((code, report.count("[fit] / at")), (1, 1), report)
        self.assertRegex(report, r"/ at 1440 by 900: title at 1[56]\d, not 124")

    def test_no_picture_and_no_chrome_never_count_as_a_pass(self):
        """Each says why."""
        self.assertIn("No picture to check", self.run_check({"": "<p>Words</p>"})[1])
        with mock.patch.object(check_fit, "find_browser", return_value=None):
            code, report = self.run_check({"": box("machines", "10px")})
        self.assertEqual((code, "was not found" in report), (1, True))

    def test_a_failed_measurement_names_its_page(self):
        """An error is never read as no fault."""
        with (
            mock.patch.object(check_fit, "FIT_JS", "Promise.reject(new Error('broken'))"),
            self.assertRaisesRegex(RuntimeError, "Fit check failed on http.*broken"),
        ):
            self.run_check({"": box("machines", "10px")})

    def test_the_command_fails_on_an_empty_folder(self):
        """Started as in the Makefile."""
        done = subprocess.run([sys.executable, check_fit.__file__, str(folder(self))], capture_output=True, text=True, check=False)
        self.assertEqual((done.returncode, "No picture to check" in done.stdout), (1, True), done.stderr)


if __name__ == "__main__":
    unittest.main()
