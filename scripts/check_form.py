#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Check the form of the Markdown files of a repository.

A page has one title, and no heading skips a level: a screen reader moves by
them. A picture says what it shows. A block of code names its language. The
rows of a table have as many cells as its head. Links are the work of
check_links.py. A form for a report is one that GitHub can read: it shows
none at all when a bare value holds a colon and a space.

    scripts/check_form.py                    every page that Git knows
    scripts/check_form.py --except FOLDER    leaves out a folder or a file

Standard library only, so any repository can run it with `python3 -I`.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections.abc import Iterator
from itertools import pairwise
from pathlib import Path

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*(\S*)")
HEADING = re.compile(r"^(#{1,6})\s+\S")
TITLE = re.compile(r"<h1\b", re.IGNORECASE)
CODE = re.compile(r"(`+).*?\1")
SILENT = re.compile(r"!\[\s*\]\(|<img\b(?=[^>]*\bsrc=)(?![^>]*\balt=[\"'][^\"']+[\"'])[^>]*>", re.IGNORECASE)
VALUE = re.compile(r"^( *)(?:- )?[\w-]+: +(.*)$")
RULE = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")

Line = tuple[int, str]


def split(text: str) -> tuple[list[Line], list[Line]]:
    """The lines outside of code, without the code in them, and each line that opens a block of code."""
    prose, blocks, mark = [], [], ""
    for number, line in enumerate(text.splitlines(), 1):
        fence = FENCE.match(line)
        if not mark and fence:
            mark = fence[1]
            blocks.append((number, fence[2]))
        elif mark:
            mark = "" if fence and fence[1].startswith(mark) and not fence[2] else mark
        else:
            prose.append((number, CODE.sub("code", line)))
    return prose, blocks


def headings(prose: list[Line], titles: int) -> Iterator[Line]:
    """A second title, a missing one, and a heading that skips a level. `titles` is 1 when GitHub writes the title."""
    before = titles
    for number, line in prose:
        found = HEADING.match(line)
        level = len(found[1]) if found else 1 if TITLE.search(line) else 0
        if not level:
            continue
        titles += level == 1
        if level == 1 and titles == 2:
            yield number, "a second title"
        if level > before + 1:
            yield number, f"a heading of level {level} after one of level {before}"
        before = level
    if not titles:
        yield 1, "no title"


def cells(line: str) -> int:
    """How many cells a row has."""
    return len(line.replace("\\|", "").strip().strip("|").split("|"))


def tables(prose: list[Line]) -> Iterator[Line]:
    """A row that has more or fewer cells than the head of its table."""
    wanted = 0
    for (_, before), (number, line) in pairwise(prose):
        if "|" in before and "|" in line and RULE.match(line):
            wanted = cells(before)
        elif not line.strip().startswith("|"):
            wanted = 0
        if wanted and cells(line) != wanted:
            yield number, f"{cells(line)} cells in a table of {wanted}"


def unreadable(text: str) -> Iterator[Line]:
    """Each bare value of a YAML file with a colon and a space in it. A block of text may hold both."""
    block = -1
    for number, line in enumerate(text.splitlines(), 1):
        if block >= 0 and (not line.strip() or len(line) - len(line.lstrip()) > block):
            continue
        found = VALUE.match(line)
        value = found[2] if found else ""
        block = len(found[1]) if found and value[0:1] in ("|", ">") else -1
        if block < 0 and value[0:1] not in ("'", '"') and ": " in value:
            yield number, "a value with a colon and no quotes, which GitHub cannot read"


def faults(name: str, text: str) -> list[Line]:
    """Everything that is wrong in one page, in its order. GitHub gives a template or the text of a release its title."""
    if name.endswith(".yml"):
        return list(unreadable(text))
    titled = name.startswith(".github/")
    prose, blocks = split(text)
    found = [(number, "a picture without words for it") for number, line in prose if SILENT.search(line)]
    found += [(number, "a block of code without its language") for number, language in blocks if not language]
    return sorted([*found, *headings(prose, int(titled)), *tables(prose)])


def pages(left_out: list[str]) -> list[str]:
    """Every page that Git knows, but for those that are left out."""
    said = subprocess.run(
        ["git", "ls-files", "-z", "--", "*.md", "*.MD", "*ISSUE_TEMPLATE/*.yml"], capture_output=True, text=True, check=True
    )
    names = [name for name in said.stdout.split("\0") if name]
    return [name for name in names if not any(name == out or name.startswith(f"{out}/") for out in left_out)]


def main() -> int:
    """Read every page, and say what is wrong and where."""
    parser = argparse.ArgumentParser(description="Check the form of the Markdown files")
    parser.add_argument("--except", dest="left_out", action="append", default=[], metavar="PLACE", help="leave out a folder or a file")
    names = pages(parser.parse_args().left_out)
    found = [f"{name}:{number}: {fault}" for name in names for number, fault in faults(name, Path(name).read_text(encoding="utf-8"))]
    print("\n".join([*found, f"form: {len(names)} pages, {len(found)} faults"]))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
