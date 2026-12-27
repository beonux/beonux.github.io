"""Check that the live-site check notices a page that is missing, changed or redirected."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_live
from devtools import serve


class TestCheckLive(unittest.TestCase):
    """Compare a small site with a server's copy of it."""

    def setUp(self):
        """Build a site with a page, a file the host leaves out and one retired address."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.site = Path(folder.name)
        (self.site / "tour").mkdir()
        (self.site / "partials").mkdir()
        (self.site / "index.html").write_text("home")
        (self.site / "tour/index.html").write_text("tour")
        (self.site / "partials/header.html").write_text("part")
        (self.site / ".assetsignore").write_text(".meta/\npartials/\n")
        (self.site / "_redirects").write_text("/old/ /tour/ 301\n")

    def test_only_served_files_are_expected(self):
        """Pages use their folder address. Files the host ignores are left out."""
        self.assertEqual(sorted(check_live.published(self.site)), ["/", "/tour/"])

    def test_changed_and_missing_files_are_reported(self):
        """The same bytes pass. Other bytes and a missing file do not."""
        with serve(self.site) as origin:
            page = self.site / "tour/index.html"
            self.assertEqual(check_live.file_fault(origin, "/tour/", page), "")
            self.assertIn("differs", check_live.file_fault(origin, "/", page))
            self.assertIn("404", check_live.file_fault(origin, "/gone/", page))

    def test_a_retired_address_that_does_not_redirect_is_a_fault(self):
        """The plain server has no redirects, security headers or noindex."""
        with serve(self.site) as origin:
            faults, total = check_live.check(origin, self.site, preview=True)
        self.assertEqual(total, 2)
        self.assertIn("/old/: answered 404", " ".join(faults))
        self.assertIn("/: X-Robots-Tag is missing from the preview", faults)

    def test_no_answer_is_a_fault(self):
        """A host that does not answer is reported, not raised."""
        self.assertEqual(check_live.fetch("http://127.0.0.1:9/")[0], 0)


if __name__ == "__main__":
    unittest.main()
