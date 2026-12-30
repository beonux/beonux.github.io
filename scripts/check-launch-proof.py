"""Hold production until every launch statement that depends on the image has its evidence."""

import argparse
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = {"en": "content", "fr": "content/fr"}


def text_faults(records, root):
    """Name each record whose words are no longer on its page, in either language."""
    for record in records:
        for language, folder in FOLDERS.items():
            if record[language] not in (root / folder / f"{record['page']}.md").read_text():
                yield f"{record['id']}: the {language} {record['page']} page says something else"


def waiting(records, today):
    """Name each record without a dated https link to its evidence."""
    for record in records:
        proof, checked = record.get("proof", ""), record.get("checked")
        if not proof.startswith("https://") or not isinstance(checked, date) or checked > today:
            yield f"{record['id']}: {record['needs']}"


def main():
    """Always check the words. Stop on missing evidence only for production."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production", action="store_true", help="fail while any statement lacks evidence")
    options = parser.parse_args()
    records = tomllib.loads((ROOT / "data/launch-proof.toml").read_text())["statement"]
    if found := list(text_faults(records, ROOT)):
        raise SystemExit("\n".join(found))
    missing = list(waiting(records, date.today()))
    print(f"[launch proof] {len(records) - len(missing)} of {len(records)} statements have evidence.")
    if options.production and missing:
        raise SystemExit("Not ready for production:\n" + "\n".join(missing))


if __name__ == "__main__":
    main()
