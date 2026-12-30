"""Check that the touch check finds what a finger cannot use, and says so."""

import contextlib
import io
import socket
import sys
import unittest
from pathlib import Path
from unittest import mock

from support import folder, write

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import check_touch

GOOD = '<a href="/" style="display:inline-block;width:44px;height:44px">Home</a>'
SENTENCE = '<p>Read the <a href="/">guide</a> before you start.</p>'
SMALL = '<nav><a href="/" class="tiny">Tiny</a></nav>'
GROWN = """<style>.grown{position:relative;margin:40px;display:inline-block}
.grown::after{content:"";position:absolute;inset:-20px}</style><a class="grown" href="/">Grown</a>"""
CHOICE = """<label style="display:inline-block;width:90px;height:44px"><input type="radio" style="width:13px;height:13px">Dark</label>"""
HOVER = "<style>.tip{opacity:0}.card:hover .tip{opacity:1}.card:hover .word,.card:focus .word{opacity:1}@media print{a:hover{display:none}}</style>"
FILM = '<div><video width="200" height="100"></video></div>'
WIDE = '<div style="width:2000px;height:10px"></div>'
CUT = """<div style="overflow:clip"><button style="margin-left:300px;width:60px;height:44px">Pause</button></div>
<div style="overflow-x:auto;white-space:nowrap"><a href="/" style="display:inline-block;width:300px;height:44px">Card</a>
<a href="/" style="display:inline-block;width:300px;height:44px">Swipe</a></div>"""
BROKEN = """<table style="width:60px;table-layout:fixed;overflow-wrap:anywhere"><tr><td>Peacocking<td>Boat</table>
<p style="width:60px;overflow-wrap:anywhere">averylongfilename.toml</p>"""
TIGHT = """<style>button{height:44px;margin:0;border:1px solid}</style><div style="display:flex;gap:3px"><button>Near by</button>
<button>Too near</button></div><div style="display:flex;gap:8px;margin-top:30px"><button>Well apart</button><button>As it should</button></div>"""
OPENED = """<button aria-expanded="false" style="width:60px;height:44px" onclick="const o=this.ariaExpanded==='true';
this.ariaExpanded=String(!o);document.querySelector('#menu').hidden=o">Menu</button><div id="menu" hidden><a href="/">Inside</a></div>"""


def page(body):
    """Wrap a body in a page."""
    return f'<!doctype html><html lang="en"><meta name="viewport" content="width=device-width"><title>T</title><body>{body}</body></html>'


class TestTouch(unittest.TestCase):
    """Run the check on small pages with one known fault each."""

    def run_check(self, pages):
        """Build a site from the pages and return the exit code and the report."""
        public = folder(self)
        for name, body in pages.items():
            write(public / name / "index.html", page(body))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check_touch.check(public)
        return code, out.getvalue()

    def test_pages_a_finger_can_use_pass(self):
        """Big targets, links in a sentence, enlarged areas and labelled choices are fine."""
        code, report = self.run_check({"": GOOD + SENTENCE + GROWN + CHOICE})
        self.assertEqual((code, "0 faults" in report), (0, True), report)

    def test_each_fault_is_named(self):
        """Every kind of fault fails the check with its page and screen."""
        code, report = self.run_check(
            {"small": SMALL, "hover": HOVER, "film": FILM, "wide": WIDE, "word": BROKEN, "cut": CUT, "tight": TIGHT, "menu": OPENED}
        )
        self.assertEqual(code, 1)
        for line in (
            '/small/ on a phone: under 44x44: nav a.tiny "Tiny"',
            "/small/ on a tablet: under 44x44",
            "/hover/ on a phone: shown only on hover: .card:hover .tip",
            "/film/ on a phone: film without a stop button",
            "/wide/ on a phone: the page scrolls sideways",
            "/word/ on a phone: a word is broken in two: Peacocking",
            '/cut/ on a small phone: cut off at the edge: body button "Pause"',
            '/tight/ on a phone: less than 8 of air: body button "Near by" 3.0 from body button "Too near"',
            '/menu/ on a phone: under 44x44: body a "Inside"',
        ):
            self.assertIn(line, report)
        self.assertNotIn("Well apart", report)
        self.assertNotIn(".word", report)
        self.assertNotIn("averylong", report)
        self.assertNotIn("Swipe", report)

    def test_nothing_to_check_is_a_failure(self):
        """No page, or no Chrome, never counts as a pass."""
        self.assertEqual(self.run_check({})[0], 1)
        with mock.patch.object(check_touch, "find_browser", return_value=None):
            code, report = self.run_check({"": GOOD})
        self.assertEqual((code, "was not found" in report), (1, True))

    def test_a_slow_picture_server_changes_nothing(self):
        """A check that waits for the internet fails by chance."""
        silent = socket.create_server(("127.0.0.1", 0))
        self.addCleanup(silent.close)
        picture = f'<img src="http://localhost:{silent.getsockname()[1]}/slow.webp" width="90" height="60" alt="">'
        code, report = self.run_check({"": GOOD + picture})
        self.assertEqual((code, "0 faults" in report), (0, True), report)

    def test_an_error_in_the_page_is_reported(self):
        """A failed measurement names the page."""
        with (
            mock.patch.object(check_touch, "TOUCH_JS", "Promise.reject(new Error('broken'))"),
            self.assertRaisesRegex(RuntimeError, "Touch check failed on http.*broken"),
        ):
            self.run_check({"": GOOD})


if __name__ == "__main__":
    unittest.main()
