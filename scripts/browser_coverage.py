#!/usr/bin/env python3
"""Fail unless visits in a real browser run every line of the site's own JavaScript.

Use: browser_coverage.py, after `make build`. Each visit in tests/browser/visits.js
acts on a page like a person would and checks what happens. The pages are served
from a copy that holds the readable programs, because the build shortens them.
Standard library only.
"""

from __future__ import annotations

import re
import shutil
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from devtools import find_browser, headless_page, serve, wait_until_loaded

ROOT = Path(__file__).resolve().parents[1]
VISITS = ROOT / "tests/browser"
SOURCES = {
    "main.js": "_layouts/main.js",
    "theme-init.js": "_layouts/theme-init.js",
    "specimen.js": "fonts/specimen.js",
    "launcher.js": "parts/launcher.js",
    "parts.js": "parts/parts.js",
    "search.js": "parts/search.js",
}
AT_ONCE = 4
# Name of the visit, page, width, and what is different about this visitor's browser.
PLAN = [
    ("homepage", "/", 1440, "motion player"),
    ("reel", "/", 1440, "motion fast"),
    ("still", "/", 1440, ""),
    ("noFilm", "/", 1440, "motion refuseplay"),
    ("gallery", "/", 390, ""),
    ("gallery", "/", 1440, "motion"),
    ("menu", "/tour/", 390, ""),
    ("menuGrows", "/tour/", 390, ""),
    ("theme", "/tour/", 1440, ""),
    ("savedTheme", "/tour/", 1440, "saved"),
    ("noStorage", "/tour/", 1440, "nostorage"),
    ("language", "/tour/", 1440, "motion"),
    ("search", "/", 1440, ""),
    ("searchFails", "/", 1440, "offline"),
    ("parts", "/made-of/", 1440, ""),
    ("partsByAddress", "/made-of/#q=preview&id=package/beonux-preview&kind=nothing", 390, "needed"),
    ("partsInFrench", "/fr/made-of/", 1440, ""),
    ("partsFail", "/made-of/", 1440, "offline"),
    ("specimen", "/typeface/", 1440, ""),
    ("onPc", "/", 1440, "pc"),
    ("onPc", "/", 390, "ipad"),
    ("onMac", "/", 1440, "safari"),
    ("onMac", "/", 1440, "intelchip"),
    ("onAppleChip", "/", 1440, "applechip"),
    ("bare", "/bare.html", 390, "noobserver"),
    ("empty", "/empty.html", 390, ""),
]
COMPUTER = (
    "for (const [name, value] of Object.entries({platform: '%s', maxTouchPoints: %d, userAgentData: %s}))"
    " Object.defineProperty(navigator, name, {get: () => value});"
)
CHIP = "{getHighEntropyValues: async () => ({architecture: '%s'})}"
PRELUDES = {
    "pc": COMPUTER % ("Win32", 0, CHIP % "x86"),
    "ipad": COMPUTER % ("MacIntel", 5, "undefined"),
    "safari": COMPUTER % ("MacIntel", 0, "undefined"),
    "intelchip": COMPUTER % ("MacIntel", 0, CHIP % "x86"),
    "applechip": COMPUTER % ("MacIntel", 0, CHIP % "arm"),
    "fast": "const slow = setInterval; window.setInterval = (run, wait) => slow(run, Math.min(wait, 200));",
    "refuseplay": "HTMLMediaElement.prototype.play = () => { window.refused = true; return Promise.reject(new Error('refused')); };",
    "player": "const on = new Set(); const media = HTMLMediaElement.prototype; media.pause = function () { on.delete(this); };"
    " media.play = async function () { on.add(this); };"
    " Object.defineProperty(media, 'paused', {get() { return !on.has(this); }});",
    "saved": "localStorage.setItem('theme', 'dark');",
    "nostorage": "Object.defineProperty(window, 'localStorage', {get() { throw new Error('blocked'); }});",
    "needed": "const real = window.fetch; window.fetch = async address => { const list = await (await real(address)).json();"
    " list.parts?.forEach(part => { part.needed_by = ['cups']; }); return {ok: true, json: async () => list}; };",
    "offline": "window.fetch = async () => ({ok: false});",
    "noobserver": "delete window.IntersectionObserver; delete window.ResizeObserver;",
}


def readable_copy(public: Path, copy: Path) -> None:
    """Copy the built site, with each shortened program replaced by its source."""
    shutil.copytree(public, copy, dirs_exist_ok=True)
    for name, source in SOURCES.items():
        stem = name.removesuffix(".js")
        for built in [*copy.glob(f"{stem}.*js"), *copy.glob(f"fonts/{name}"), *copy.glob(f"parts/{stem}.*.js")]:
            shutil.copyfile(ROOT / source, built)
    for page in copy.rglob("*.html"):
        text = re.sub(r' integrity="[^"]*"', "", page.read_text(encoding="utf-8"))
        # The other language is named by its full address, which here is this server.
        page.write_text(re.sub(r'(hreflang="[^"]*" href=")https://beonux\.com', r"\1", text), encoding="utf-8")
    for page in VISITS.glob("*.html"):
        shutil.copyfile(page, copy / page.name)
    for name in ("main.js", "theme-init.js"):
        shutil.copyfile(ROOT / SOURCES[name], copy / name)


