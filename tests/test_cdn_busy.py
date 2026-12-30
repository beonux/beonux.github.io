"""The picture check waits when cloudcdn.pro asks it to, and still reports a file it never gets."""

import contextlib
import email.message
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("cdn_assets", ROOT / "scripts/cdn_assets.py")
CDN = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CDN)
SOURCE = next(path for path in sorted((ROOT / "images").rglob("*.webp")) if "diagrams" not in path.parts)
NAME = SOURCE.relative_to(ROOT / "images").with_suffix("").as_posix() + "-0.0.1.webp"


def refused(code, wait=None):
    """Build the answer of a server that refuses."""
    headers = email.message.Message()
    if wait is not None:
        headers["Retry-After"] = wait
    return HTTPError(CDN.BASE + NAME, code, "refused", headers, None)


class TestBusyServer(unittest.TestCase):
    """How the check behaves when the picture server refuses a request."""

    def compare(self, *answers):
        """Return the finding, the waits and the number of requests for these answers."""
        with mock.patch.object(CDN.urllib.request, "urlopen", side_effect=answers) as opened, mock.patch.object(CDN.time, "sleep") as slept:
            finding = CDN.compare_published(NAME)
        return finding, [call.args[0] for call in slept.call_args_list], opened.call_count

    def test_it_waits_as_long_as_the_server_asks(self):
        """The time in Retry-After is the time it waits."""
        right = io.BytesIO(SOURCE.read_bytes())
        self.assertEqual(self.compare(refused(429, "7"), right), (None, [7], 2))

    def test_it_waits_ten_seconds_without_a_usable_time(self):
        """No time, or a date, means ten seconds."""
        for given in (None, "Wed, 21 Oct 2026 07:28:00 GMT"):
            with self.subTest(given=given):
                self.assertEqual(self.compare(refused(429, given), io.BytesIO(SOURCE.read_bytes())), (None, [10], 2))

    def test_a_long_wait_is_cut_to_a_minute(self):
        """An hour would stop the build, so a minute is the most."""
        self.assertEqual(self.compare(refused(429, "3600"), io.BytesIO(SOURCE.read_bytes()))[1], [60])

    def test_a_server_that_stays_busy_is_a_finding(self):
        """Four refusals in a row fail the check."""
        finding, waits, requests = self.compare(*[refused(429, "1")] * 4)
        self.assertIn("429", finding)
        self.assertEqual((len(waits), requests), (3, 4))

    def test_a_missing_file_is_reported_at_once(self):
        """Waiting does not help a file that is not there."""
        finding, waits, requests = self.compare(refused(404))
        self.assertIn("404", finding)
        self.assertEqual((waits, requests), ([], 1))

    def test_a_wrong_file_is_still_a_finding_after_a_wait(self):
        """A second try compares the file as strictly as the first."""
        self.assertIn("differs", self.compare(refused(429, "1"), io.BytesIO(b"other"))[0])


class TestPlannedPictures(unittest.TestCase):
    """What a pull request may wait for before launch day, and what it may not."""

    def planned(self, plan, *answers):
        """Return the findings and the message for this plan, with one page that uses one picture."""
        with tempfile.TemporaryDirectory() as folder:
            public, listed = Path(folder) / "public", Path(folder) / "plan.txt"
            public.mkdir()
            (public / "index.html").write_text(f'<img src="{CDN.BASE}{NAME}">')
            listed.write_text("\n".join(plan))
            said = io.StringIO()
            with (
                mock.patch.object(CDN, "PLANNED", listed),
                contextlib.redirect_stdout(said),
                mock.patch.object(CDN.urllib.request, "urlopen", side_effect=answers),
            ):
                return CDN.planned(public), said.getvalue()

    def test_a_planned_picture_may_be_missing(self):
        """It is named as waiting, and is no fault."""
        faults, said = self.planned([NAME], refused(404))
        self.assertEqual(faults, [])
        self.assertIn("1 images are not uploaded yet", said)

    def test_a_missing_picture_without_a_plan_is_a_fault(self):
        """A forgotten upload still fails the check."""
        faults, said = self.planned([], refused(404))
        self.assertEqual(faults, [f"{NAME}: not on cloudcdn.pro (404)"])
        self.assertIn("0 images", said)

    def test_a_planned_picture_that_differs_is_a_fault(self):
        """The plan excuses a file that is absent, never one that is wrong."""
        self.assertIn("differs", self.planned([NAME], io.BytesIO(b"other"))[0][0])

    def test_a_planned_picture_behind_a_broken_server_is_a_fault(self):
        """Only a clear answer that the file is absent counts as waiting."""
        self.assertIn("500", self.planned([NAME], refused(500))[0][0])

    def test_a_plan_for_an_unused_picture_is_a_fault(self):
        """The list cannot keep names that no page needs."""
        self.assertIn("no page uses it", self.planned([NAME, "home/old-0.0.1.webp"], refused(404))[0][0])

    def test_the_command_planned_reports_success(self):
        """The command ends with zero when only planned files are missing."""
        with mock.patch.object(CDN, "planned", return_value=[]), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(CDN.main(["planned"]), 0)


if __name__ == "__main__":
    unittest.main()
