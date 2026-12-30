"""Hold every statement about another product to a source someone read in the last 90 days."""

import re
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DAYS = 90
ROW = re.compile(r'<tr><th scope="row"><a href="(https://[^"]+)">([^<]+)</a></th><td>(.*?)</td></tr>')
FOLDERS = {"en": "content", "fr": "content/fr"}


def record_faults(claim, today):
    """Name what is missing or too old in one record."""
    age = (today - claim["checked"]).days
    if not 0 <= age <= DAYS:
        yield f"{claim['system']}: read on {claim['checked']}; read the source again"
    if not claim["found"] or not claim["sources"] or any(not url.startswith("https://") for url in claim["sources"]):
        yield f"{claim['system']}: needs a finding and an https source"


def page_faults(claims, text, language):
    """Name each record the page no longer says, and each compared system without a record."""
    for claim in claims:
        if claim[language] not in text:
            yield f"{claim['system']}: the {language} page says something else"
    known = {claim["system"]: claim for claim in claims}
    for link, system, cell in ROW.findall(text):
        claim = known.get(system)
        if not claim or link not in claim["sources"] or claim[language] not in cell:
            yield f"{system}: the {language} row has no matching record"


def faults(claims, root, today):
    """Check the records, then both languages of each page they name."""
    for claim in claims:
        yield from record_faults(claim, today)
    for page in sorted({claim["page"] for claim in claims}):
        for language, folder in FOLDERS.items():
            named = [claim for claim in claims if claim["page"] == page]
            yield from page_faults(named, (root / folder / f"{page}.md").read_text(), language)


def main():
    """Stop the build on any fault."""
    claims = tomllib.loads((ROOT / "data/claims.toml").read_text())["claim"]
    if found := list(faults(claims, ROOT, date.today())):
        raise SystemExit("\n".join(found))
    print(f"[claims] {len(claims)} statements about other products, each read in the last {DAYS} days.")


if __name__ == "__main__":
    main()
