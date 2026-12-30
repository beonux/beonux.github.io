"""Check that the coverage gate finds a line that no test runs."""

import subprocess
import sys
import unittest

from support import ROOT, folder, write

TOOL = "#!/usr/bin/env python3\nimport sys\ndef more():\n    return 1\nprint(len(sys.argv))\n"
TEST = """import subprocess, sys, unittest
class T(unittest.TestCase):
    def test_the_tool_can_be_started(self):
        subprocess.run([sys.executable, 'tool'], check=True)
"""


class TestCoverage(unittest.TestCase):
    """Measure a small repository with one program and one test."""

    def test_a_line_that_never_runs_is_a_fault(self):
        """A program that a test starts is measured, and its number of the line is given."""
        small = folder(self)
        write(small / "tool", TOOL)
        write(small / "tests/test_tool.py", TEST)
        subprocess.run(["git", "init", "-q", small], check=True)
        subprocess.run(["git", "-C", small, "add", "."], check=True)
        for floor, status in (("100", 1), ("70", 0)):
            done = subprocess.run([sys.executable, ROOT / "scripts/coverage.py", floor, small],
                                  capture_output=True, text=True, check=False)
            self.assertEqual(done.returncode, status, done.stderr)
            self.assertIn("tool: 1 of 4 lines never run: [4]", done.stdout)


if __name__ == "__main__":
    unittest.main()
