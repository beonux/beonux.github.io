#!/usr/bin/env python3
"""Turn inventory.json, which the build of Beonux writes, into the small list that the website searches.

    web/parts_list.py inventory.json <language> > list.json

A part without a name, a known kind, a licence or a sentence stops the work: a list with holes helps nobody.
docs/FORMAT.md describes both files.
"""

import json
import re
import sys
import tomllib
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

WORDS = Path(__file__).with_name("words.toml")
FORMAT = 1
NEEDED = (
    "id",
    "name",
    "version",
    "kind",
    "what",
    "licence",
    "source",
    "direct",
    "needed_by",
    "maker",
    "ours",
)
MAKERS = {"beonux": "Beonux", "arch": "Arch Linux", "cachyos": "CachyOS"}
LICENCE = re.compile(r"[A-Za-z0-9][A-Za-z0-9.:+/-]*")
# The families of licences, by how their names begin. What no line knows has terms of its own.
FAMILIES = {
    "open": "MIT Apache BSD 0BSD ISC Zlib zlib CC0 CC-PDM CC-BY-4 Unlicense X11 HPND SMLNJ Unicode PSF Python curl libpng libtiff IJG"
    " BSL Beerware FSFUL FSFAP NCSA PostgreSQL OLDAP OpenSSL Info-ZIP bzip2 WTFPL Artistic PublicDomain Public-Domain",
    "part": "LGPL MPL EPL CDDL SISSL",
    "all": "GPL AGPL GFDL EUPL Sleepycat CC-BY-SA",
    "font": "OFL",
}


def read_words() -> dict:
    """What the controls say, and which words mean the same."""
    return tomllib.loads(WORDS.read_text(encoding="utf-8"))


def read_inventory(path: Path) -> dict:
    """The inventory, or a clear word about what is missing in it."""
    inventory = json.loads(path.read_text(encoding="utf-8"))
    if inventory.get("format") != FORMAT:
        raise ValueError(f"format {inventory.get('format')}: this program reads format {FORMAT}")
    kinds = read_words()["en"]["kinds"]
    seen = set()
    for part in inventory["parts"]:
        missing = [name for name in NEEDED if name not in part]
        if missing or not part["name"] or not part["licence"] or not (part["what"].get("en") or part.get("inside")):
            raise ValueError(f"{part.get('id', part)}: incomplete, look at {missing or 'name, licence and what'}")
        if part["kind"] not in kinds or part["id"] in seen:
            raise ValueError(f"{part['id']}: an unknown kind, or an id that occurs twice")
        if any(address and not address.startswith(("https://", "http://")) for address in (part["source"], part.get("package"))):
            raise ValueError(f"{part['id']}: an address that is none")
        seen.add(part["id"])
    return inventory


def folded(word: str) -> str:
    """A word as the search compares it: small letters, no accents, no s at the end. search.js does the same."""
    plain = "".join(letter for letter in unicodedata.normalize("NFD", word.lower()) if not unicodedata.combining(letter))
    return re.sub(r"(?<!s)s$", "", plain) if len(plain) > 3 else plain


def same_words(groups: list[str]) -> dict[str, list[str]]:
    """Each word with the others that mean the same."""
    same: dict[str, set[str]] = {}
    for group in groups:
        words = {folded(word) for word in group.split()}
        for word in words:
            same.setdefault(word, set()).update(words - {word})
    return {word: sorted(others) for word, others in sorted(same.items())}


def family(name: str) -> str:
    """The family of one licence."""
    plain = re.sub(r"^(LicenseRef-|custom:)", "", name)
    return next(
        (kin for kin, starts in FAMILIES.items() if plain.startswith(tuple(starts.split()))),
        "own",
    )


def families_in(licence: str) -> list[str]:
    """The families that an expression names. What follows WITH is an exception to a licence, not a licence."""
    names = LICENCE.findall(re.sub(r"\bWITH \S+", "", licence))
    return sorted({family(name) for name in names if name not in ("OR", "AND")})


def host(address: str) -> str:
    """The place of an address, as people say it."""
    return urlsplit(address).netloc.removeprefix("www.")


def common_places(parts: list[dict]) -> set[str]:
    """The places that hold at least ten projects. A choice for each of the others would make a list nobody reads."""
    counted = Counter(host(part["source"]) for part in parts)
    return {place for place, number in counted.items() if place and number >= 10}


def in_order(parts: list[dict]) -> list[dict]:
    """Our own parts first, then those we chose, then those that others need."""
    return sorted(
        parts,
        key=lambda part: (
            not part["ours"],
            not part["direct"],
            part["name"].lower(),
            part["id"],
        ),
    )


def sentence(part: dict, language: str, names: dict[str, str]) -> tuple[str, bool]:
    """What a part does, and whether that is said in English on a page in another language."""
    what = part["what"]
    if what.get("en"):
        return what.get(language) or what["en"], language != "en" and not what.get(language)
    inside = ", ".join(names.get(name, name) for name in part["inside"])
    return read_words()[language]["part_of"].replace("{names}", inside), False


def called(part: dict, language: str) -> str:
    """The name of a part, as people who read this language see it."""
    return (part.get("names") or {}).get(language) or part["name"]


def spoken(words: dict | None, language: str) -> str:
    """The everyday words for a part, whether they came as a list or as one line."""
    said = (words or {}).get(language) or ""
    return said if isinstance(said, str) else " ".join(said)


def entry(part: dict, language: str, places: set[str], names: dict[str, str]) -> dict:
    """One part for the search, in one language."""
    place, known = host(part["source"]), part["maker"] in MAKERS
    what, foreign = sentence(part, language, names)
    return {
        "id": part["id"],
        "name": called(part, language),
        "version": part["version"],
        "kind": part["kind"],
        "what": what,
        "foreign": foreign,
        "why": (part.get("why") or {}).get(language, ""),
        "words": f"{part['name']} {spoken(part.get('words'), language)}",
        "licence": part["licence"],
        "families": families_in(part["licence"]),
        "from": place if place in places else "other",
        "maker": part["maker"] if known else "beonux",
        "author": "" if known else part["maker"],
        "language": part.get("language") or "",
        "source": part["source"],
        "package": part.get("package") or "",
        "direct": part["direct"],
        "needed_by": part["needed_by"],
        "inside": [names.get(name, name) for name in part.get("inside") or []],
    }


def make_list(inventory: dict, language: str) -> dict:
    """The parts in their order, in one language, and the words that mean the same."""
    parts = in_order(inventory["parts"])
    places = common_places(parts)
    names = {part["id"].partition("/")[2]: called(part, language) for part in parts if part["ours"]}
    entries = [entry(part, language, places, names) for part in parts]
    return {"parts": entries, "same": same_words(read_words()["same"]["groups"])}


def main() -> int:
    """Read the inventory and write the list for one language."""
    json.dump(
        make_list(read_inventory(Path(sys.argv[1])), sys.argv[2]),
        sys.stdout,
        ensure_ascii=False,
        separators=(",", ":"),
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
