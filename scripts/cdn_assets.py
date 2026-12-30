#!/usr/bin/env python3
"""Keep the site's images on cloudcdn.pro in step with their sources under images/.

Published files are immutable: change an image and it needs a new version in its name.

    cdn_assets.py check        every CDN image in public/ has a source, and none is self-hosted
    cdn_assets.py stage DIR    copy the referenced sources to DIR under their published names
    cdn_assets.py verify [DIR]  compare each published file with its source, for the site in DIR
    cdn_assets.py planned      the same, but name the files that data/launch-images.txt plans for launch day
"""

import re
import shutil
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://cloudcdn.pro/beonux/v1/images/"
VERSION = "0.0.1"
PLANNED = ROOT / "data/launch-images.txt"
NOT_THERE = "not on cloudcdn.pro"
PUBLISHED = re.compile(re.escape(BASE) + r"([A-Za-z0-9_./-]+\.[a-z0-9]+)")
SELF_HOSTED = re.compile(r"""(?:["'(\s,]|https://beonux\.com)(/images/[^\s"')]+)""")
ACTIVE_SVG = re.compile(r"<\s*(?:[\w.-]+:)?(?:script|foreignobject|iframe|embed|object)\b", re.IGNORECASE)
RENDERED = {".html", ".css", ".js", ".json", ".xml", ".txt"}


def rendered_files(public):
    """List the text files a browser or crawler reads image addresses from."""
    return [path for path in sorted(public.rglob("*")) if path.suffix in RENDERED and path.is_file()]


def referenced(public):
    """Collect the published names used anywhere in the built site."""
    return sorted({name for path in rendered_files(public) for name in PUBLISHED.findall(path.read_text())})


def source_of(name):
    """Map a published name to its file. Diagram names already carry a content hash."""
    return ROOT / "images" / (name if name.startswith("diagrams/") else name.replace(f"-{VERSION}.", "."))


def check(public):
    """List images with no source, images the site serves itself and SVG files the CDN refuses."""
    missing = [f"{name}: no source at {source_of(name).relative_to(ROOT)}" for name in referenced(public) if not source_of(name).is_file()]
    local = [
        f"{path.relative_to(public)}: self-hosted {match}"
        for path in rendered_files(public)
        for match in SELF_HOSTED.findall(path.read_text())
    ]
    active = [
        f"{name}: cloudcdn.pro refuses SVG files with embedded HTML or scripts"
        for name in referenced(public)
        if name.endswith(".svg") and source_of(name).is_file() and ACTIVE_SVG.search(source_of(name).read_text())
    ]
    return missing + local + active


def stage(public, directory):
    """Copy each referenced source to its published name, refusing to change a published file."""
    for name in referenced(public):
        target = directory / name
        if target.exists() and target.read_bytes() != source_of(name).read_bytes():
            raise SystemExit(f"{name} is already published with other content. Give it a new version.")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source_of(name), target)


def asked_wait(error):
    """Read how many seconds a busy server asks for: ten when it does not say, a minute at most."""
    asked = error.headers.get("Retry-After", "")
    return min(int(asked), 60) if asked.isdigit() else 10


def fetch(name):
    """Read one published file, waiting up to three times when the server is busy (429)."""
    request = urllib.request.Request(BASE + name, headers={"User-Agent": "beonux-site-check"})
    for tries_left in (3, 2, 1, 0):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code != 429 or not tries_left:
                raise
            time.sleep(asked_wait(error))


def compare_published(name):
    """Fetch one published file and describe any difference from its source."""
    try:
        published = fetch(name)
    except OSError as error:
        return f"{name}: {NOT_THERE} (404)" if getattr(error, "code", None) == 404 else f"{name}: {error}"
    return None if published == source_of(name).read_bytes() else f"{name}: differs from its source"


def verify(public):
    """Compare every referenced file with the copy visitors receive."""
    if not referenced(public):
        return [f"{public}: no published image is used there"]
    with ThreadPoolExecutor(8) as pool:
        return [problem for problem in pool.map(compare_published, referenced(public)) if problem]


def planned(public):
    """Name the files that wait for launch day. Report any other fault, and a plan for a file no page uses."""
    names = PLANNED.read_text(encoding="utf-8").split()
    waiting = {f"{name}: {NOT_THERE} (404)" for name in names}
    found = verify(public)
    print(f"[cdn] {len(waiting & set(found))} images are not uploaded yet, as planned for launch day.")
    unused = [f"{name}: planned for launch day, but no page uses it" for name in names if name not in referenced(public)]
    return [problem for problem in found if problem not in waiting] + unused


def main(arguments):
    """Run one command and exit non-zero when it finds a problem."""
    public = ROOT / "public"
    match arguments:
        case ["check"]:
            problems = check(public)
        case ["verify"]:
            problems = verify(public)
        case ["verify", directory]:
            public = Path(directory)
            problems = verify(public)
        case ["planned"]:
            problems = planned(public)
        case ["stage", directory]:
            problems = check(public)
            if not problems:
                stage(public, Path(directory))
        case _:
            raise SystemExit(__doc__)
    print("\n".join(problems) or f"[cdn] {len(referenced(public))} images: {arguments[0]} passed.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
