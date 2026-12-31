"""scripts/check_dependencies.py: a new package from other people does not slip in."""

import contextlib
import importlib.util
import io
import json
import runpy
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_dependencies.py"
SPEC = importlib.util.spec_from_file_location("check_dependencies", SCRIPT)
dependencies = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(dependencies)

LOCK = {"packages": {"": {"devDependencies": {"tool": "1.0.0"}}, "node_modules/tool": {}, "node_modules/part": {}}}


class TestDependencies(unittest.TestCase):
    """A small repository with two lock files."""

    def setUp(self) -> None:
        """One lock file of npm with two packages, one of pip with one."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "docs").mkdir()
        (self.root / "package-lock.json").write_text(json.dumps(LOCK))
        (self.root / "ruff.txt").write_text("# only a remark\nruff==1.2.3 \\\n    --hash=sha256:00\n")

    def answer(self, npm: int, words: str) -> tuple[int, str]:
        """The result with this number for npm and these words in the list."""
        (self.root / "dependency-baseline.json").write_text(json.dumps({"package-lock.json": npm, "ruff.txt": 1}))
        (self.root / "docs" / "DEPENDENCIES.md").write_text(words)
        said = io.StringIO()
        with mock.patch.object(dependencies, "ROOT", self.root), contextlib.redirect_stdout(said):
            return dependencies.main(), said.getvalue()

    def test_the_agreed_number_of_packages_passes(self) -> None:
        """Two and one make three."""
        self.assertEqual(self.answer(2, "`tool` `ruff`"), (0, "dependencies: 3 from other people, none new\n"))

    def test_one_package_more_or_less_than_agreed_fails(self) -> None:
        """More needs a yes, and fewer has to be written down."""
        self.assertIn("2 packages, 1 allowed. A new one", self.answer(1, "`tool` `ruff`")[1])
        self.assertIn("2 packages, 3 allowed. Write the smaller", self.answer(3, "`tool` `ruff`")[1])

    def test_a_package_without_a_reason_is_named(self) -> None:
        """The list has to say why each one is there."""
        code, said = self.answer(2, "`ruff`")
        self.assertEqual((code, said), (1, "docs/DEPENDENCIES.md does not name tool\n"))

    def test_this_repository_holds_its_agreed_number(self) -> None:
        """The program as the gate calls it."""
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(end.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
