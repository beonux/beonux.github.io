"""Tests that a failed release check still leaves its measurements behind."""

import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
SPEC = importlib.util.spec_from_file_location("verify_website", ROOT / "scripts/verify-website.py")
VERIFY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFY)


class TestEvidence(unittest.TestCase):
    """The workflow can only upload evidence it was told about."""

    def test_evidence_is_announced_before_anything_can_fail(self):
        """A failure in the first measurement leaves the folder's address in the job output."""
        with tempfile.TemporaryDirectory(dir=ROOT) as audits, tempfile.NamedTemporaryFile() as output:
            with (
                mock.patch.object(VERIFY, "AUDITS", Path(audits)),
                mock.patch.object(VERIFY.shutil, "which", return_value="lighthouse"),
                mock.patch.object(VERIFY, "public_digest", side_effect=RuntimeError("stop")),
                mock.patch.dict(os.environ, {"GITHUB_OUTPUT": output.name}),
                mock.patch("builtins.print"),
                self.assertRaises(RuntimeError),
            ):
                VERIFY.run()
            written = Path(output.name).read_text()
        self.assertRegex(written, r"^evidence=.+/release-\w+\n$")

    def test_speed_table_names_each_page_and_run(self):
        """The log shows which page was slow and by how much."""
        runs = [{"performance": 98, "lcpMs": 2366}, {"performance": 100, "lcpMs": 1053}]
        self.assertRegex(VERIFY.speed_table([{"route": "/tour/", "runs": runs}]), r"/tour/ +98  2366 ms  100  1053 ms")


if __name__ == "__main__":
    unittest.main()
