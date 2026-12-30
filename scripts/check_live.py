#!/usr/bin/env python3
"""Compare the live website with the tested build in public/, and check its redirects and headers.

    check_live.py --origin https://beonux.com      every published file and rule
    check_live.py --origin https://... --preview   the same for the preview, which has no zone rules
"""
import argparse
import fnmatch
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTROL_FILES = ["_headers", "_redirects", ".assetsignore", ".DS_Store", "404.html"]
HEADERS = {
    "x-content-type-options": "nosniff",
    "x-frame-options": "DENY",
    "referrer-policy": "strict-origin-when-cross-origin",
    "permissions-policy": "camera=()",
    "cross-origin-opener-policy": "same-origin",
    "cross-origin-resource-policy": "same-site",
    "x-permitted-cross-domain-policies": "none",
}


class KeepRedirect(urllib.request.HTTPRedirectHandler):
    """Report a redirect instead of following it."""

    def redirect_request(self, *_args):
        """Decline every redirect."""


OPENER = urllib.request.build_opener(KeepRedirect)


def fetch(url):
    """Return the status, headers and body of one address. A status of 0 means no answer."""
    request = urllib.request.Request(url, headers={"User-Agent": "beonux-live-check"})
    try:
        with OPENER.open(request, timeout=30) as reply:
            return reply.status, reply.headers, reply.read()
    except urllib.error.HTTPError as error:
        return error.code, error.headers, error.read()
    except OSError as error:
        return 0, {}, str(error).encode()


def ignored(name, patterns):
    """Match a file the way .assetsignore does: any part by its name, or a leading folder path."""
    parts = name.split("/")
    folders = ["/".join(parts[:end]) for end in range(1, len(parts) + 1)]
    return any(fnmatch.fnmatch(part, pattern) for pattern in patterns for part in parts + folders)


def published(public):
    """Map each public address to its built file, leaving out what the host does not serve."""
    patterns = CONTROL_FILES + [line.strip("/") for line in (public / ".assetsignore").read_text().split()]
    names = {path.relative_to(public).as_posix(): path for path in sorted(public.rglob("*")) if path.is_file()}
    return {
        "/" + re.sub(r"(^|/)index\.html$", r"\1", name): path
        for name, path in names.items()
        if not ignored(name, patterns)
    }


def redirects(public):
    """Read the retired addresses and their replacements from _redirects."""
    rows = [line.split() for line in (public / "_redirects").read_text().splitlines() if line.strip()]
    return {old: new for old, new, _status in rows}


def file_fault(origin, address, path):
    """Say how one served file differs from the tested one."""
    status, _headers, body = fetch(origin + address)
    if status != 200:
        return f"{address}: answered {status}, expected 200"
    return "" if body == path.read_bytes() else f"{address}: differs from the tested file"


def redirect_fault(url, target):
    """Say how one address fails to redirect in one step."""
    status, headers, _body = fetch(url)
    where = headers.get("location", "")
    return "" if status == 301 and where in target else f"{url}: answered {status} {where}, expected {target[0]}"


def header_faults(origin, preview):
    """List missing security headers, and a noindex that would hide the site from search."""
    _status, headers, _body = fetch(origin + "/")
    wanted = HEADERS if preview else HEADERS | {"strict-transport-security": "max-age="}
    faults = [f"/: {name} is missing or wrong" for name, value in wanted.items() if value not in headers.get(name, "")]
    if ("noindex" in headers.get("x-robots-tag", "")) != preview:
        faults.append("/: X-Robots-Tag " + ("is missing from the preview" if preview else "hides the site from search"))
    return faults


def missing_page_fault(origin):
    """Check that an unknown address is a real 404."""
    status, _headers, _body = fetch(origin + "/no-such-page/")
    return "" if status == 404 else f"/no-such-page/: answered {status}, expected 404"


def host_faults(origin):
    """Check the zone rules: http, www and untidy addresses reach the page in one permanent step."""
    host = origin.removeprefix("https://")
    return [
        redirect_fault(f"http://{host}/tour/", [f"{origin}/tour/"]),
        redirect_fault(f"https://www.{host}/tour/?q=1", [f"{origin}/tour/?q=1"]),
        redirect_fault(f"{origin}/tour?q=1", [f"{origin}/tour/?q=1"]),
        redirect_fault(f"{origin}/tour/index.html", [f"{origin}/tour/"]),
    ]


def check(origin, public, preview):
    """Return every fault found, and the number of files compared."""
    moved = redirects(public)
    replaced = {*moved, "/robots.txt"} if preview else {*moved}
    files = {address: path for address, path in published(public).items() if address not in replaced}
    with ThreadPoolExecutor(8) as pool:
        faults = list(pool.map(lambda item: file_fault(origin, *item), files.items()))
        faults += pool.map(lambda item: redirect_fault(origin + item[0], [origin + item[1], item[1]]), moved.items())
    faults += header_faults(origin, preview) + [missing_page_fault(origin)]
    if not preview:
        faults += host_faults(origin)
    return [fault for fault in faults if fault], len(files)


def main():
    """Check one origin and exit with an error when anything differs."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--origin", default="https://beonux.com")
    parser.add_argument("--public", type=Path, default=ROOT / "public")
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    faults, total = check(args.origin.rstrip("/"), args.public, args.preview)
    print("\n".join(faults[:40]))
    print(f"[live] {args.origin}: {total} files compared, {len(faults)} faults.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
