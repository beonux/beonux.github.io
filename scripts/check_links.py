#!/usr/bin/env python3
"""Check the certificate of the live site and every page it links to elsewhere.

    check_links.py --host beonux.com --public public
"""
import argparse
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DAYS = 14
LINK = re.compile(r'<a\s[^>]*?href="(https://[^"#]+)')
GONE = {404, 410}
# Apple's servers never answer a request without an Accept header.
VISITOR = {"User-Agent": "Mozilla/5.0 (compatible; beonux-live-check)", "Accept": "text/html,*/*"}


def outbound(public, host):
    """List the addresses on other hosts that a reader can follow."""
    pages = sorted(public.rglob("*.html"))
    found = {link.replace("&amp;", "&") for page in pages for link in LINK.findall(page.read_text())}
    return sorted(link for link in found if not link.startswith(f"https://{host}/"))


def status(url):
    """Return the final status of one address. 0 means no answer."""
    request = urllib.request.Request(url, headers=VISITOR)
    try:
        with urllib.request.urlopen(request, timeout=20) as reply:
            return reply.status
    except urllib.error.HTTPError as error:
        return error.code
    except OSError:
        return 0


def certificate_days(host, port=443, context=None):
    """Return the days left on a certificate that a browser would trust."""
    context = context or ssl.create_default_context()
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    with socket.create_connection((host, port), timeout=20) as plain, context.wrap_socket(plain, server_hostname=host) as secure:
        ends = ssl.cert_time_to_seconds(secure.getpeercert()["notAfter"])
    return int((ends - time.time()) // 86400)


def certificate_fault(host):
    """Say when the certificate is not trusted or is about to end."""
    try:
        left = certificate_days(host)
    except OSError as error:
        return f"certificate: {error}"
    return f"certificate: ends in {left} days" if left < DAYS else ""


def check(host, public):
    """Return the faults, and the links whose owner refused or did not answer an automatic visit."""
    links = outbound(public, host)
    with ThreadPoolExecutor(8) as pool:
        answers = dict(zip(links, pool.map(status, links), strict=True))
    faults = [f"{link}: answered {code}" for link, code in answers.items() if code in GONE]
    unsure = [f"{link}: answered {code or 'nothing'}" for link, code in answers.items() if code not in GONE and code != 200]
    return [fault for fault in [certificate_fault(host), *faults] if fault], unsure, len(links)


def main():
    """Print every finding. Only a missing page or a bad certificate is an error."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--host", default="beonux.com")
    parser.add_argument("--public", type=Path, default=ROOT / "public")
    args = parser.parse_args()
    faults, unsure, total = check(args.host, args.public)
    print("\n".join(faults + [f"not checked: {line}" for line in unsure]))
    print(f"[links] {args.host}: {total} links, {len(faults)} faults, {len(unsure)} not checked.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
