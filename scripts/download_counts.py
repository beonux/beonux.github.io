#!/usr/bin/env python3
"""Say on the release pages how often Beonux was downloaded.

Use: download_counts.py SITE ANSWER. ANSWER is what GitHub says about the
releases, saved by the workflow with `gh api --paginate --slurp`. No visitor
asks GitHub. Without an answer, a release or a download, the pages stay as they
are. The date is the day of the answer. Standard library only.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import UTC, date, datetime
from pathlib import Path

PAGES = ("release/index.html", "fr/release/index.html")
# A whole image, for a stick or, under its second name, for a virtual machine.
# The parts of an update, the lists of codes and test versions have other names.
IMAGE = re.compile(r"beonux-v\d+\.\d+\.\d+\.(raw|iso)\.xz")
PLACE = re.compile(
    r'<p>\s*<a [^>]*href="?https://github\.com/beonux/beonux-core/releases/download/[^">\s]+\.raw\.xz"?[^>]*>.*?</p>', re.DOTALL
)
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


def downloads(pages: list) -> int:
    """How often GitHub sent a whole image of a real release."""
    releases = [release for page in pages for release in page if not (release["draft"] or release["prerelease"])]
    return sum(asset["download_count"] for release in releases for asset in release["assets"] if IMAGE.fullmatch(asset["name"]))


def sentences(count: int, day: date) -> tuple[str, str]:
    """The number and its day, in English and in French."""
    times = "once" if count == 1 else f"{count:,} times"
    fois = "une fois" if count == 1 else f"{count:,} fois".replace(",", " ")
    jour = "1er" if day.day == 1 else str(day.day)
    return (
        f"Downloaded {times} by {day.day} {MONTHS[day.month - 1]} {day.year}. GitHub counts files, not people.",
        f"Téléchargé {fois} au {jour} {MOIS[day.month - 1]} {day.year}. GitHub compte les fichiers, pas les personnes.",
    )


def write(site: Path, texts: tuple[str, str]) -> int:
    """Put each sentence behind the download link of its page: all of them, or none."""
    ready = {}
    for name, text in zip(PAGES, texts, strict=True):
        page = (site / name).read_text(encoding="utf-8")
        place = PLACE.search(page)
        if not place:
            print(f"[downloads] {name} has no download link to put the number behind")
            return 1
        ready[name] = f"{page[: place.end()]}<p>{text}</p>{page[place.end() :]}"
    for name, page in ready.items():
        (site / name).write_text(page, encoding="utf-8")
    return 0


def main(words: list[str]) -> int:
    """Read the answer and write the sentence, when there is something to say."""
    site, answer = map(Path, words)
    if not answer.is_file():
        print("[downloads] no answer of GitHub here, so the pages say no number")
        return 0
    try:
        count = downloads(json.loads(answer.read_text(encoding="utf-8")))
    except (ValueError, KeyError, TypeError) as fault:
        print(f"::warning::The answer of GitHub about downloads cannot be read, so the pages say no number: {fault!r}")
        return 0
    print(f"[downloads] {count} whole images")
    day = datetime.fromtimestamp(answer.stat().st_mtime, UTC).date()
    return write(site, sentences(count, day)) if count else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
