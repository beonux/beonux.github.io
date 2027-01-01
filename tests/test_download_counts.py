"""The number of downloads on the release pages."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import UTC, date, datetime
from pathlib import Path

PROGRAM = Path(__file__).resolve().parents[1] / "scripts/download_counts.py"
SPEC = importlib.util.spec_from_file_location("download_counts", PROGRAM)
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)

LINK = '<p><a href="https://github.com/beonux/beonux-core/releases/download/v0.0.1/beonux-v0.0.1.raw.xz">Get it</a>. Take it.</p>'
IMAGE = "beonux-v0.0.1.raw.xz"


def release(downloads: dict[str, int], **more: bool) -> dict:
    """One release as GitHub describes it."""
    assets = [{"name": name, "download_count": count} for name, count in downloads.items()]
    return {"draft": False, "prerelease": False, "assets": assets, **more}


class DownloadCounts(unittest.TestCase):
    """What a visitor reads, and when there is nothing to read."""

    def setUp(self) -> None:
        """A built site with both release pages."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.site = Path(folder.name) / "public"
        self.answer = Path(folder.name) / "downloads.json"
        for page in tool.PAGES:
            (self.site / page).parent.mkdir(parents=True)
            (self.site / page).write_text(f"<main>{LINK}<p>After</p></main>", encoding="utf-8")

    def run_with(self, text: str) -> tuple[int, str, str, str]:
        """Give the program this answer of GitHub: its result, what it says, and both pages."""
        self.answer.write_text(text, encoding="utf-8")
        noon = datetime(2027, 1, 1, 12, tzinfo=UTC).timestamp()
        os.utime(self.answer, (noon, noon))
        return self.run_tool()

    def run_tool(self) -> tuple[int, str, str, str]:
        """Run the program on the site."""
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            result = tool.main([str(self.site), str(self.answer)])
        return result, said.getvalue(), *((self.site / page).read_text(encoding="utf-8") for page in tool.PAGES)

    def test_both_pages_say_the_number_and_its_day(self) -> None:
        """The sentence follows the download link, in the language of the page."""
        result, _, english, french = self.run_with(json.dumps([[release({IMAGE: 1200})], [release({"beonux-v0.0.2.raw.xz": 34})]]))
        self.assertEqual(result, 0)
        self.assertIn(f"{LINK}<p>Downloaded 1,234 times by 1 January 2027. GitHub counts files, not people.</p><p>After", english)
        self.assertIn(
            f"{LINK}<p>Téléchargé 1 234 fois au 1er janvier 2027. GitHub compte les fichiers, pas les personnes.</p><p>After", french
        )

    def test_only_whole_images_of_real_releases_count(self) -> None:
        """An update, a list of codes, a draft and a test version are no download of Beonux."""
        parts = {"beonux-v3_0.0.1.usr-x86-64.raw.zst": 500, "SHA256SUMS": 90, "beonux-v3_0.0.1.efi": 7, "beonux-v0.0.1-dev.9.raw.xz": 4}
        pages = [[release({IMAGE: 2, **parts}), release({IMAGE: 30}, draft=True), release({IMAGE: 60}, prerelease=True)]]
        self.assertEqual(tool.downloads(pages), 2)

    def test_the_disc_image_counts_as_a_download_too(self) -> None:
        """The same file has a second name for virtual machines, and a test version of it does not count."""
        discs = {"beonux-v0.0.1.iso.xz": 5, "beonux-v0.0.1-dev.9.iso.xz": 40, "beonux-v0.0.1.iso.xz.sig": 70}
        self.assertEqual(tool.downloads([[release({IMAGE: 2, **discs})]]), 7)

    def test_nothing_is_said_without_a_download(self) -> None:
        """Before the release, and at zero, the pages stay as they are."""
        for answer in ("[[]]", json.dumps([[release({IMAGE: 0})]])):
            with self.subTest(answer):
                result, _, english, french = self.run_with(answer)
                self.assertEqual((result, "Downloaded" in english, "Téléchargé" in french), (0, False, False))

    def test_a_missing_answer_leaves_the_pages_alone(self) -> None:
        """A build on a computer of one's own asks nobody."""
        result, said, english, _ = self.run_tool()
        self.assertEqual((result, "Downloaded" in english), (0, False))
        self.assertIn("no answer", said)

    def test_a_broken_answer_warns_and_still_builds(self) -> None:
        """A bad answer of GitHub must not hold back the website, nor pass in silence."""
        for answer in ("", "{", '{"message": "Not Found"}', '[[{"draft": false}]]', "[[7]]"):
            with self.subTest(answer):
                result, said, english, _ = self.run_with(answer)
                self.assertEqual((result, "Downloaded" in english), (0, False))
                self.assertIn("::warning::", said)

    def test_a_page_without_its_link_fails(self) -> None:
        """A sentence that has lost its place is a fault of ours."""
        (self.site / tool.PAGES[1]).write_text("<main></main>", encoding="utf-8")
        result, said, english, _ = self.run_with(json.dumps([[release({IMAGE: 5})]]))
        self.assertEqual((result, "Downloaded" in english), (1, False))
        self.assertIn("fr/release/index.html", said)

    def test_one_download_reads_as_one(self) -> None:
        """One is not "1 times"."""
        english, french = tool.sentences(1, date(2027, 2, 3))
        self.assertTrue(english.startswith("Downloaded once by 3 February 2027."))
        self.assertTrue(french.startswith("Téléchargé une fois au 3 février 2027."))

    def test_the_program_runs_by_itself(self) -> None:
        """The build calls it as a program."""
        done = subprocess.run([sys.executable, str(PROGRAM), str(self.site), str(self.answer)], capture_output=True, text=True, check=False)
        self.assertEqual(done.returncode, 0, done.stderr)


if __name__ == "__main__":
    unittest.main()
