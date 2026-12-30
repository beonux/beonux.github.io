#!/usr/bin/env python3
"""Measure the deployed website with Lighthouse, since the release check measures a copy on the same machine.

check_live_speed.py --origin https://... --out DIR
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIGHTHOUSE = ROOT / "tools/node_modules/.bin/lighthouse"
PAGES = ["/", "/fr/", "/intel-mac/", "/fr/intel-mac/"]
RUNS, SCORE, FLOOR, PICTURE_MS = 3, 99, 95, 2500


def measure(address, report):
    """Load one page as a phone and return its speed score and the time of its largest picture."""
    subprocess.run(
        [
            str(LIGHTHOUSE),
            address,
            "--quiet",
            "--only-categories=performance",
            "--output=json",
            f"--output-path={report}",
            "--chrome-flags=--headless=new",
        ],
        check=True,
    )
    result = json.loads(Path(report).read_text())
    score = result["categories"]["performance"]["score"]
    if result.get("runtimeError") or score is None or result["finalDisplayedUrl"] != address:
        raise ValueError(f"No speed result for {address}, which led to {result.get('finalDisplayedUrl')}")
    return round(score * 100), round(result["audits"]["largest-contentful-paint"]["numericValue"])


def faults(page, runs):
    """Apply the release rule: two of three runs reach 99, none falls below 95 or passes 2.5 seconds."""
    scores = [score for score, _picture in runs]
    if len(runs) != RUNS or sum(score >= SCORE for score in scores) < 2 or min(scores) < FLOOR:
        yield f"{page} scored {scores}"
    if max((picture for _score, picture in runs), default=0) > PICTURE_MS:
        yield f"{page} showed its largest picture after {max(picture for _score, picture in runs)} ms"


def main():
    """Measure each page three times, print every run and report the faults."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--origin", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    origin, found = args.origin.rstrip("/"), []
    # The first start of Chrome on a new machine is slow whatever the page. Show that load, and judge the next ones.
    score, picture = measure(origin + PAGES[0], args.out / "warm-up.json")
    print(f"{'(warm-up)':16}{score:3} {picture:5} ms, not judged", flush=True)
    for number, page in enumerate(PAGES):
        runs = [measure(origin + page, args.out / f"live-{number}-{run}.json") for run in range(RUNS)]
        print(f"{page:16}" + "  ".join(f"{score:3} {picture:5} ms" for score, picture in runs), flush=True)
        found += faults(page, runs)
    for fault in found:
        print(f"[speed] {fault}")
    print(f"[speed] {args.origin}: {len(PAGES)} pages, {len(found)} faults.")
    return bool(found)


if __name__ == "__main__":
    sys.exit(main())
