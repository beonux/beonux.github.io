#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Measure reading ease (EN & FR) and real-browser layout/structure across every built page.

Standard library only (Python 3.12+) plus any local Chromium/Chrome binary for
real headless phone (390x844), desktop (1440x900), and no-JS verification.

Usage:
    python3 scripts/check-readability-and-layout.py [--public public] [--no-fail]
        [--baseline docs/QUALITY-BASELINE.md | --kept docs/QUALITY-BASELINE.md]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from browser_audit import measure
from readability import PageTextExtractor, extract_words, reading_ease, split_sentences

ROOT = Path(__file__).resolve().parent.parent
STYLES = "styles/"
BASE = "_layouts/base.html"
PHONE_HEIGHT = 844


def discover_html_pages(public_dir: Path) -> list[tuple[str, Path]]:
    """Every built page: its address on the site and its file."""
    pages: list[tuple[str, Path]] = []
    for path in sorted(public_dir.rglob("index.html")):
        rel = path.relative_to(public_dir)
        if rel.parts and rel.parts[0].startswith("."):
            continue
        if len(rel.parts) == 1:
            route = "/"
        else:
            route = "/" + "/".join(rel.parts[:-1]) + "/"
        pages.append((route, path))
    return pages


def measure_copy(parser: PageTextExtractor) -> dict:
    """Score the prose of one page."""
    paragraphs = [split_sentences(text) for _cls, text in parser.paragraphs]
    sentences = [sentence for paragraph in paragraphs for sentence in paragraph]
    counted = [(len(extract_words(sentence)), sentence) for sentence in sentences]
    score, average, longest, passive = reading_ease(sentences, parser.lang)
    return {
        "reading_ease": score,
        "avg_sentence": average,
        "max_sentence": longest,
        "max_para_sents": max(map(len, paragraphs), default=0),
        "opening_words": len(extract_words(parser.paragraphs[0][1])) if parser.paragraphs else 0,
        "passive_pct": passive,
        "long_sents": [(words, sentence) for words, sentence in counted if words >= 20],
    }


def copy_failures(copy: dict, lang: str) -> list[tuple[str, str]]:
    """Compare the prose scores with the writing budget."""
    checks = (
        (copy["reading_ease"] < 60.0, f"reading-ease {copy['reading_ease']} < 60 ({lang.upper()})"),
        (copy["max_sentence"] >= 20, f"max-sentence {copy['max_sentence']}w >= 20w ({len(copy['long_sents'])} long)"),
        (copy["max_para_sents"] > 4, f"paragraph {copy['max_para_sents']} sents > 4"),
        (not 1 <= copy["opening_words"] <= 50, f"opening-answer {copy['opening_words']}w (must be 1..50w)"),
        (copy["passive_pct"] > 15.0, f"passive-voice {copy['passive_pct']}% > 15%"),
    )
    return [(message, f"content ({lang})") for failed, message in checks if failed]


def structure_failures(parser: PageTextExtractor) -> list[tuple[str, str]]:
    """Require one main landmark and one main heading in the static HTML."""
    checks = (
        (parser.main_count != 1, f"main-count={parser.main_count}", BASE),
        (parser.h1_count != 1, f"h1-count={parser.h1_count}", parser.layout_hint),
    )
    return [(message, source) for failed, message, source in checks if failed]


