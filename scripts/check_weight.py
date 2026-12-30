#!/usr/bin/env python3
"""Fail when a page loads more than its limit before anyone scrolls.

Real Chrome opens each built page as a new visitor on a sharp desktop screen. The pictures come from images/, as they
are on the image server. Text counts compressed, as both servers send it.
"""

from __future__ import annotations

import gzip
import re
import shutil
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cdn_assets
from devtools import find_browser, headless_page, serve, wait_until_loaded

ROOT = Path(__file__).resolve().parents[1]
CHECKSUM = re.compile(r'\s+integrity="[^"]*"')
LIMIT = 700 * 1024
SETTLED = 2  # Seconds after the page has loaded, for what its scripts ask for.
MOTION = {"features": [{"name": "prefers-reduced-motion", "value": "no-preference"}]}
SCREEN = {"width": 1440, "height": 900, "deviceScaleFactor": 2, "mobile": False}
TEXT = {".html", ".css", ".js", ".json", ".svg"}
LOADED_JS = """['navigation', 'resource'].flatMap(kind => performance.getEntriesByType(kind))
  .map(entry => new URL(entry.name).pathname)"""


def with_pictures(public: Path, copy: Path) -> None:
    """Copy the site, and let its pictures come from the copy too.

    New addresses change the style sheet, so its checksum goes: a browser drops a file that does not fit it.
    """
    shutil.copytree(public, copy)
    cdn_assets.stage(public, copy / "cdn")
    for path in cdn_assets.rendered_files(copy):
        text = path.read_text(encoding="utf-8").replace(cdn_assets.BASE, "/cdn/")
        path.write_text(CHECKSUM.sub("", text) if path.suffix == ".html" else text, encoding="utf-8")


def sent(site: Path, name: str) -> int:
    """Count the bytes that a server sends for one file. A browser also asks for icons that are not there."""
    path = site / name.lstrip("/")
    path = path / "index.html" if path.is_dir() else path
    data = path.read_bytes() if path.is_file() else b""
    return len(gzip.compress(data, 6)) if path.suffix in TEXT else len(data)


def loaded(browser: str, url: str) -> set[str]:
    """Open one page in a browser of its own, and name each file it loads."""
    with headless_page(browser) as cdp:
        cdp.call("Emulation.setDeviceMetricsOverride", SCREEN)
        cdp.call("Emulation.setEmulatedMedia", MOTION)
        cdp.call("Page.navigate", {"url": url})
        wait_until_loaded(cdp, url)
        time.sleep(SETTLED)
        answer = cdp.call("Runtime.evaluate", {"expression": LOADED_JS, "returnByValue": True})
    return set(answer["result"]["value"])


def routes(public: Path) -> list[str]:
    """List the address of every page."""
    folders = sorted(page.parent.relative_to(public) for page in public.rglob("index.html"))
    return ["/" if folder == Path() else f"/{folder.as_posix()}/" for folder in folders]


def check(public: Path) -> int:
    """Weigh every page and report; return 1 when one is too heavy."""
    browser, pages = find_browser(), routes(public)
    if not browser or not pages:
        print("[weight] Chrome is needed for this check and was not found." if pages else f"[weight] No page in {public}.")
        return 1
    with tempfile.TemporaryDirectory() as room:
        copy = Path(room) / "site"
        with_pictures(public, copy)
        with serve(copy) as origin, ThreadPoolExecutor(3) as pool:
            files = list(pool.map(lambda route: loaded(browser, origin + route), pages))
        parts = {
            route: sorted(((sent(copy, name), name) for name in names), reverse=True) for route, names in zip(pages, files, strict=True)
        }
    weights = {route: sum(size for size, _ in found) for route, found in parts.items()}
    heavy = [route for route in pages if weights[route] > LIMIT]
    for route in heavy:
        largest = ", ".join(f"{name} {size // 1024} KB" for size, name in parts[route][:3])
        print(f"[weight] {route} loads {weights[route] // 1024} KB, more than {LIMIT // 1024}. Largest: {largest}")
    most = max(pages, key=weights.__getitem__)
    print(f"[weight] {len(pages)} pages, {len(heavy)} too heavy. The heaviest is {most} with {weights[most] // 1024} KB.")
    return 1 if heavy else 0


if __name__ == "__main__":
    raise SystemExit(check((ROOT / (sys.argv[1] if len(sys.argv) > 1 else "public")).resolve()))
