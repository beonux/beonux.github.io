"""Check that the browser coverage gate counts honestly and stops on every kind of fault."""

import contextlib
import io
import re
import unittest
from unittest import mock

from support import ROOT, folder, load, write

gate = load("browser_coverage")


class FakeChrome:
    """Answer the calls of one visit; the visit ends with this fault."""

    def __init__(self, fault="", scripts=()):
        self.fault, self.scripts, self.calls = fault, list(scripts), []

    def call(self, method, params=None):
        """Return what Chrome would for one call."""
        self.calls.append((method, params))
        if method == "Page.addScriptToEvaluateOnNewDocument":
            return {"identifier": "1"}
        if method == "Profiler.takePreciseCoverage":
            return {"result": self.scripts}
        if params and params.get("expression") == "document.readyState":
            return {"result": {"value": "complete"}}
        return {"result": {"value": self.fault}}


def whole(url, length, count=1):
    """Say that a program ran from its first character to its last."""
    return {"url": url, "functions": [{"ranges": [{"startOffset": 0, "endOffset": length, "count": count}]}]}


class TestCounting(unittest.TestCase):
    """What counts as a line, and as a line that ran."""

    def test_a_part_that_never_ran_is_named(self):
        """An inner range without a run overrides the function around it."""
        source = "/* a note\n   on two lines */\nstart();\n// a remark\nif (no) {\n  never();\n}\n"
        at = source.index("never")
        marks = gate.ran(
            [{"ranges": [{"startOffset": 0, "endOffset": 999, "count": 1}, {"startOffset": at, "endOffset": at + 8, "count": 0}]}],
            len(source),
        )
        self.assertEqual(gate.missed_lines(source, marks), ([6], 3))

    def test_programs_are_known_by_their_name(self):
        """The build adds a fingerprint to a name; anything else is not ours."""
        self.assertEqual(gate.source_of("http://x/main.2b37cb6f.js"), "main.js")
        self.assertEqual(gate.source_of("http://x/fonts/specimen.js"), "specimen.js")
        self.assertIsNone(gate.source_of("http://x/other.js"))

    def test_every_visit_in_the_plan_exists_and_is_used(self):
        """A visit nobody makes proves nothing."""
        written = set(re.findall(r"async function (\w+)\(\) {", (gate.VISITS / "visits.js").read_text())) - {"until"}
        self.assertEqual(written, {step[0] for step in gate.PLAN})
        traits = {trait for step in gate.PLAN for trait in step[3].split()} - {"motion"}
        self.assertEqual(traits, set(gate.PRELUDES))


class TestVisits(unittest.TestCase):
    """How the browser is driven."""

    def test_the_copy_holds_the_readable_programs(self):
        """The shortened program and its fingerprint are replaced, and links to the site stay here."""
        public, copy = folder(self), folder(self)
        write(public / "main.2b37cb6f.js", "short")
        write(public / "fonts/specimen.js", "short")
        write(
            public / "index.html",
            '<script src="/main.2b37cb6f.js" integrity="sha384-x"></script><link hreflang="fr" href="https://beonux.com/fr/">',
        )
        gate.readable_copy(public, copy)
        self.assertEqual((copy / "main.2b37cb6f.js").read_text(), (ROOT / "_layouts/main.js").read_text())
        self.assertEqual((copy / "fonts/specimen.js").read_text(), (ROOT / "fonts/specimen.js").read_text())
        self.assertEqual((copy / "index.html").read_text(), '<script src="/main.2b37cb6f.js"></script><link hreflang="fr" href="/fr/">')
        self.assertTrue((copy / "bare.html").exists() and (copy / "theme-init.js").exists())

    def test_a_fault_names_the_visit_and_the_page(self):
        """A failed check stops the gate, and says where."""
        with self.assertRaisesRegex(RuntimeError, "visit menu on /tour/: it stays open"):
            gate.visit(FakeChrome("it stays open"), "http://x", "menu", "/tour/", 390, "")

    def test_a_visitor_can_turn_the_system_dark_or_widen_the_window(self):
        """Both happen while the page is open."""
        for name, method in (("theme", "Emulation.setEmulatedMedia"), ("menuGrows", "Emulation.setDeviceMetricsOverride")):
            chrome = FakeChrome(scripts=["counted"])
            self.assertEqual(gate.visit(chrome, "http://x", name, "/tour/", 390, "motion saved"), ["counted"])
            self.assertEqual(sum(call == method for call, _ in chrome.calls), 2)


class TestGate(unittest.TestCase):
    """The answer the gate gives."""

    def run_gate(self, count, browser="chrome"):
        """Run the gate on an empty site where every program ran `count` times."""
        scripts = [whole("http://x/other.js", 5)] + [
            whole(f"http://x/{name}", len((ROOT / path).read_text()), count) for name, path in gate.SOURCES.items()
        ]
        page = mock.patch.object(gate, "headless_page", lambda _: contextlib.nullcontext(FakeChrome(scripts=scripts)))
        said = io.StringIO()
        with (
            page,
            mock.patch.object(gate, "find_browser", return_value=browser),
            mock.patch.object(gate, "readable_copy"),
            contextlib.redirect_stdout(said),
        ):
            return gate.main(), said.getvalue()

    def test_it_passes_only_when_every_line_ran(self):
        """One program with a line left out is enough to fail."""
        self.assertEqual(self.run_gate(1)[0], 0)
        status, said = self.run_gate(0)
        self.assertEqual(status, 1)
        self.assertIn("never run: [", said)

    def test_coverage_without_chrome_fails(self):
        """Without Chrome nothing was measured, so nothing passes."""
        self.assertEqual(self.run_gate(1, browser=None), (1, "[browser coverage] FAIL: no Chrome found\n"))


if __name__ == "__main__":
    unittest.main()
