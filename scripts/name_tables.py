"""Name each table that scrolls after its caption or heading, in the language of its page.

ssg gives every one the same English name, so a screen reader cannot tell two of them apart.
"""

import html
import re
import sys
from pathlib import Path

GIVEN = 'aria-label="Table, scrollable horizontally"'
CAPTION = re.compile(r"<table[^>]*>\s*<caption[^>]*>(.*?)</caption>", re.DOTALL)
HEADING = re.compile(r"<h[1-6][^>]*>(.*?)</h[1-6]>", re.DOTALL)
SPACE = {"fr": "Tableau\u00a0: "}


def words(markup: str) -> str:
    """The plain words of a piece of a page."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", markup)).split())


def name_of(before: str, after: str) -> str:
    """The table's own caption, else the last heading above it."""
    caption = CAPTION.search(after.split("</table>")[0])
    return words(caption[1]) if caption else words((HEADING.findall(before) or [""])[-1])


def name_tables(page: str) -> str:
    """The page, where each of these tables has a name of its own."""
    language = re.search(r'<html[^>]*\blang="(\w+)', page)
    start = SPACE.get(language[1] if language else "", "Table: ")
    first, *rest = page.split(GIVEN)
    done, used = first, {}
    for part in rest:
        name = start + name_of(done, part)
        used[name] = used.get(name, 0) + 1
        label = name if used[name] == 1 else f"{name} ({used[name]})"
        done += f'aria-label="{html.escape(label)}"{part}'
    return done


def main(folder: str) -> int:
    """Name the tables in every page of the built site."""
    changed = 0
    for path in sorted(Path(folder).rglob("*.html")):
        page = path.read_text(encoding="utf-8")
        named = name_tables(page)
        if named != page:
            path.write_text(named, encoding="utf-8")
            changed += 1
    print(f"[tables] named in {changed} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
