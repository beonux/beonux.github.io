"""Check that the layout report fails for each fault, and only then."""

import contextlib
import io
import json
import sys
import unittest
from unittest import mock

from support import folder, load, write

AUDIT = load("check-readability-and-layout")
GOOD = {
    "stableDeviceView": True,
    "usesSystemType": True,
    "frameAligned": True,
    "comparisonFits": True,
    "horizontalOverflow": False,
    "mainCount": 1,
    "h1Count": 1,
    "bodyFontPx": 17,
    "lineHeightRatio": 1.6,
    "secondaryBeforeMainCopy": False,
    "h1Visible": True,
    "leadVisible": True,
    "mainTextLen": 400,
    "h1Top": 100,
    "h1Bottom": 200,
    "leadTop": 210,
    "leadBottom": 300,
}
PAGE = '<html lang="{}"><body><main><h1>Start</h1><p>{}</p></main></body></html>'
LONG = "You " + "see it and " * 8 + "stop."


def views(**changes):
    """Give the three measured views of a page, with the same change in each."""
    return {mode: GOOD | changes for mode in ("mobile", "mobile_nojs", "desktop")}


class TestViews(unittest.TestCase):
    """Judge the measurements of the browser."""

    def test_a_good_page_has_no_fault(self):
        """Neither does a page that no browser measured."""
        self.assertEqual(AUDIT.browser_failures(views(), "x"), [])
        self.assertEqual(AUDIT.browser_failures({}, "x"), [])

    def test_a_measurement_on_the_limit_passes(self):
        """A value on the limit passes, and a missing one does not."""
        limits = {"bodyFontPx": 16, "lineHeightRatio": 1.45, "mainTextLen": 40, "h1Top": 0, "leadBottom": 844}
        self.assertEqual(AUDIT.browser_failures(views(**limits), "x"), [])
        for name in limits:
            measured = {mode: {key: value for key, value in view.items() if key != name} for mode, view in views().items()}
            with self.subTest(missing=name):
                self.assertGreaterEqual(len(AUDIT.browser_failures(measured, "x")), 2)

    def test_each_bad_measurement_is_a_fault_in_every_view(self):
        """Change one measurement at a time."""
        bad = {
            "stableDeviceView": False,
            "usesSystemType": False,
            "frameAligned": False,
            "comparisonFits": False,
            "horizontalOverflow": True,
            "mainCount": 2,
            "h1Count": 0,
            "bodyFontPx": 15,
            "lineHeightRatio": 1.4,
            "secondaryBeforeMainCopy": True,
            "h1Visible": False,
            "leadVisible": False,
            "mainTextLen": 39,
        }
        for name, value in bad.items():
            with self.subTest(measurement=name):
                self.assertEqual(len(AUDIT.browser_failures(views(**{name: value}), "x")), 3)

    def test_the_first_phone_screen_holds_title_and_lead(self):
        """A desktop has no such limit."""
        self.assertEqual(
            [message for message, _source in AUDIT.browser_failures(views(leadBottom=845), "x")],
            ["mobile: lead-below-fold (y=210..845)", "mobile_nojs: lead-below-fold (y=210..845)"],
        )

    def test_only_whole_pixels_are_printed(self):
        """Anything else reads n/a."""
        self.assertEqual([AUDIT.pixel_coordinate({"a": value}, "a") for value in (12, "12", True, None)], ["12", "n/a", "n/a", "n/a"])


class TestReport(unittest.TestCase):
    """Run the whole check on a site of three pages, with a pretend browser."""

    def setUp(self):
        """Write two English pages, a French error page and a hidden folder."""
        self.site = folder(self)
        write(self.site / "index.html", PAGE.format("en", "Plug in the stick."))
        write(self.site / "fr/404/index.html", PAGE.format("fr", LONG))
        write(self.site / "tour/index.html", PAGE.format("en", "Plug in the stick."))
        write(self.site / ".meta/index.html", "not a page")

    def run_check(self, *arguments, measured=None):
        """Run the check and return its exit code, its words and the routes it measured."""
        seen = {}

        def measure(public, routes, axe):
            """Stand in for Chrome."""
            seen.update(public=public, routes=routes, axe=axe)
            return dict.fromkeys(routes, views()) if measured is None else measured

        out = io.StringIO()
        with (
            mock.patch.object(AUDIT, "measure", measure),
            contextlib.redirect_stdout(out),
            mock.patch.object(sys, "argv", ["check", "--public", str(self.site), *arguments]),
        ):
            code = AUDIT.main()
        return code, out.getvalue(), seen

    def test_a_long_sentence_fails_the_run(self):
        """The page, its rule and the template to change are named, and the results are kept."""
        axe, evidence, baseline = write(self.site / "axe.js", "axe"), self.site / "e.json", self.site / "docs/b.md"
        code, printed, seen = self.run_check("--axe", str(axe), "--evidence", str(evidence), "--baseline", str(baseline))
        self.assertEqual((code, seen["routes"], seen["axe"]), (1, ["/fr/404/", "/", "/tour/"], "axe"))
        self.assertIn("Summary: 2/3 pages passed, 1 failing.", printed)
        self.assertIn("max-sentence 26w >= 20w (1 long)", printed)
        rows = {row["route"]: row for row in json.loads(evidence.read_text())}
        self.assertEqual((rows["/fr/404/"]["layout"], rows["/"]["failures"]), ("_layouts/404.html", []))
        report = baseline.read_text()
        self.assertIn("Measured **3** built pages (2 EN, 1 FR). Failing pages: **1**.", report)
        self.assertIn(f"Long sentence (26w): _{LONG}_", report)
        self.assertIn("y=100..300 | **PASS** | none", report)

    def test_faults_can_be_recorded_without_failing(self):
        """The baseline run ends well. A site that passes does too."""
        self.assertEqual(self.run_check("--no-fail", measured={})[0], 0)
        write(self.site / "fr/404/index.html", PAGE.format("fr", "Un bon vin."))
        self.assertEqual(self.run_check()[0], 0)

    def test_a_missing_site_is_refused(self):
        """An empty folder name must not pass as zero pages."""
        self.site = self.site / "nowhere"
        with self.assertRaisesRegex(SystemExit, "Built site directory not found"):
            self.run_check()


if __name__ == "__main__":
    unittest.main()
