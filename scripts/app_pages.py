"""One page for each app that we make: the inventory gives the facts, content/apps gives the words.

Other things of ours, such as the desktop and the fonts, may have a page too, in content/made-of.

What others make has no page here. The page of an app counts it, and the list of all parts names it.
An app of ours without a page, a page without its app, or a page that calls it something else stops the build.
"""

import re
import tomllib
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PLACE = "<div data-app-facts></div>"
OTHERS = "<nav data-app-others></nav>"
OURS = ("https://github.com/beonux/", "https://github.com/sebastienrousseau/")
ICON = "https://cloudcdn.pro/beonux/v1/images/apps/{}-0.0.1.svg"
FIELD = re.compile(r'^(app_id|app_slug|headline|lead): "(.*)"$', re.MULTILINE)


def written_pages(folder: str) -> dict[str, dict]:
    """The pages in one language, by the part that each is about."""
    pages = {}
    for place in ("apps", "made-of"):
        for path in sorted((ROOT / "content" / folder / place).glob("*.md")):
            page = dict(FIELD.findall(path.read_text(encoding="utf-8")))
            pages[page["app_id"]] = page | {"address": f"/{folder}{place}/{page['app_slug']}/"}
    return pages


def join(entries: list[dict], folder: str) -> list[dict]:
    """The parts, where each app and what else we describe has its page, its icon and the name that people read."""
    pages = written_pages(folder)
    ours = {part["id"] for part in entries if part["source"].startswith(OURS)}
    apps = {part["id"] for part in entries if part["kind"] == "app" and part["id"] in ours}
    wrong = (apps - pages.keys()) | (pages.keys() - ours)
    if wrong:
        raise ValueError(f"content/{folder}: page and part do not match for {sorted(wrong)}")
    joined = []
    for part in entries:
        page = pages.get(part["id"])
        if page and (page["headline"], page["lead"]) != (part["name"], part["what"]):
            raise ValueError(f"content{page['address']}: the list says “{part['name']}: {part['what']}”")
        if part["id"] in ours and part["foreign"]:
            raise ValueError(f"{part['id']}: what we make says what it does in both languages")
        address = {"page": page["address"], "icon": ICON.format(page["app_slug"])} if page else {}
        joined.append(part | address | ({"own": True} if part["id"] in ours else {}))
    return joined


def read_messages(language: str) -> dict:
    """What the website itself says about apps."""
    return tomllib.loads((ROOT / "data/app-words.toml").read_text(encoding="utf-8"))[language]


def built_with(part: dict, entries: list[dict], folder: str, messages: dict) -> str:
    """How many works of other people are inside, with the way to their names and licences."""
    count = sum(part["name"] in other["inside"] and "own" not in other for other in entries)
    said = messages["inside_one" if count == 1 else "inside"].replace("{n}", str(count))
    return count and f'<a href="/{folder}made-of/#q={quote(part["name"])}">{escape(said)}</a>'


def source_link(address: str, said: str) -> str:
    """The way to the project, as plain text where its own website has no safe connection."""
    return f'<a href="{escape(address)}">{escape(said)}</a>' if address.startswith("https://") else escape(said)


def neighbours(part: dict, entries: list[dict], label: str) -> str:
    """The way to the other pages of the same kind, so that each page can be reached without a search."""
    kind = part["page"].split("/")[-3]
    pages = [(other["page"], other["name"]) for other in entries if other.get("page", "//").split("/")[-3] == kind and other is not part]
    links = "".join(f'<li><a href="{page}">{escape(name)}</a></li>' for page, name in pages)
    return f'<nav class="app-others" aria-label="{escape(label)}"><strong>{escape(label)}</strong><ul role="list">{links}</ul></nav>'


def facts(part: dict, words: dict, built: tuple[str, str]) -> str:
    """What the inventory knows about one part."""
    source = part["source"]
    rows = (
        (words["why"], escape(part["why"])),
        (words["version"], escape(part["version"])),
        (words["licence"], escape(part["licence"])),
        (words["source"], source and source_link(source, source.split("://")[1])),
        built,
    )
    return '<dl class="app-facts">' + "".join(f"<dt>{escape(label)}</dt><dd>{said}</dd>" for label, said in rows if said) + "</dl>"


def fill(public: Path, entries: list[dict], words: dict, folder: str) -> None:
    """Put the facts of each part into its page."""
    messages = read_messages(folder.strip("/") or "en")
    for part in entries:
        if "page" not in part:
            continue
        page = public / part["page"].strip("/") / "index.html"
        text = page.read_text(encoding="utf-8")
        if (text.count(PLACE), text.count(OTHERS)) != (1, 1):
            raise ValueError(f"{page} has no place for the facts")
        built = (messages["built"], built_with(part, entries, folder, messages))
        others = neighbours(part, entries, messages["apps" if "/apps/" in part["page"] else "parts"])
        page.write_text(text.replace(PLACE, facts(part, words, built)).replace(OTHERS, others), encoding="utf-8")
