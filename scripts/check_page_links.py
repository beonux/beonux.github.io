#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Check every link between the finished pages of a website, without a network.

    scripts/check_page_links.py public

A link to a page or a file needs that file in the folder, and a link with a
name behind `#` needs an element with that name. Links to other websites are
counted and not asked for.
"""

import sys
from functools import cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit

ADDRESSES = ("href", "src", "poster")


class Page(HTMLParser):
    """The names in a page and the addresses it uses."""

    def __init__(self) -> None:
        """Nothing is known before the page was read."""
        super().__init__()
        self.names: set[str] = set()
        self.links: list[str] = []
        self.fields: dict[str, set[str]] = {}  # A field for words has no choices.

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Keep the name of an element, each address in it, and what a form lets people choose."""
        said = dict(attrs)
        if tag in ("input", "select") and said.get("name"):
            self.fields[said["name"]] = set()
        elif tag == "option" and self.fields and said.get("value"):
            self.fields[[*self.fields][-1]].add(said["value"])
        for key, value in attrs:
            if key in ("id", "name") and value:
                self.names.add(value)
            elif key in ADDRESSES and value:
                self.links.append(value)
            elif key == "srcset" and value:
                self.links += [part.split()[0] for part in value.split(",") if part.strip()]


@cache
def read(path: Path) -> Page:
    """A page, read once."""
    page = Page()
    page.feed(path.read_text(encoding="utf-8"))
    return page


def file_for(root: Path, page: Path, address: str) -> Path:
    """The file that a server gives for an address."""
    base = root if address.startswith("/") else page.parent
    target = base / unquote(address).lstrip("/") if address else page
    return target / "index.html" if target.is_dir() else target


def fits(target: Path, name: str) -> bool:
    """Whether a page has this place, or a search with these choices: made-of/#kind=app&maker=beonux."""
    page = read(target)
    chosen = parse_qsl(name)
    return (
        name in page.names or bool(chosen) and all(key in page.fields and value in (page.fields[key] or {value}) for key, value in chosen)
    )


def fault_in(root: Path, page: Path, link: str) -> str:
    """What is wrong with a link inside the website, or nothing."""
    parts = urlsplit(link)
    target = file_for(root, page, parts.path)
    if not target.is_file():
        return "leads to nothing"
    name = unquote(parts.fragment)
    if name and target.suffix == ".html" and not fits(target, name):
        return "leads to a part that is not there"
    return ""


def main() -> int:
    """Read every page, and name each link that leads nowhere."""
    root = Path(sys.argv[1])
    pages = sorted(root.rglob("*.html"))
    inside = outside = 0
    faults = []
    for page in pages:
        for link in read(page).links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                outside += 1
                continue
            inside += 1
            fault = fault_in(root, page, link)
            faults += [f"{page.relative_to(root)}: {link} {fault}"] if fault else []
    print("\n".join(faults), end="\n" if faults else "")
    print(f"page links: {inside} in {len(pages)} pages, {outside} to other websites (not asked for), {len(faults)} broken")
    return 1 if faults or not pages else 0


if __name__ == "__main__":
    sys.exit(main())
