"""Check that the live-site check notices a page that is missing, changed or redirected."""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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

    def test_ignored_files_follow_the_rules_of_the_host(self):
        """A name counts at any depth, and a path counts from the top."""
        for name, pattern, left_out in (
            ("a/b/c.txt", "a/b", True),
            ("a/b/c.txt", "b", True),
            ("a/b/c.txt", "*.txt", True),
            ("a.txt", "a.txt", True),
            ("x/a/b/c.txt", "a/b", False),
            ("a/bc/d.txt", "a/b", False),
        ):
            with self.subTest(name=name, pattern=pattern):
                self.assertEqual(check_live.ignored(name, [pattern]), left_out)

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

    def test_every_header_the_live_check_expects_is_set_by_the_site(self):
        """A header is expected with the value that the first block of the header file gives it."""
        block = (check_live.ROOT / "assets/worker-headers").read_text().split("\n\n")[0]
        given = {name.strip().lower(): value for name, _, value in (line.partition(":") for line in block.splitlines()[1:])}
        for name, value in check_live.HEADERS.items():
            with self.subTest(header=name):
                self.assertIn(value, given[name])

    def test_no_answer_is_a_fault(self):
        """A host that does not answer is reported, not raised."""
        self.assertEqual(check_live.fetch("http://127.0.0.1:9/")[0], 0)

    def test_the_zone_rules_are_checked_on_the_real_domain(self):
        """Plain http, www and untidy addresses each reach the page in one permanent step."""

        def answer(url):
            """Answer as the zone does, except that www answers with a temporary redirect."""
            return (
                (302 if "www." in url else 301),
                {"location": url.replace("http:", "https:").replace("www.", "").replace("/tour?", "/tour/?").replace("index.html", "")},
                b"",
            )

        with mock.patch.object(check_live, "fetch", answer):
            faults = [fault for fault in check_live.host_faults("https://beonux.com") if fault]
        self.assertEqual(
            faults, ["https://www.beonux.com/tour/?q=1: answered 302 https://beonux.com/tour/?q=1, expected https://beonux.com/tour/?q=1"]
        )

    def run_check(self, *arguments, broken="", zone_fault=False):
        """Run the check against pretend answers that serve the site as its host does."""

        def answer(url):
            """Serve the files, the redirect, the zone rules and the headers of the live site."""
            path = url.partition("site.test")[2]
            headers = check_live.HEADERS | {"strict-transport-security": "max-age=1"}
            if path == "/old/":
                return 301, {"location": "/tour/"}, b""
            if "www." in url and zone_fault:
                return 200, {}, b""
            if "www." in url or "?" in url or url.startswith("http:") or path.endswith("index.html"):
                return 301, {"location": "https://site.test/tour/" + ("?q=1" if "?" in url else "")}, b""
            page = self.site / path.strip("/") / "index.html"
            return (200, headers, page.read_bytes() + broken.encode()) if page.is_file() else (404, {}, b"")

        out = io.StringIO()
        with (
            mock.patch.object(check_live, "fetch", answer),
            contextlib.redirect_stdout(out),
            mock.patch.object(sys, "argv", ["check", "--origin", "https://site.test/", "--public", str(self.site), *arguments]),
        ):
            return check_live.main(), out.getvalue()

    def test_a_good_live_site_passes_and_a_changed_one_fails(self):
        """The exit code and the summary agree."""
        code, printed = self.run_check()
        self.assertEqual((code, "2 files compared, 0 faults" in printed), (0, True), printed)
        self.assertIn("https://www.site.test/tour/?q=1: answered 200", self.run_check(zone_fault=True)[1])
        code, printed = self.run_check(broken="!")
        self.assertEqual((code, "2 files compared, 2 faults" in printed), (1, True), printed)

    def test_the_live_site_is_not_a_preview(self):
        """A preview must stay out of search, and the live site must not."""
        printed = self.run_check("--preview")[1]
        self.assertIn("X-Robots-Tag is missing from the preview", printed)
        self.assertIn("2 files compared, 1 faults", printed)


if __name__ == "__main__":
    unittest.main()
