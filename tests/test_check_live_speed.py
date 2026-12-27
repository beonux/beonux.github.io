"""Check that the deployed-speed rule refuses a slow page."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_live_speed as speed


class TestSpeedRule(unittest.TestCase):
    """The deployed site follows the release rule."""

    def test_two_of_three_runs_decide(self):
        """One 98 passes. Two do not, nor does a run under 95 or a missing run."""
        self.assertEqual(list(speed.faults("/", [(99, 1900), (98, 2400), (100, 1700)])), [])
        for runs in ([(98, 1900), (98, 1900), (99, 1900)], [(100, 1), (100, 1), (94, 1)], [(100, 1), (100, 1)]):
            with self.subTest(runs=runs):
                self.assertEqual(len(list(speed.faults("/", runs))), 1)

    def test_a_late_picture_is_reported(self):
        """The largest picture has 2.5 seconds."""
        self.assertEqual(len(list(speed.faults("/", [(99, 2501), (99, 1), (99, 1)]))), 1)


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