def view_failures(mode: str, m: dict, layout: str) -> list[tuple[str, str]]:
    """Check the measurements shared by every viewport."""
    unreadable = not m.get("h1Visible") or not m.get("leadVisible") or m.get("mainTextLen", 0) < 40
    checks = (
        (not m.get("stableDeviceView"), "laptop or caption moved when switching views", STYLES),
        (not m.get("usesSystemType"), "headline does not use the Beonux Sans type scale", STYLES),
        (not m.get("frameAligned"), "header, main and footer widths differ", STYLES),
        (not m["comparisonFits"], "comparison table scrolls or a header does not fit on one line", STYLES),
        (m.get("horizontalOverflow"), "horizontal page overflow", STYLES),
        (m.get("mainCount") != 1, f"main={m.get('mainCount')}", BASE),
        (m.get("h1Count") != 1, f"h1={m.get('h1Count')}", layout),
        (m.get("bodyFontPx", 0) < 16.0, f"font={m.get('bodyFontPx')}px < 16px", STYLES),
        (m.get("lineHeightRatio", 0) < 1.45, f"lh={m.get('lineHeightRatio')} < 1.45", STYLES),
        (m.get("secondaryBeforeMainCopy"), "secondary-before-copy", layout),
        (unreadable, "unreadable", layout),
    )
    return [(f"{mode}: {message}", source) for failed, message, source in checks if failed]


def fold_failures(mode: str, m: dict, layout: str) -> list[tuple[str, str]]:
    """Require the title and lead inside the first phone screen."""
    return [
        (f"{mode}: {name}-below-fold (y={m.get(name + 'Top')}..{m.get(name + 'Bottom')})", layout)
        for name in ("h1", "lead")
        if m.get(name + "Top", -1) < 0 or m.get(name + "Bottom", 9999) > PHONE_HEIGHT
    ]


def browser_failures(views: dict, layout: str) -> list[tuple[str, str]]:
    """Check each measured viewport of one page."""
    failures: list[tuple[str, str]] = []
    for mode in ("mobile", "mobile_nojs", "desktop") if views else ():
        failures += view_failures(mode, views[mode], layout)
        if mode != "desktop":
            failures += fold_failures(mode, views[mode], layout)
    return failures


def audit_page(route: str, path: Path, views: dict) -> dict:
    """Combine the prose, structure and browser findings for one page."""
    parser = PageTextExtractor()
    parser.feed(path.read_text(encoding="utf-8", errors="ignore"))
    if route.endswith("/404/"):
        parser.layout_hint = "_layouts/404.html"
    copy = measure_copy(parser)
    findings = copy_failures(copy, parser.lang) + structure_failures(parser) + browser_failures(views, parser.layout_hint)
    return {
        "route": route,
        "lang": parser.lang,
        "layout": parser.layout_hint,
        **copy,
        "long_sents": copy["long_sents"][:3],
        "browser": views,
        "failures": [message for message, _source in findings],
        "responsible": sorted({source for _message, source in findings}),
    }


def audit_pages(public_dir: Path, axe_script: str | None = None) -> list[dict]:
    """Audit every built page."""
    pages = discover_html_pages(public_dir)
    browser_data = measure(public_dir, [route for route, _path in pages], axe_script)
    return [audit_page(route, path, browser_data.get(route, {})) for route, path in pages]


def pixel_coordinate(metrics: dict, name: str) -> str:
    """Format only a measured integer coordinate for release reports."""
    value = metrics.get(name)
    if type(value) is not int:
        return "n/a"
    return str(int(value))


