"""Start every script by its name, as the Makefile does, and read how it ends."""

import contextlib
import io
import runpy
import unittest
from unittest import mock

from support import ROOT, folder

EMPTY = "a folder without a site"
# Script, words after its name, and how it ends: None when it stops by itself.
COMMANDS = [
    ("cdn_assets", ["nothing"], "cdn_assets.py check"),
    ("check-claims", [], None),
    ("check-diagrams", [], None),
    ("check-launch-proof", ["--help"], 0),
    ("check-readability-and-layout", ["--help"], 0),
    ("check_links", ["--help"], 0),
    ("check_live", ["--help"], 0),
    ("check_live_speed", ["--help"], 0),
    ("check_touch", [EMPTY], 1),
    ("observability", ["--compact"], 0),
    ("sbom", ["--verify"], 0),
]


class TestCommands(unittest.TestCase):
    """A script that cannot start checks nothing."""

    def start(self, name, words=()):
        """Run a script as a program, and return its exit status."""
        said = io.StringIO()
        with mock.patch("sys.argv", [name, *words]), contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            try:
                runpy.run_path(str(ROOT / f"scripts/{name}.py"), run_name="__main__")
            except SystemExit as end:
                return end.code
        return None

    def test_each_script_starts(self):
        """The status it ends with comes from its own work."""
        empty = str(folder(self))
        for name, words, expected in COMMANDS:
            with self.subTest(name):
                status = self.start(name, [empty if word == EMPTY else word for word in words])
                if isinstance(expected, str):
                    self.assertIn(expected, status)
                else:
                    self.assertEqual(status, expected)

    def test_without_its_tools_a_script_says_so(self):
        """No browser and no audit tool are failures, never a pass."""
        with mock.patch("devtools.find_browser", return_value=None):
            self.assertEqual(self.start("browser_coverage"), 1)
        with mock.patch("shutil.which", return_value=None):
            self.assertIn("make verify-website", self.start("verify-website"))

    def test_the_scripts_that_write_begin_their_work(self):
        """Each is stopped at its first step, so that a test leaves the site alone."""
        for name, step in (("build-discovery", "site_messages.load_messages"),
                           ("render-diagrams", "concurrent.futures.ThreadPoolExecutor")):
            with self.subTest(name), mock.patch(step, side_effect=InterruptedError(name)), \
                    self.assertRaisesRegex(InterruptedError, name):
                self.start(name)


if __name__ == "__main__":
    unittest.main()
