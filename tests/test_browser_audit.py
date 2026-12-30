"""Check that the browser audit measures loaded pages and never hides a failure."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import browser_audit


class FakeBrowser:
    """Answer the audit's calls, with the page still loading for the first few."""

    def __init__(self, layout, loading=3):
        self.layout, self.loading = layout, loading

    def call(self, method, params):
        """Return what Chrome would for one call."""
        if method != "Runtime.evaluate":
            return {}
        if params["expression"] == "document.readyState":
            self.loading -= 1
            return {"result": {"value": "loading" if self.loading >= 0 else "complete"}}
        return self.layout if self.loading < 0 else {"result": {}, "exceptionDetails": {}}


class TestBrowserAudit(unittest.TestCase):
    """The browser check waits for a page, and names the page that fails."""

    def test_layout_is_measured_after_the_page_loads(self):
        """A slow page is waited for, not measured half built."""
        browser = FakeBrowser({"result": {"value": {"h1Count": 1}}})
        self.assertEqual(browser_audit.inspect(browser, "http://site/", 390, 844), {"h1Count": 1})

    def test_a_failed_measurement_is_reported(self):
        """An error in the page names the page instead of returning nothing."""
        browser = FakeBrowser({"result": {"description": "TypeError"}, "exceptionDetails": {}})
        with self.assertRaisesRegex(RuntimeError, "http://site/: TypeError"):
            browser_audit.inspect(browser, "http://site/", 390, 844)

    def test_a_page_that_never_loads_is_reported(self):
        """Waiting ends with an error."""
        with self.assertRaisesRegex(RuntimeError, "did not finish loading"):
            browser_audit.wait_until_loaded(FakeBrowser({}, loading=10**9), "http://site/", timeout=0.1)


if __name__ == "__main__":
    unittest.main()
