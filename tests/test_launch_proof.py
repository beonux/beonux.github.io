"""Production waits for evidence, and the list follows the words on the pages."""

import importlib.util
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("launch_proof", ROOT / "scripts/check-launch-proof.py")
proof = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(proof)
TODAY = date(2026, 12, 28)
OPEN = {"id": "sound", "page": "live-usb", "en": "Sound works.", "fr": "Le son marche.", "needs": "a named laptop"}
DONE = OPEN | {"proof": "https://github.com/beonux/x", "checked": TODAY}


class LaunchProofTest(unittest.TestCase):
    """A promise is not evidence, and only production stops for it."""

    def test_missing_undated_and_future_evidence_all_wait(self):
        """Evidence needs a link and a date that has passed."""
        for record in (OPEN, DONE | {"proof": "a promise"}, OPEN | {"proof": DONE["proof"]}, DONE | {"checked": date(2027, 1, 1)}):
            self.assertEqual(["sound: a named laptop"], list(proof.waiting([record], TODAY)))
        self.assertEqual([], list(proof.waiting([DONE], TODAY)))

    def test_a_changed_page_is_named(self):
        """A page that no longer says it stops every build."""
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "content/fr").mkdir(parents=True)
            (root / "content/live-usb.md").write_text("Sound works.")
            (root / "content/fr/live-usb.md").write_text("Autre chose.")
            self.assertEqual(["sound: the fr live-usb page says something else"], list(proof.text_faults([OPEN], root)))

    def run_main(self, records, *arguments):
        """Run the command on chosen records."""
        with (
            mock.patch.object(proof.tomllib, "loads", return_value={"statement": records}),
            mock.patch.object(proof, "text_faults", return_value=[]),
            mock.patch("sys.argv", ["check", *arguments]),
            mock.patch("builtins.print"),
        ):
            proof.main()

    def test_only_production_stops(self):
        """The preview stays open while evidence is missing."""
        self.run_main([OPEN])
        self.run_main([DONE], "--production")
        with self.assertRaisesRegex(SystemExit, "a named laptop"):
            self.run_main([OPEN], "--production")

    def test_wrong_words_always_stop(self):
        """Changed words stop the preview too."""
        with (
            mock.patch.object(proof, "text_faults", return_value=["sound: wrong"]),
            mock.patch("sys.argv", ["check"]),
            self.assertRaisesRegex(SystemExit, "wrong"),
        ):
            proof.main()

    def test_the_production_deploy_runs_the_check_first(self):
        """The build job checks first, and the deploy waits for it."""
        steps = (ROOT / ".github/workflows/pages.yml").read_text()
        build, deploy = steps.split("\n  deploy:\n")
        self.assertLess(build.index("actions/checkout@"), build.index("check-launch-proof.py --production"))
        self.assertIn("needs: build", deploy)
        self.assertIn("wrangler deploy --env production", deploy)
