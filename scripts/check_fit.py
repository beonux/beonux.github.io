#!/usr/bin/env python3
"""Fail when a moving picture is cut off by the window: the opening of a homepage, a film, a capture or a card."""

from __future__ import annotations

import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from devtools import CDPClient, find_browser, headless_page, serve, wait_until_loaded

ROOT = Path(__file__).resolve().parents[1]
PICTURES = re.compile(r'class="?[^">]*\b(machines|tour-film|capture|reel-card)\b')
# What a browser leaves of common screens: desktops, laptops, tablets, phones, and a phone on its side.
WINDOWS = (
    (2560, 1300),
    (1920, 945),
    (1728, 985),
    (1512, 850),
    (1440, 789),
    (1366, 625),
    (1280, 720),
    (1280, 600),
    (1180, 740),
    (1024, 768),
    (820, 1106),
    (768, 954),
    (430, 740),
    (390, 664),
    (375, 553),
    (360, 640),
    (844, 340),
)
# Where the opening of every Beonux site stands, so that nothing jumps from one site to the other: the height of the
# header, the left edge of the logo, the top of title and button, and left, top and width of the computers.
# This table is the same in all repositories. Change it in all of them, or in none.
PLACES = {
    (1920, 945): (65, 106, 126, 361, 326, 430, 1268),
    (1440, 900): (65, 79, 124, 344, 120, 412, 1200),
    (1280, 720): (65, 70, 117, 307, 215, 371, 850),
    (820, 1106): (61, 45, 124, 292, 46, 437, 727),
    (390, 664): (61, 20, 112, 339, 12, 449, 367),
}
NAMES = ("header height", "logo", "title", "button", "left of the computers", "top of the computers", "width of the computers")
# A slow computer changes the page some time after the window. So wait until the window has its size and nothing has moved
# for three pictures. What still moves after five seconds is measured as it is.
STILL_JS = """(async (wide, high) => {
  await document.fonts.ready;
  scrollTo(0, 0);
  const end = performance.now() + 5000;
  for (let before = '', still = 0; still < 3 && performance.now() < end;) {
    await new Promise(requestAnimationFrame);
    const parts = document.querySelectorAll('.opening, .opening h1, .opening .btn, .machines, .tour-film, .capture, .reel-card');
    const now = [...parts].map(part => Object.values(part.getBoundingClientRect().toJSON())).join();
    still = now === before && innerWidth === wide && innerHeight === high ? still + 1 : 0;
    before = now;
  }
})"""
PLACES_JS = """(async () => {
  const box = name => document.querySelector(name)?.getBoundingClientRect();
  const title = document.querySelector('.opening h1'), computers = box('.opening .machines');
  if (!title || !computers) return null;
  const words = document.createRange();
  words.selectNodeContents(title.lastChild);
  return [box('.site-header').height, box('.site-header .brand').left, words.getBoundingClientRect().top,
          box('.opening .btn').top, computers.left, computers.top, computers.width];
})()"""
# The opening must end inside the window before anyone scrolls. The rest must fit under the header, which stays.
# A card holds words too: on a phone on its side it may be taller, so that no word is cut.
FIT_JS = """(async () => {
  const head = document.querySelector('.site-header, .masthead')?.offsetHeight ?? 0, wrong = [];
  for (const opening of document.querySelectorAll('.machines')) {
    const over = Math.round(opening.getBoundingClientRect().bottom - innerHeight);
    if (over > 0) wrong.push(`the opening picture ends ${over} px below the window`);
  }
  for (const part of document.querySelectorAll('.tour-film, .capture, .reel-card')) {
    if (part.matches('.reel-card') && innerHeight < 480) continue;
    const over = part.offsetHeight + head - innerHeight;
    if (over > 0) wrong.push(`${part.classList[0]} is ${over} px too tall`);
  }
  return [...new Set(wrong)];
})()"""


def routes(public_dir: Path) -> list[str]:
    """List the address of every built page that has such a picture."""
    pages = (page for page in public_dir.rglob("index.html") if PICTURES.search(page.read_text(encoding="utf-8")))
    folders = sorted(page.parent.relative_to(public_dir) for page in pages)
    return ["/" if folder == Path() else f"/{folder.as_posix()}/" for folder in folders]


def misplaced(seen: list[float] | None, size: tuple[int, int]) -> list[str]:
    """Name each part of an opening that is more than two pixels from its place."""
    if seen is None:
        return []
    return [
        f"{size[0]} by {size[1]}: {name} at {round(found)}, not {place}"
        for name, found, place in zip(NAMES, seen, PLACES[size], strict=True)
        if abs(found - place) > 2
    ]


def measure(cdp: CDPClient, url: str) -> list[str]:
    """Open one page and look at it in every window."""
    # Linux draws a bar beside the page, a Mac over it. Without it both measure the same page.
    cdp.call("Emulation.setScrollbarsHidden", {"hidden": True})
    wrong = []
    for number, (width, height) in enumerate(sorted({*WINDOWS, *PLACES}, reverse=True)):
        cdp.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 1, "mobile": width < 600})
        if number == 0:
            cdp.call("Page.navigate", {"url": url})
            wait_until_loaded(cdp, url)
        cdp.call("Runtime.evaluate", {"expression": f"{STILL_JS}({width}, {height})", "awaitPromise": True})
        answer = cdp.call("Runtime.evaluate", {"expression": FIT_JS, "awaitPromise": True, "returnByValue": True})
        if "exceptionDetails" in answer:
            raise RuntimeError(f"Fit check failed on {url}: {answer['exceptionDetails']['text']}")
        wrong += [f"{width} by {height}: {fault}" for fault in answer["result"]["value"]]
        if (width, height) in PLACES:
            seen = cdp.call("Runtime.evaluate", {"expression": PLACES_JS, "awaitPromise": True, "returnByValue": True})
            wrong += misplaced(seen["result"].get("value"), (width, height))
    return wrong


def look(browser: str, url: str) -> list[str]:
    """Check one page in its own browser."""
    with headless_page(browser) as cdp:
        return measure(cdp, url)


def check(public_dir: Path) -> int:
    """Check every page and report; return 1 when something is wrong."""
    browser, pages = find_browser(), routes(public_dir)
    if not browser or not pages:
        print("[fit] Chrome is needed for this check and was not found." if pages else f"[fit] No picture to check in {public_dir}.")
        return 1
    with serve(public_dir) as origin, ThreadPoolExecutor(3) as pool:
        results = list(pool.map(lambda route: look(browser, origin + route), pages))
    wrong = [f"{route} at {fault}" for route, faults in zip(pages, results, strict=True) for fault in faults]
    for line in wrong:
        print(f"[fit] {line}")
    print(f"[fit] {len(pages)} pages in {len({*WINDOWS, *PLACES})} windows, {len(wrong)} faults.")
    return 1 if wrong else 0


if __name__ == "__main__":
    raise SystemExit(check((ROOT / (sys.argv[1] if len(sys.argv) > 1 else "public")).resolve()))
