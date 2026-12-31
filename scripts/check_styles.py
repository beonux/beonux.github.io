#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Name each style rule that no page can use: every visitor would load it for nothing.

    scripts/check_styles.py [SITE]    SITE is the built website, public/ if not given

A selector counts as used when each class, id and attribute in it stands somewhere in a page or a
script of the website. So a rule that is named here is certainly unused, and one that is not named may
still be. A variable and a movement count as used when a rule or a script asks for them.
`a-controls.css` is the same file on all our websites, so its rules are not looked at here.
"""

import re
import sys
from collections.abc import Iterator
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = "a-controls.css"
READ = {".html", ".js", ".svg", ".css"}
WORD = r"[A-Za-z_][\w-]*"


def without_notes(text: str) -> str:
    """The rules alone. Each line stays where it is."""
    return re.sub(r"/\*.*?\*/", lambda note: re.sub(r"[^\n]", " ", note[0]), text, flags=re.DOTALL)


def needed_by(selector: str) -> list[str]:
    """The names that a page must have, so that this selector can fit."""
    positive = re.sub(r":not\([^)]*\)", "", selector)
    bare = re.sub(r"\[[^\]]*\]", "", positive)
    return re.findall(rf"[.#]({WORD})", bare) + re.findall(rf"\[({WORD})", positive)


def dead_selectors(css: str, words: set[str]) -> Iterator[tuple[int, str]]:
    """The line and the text of each selector that fits nowhere."""
    for rule in re.finditer(r"([^{}@;]+)\{", css):
        line = css.count("\n", 0, rule.start(1) + len(rule[1]) - len(rule[1].lstrip())) + 1
        for one in re.split(r",(?![^(]*\))", rule[1]):
            if not set(needed_by(one)) <= words:
                yield line, " ".join(one.split())


def dead_names(css: str, page: str) -> Iterator[str]:
    """Each variable and each movement that nobody asks for."""
    for name in sorted(set(re.findall(r"(--[\w-]+)\s*:", css))):
        if not re.search(rf"var\(\s*{name}(?![\w-])", css + page) and not re.search(rf"[\"'`]{name}[\"'`]", page):
            yield name
    for name in sorted(set(re.findall(r"@keyframes ([\w-]+)", css))):
        if len(re.findall(rf"(?<![\w-]){name}(?![\w-])", css + page)) < 2:
            yield f"@keyframes {name}"


def main() -> int:
    """Read the pages and the rules, and say what is left over."""
    site = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "public"
    # Our own rules are in styles.HASH.css there, and cannot stand for a page that uses them.
    files = [path for path in sorted(site.rglob("*")) if path.suffix in READ and not path.name.startswith("styles.")]
    page = "\n".join(path.read_text(encoding="utf-8") for path in files)
    words = {word for path in files if path.suffix != ".css" for word in re.findall(WORD, path.read_text(encoding="utf-8"))}
    sheets = {path.name: without_notes(path.read_text(encoding="utf-8")) for path in sorted((ROOT / "styles").glob("*.css"))}
    faults = [
        f"styles/{name}:{line}: no page has {selector}"
        for name, css in sheets.items()
        if name != SHARED
        for line, selector in dead_selectors(css, words)
    ]
    ours = "\n".join(text for name, text in sheets.items() if name != SHARED)
    faults += [f"styles/: nobody uses {name}" for name in dead_names(ours, page + sheets.get(SHARED, ""))]
    print("\n".join(faults) or f"styles: {len(sheets)} files, every rule fits a page")
    return 1 if faults or not words else 0


if __name__ == "__main__":
    sys.exit(main())
