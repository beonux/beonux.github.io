#!/usr/bin/env python3
"""Fail when a finger cannot use a page: small targets, no air, hover-only parts, broken words, sideways scrolling."""

from __future__ import annotations

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from devtools import CDPClient, find_browser, headless_page, serve, wait_until_loaded

ROOT = Path(__file__).resolve().parents[1]
TOUCH_JS = (Path(__file__).resolve().parent / "browser/touch.js").read_text(encoding="utf-8")
SCREENS = {"small phone": (320, 568), "phone": (390, 844), "tablet": (820, 1180)}
# Headless Chrome 159 on macOS exits by itself after about 31 seconds, so each browser takes few pages.
BATCH = 4
BROWSERS = 3


def routes(public_dir: Path) -> list[str]:
    """List the address of every built page."""
    folders = sorted(page.parent.relative_to(public_dir) for page in public_dir.rglob("index.html"))
    return ["/" if folder == Path() else f"/{folder.as_posix()}/" for folder in folders]


def touch(cdp: CDPClient, url: str, size: tuple[int, int]) -> dict:
    """Open one page as a touch screen and list what a finger cannot use well."""
    width, height = size
    cdp.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 1, "mobile": True})
    cdp.call("Emulation.setTouchEmulationEnabled", {"enabled": True})
    cdp.call("Page.navigate", {"url": url})
    wait_until_loaded(cdp, url)
    answer = cdp.call("Runtime.evaluate", {"expression": TOUCH_JS, "awaitPromise": True, "returnByValue": True})
    if "exceptionDetails" in answer:
        raise RuntimeError(f"Touch check failed on {url}: {answer['exceptionDetails']['text']}")
    return answer["result"]["value"]


def faults(seen: dict) -> list[str]:
    """Put what one page got wrong into words."""
    return (
        [f"under 44x44: {target}" for target in seen["small"]]
        + [f"less than 8 of air: {pair}" for pair in seen["tight"]]
        + [f"shown only on hover: {rule}" for rule in seen["hoverOnly"]]
        + [f"film without a stop button: {film}" for film in seen["endless"]]
        + [f"cut off at the edge: {target}" for target in seen["cut"]]
        + [f"a word is broken in two: {word}" for word in seen["broken"]]
        + ["the page scrolls sideways"] * seen["sideways"]
    )


def look(browser: str, origin: str, batch: list[str]) -> list[tuple[str, dict]]:
    """Check a few pages at each screen size in one browser."""
    with headless_page(browser) as cdp:
        return [(f"{route} on a {screen}", touch(cdp, origin + route, size)) for route in batch for screen, size in SCREENS.items()]


def check(public_dir: Path) -> int:
    """Check every page and report; return 1 when something is wrong."""
    browser = find_browser()
    if not browser:
        print("[touch] Chrome is needed for this check and was not found.")
        return 1
    pages = routes(public_dir)
    if not pages:
        print(f"[touch] No built page in {public_dir}.")
        return 1
    batches = [pages[start : start + BATCH] for start in range(0, len(pages), BATCH)]
    with serve(public_dir) as origin, ThreadPoolExecutor(BROWSERS) as pool:
        results = [result for group in pool.map(lambda batch: look(browser, origin, batch), batches) for result in group]
    wrong = [f"{where}: {fault}" for where, seen in results for fault in faults(seen)]
    for line in wrong:
        print(f"[touch] {line}")
    total = sum(seen["checked"] for _where, seen in results)
    print(f"[touch] {len(pages)} pages, {total} targets on two phones and a tablet, {len(wrong)} faults.")
    return 1 if wrong else 0


if __name__ == "__main__":
    raise SystemExit(check((ROOT / (sys.argv[1] if len(sys.argv) > 1 else "public")).resolve()))
