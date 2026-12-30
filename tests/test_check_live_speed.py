"""Check that the deployed-speed rule refuses a slow page."""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_live_speed as speed


class TestSpeedRule(unittest.TestCase):
    """The deployed site follows the release rule."""

    def test_two_of_three_runs_decide(self):
        """One 98 passes. Two do not, nor does a run under 95 or a missing run."""
        self.assertEqual(list(speed.faults("/", [(99, 1900), (98, 2400), (100, 1700)])), [])
        self.assertEqual(list(speed.faults("/", [(99, 2500), (95, 1), (99, 1)])), [], "the limits themselves are allowed")
        for runs in ([(98, 1900), (98, 1900), (99, 1900)], [(100, 1), (100, 1), (94, 1)], [(100, 1), (100, 1)]):
            with self.subTest(runs=runs):
                self.assertEqual(len(list(speed.faults("/", runs))), 1)

    def test_a_late_picture_is_reported(self):
        """The largest picture has 2.5 seconds."""
        self.assertEqual(len(list(speed.faults("/", [(99, 2501), (99, 1), (99, 1)]))), 1)


class TestMeasuring(unittest.TestCase):
    """Run the check with a pretend Lighthouse."""

    def run_check(self, score=0.99, slow_first=0, **changes):
        """Give every page the same result, after a number of slow loads."""
        loads = []

        def lighthouse(command, check):
            """Write the report where the check looks for it."""
            self.assertTrue(check)
            loads.append(command[1])
            now = 0.8 if len(loads) <= slow_first else score
            report = next(part for part in command if part.startswith("--output-path=")).split("=", 1)[1]
            Path(report).write_text(
                json.dumps(
                    {
                        "categories": {"performance": {"score": now}},
                        "finalDisplayedUrl": command[1],
                        "audits": {"largest-contentful-paint": {"numericValue": 1900.4}},
                    }
                    | changes
                )
            )

        out = io.StringIO()
        with (
            tempfile.TemporaryDirectory() as temp,
            mock.patch.object(speed.subprocess, "run", lighthouse),
            contextlib.redirect_stdout(out),
            mock.patch.object(sys, "argv", ["check", "--origin", "https://site.test/", "--out", temp + "/new"]),
        ):
            return speed.main(), out.getvalue(), len(list(Path(temp, "new").iterdir()))

    def test_four_pages_are_measured_three_times(self):
        """A fast site passes. A slow one fails, and each page is named."""
        failed, printed, reports = self.run_check()
        self.assertEqual((failed, reports, " 99  1900 ms" in printed), (False, 13, True))
        failed, printed, _reports = self.run_check(score=0.9)
        self.assertEqual((failed, printed.count("scored [90, 90, 90]")), (True, 4))

    def test_only_the_first_load_of_the_machine_is_not_judged(self):
        """It is still printed. The same page has to be fast in the loads after it."""
        failed, printed, _reports = self.run_check(slow_first=1)
        self.assertEqual((failed, "(warm-up)        80  1900 ms, not judged" in printed), (False, True), printed)
        self.assertTrue(self.run_check(slow_first=2)[0])

    def test_a_result_for_another_page_is_refused(self):
        """A redirect, an error or a missing score is no measurement."""
        for changes in ({"finalDisplayedUrl": "https://site.test/other/"}, {"runtimeError": {"code": "NO_FCP"}}, {"score": None}):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, "No speed result for https://site.test/"):
                self.run_check(**changes)


class TestPageHead(unittest.TestCase):
    """Nothing holds up the main picture or the styles."""

    def test_policy_and_preloads_come_before_the_first_script(self):
        """A script above the security policy costs a round trip."""
        for page in ("", "fr/", "intel-mac/"):
            html = (ROOT / "public" / page / "index.html").read_text()
            script = html.index("<script")
            self.assertLess(html.index("Content-Security-Policy"), script)
            self.assertLess(html.index('rel="preload"'), script)


class TestStrayFiles(unittest.TestCase):
    """Search engines find one robots file, one feed and one sitemap."""

    def test_no_folder_carries_its_own_copy(self):
        """Only the root has them, and no news sitemap exists."""
        public = ROOT / "public"
        for name, places in (("robots.txt", [public]), ("rss.xml", [public]), ("sitemap.xml", [public]), ("news-sitemap.xml", [])):
            self.assertEqual([file.parent for file in public.rglob(name)], places, name)


if __name__ == "__main__":
    unittest.main()
