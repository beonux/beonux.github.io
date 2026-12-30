"""Tests for the register of statements about other products."""

import contextlib
import copy
import io
import unittest
from datetime import date, timedelta
from unittest import mock

from support import ROOT, folder, load, write

claims = load("check-claims")
DAY = date(2026, 12, 28)
CLAIM = {
    "page": "solutions",
    "system": "Debian",
    "en": "Debian changes little.",
    "fr": "Debian change peu.",
    "sources": ["https://www.debian.org/"],
    "checked": DAY,
    "found": "Five years of support.",
}


def row(text, link="https://www.debian.org/", system="Debian"):
    """Write one comparison row."""
    return f'<tr><th scope="row"><a href="{link}">{system}</a></th><td>{text} Beonux differs.</td></tr>'


class TestClaims(unittest.TestCase):
    """Refuse a statement that is changed, unsourced or old."""

    def site(self, english):
        """Make a site of one page in two languages."""
        root = folder(self)
        write(root / "content/solutions.md", english)
        write(root / "content/fr/solutions.md", row("Debian change peu."))
        return root

    def test_matching_claim_passes_until_it_is_90_days_old(self):
        """Day 90 passes. Day 91, and a date in the future, do not."""
        root = self.site(row("Debian changes little."))
        self.assertEqual(list(claims.faults([CLAIM], root, DAY + timedelta(90))), [])
        for day in (DAY + timedelta(91), DAY - timedelta(1)):
            self.assertIn("read the source again", "".join(claims.faults([CLAIM], root, day)))

    def test_record_needs_a_finding_and_a_secure_source(self):
        """An empty finding, no source and a plain http source each fail."""
        root = self.site(row("Debian changes little."))
        for change in ({"found": ""}, {"sources": []}, {"sources": ["http://www.debian.org/"]}):
            with self.subTest(change=change):
                self.assertIn("needs a finding", "".join(claims.faults([copy.deepcopy(CLAIM) | change], root, DAY)))

    def test_changed_sentence_fails(self):
        """New wording on the page needs a new look at the source."""
        found = "".join(claims.faults([CLAIM], self.site(row("Debian never changes.")), DAY))
        self.assertIn("the en page says something else", found)
        self.assertNotIn("the fr", found)

    def test_row_without_a_record_or_with_another_link_fails(self):
        """A new system, and a link that is not among the sources, both fail."""
        for extra in (row("New.", system="Haiku"), row("Debian changes little.", link="https://example.com/")):
            page = row("Debian changes little.") + extra
            self.assertIn("has no matching record", "".join(claims.faults([CLAIM], self.site(page), DAY)))

    def test_the_claims_command_counts_or_stops_at_a_fault(self):
        """The command prints the count, or stops and names the fault."""
        root = self.site(row("Debian changes little."))
        write(
            root / "data/claims.toml",
            '[[claim]]\npage = "solutions"\nsystem = "Debian"\nen = "Debian changes little."\n'
            f'fr = "Debian change peu."\nsources = ["https://www.debian.org/"]\nchecked = {date.today()}\nfound = "Yes."\n',
        )
        with mock.patch.object(claims, "ROOT", root), contextlib.redirect_stdout(io.StringIO()) as out:
            claims.main()
            self.assertIn("1 statements", out.getvalue())
            write(root / "content/solutions.md", "")
            with self.assertRaises(SystemExit):
                claims.main()

    def test_every_compared_system_is_recorded(self):
        """The site's own page has 15 outside rows in each language."""
        for page in ("content/solutions.md", "content/fr/solutions.md"):
            self.assertEqual(len(claims.ROW.findall((ROOT / page).read_text())), 15)


if __name__ == "__main__":
    unittest.main()
