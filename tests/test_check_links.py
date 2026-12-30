"""Tests for the check of the certificate and the links to other sites."""

import contextlib
import io
import sys
import time
import unittest
from unittest import mock

from support import folder, load, write

links = load("check_links")
from devtools import serve


class TestCheckLinks(unittest.TestCase):
    """Report what is gone, and say what could not be seen."""

    def test_only_links_to_other_hosts_are_listed(self):
        """Own pages, plain http, fragments and repeats are left out."""
        site = folder(self)
        write(
            site / "index.html",
            '<a href="https://a.test/x#part">A</a> <a class="b" href="https://a.test/?p=1&amp;q=2">B</a>'
            '<a href="https://beonux.com/tour/">T</a><a href="/fr/">F</a><link href="https://c.test/">',
        )
        write(site / "fr/index.html", '<a href="https://a.test/x">A</a>')
        self.assertEqual(links.outbound(site, "beonux.com"), ["https://a.test/?p=1&q=2", "https://a.test/x"])

    def test_a_silent_host_has_status_zero_and_a_missing_page_404(self):
        """A real server answers 200 and 404. A closed port answers nothing."""
        site = folder(self)
        write(site / "index.html", "home")
        with serve(site) as origin:
            self.assertEqual([links.status(origin + "/"), links.status(origin + "/gone")], [200, 404])
        self.assertEqual(links.status("http://127.0.0.1:9/"), 0)

    def test_certificate_days_are_counted_from_its_end_date(self):
        """The date comes from the certificate the host presents."""
        ends = time.strftime("%b %d %H:%M:%S %Y GMT", time.gmtime(time.time() + 20.5 * 86400))
        context = mock.MagicMock()
        context.wrap_socket.return_value.__enter__.return_value.getpeercert.return_value = {"notAfter": ends}
        with mock.patch.object(links.socket, "create_connection"):
            self.assertEqual(links.certificate_days("a.test", context=context), 20)
        self.assertEqual(context.minimum_version, links.ssl.TLSVersion.TLSv1_2)

    def test_a_certificate_that_ends_soon_or_is_refused_is_a_fault(self):
        """Fourteen days pass. Thirteen days, and an untrusted certificate, do not."""
        for answer, fault in ((14, ""), (13, "certificate: ends in 13 days")):
            with mock.patch.object(links, "certificate_days", return_value=answer):
                self.assertEqual(links.certificate_fault("a.test"), fault)
        with mock.patch.object(links, "certificate_days", side_effect=links.ssl.SSLCertVerificationError("expired")):
            self.assertIn("expired", links.certificate_fault("a.test"))

    def run_check(self, codes):
        """Run the command on a site that links to one address per answer."""
        site = folder(self)
        write(site / "index.html", "".join(f'<a href="https://a.test/{code}">x</a>' for code in codes))
        out = io.StringIO()
        with (
            mock.patch.object(links, "status", lambda url: int(url.rpartition("/")[2])),
            contextlib.redirect_stdout(out),
            mock.patch.object(links, "certificate_fault", return_value=""),
            mock.patch.object(sys, "argv", ["check", "--public", str(site)]),
        ):
            return links.main(), out.getvalue()

    def test_only_a_missing_page_stops_the_check(self):
        """A refusal and silence are printed, since the page may be fine for people."""
        code, printed = self.run_check([200, 403, 0])
        self.assertEqual((code, "3 links, 0 faults, 2 not checked" in printed), (0, True), printed)
        code, printed = self.run_check([200, 404, 410])
        self.assertEqual((code, "3 links, 2 faults, 0 not checked" in printed), (1, True), printed)


if __name__ == "__main__":
    unittest.main()
