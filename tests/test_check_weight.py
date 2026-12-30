"""Check that a page that loads too much is found and named."""

import base64
import contextlib
import hashlib
import io
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from support import folder, write

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import check_weight


class TestWeight(unittest.TestCase):
    """Run the check on small pages."""

    def run_check(self, pages, **files):
        """Build a site from the pages and more files, and return the exit code and the report."""
        public = folder(self)
        for name, body in pages.items():
            write(public / name / "index.html", f'<!doctype html><html lang="en"><title>T</title><body>{body}</body></html>')
        for name, text in files.items():
            write(public / f"{name}.js", text)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check_weight.check(public)
        return code, out.getvalue()

    def test_a_heavy_page_is_named_with_its_largest_file(self):
        """The light page beside it passes."""
        noise = random.Random(1).randbytes(check_weight.LIMIT).hex()  # Compressed, it is as heavy as the bytes behind it.
        code, report = self.run_check({"": "<p>Light</p>", "big": '<script src="/big.js"></script>'}, big="//" + noise)
        self.assertEqual(code, 1)
        self.assertRegex(report, r"/big/ loads \d{3} KB, more than 700\. Largest: /big\.js \d{3} KB")
        self.assertIn("2 pages, 1 too heavy", report)

    def test_pictures_of_the_image_server_count(self):
        """They come from images/ under their published names."""
        name = "home/hero-display-light-1600-0.0.1.webp"
        size = check_weight.cdn_assets.source_of(name).stat().st_size // 1024
        with mock.patch.object(check_weight, "LIMIT", 1024):
            code, report = self.run_check({"": f'<img src="{check_weight.cdn_assets.BASE}{name}" alt="">'})
        self.assertEqual((code, f"/cdn/{name} {size} KB" in report), (1, True), report)

    def test_a_changed_style_sheet_still_counts_its_picture(self):
        """Its checksum fits only the addresses it had before, so a browser would drop it, and its picture with it."""
        name = "home/hero-display-light-1600-0.0.1.webp"
        public = folder(self)
        write(public / "a.css", f"p {{ background: url({check_weight.cdn_assets.BASE}{name}) }}")
        checksum = "sha384-" + base64.b64encode(hashlib.sha384((public / "a.css").read_bytes()).digest()).decode()
        write(
            public / "index.html",
            f'<!doctype html><title>T</title><link rel="stylesheet" href="/a.css" integrity="{checksum}"><p>Words</p>',
        )
        with tempfile.TemporaryDirectory() as room:
            copy = Path(room) / "site"
            check_weight.with_pictures(public, copy)
            with check_weight.serve(copy) as origin:
                self.assertIn(f"/cdn/{name}", check_weight.loaded(check_weight.find_browser(), origin + "/"))

    def test_a_missing_page_or_browser_never_counts_as_light(self):
        """Each says why."""
        self.assertIn("No page in", self.run_check({})[1])
        with mock.patch.object(check_weight, "find_browser", return_value=None):
            code, report = self.run_check({"": "<p>Words</p>"})
        self.assertEqual((code, "was not found" in report), (1, True))

    def test_the_weight_command_fails_on_an_empty_folder(self):
        """Started as in the Makefile."""
        done = subprocess.run([sys.executable, check_weight.__file__, str(folder(self))], capture_output=True, text=True, check=False)
        self.assertEqual((done.returncode, "No page in" in done.stdout), (1, True), done.stderr)


if __name__ == "__main__":
    unittest.main()
