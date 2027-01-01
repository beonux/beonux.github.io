# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""A tag becomes a release only when its commit is on main."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/release.yml"
ASKS = 'place="$(gh api "$repository/compare/main...$GITHUB_SHA" --jq .status)"'


class GateTests(unittest.TestCase):
    """The lines of the workflow, with a gh that gives one answer."""

    def gate(self, answer: str) -> subprocess.CompletedProcess:
        """Run the question and the line after it, as GitHub does."""
        lines = [line.strip() for line in WORKFLOW.read_text(encoding="utf-8").splitlines()]
        start = lines.index(ASKS)
        script = "set -eo pipefail\n" + "\n".join(lines[start : start + 2])
        with tempfile.TemporaryDirectory() as name:
            program = Path(name) / "gh"
            program.write_text(f"#!/bin/sh\n{answer}\n", encoding="utf-8")
            program.chmod(0o755)
            known = {"PATH": f"{name}:{os.environ['PATH']}", "GITHUB_SHA": "abc", "repository": "repos/a/b"}
            return subprocess.run(["bash", "-c", script], env=known, capture_output=True, text=True, check=False)

    def test_a_commit_on_main_passes(self) -> None:
        """The newest commit of main, and an older one."""
        for place in ("identical", "behind"):
            self.assertEqual(self.gate(f"echo {place}").returncode, 0, place)

    def test_a_commit_beside_main_stops_the_release(self) -> None:
        """A branch that is ahead or has gone its own way is named."""
        for place in ("ahead", "diverged"):
            done = self.gate(f"echo {place}")
            self.assertEqual((done.returncode, done.stderr), (1, f"The tag is not on main: {place}\n"))

    def test_a_question_without_an_answer_stops_the_release(self) -> None:
        """An unknown commit, or a GitHub that does not answer."""
        self.assertNotEqual(self.gate("exit 1").returncode, 0)


if __name__ == "__main__":
    unittest.main()