def source_of(url: str) -> str | None:
    """Name the program behind an address such as /main.2b37cb6f.js."""
    name = re.sub(r"\.[0-9a-f]{8}\.js$", ".js", url.rsplit("/", 1)[-1])
    return name if name in SOURCES else None


def ran(functions: list[dict], length: int) -> bytearray:
    """Mark each character that ran. A range inside another one overrides it."""
    marks = bytearray(length)
    for function in functions:
        for block in function["ranges"]:
            start, end = block["startOffset"], min(block["endOffset"], length)
            marks[start:end] = (b"\1" if block["count"] else b"\0") * (end - start)
    return marks


def missed_lines(source: str, marks: bytearray) -> tuple[list[int], int]:
    """List the lines with code that did not run, and count the lines with code."""
    blank = lambda match: re.sub(r"\S", " ", match[0])
    code = re.sub(r"/\*.*?\*/|^\s*//[^\n]*", blank, source, flags=re.DOTALL | re.MULTILINE)
    missed, total, at = [], 0, 0
    for number, line in enumerate(code.splitlines(keepends=True), 1):
        words = [at + match.start() for match in re.finditer(r"\w", line)]
        total += bool(words)
        if any(not marks[place] for place in words):
            missed.append(number)
        at += len(line)
    return missed, total


def visit(cdp, origin: str, name: str, page: str, width: int, traits: str) -> list[dict]:
    """Make one visit, and return what the browser counted during it."""
    cdp.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": 900, "deviceScaleFactor": 1, "mobile": False})
    motion = "no-preference" if "motion" in traits.split() else "reduce"
    cdp.call(
        "Emulation.setEmulatedMedia",
        {"features": [{"name": "prefers-reduced-motion", "value": motion}, {"name": "prefers-color-scheme", "value": "light"}]},
    )
    prelude = "".join(PRELUDES[trait] for trait in traits.split() if trait in PRELUDES)
    added = cdp.call("Page.addScriptToEvaluateOnNewDocument", {"source": f"{{{prelude}}}"})
    cdp.call("Page.navigate", {"url": origin + page})
    wait_until_loaded(cdp, origin + page)
    cdp.call("Runtime.evaluate", {"expression": (VISITS / "visits.js").read_text(encoding="utf-8")})
    if name == "menuGrows":
        cdp.call("Emulation.setDeviceMetricsOverride", {"width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False})
    if name == "theme":
        cdp.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-color-scheme", "value": "dark"}]})
    seen = cdp.call(
        "Runtime.evaluate",
        {"expression": f"visits.{name}().then(() => '', fault => fault.message)", "awaitPromise": True, "returnByValue": True},
    )
    fault = seen["result"].get("value", seen["result"].get("description"))
    if fault:
        raise RuntimeError(f"visit {name} on {page}: {fault}")
    counted = cdp.call("Profiler.takePreciseCoverage")["result"]
    cdp.call("Page.removeScriptToEvaluateOnNewDocument", {"identifier": added["identifier"]})
    cdp.call("Runtime.evaluate", {"expression": "try { localStorage.clear(); } catch {}"})
    return counted


def watch(browser: str, origin: str, step: tuple) -> list[dict]:
    """Make one visit in a browser of its own: headless Chrome 159 on macOS stops by itself after 31 seconds."""
    with headless_page(browser) as cdp:
        cdp.call("Profiler.enable")
        cdp.call("Profiler.startPreciseCoverage", {"callCount": True, "detailed": True})
        return visit(cdp, origin, *step)


def measure(browser: str, site: Path) -> dict[str, bytearray]:
    """Make every visit, and join what ran in each program."""
    marks = {name: bytearray(len((ROOT / path).read_text(encoding="utf-8"))) for name, path in SOURCES.items()}
    with serve(site) as origin, ThreadPoolExecutor(AT_ONCE) as pool:
        for scripts in pool.map(lambda step: watch(browser, origin, step), PLAN):
            for script in scripts:
                if name := source_of(script["url"]):
                    new = ran(script["functions"], len(marks[name]))
                    marks[name] = bytearray(a | b for a, b in zip(marks[name], new))
    return marks


def main() -> int:
    """Measure the built site and name each line that no visit runs."""
    browser = find_browser()
    if not browser:
        print("[browser coverage] FAIL: no Chrome found")
        return 1
    with tempfile.TemporaryDirectory() as folder:
        readable_copy(ROOT / "public", Path(folder))
        marks = measure(browser, Path(folder))
    failed = False
    for name, path in SOURCES.items():
        missed, total = missed_lines((ROOT / path).read_text(encoding="utf-8"), marks[name])
        failed |= bool(missed)
        print(f"[browser coverage] {path}: {total - len(missed)}/{total} lines" + (f", never run: {missed}" if missed else ""))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
