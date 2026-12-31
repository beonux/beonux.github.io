"""A release comes from the packed source, is the same twice, and stops when it is not."""

import contextlib
import gzip
import importlib.util
import io
import os
import runpy
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/release.py"
SPEC = importlib.util.spec_from_file_location("release", SCRIPT)
release = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(release)

SMALL = {
    "release.toml": 'name = "kettle"\nmake = ["pages", "KIND=hot"]\nfolder = "out"\nholds = "site"\n',
    "Makefile": "pages:\n\t@mkdir -p out/deep && echo $(KIND) $$SOURCE_DATE_EPOCH > out/deep/page && chmod 700 out/deep/page\n",
    "scripts/check_versions.py": "print('0.0.1')\n",
    "scripts/sbom.py": "print('{}')\n",
    "scripts/cyclonedx.py": "import sys\nprint(sys.stdin.read(), *sys.argv[1:])\n",
    "scripts/release_notes.py": "import sys\nprint('Notes of', *sys.argv[1:])\n",
}


class ReleaseTests(unittest.TestCase):
    """Each test releases a small project of its own."""

    def setUp(self) -> None:
        """Commit that project, at a fixed time."""
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        for name, text in SMALL.items():
            (self.root / name).parent.mkdir(exist_ok=True)
            (self.root / name).write_text(text, encoding="utf-8")
        self.enterContext(mock.patch.object(release, "ROOT", self.root))
        self.commit()

    def commit(self) -> None:
        """Keep the files as they are now."""
        who = {f"GIT_{role}_{part}": "2026-01-02T03:04:05Z" if part == "DATE" else "a@example.org"
               for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL", "DATE")}  # fmt: skip
        for words in (["init", "-q"], ["add", "-A"], ["-c", "commit.gpgsign=false", "commit", "-qm", "All"]):
            subprocess.run(["git", "-C", str(self.root), *words], check=True, env={**os.environ, **who})

    def run_part(self, *words: str) -> str:
        """What the program says to one call."""
        said = io.StringIO()
        with contextlib.redirect_stdout(said), mock.patch.dict(os.environ, DIST=str(self.root / "dist")):
            self.assertEqual(release.main(*words), 0)
        return said.getvalue()

    def test_the_files_hold_the_source_and_what_was_made_from_it(self) -> None:
        """A file that nobody committed is in neither. Owners, times and rights are fixed."""
        (self.root / "secret").write_text("not committed", encoding="utf-8")
        sums = self.run_part("files")
        names = ["kettle-0.0.1-site.tar.gz", "kettle-0.0.1.cdx.json", "kettle-0.0.1.spdx.json", "kettle-0.0.1.tar.gz"]
        self.assertEqual([line.split("  ")[1] for line in sums.splitlines()], names)
        with tarfile.open(self.root / "dist/kettle-0.0.1.tar.gz") as source:
            self.assertNotIn("kettle-0.0.1/secret", source.getnames())
        with tarfile.open(self.root / "dist/kettle-0.0.1-site.tar.gz") as site:
            page = site.getmember("kettle-0.0.1-site/deep/page")
            self.assertEqual((page.uid, page.uname, page.mtime, page.mode), (0, "", 1767323045, 0o755))
            self.assertEqual(site.extractfile(page).read(), b"hot 1767323045\n")

    def test_a_project_without_a_result_has_its_source_only(self) -> None:
        """Then make only has to work."""
        (self.root / "release.toml").write_text('name = "kettle"\nmake = ["pages"]\n', encoding="utf-8")
        self.commit()
        self.assertNotIn("site", self.run_part("files"))

    def test_a_rehearsal_shows_the_notes_and_the_sizes(self) -> None:
        """It leaves nothing behind."""
        said = self.run_part()
        self.assertIn("Notes of kettle 0.0.1\n", said)
        self.assertRegex(said, r"\d\.\d\d MB  kettle-0\.0\.1-site\.tar\.gz\n")
        self.assertTrue(said.endswith("and the same.\n"))
        self.assertFalse((self.root / "dist").exists())

    def test_the_notes_take_what_github_says(self) -> None:
        """The file is handed on."""
        self.assertEqual(self.run_part("notes", "said.md"), "Notes of kettle 0.0.1 said.md\n\n")

    def test_a_result_that_differs_stops_the_rehearsal(self) -> None:
        """The file is named, and so are notes that differ."""
        for name, text, words in (
            ("Makefile", "pages:\n\t@mkdir out && mktemp > out/page\n", "kettle-0.0.1-site.tar.gz"),
            ("scripts/release_notes.py", "import time\nprint(time.time_ns())\n", "the notes"),
        ):
            with self.subTest(name=name):
                (self.root / name).write_text(text, encoding="utf-8")
                self.commit()
                with self.assertRaisesRegex(SystemExit, f"not the same twice.*{words}"):
                    self.run_part("try")
                (self.root / name).write_text(SMALL[name], encoding="utf-8")

    def test_the_command_line_does_what_its_first_word_says(self) -> None:
        """A word that it does not know stops it."""
        with mock.patch("sys.argv", ["release.py", "publish"]), self.assertRaises(KeyError):
            runpy.run_path(str(SCRIPT), run_name="__main__")

    def test_two_archives_of_one_folder_are_the_same(self) -> None:
        """Also when the files are younger."""
        first = release.packed(self.root / "scripts", "x", 1)
        os.utime(self.root / "scripts/sbom.py", (5, 5))
        self.assertEqual(first, release.packed(self.root / "scripts", "x", 1))
        self.assertEqual(gzip.decompress(first)[:1], b"x")


if __name__ == "__main__":
    unittest.main()