def write_baseline_markdown(rows: list[dict], out_path: Path) -> None:
    """Write the measured pages as a table that people can read."""
    failing = [r for r in rows if r["failures"]]
    lines = [
        "# Beonux Website · Readability & Layout Baseline",
        "",
        (
            f"Measured **{len(rows)}** built pages ({sum(1 for r in rows if r['lang'] == 'en')} EN, {sum(1 for r in rows if r['lang'] == 'fr')} FR). "
            f"Failing pages: **{len(failing)}**."
        ),
        "",
        "| Route | Lang | Ease (≥60) | Max Sent (<20) | Max Para (≤4) | Open (≤50w) | Passive (≤15%) | Phone H1/Lead Fold | Status | Responsible |",
        "| :--- | :---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :--- |",
    ]
    for r in rows:
        b = r["browser"].get("mobile_nojs") or r["browser"].get("mobile") or {}
        fold = f"y={pixel_coordinate(b, 'h1Top')}..{pixel_coordinate(b, 'leadBottom')}" if b else "n/a"
        status = "PASS" if not r["failures"] else "FAIL"
        resp = ", ".join(r["responsible"]) if r["responsible"] else "none"
        lines.append(
            f"| `{r['route']}` | {r['lang'].upper()} | {r['reading_ease']} | {r['max_sentence']}w | "
            f"{r['max_para_sents']} | {r['opening_words']}w | {r['passive_pct']}% | {fold} | **{status}** | {resp} |"
        )
    if failing:
        lines += ["", "## Failing Pages Detail", ""]
        for r in failing:
            lines.append(f"- **`{r['route']}`** (`{r['layout']}`): " + "; ".join(r["failures"]))
            for wc, s in r["long_sents"]:
                lines.append(f"  - Long sentence ({wc}w): _{s}_")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def out_of_date(rows: list[dict], kept: Path) -> list[str]:
    """The pages whose words the kept report no longer describes. Where the title stands differs between computers, so it does not count."""
    then = {}
    for line in kept.read_text(encoding="utf-8").splitlines():
        if line.startswith("| `/"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            then[cells[0].strip("`")] = cells[1:7]
    now = {
        r["route"]: [
            r["lang"].upper(),
            str(r["reading_ease"]),
            f"{r['max_sentence']}w",
            str(r["max_para_sents"]),
            f"{r['opening_words']}w",
            f"{r['passive_pct']}%",
        ]
        for r in rows
    }
    return sorted(route for route in now.keys() | then.keys() if now.get(route) != then.get(route))


def main() -> int:
    """Measure every page. The answer is 1 when one fails."""
    parser = argparse.ArgumentParser(description="Check Beonux Website EN/FR reading ease & browser layout.")
    parser.add_argument("--public", default="public", help="Built HTML directory")
    parser.add_argument("--evidence", type=Path, help="Write individual browser measurements as JSON")
    parser.add_argument("--axe", type=Path, help="Run axe-core from this local script in both themes")
    parser.add_argument("--baseline", help="Write Markdown baseline report to this path")
    parser.add_argument("--kept", help="Fail when this report no longer describes the pages")
    parser.add_argument("--no-fail", action="store_true", help="Exit 0 even when failures are found (for baseline capture)")
    args = parser.parse_args()

    public_dir = (ROOT / args.public).resolve()
    if not public_dir.is_dir():
        raise SystemExit(f"Built site directory not found: {public_dir}")

    rows = audit_pages(public_dir, args.axe.read_text() if args.axe else None)
    if args.evidence:
        args.evidence.write_text(json.dumps(rows, ensure_ascii=False, indent=2))
    failing = [r for r in rows if r["failures"]]

    if args.baseline:
        write_baseline_markdown(rows, ROOT / args.baseline)

    for r in rows:
        b = r["browser"].get("mobile_nojs") or {}
        tag = "PASS" if not r["failures"] else "FAIL"
        print(
            f"[{tag}] {r['route']:<20} ({r['lang'].upper()}) ease={r['reading_ease']:<5} "
            f"max_sent={r['max_sentence']:<2}w para={r['max_para_sents']} open={r['opening_words']:<2}w "
            f"passive={r['passive_pct']:<4}% mobile_nojs_lead_y={pixel_coordinate(b, 'leadBottom')}"
        )
        if r["failures"]:
            print(f"       -> {'; '.join(r['failures'])}  [responsible: {', '.join(r['responsible'])}]")

    print(f"\nSummary: {len(rows) - len(failing)}/{len(rows)} pages passed, {len(failing)} failing.")
    old = out_of_date(rows, ROOT / args.kept) if args.kept else []
    if old:
        print(f"{Path(args.kept).name} is out of date for: {', '.join(old)}. Run: make quality")
    return int(bool(old) or (bool(failing) and not args.no_fail))


if __name__ == "__main__":
    raise SystemExit(main())
