"""Check that the benchmark notices a slow step, and only a clearly slow one."""

import contextlib
import io
import json
import runpy
import sys
import unittest
from unittest import mock

from support import ROOT, folder, load, write

bench = load("bench")


class TestBench(unittest.TestCase):
    """Measure one small step against a record."""

    def answer(self, before, now, words=()):
        """The exit status, the words and the record after one step took `now` yardsticks."""
        step = {"command": ["true"], **({"yardsticks": before} if before else {})}
        record, said = write(folder(self) / "bench.json", json.dumps({"build": step})), io.StringIO()
        with (
            mock.patch.object(bench, "RECORD", record),
            contextlib.redirect_stdout(said),
            mock.patch.object(bench, "measure", return_value={"ms": 7, "yardsticks": now}),
        ):
            status = bench.main(list(words))
        return status, said.getvalue(), json.loads(record.read_text())["build"].get("yardsticks")

    def test_only_a_clearly_slower_step_is_a_fault(self):
        """Noise passes, and the record stays as it was."""
        self.assertEqual(self.answer(2.0, 2.9)[::2], (0, 2.0))
        status, said, record = self.answer(2.0, 3.1)
        self.assertEqual((status, record), (1, 2.0))
        self.assertIn("Clearly slower: build", said)

    def test_a_new_record_is_written_only_when_asked(self):
        """A step without a record cannot be slower than it."""
        self.assertEqual(self.answer(None, 3.0)[::2], (0, None))
        self.assertEqual(self.answer(2.0, 9.0, ["record"])[::2], (0, 9.0))

    def test_a_slow_step_is_measured_as_slow(self):
        """The time comes from the step itself, and a step that fails stops the measurement."""
        with mock.patch.object(bench, "RUNS", 3):
            quick, slow = (bench.measure([sys.executable, "-c", f"import time; time.sleep({pause})"]) for pause in (0, 0.4))
        # A busy computer makes both longer. The slow step is never shorter than its pause.
        self.assertGreaterEqual(slow["ms"], 400)
        self.assertGreater(slow["ms"], quick["ms"])
        self.assertGreater(slow["yardsticks"], quick["yardsticks"])
        with self.assertRaises(bench.subprocess.CalledProcessError):
            bench.run([sys.executable, "-c", "raise SystemExit(3)"])

    def test_two_versions_are_compared_on_one_computer(self):
        """A step that became slower is a fault, the same step is not, and a new one only has to work."""
        root = folder(self).resolve()
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false", "-C", str(root)]
        steps = {name: {"command": [sys.executable, f"{name}.py"]} for name in ("same", "slower")}
        write(root / "same.py", "print(100)")
        write(root / "slower.py", "print(100)")
        (root / "data").mkdir()
        write(root / "data/bench.json", json.dumps(steps))
        for words in (["init", "-q"], ["add", "."], ["commit", "-q", "--no-verify", "-m", "one"]):
            bench.subprocess.run([*git, *words], check=True)
        write(root / "slower.py", "print(900)")
        write(root / "data/bench.json", json.dumps({**steps, "new": {"command": [sys.executable, "-c", "print(40)"]}}))

        def told(command, place=None):
            """Each step says how long it took, so that a busy computer cannot change the answer."""
            done = bench.subprocess.run(command, cwd=place or root, check=True, capture_output=True, text=True)
            return int(done.stdout) / 1000

        said = io.StringIO()
        with mock.patch.multiple(bench, ROOT=root, RECORD=root / "data/bench.json", RUNS=3, timed=told), contextlib.redirect_stdout(said):
            self.assertEqual(bench.main(["since", "HEAD"]), 1)
        self.assertIn("Clearly slower: slower\n", said.getvalue())
        self.assertRegex(said.getvalue(), r"new: 40 ms, nothing earlier")
        left = bench.subprocess.run([*git, "worktree", "list"], capture_output=True, text=True, check=True).stdout
        self.assertEqual(len(left.splitlines()), 1)

    def test_the_command_reads_the_record_of_this_site(self):
        """Every step of the record is run when the script is started by its name."""
        steps = json.loads(bench.RECORD.read_text())
        with (
            mock.patch("subprocess.run") as run,
            mock.patch("sys.argv", ["bench"]),
            contextlib.redirect_stdout(io.StringIO()),
            self.assertRaises(SystemExit) as end,
        ):
            runpy.run_path(str(ROOT / "scripts/bench.py"), run_name="__main__")
        self.assertEqual(end.exception.code, 0)
        self.assertEqual([call.args[0] for call in run.call_args_list[:: bench.RUNS]], [step["command"] for step in steps.values()])


if __name__ == "__main__":
    unittest.main()
