"""Measure every built page in headless Chrome: layout, search and accessibility."""

from __future__ import annotations

import time
from pathlib import Path

from devtools import CDPClient, find_browser, headless_page, serve

SCRIPTS = Path(__file__).resolve().parent / "browser"
LAYOUT_JS = (SCRIPTS / "layout.js").read_text(encoding="utf-8")
SEARCH_JS = (SCRIPTS / "search.js").read_text(encoding="utf-8")
ACCESSIBILITY_JS = (SCRIPTS / "accessibility.js").read_text(encoding="utf-8")
LOADED_JS = """new Promise(resolve => {
  if (document.readyState === 'complete') resolve(); else addEventListener('load', resolve, {once:true});
})"""
# Retire the renderer between batches of full accessibility-tree scans.
ROUTE_BATCH = 3


def audit_themes(cdp: CDPClient, axe_script: str) -> dict:
    """Collect rule outcomes from the live accessibility tree under both colour schemes."""
    url = cdp.call("Runtime.evaluate", {"expression": "location.href", "returnByValue": True})["result"]["value"]
    reports = {}
    for theme in ("light", "dark"):
        cdp.call("Emulation.setEmulatedMedia", {"features": [
            {"name": "prefers-color-scheme", "value": theme},
            {"name": "prefers-reduced-motion", "value": "reduce"},
        ]})
        cdp.call("Page.navigate", {"url": url})
        cdp.call("Runtime.evaluate", {"expression": LOADED_JS, "awaitPromise": True})
        cdp.call("Runtime.evaluate", {"expression": axe_script})
        result = cdp.call("Runtime.evaluate", {"expression": ACCESSIBILITY_JS, "awaitPromise": True, "returnByValue": True})
        if "exceptionDetails" in result:
            raise RuntimeError(f"Accessibility scan failed on {url}: {result['result'].get('description')}")
        reports[theme] = result["result"]["value"]
    cdp.call("Emulation.setEmulatedMedia", {"features": []})
    return reports


def verify_local_search(cdp: CDPClient, route: str) -> dict:
    """Exercise the locale index, empty state and keyboard return on a page."""
    result = cdp.call("Runtime.evaluate", {"expression": SEARCH_JS, "awaitPromise": True, "returnByValue": True})
    observation = result["result"].get("value")
    if isinstance(observation, dict):
        return observation
    raise RuntimeError(f"Search regression on {route}: {result['result']}")


def wait_until_loaded(cdp: CDPClient, url: str, timeout: float = 15) -> None:
    """Poll for the load event, which also works on a page whose own scripts are off."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        state = cdp.call("Runtime.evaluate", {"expression": "document.readyState", "returnByValue": True})
        if state.get("result", {}).get("value") == "complete":
            return
        time.sleep(0.02)
    raise RuntimeError(f"{url} did not finish loading in {timeout} seconds")


def inspect(cdp: CDPClient, url: str, width: int, height: int, js_enabled: bool = True) -> dict:
    """Load a page at one viewport size and measure its layout."""
    cdp.call(
        "Emulation.setDeviceMetricsOverride",
        {"width": width, "height": height, "deviceScaleFactor": 1, "mobile": width < 600},
    )
    cdp.call("Emulation.setScriptExecutionDisabled", {"value": not js_enabled})
    cdp.call("Page.navigate", {"url": url})
    wait_until_loaded(cdp, url)
    time.sleep(0.22)
    # Runtime.evaluate works even when page script execution is disabled.
    res = cdp.call("Runtime.evaluate", {"expression": LAYOUT_JS, "returnByValue": True})
    if "exceptionDetails" in res:
        raise RuntimeError(f"Layout measurement failed on {url}: {res['result'].get('description')}")
    return res["result"]["value"]


def inspect_route(cdp: CDPClient, origin: str, route: str, axe_script: str | None) -> dict[str, dict]:
    """Measure one route on a phone, on a phone without scripts and on a desktop."""
    url = origin + route
    mobile = inspect(cdp, url, 390, 844)
    if axe_script:
        mobile["accessibility"] = audit_themes(cdp, axe_script)
    if axe_script or route in ("/", "/fr/"):
        mobile["search"] = verify_local_search(cdp, route)
    mobile_nojs = inspect(cdp, url, 390, 844, js_enabled=False)
    desktop = inspect(cdp, url, 1440, 900)
    if axe_script:
        desktop["accessibility"] = audit_themes(cdp, axe_script)
    return {"mobile": mobile, "mobile_nojs": mobile_nojs, "desktop": desktop}


def run_browser_checks(public_dir: Path, routes: list[str], axe_script: str | None = None) -> dict[str, dict]:
    """Measure a set of routes in one browser session."""
    browser = find_browser()
    if not browser:
        return {}
    with serve(public_dir) as origin, headless_page(browser) as cdp:
        return {route: inspect_route(cdp, origin, route, axe_script) for route in routes}


def measure(public_dir: Path, routes: list[str], axe_script: str | None = None) -> dict[str, dict]:
    """Measure every route, restarting Chrome between batches.

    Headless Chrome 159 on macOS exits by itself, with code 0, about 31 seconds after it starts.
    """
    browser_data: dict[str, dict] = {}
    for index in range(0, len(routes), ROUTE_BATCH):
        batch = routes[index:index + ROUTE_BATCH]
        print("Checking browser evidence for " + ", ".join(batch), flush=True)
        try:
            observed = run_browser_checks(public_dir, batch, axe_script)
        except (EOFError, ConnectionError):
            observed = run_browser_checks(public_dir, batch, axe_script)
        browser_data.update(observed)
    return browser_data
