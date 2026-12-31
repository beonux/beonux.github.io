#!/usr/bin/env python3
"""Fill the page "What Beonux is made of" from the inventory that the build of the system writes.

    scripts/parts_page.py public data/inventory.json

The inventory is the only source: a part without a name, a kind, a licence or a sentence stops the build.
Each language gets a small file for the search, parts.json beside its page. The page itself holds the parts
that we chose by name, so it can be read without a script. The whole inventory is there as parts/latest.json.
"""

import hashlib
import json
import re
import shutil
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "parts"))

import app_pages
from parts_list import MAKERS, make_list, read_inventory, read_words

SCRIPTS = ("search.js", "launcher.js", "parts.js")
PLACE = '<div id="parts" data-parts-page></div>'


def choice(name: str, label: str, every: str, options: list[tuple[str, str]]) -> str:
    """One list of choices with its label."""
    items = "".join(
        f'<option value="{escape(value)}" data-label="{escape(text)}">{escape(text)}</option>' for value, text in [("", every), *options]
    )
    return f'<label><span>{escape(label)}</span><select name="{name}">{items}</select></label>'


def controls(entries: list[dict], words: dict) -> str:
    """The field and the choices. They stay hidden until the search is ready."""
    kinds = [(kind, name) for kind, name in words["kinds"].items() if any(part["kind"] == kind for part in entries)]
    licences = [(kin, name) for kin, name in words["families"].items() if any(kin in part["families"] for part in entries)]
    places = sorted({part["from"] for part in entries} - {"other"})
    makers = [(maker, name) for maker, name in MAKERS.items() if any(part["maker"] == maker for part in entries)]
    return (
        '<form class="parts-search" role="search" hidden>'
        f'<label class="parts-field"><span>{escape(words["field"])}</span>'
        f'<input type="search" name="q" autocomplete="off" spellcheck="false" placeholder="{escape(words["hint"])}"></label>'
        + choice("kind", words["kind"], words["every"], kinds)
        + choice("licence", words["licence"], words["every"], licences)
        + choice("from", words["place"], words["every"], [*((place, place) for place in places), ("other", words["elsewhere"])])
        + choice("maker", words["maker"], words["every"], makers)
        + f'<label class="switch"><input type="checkbox" role="switch" name="rust"><span>{escape(words["rust"])}</span></label>'
        f'<button type="reset" class="btn">{escape(words["clear"])}</button></form>'
    )


def fallback(part: dict, words: dict, about: str) -> str:
    """One part as it stands on the page before any script runs."""
    foreign = ' lang="en"' if part["foreign"] else ""
    why = f"<dt>{escape(words['why'])}</dt><dd>{escape(part['why'])}</dd>" if part["why"] else ""
    page = f'<dt>{escape(about)}</dt><dd><a href="{part["page"]}">{escape(part["name"])}</a></dd>' if "page" in part else ""
    source = part["source"] and f"<dt>{escape(words['source'])}</dt><dd>{app_pages.source_link(part['source'], part['source'])}</dd>"
    return (
        f'<li><details><summary><strong>{escape(part["name"])}</strong><span class="part-what"{foreign}>{escape(part["what"])}</span>'
        f'<span class="part-licence">{escape(part["licence"])}</span></summary><dl>{page}{why}'
        f"<dt>{escape(words['version'])}</dt><dd>{escape(part['version'] or words['unknown'])}</dd>{source}</dl></details></li>"
    )


def section(entries: list[dict], words: dict, address: str, language: str) -> str:
    """The whole component for one page."""
    said = ("found", "none", "failed", "why", "version", "licence", "maker", "author", "source", "package", "inside", "needed", "unknown")
    data = "".join(f' data-{name}="{escape(words[name])}"' for name in said)
    about = app_pages.read_messages(language)["about"]
    data += f' data-page="{escape(about)}"'
    rows = "".join(fallback(part, words, about) for part in entries if part["direct"])
    return (
        f'<section id="parts" class="parts" data-parts data-list="{address}"{data}>{controls(entries, words)}'
        f'<p role="status" class="parts-status"></p><ul class="parts-list" role="list">{rows}</ul>'
        f'<button type="button" class="btn parts-more" hidden>{escape(words["more"])}</button></section>'
    )


def fill(public: Path, inventory: dict) -> None:
    """Write the search files and put the component into both pages."""
    words = read_words()
    for language, folder in (("en", ""), ("fr", "fr/")):
        made = make_list(inventory, language)
        entries = made["parts"] = app_pages.join(made["parts"], folder)
        answer = json.dumps(made, ensure_ascii=False, separators=(",", ":"))
        page = public / folder / "made-of" / "index.html"
        page.with_name("parts.json").write_text(answer, encoding="utf-8")
        text = page.read_text(encoding="utf-8")
        if text.count(PLACE) != 1:
            raise ValueError(f"{page} has no place for the parts")
        page.write_text(text.replace(PLACE, section(entries, words[language], f"/{folder}made-of/parts.json", language)), encoding="utf-8")
        app_pages.fill(public, entries, words[language], folder)


def name_scripts(public: Path) -> None:
    """Give each script a name with its fingerprint, so a browser may keep it and never shows an old one."""
    (public / "parts").mkdir(exist_ok=True)
    names = {}
    for script in SCRIPTS:
        content = (ROOT / "parts" / script).read_bytes()
        names[script] = script.replace(".js", f".{hashlib.sha256(content).hexdigest()[:8]}.js")
        (public / "parts" / names[script]).write_bytes(content)
    for page in public.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        page.write_text(re.sub(r'"/parts/(\w+\.js)"', lambda found: f'"/parts/{names[found[1]]}"', text), encoding="utf-8")


def main() -> int:
    """Read the inventory and fill the pages."""
    public, path = Path(sys.argv[1]), Path(sys.argv[2])
    inventory = read_inventory(path)
    fill(public, inventory)
    name_scripts(public)
    shutil.copyfile(path, public / "parts" / "latest.json")
    print(f"[parts] {len(inventory['parts'])} parts of Beonux {inventory['version']}, in two languages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
