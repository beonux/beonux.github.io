#!/usr/bin/env python3
"""Set the no-break spaces of French in the pages of a built site.

Use: french_spaces.py [folder of the built site, public if not given]. French
puts a space before : ; ! ? and », and after «. The generator turns each
no-break space of the source into a plain one, so a sign could stand alone on
the next line. Only words between tags change: never code, scripts or drawings.
Standard library only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

NO_BREAK = "\u00a0"
ALONE = re.compile(
    r"<!--.*?-->|<(script|style|pre|code|svg|textarea)\b.*?</\1\s*>|<(?:\"[^\"]*\"|'[^']*'|[^'\">])*>",
    re.DOTALL | re.IGNORECASE,
)
SPACE = re.compile(r" (?=[:;!?»][.,)]?(?:\s|$))|(?<=«) |(?<=\d) (?=\d{3}(?!\d))")


def spaced(page: str) -> str:
    """Return the page with no-break spaces where French wants them."""
    parts, end = [], 0
    for match in ALONE.finditer(page):
        parts += [SPACE.sub(NO_BREAK, page[end : match.start()]), match[0]]
        end = match.end()
    return "".join([*parts, SPACE.sub(NO_BREAK, page[end:])])


def main() -> int:
    """Set the spaces of every French page, and fail when there is no such page."""
    site = Path(sys.argv[1] if len(sys.argv) > 1 else "public")
    pages = sorted((site / "fr").rglob("*.html"))
    for file in pages:
        file.write_text(spaced(file.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"[french] no-break spaces set in {len(pages)} pages")
    return 0 if pages else 1


if __name__ == "__main__":
    sys.exit(main())
