"""Measure a fresh build, kernel-check its Lean certificate and retain the replay evidence."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from devtools import PackedHandler, serve
from website_evidence import collect_pages, lighthouse_reports, routing_certificate, write_certificate

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
AUDITS = ROOT / ".site-audit"
RUNS = 3


def public_digest():
    """Bind the evidence to the exact rendered files, including media, styles and scripts."""
    manifest = hashlib.sha256()
    for path in sorted(PUBLIC.rglob("*")):
        if path.is_file():
            manifest.update(str(path.relative_to(PUBLIC)).encode() + b"\0")
            manifest.update(hashlib.sha256(path.read_bytes()).digest())
    return manifest.hexdigest()


def inventory():
    """Reconcile every built HTML file with a source page, a redirect or the shared error document."""
    paths = []
    for source in (ROOT / "content").rglob("*.md"):
        relative = source.relative_to(ROOT / "content").with_suffix("")
        if relative.name == "index":
            relative = relative.parent
        paths.append("/" + "/".join(relative.parts) + ("/" if relative.parts else ""))
    paths += ["/pricing/", "/fr/pricing/"]
    files = {p.strip("/") + ("/" if p != "/" else "") + "index.html" for p in paths}
    aliases = {"fonts/specimen.html": "/typeface/", "fonts/specimen-fr.html": "/fr/typeface/"}
    redirects = {line.split()[0]: line.split()[1:] for line in (PUBLIC / "_redirects").read_text().splitlines() if line.strip()}
    for name, target in {**aliases, "pricing/": "/live-usb/", "fr/pricing/": "/fr/live-usb/"}.items():
        if redirects.get("/" + name) != [target, "301"] or target not in paths:
            raise ValueError(f"Missing permanent redirect for {name}")
    errors = {"404.html", "fr/404.html"}
    for name in errors:
        if (PUBLIC / name).read_bytes() != (PUBLIC / name.replace(".html", "/index.html")).read_bytes():
            raise ValueError(f"The error document {name} differs from the audited error page")
    actual = {p.relative_to(PUBLIC).as_posix() for p in PUBLIC.rglob("*.html")}
    expected = files | set(aliases) | errors
    if actual != expected:
        raise ValueError(f"Unaccounted HTML in release: {sorted(actual ^ expected)}")
    return sorted(paths)


def axe_path(lighthouse):
    """Use the npm audit toolchain's pinned local copy of axe-core."""
    command = "console.log(require.resolve('axe-core/axe.min.js',{paths:[process.argv[1]]}))"
    return subprocess.check_output(["node", "-e", command, str(Path(lighthouse).resolve().parent)], text=True).strip()


def measure_speed(lighthouse, directory, routes):
    """Load each page three times as a phone, one after another, and keep every report."""
    directory.mkdir()
    with serve(PUBLIC, PackedHandler) as origin:
        origin = origin.replace("127.0.0.1", "localhost")
        for number, route in enumerate(routes):
            for turn in range(RUNS):
                report = directory / f"lhr-{number:03}-{turn}.json"
                options = ["--quiet", "--output=json", f"--output-path={report}", "--chrome-flags=--headless=new --disable-gpu"]
                subprocess.run([lighthouse, origin + route, *options], cwd=directory, check=True)


def announce_evidence(run_dir):
    """Tell the workflow where the evidence is before anything can fail, so a failed run keeps it."""
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a", encoding="utf-8") as actions:
            actions.write(f"evidence={run_dir.relative_to(ROOT)}\n")


def shortfalls(run):
    """What else holds a run back, by name: a picture that is missing online shows only here."""
    found = [f"{name} {run[key]}" for key, name in (("accessibility", "access"), ("bestPractices", "practices")) if run[key] < 100]
    found += [f"shift {run['clsMillionths'] / 1e6:.3f}"] * (run["clsMillionths"] > 100000)
    found += [f"blocked {run['blockingMs']} ms"] * (run["blockingMs"] > 200)
    found += [f"search: {', '.join(run['failedSeoAudits'])}"] * bool(run["failedSeoAudits"])
    return " (" + ", ".join(found) + (", awaited" if run["awaitedPictures"] else "") + ")" if found else ""


def speed_table(pages):
    """List each page's performance score and largest paint, run by run, and what else falls short."""
    rows = [
        f"{page['route']:<18}" + "  ".join(f"{r['performance']:>3} {r['lcpMs']:>5} ms{shortfalls(r)}" for r in page["runs"])
        for page in pages
    ]
    return "\n".join(["Speed: performance score and largest paint, three runs", *rows])


def run():
    """Generate fresh observations and stop publication whenever any proof or collection fails."""
    lighthouse = shutil.which("lighthouse")
    if not lighthouse:
        sys.exit("Run make verify-website to use the pinned browser audit tools.")
    AUDITS.mkdir(exist_ok=True)
    run_dir = Path(tempfile.mkdtemp(prefix="release-", dir=AUDITS))
    print(f"Measuring the release into {run_dir}", flush=True)
    announce_evidence(run_dir)
    digest = public_digest()
    expected = inventory()
    subprocess.run(
        [
            sys.executable,
            ROOT / "scripts/check-readability-and-layout.py",
            "--public",
            PUBLIC,
            "--evidence",
            run_dir / "layout.json",
            "--axe",
            axe_path(lighthouse),
        ],
        cwd=ROOT,
        check=True,
    )
    measure_speed(lighthouse, run_dir / "lighthouse", expected)
    reports = lighthouse_reports(run_dir / "lighthouse")
    if sorted(reports) != expected:
        raise ValueError("Lighthouse coverage does not match the site inventory")
    pages = collect_pages(PUBLIC, json.loads((run_dir / "layout.json").read_text()), reports)
    print(speed_table(pages), flush=True)
    data = {"public_sha256": digest, "expected_routes": expected, "pages": pages}
    (run_dir / "measurements.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    certificate = run_dir / "Certificate.lean"
    write_certificate(certificate, expected, pages, digest)
    routing = run_dir / "Routing.lean"
    routing_certificate(PUBLIC, expected, routing)
    for proof in (certificate, routing):
        subprocess.run(["lake", "env", "lean", proof], cwd=ROOT / "proofs", check=True)
    if public_digest() != digest:
        raise ValueError("The measured website changed during verification. Rebuild the release certificate.")
    (run_dir / "public.sha256").write_text(digest + "\n")
    result = {
        "routes": len(pages),
        "browser_layouts": sum(len(p["views"]) for p in pages),
        "axe_runs": sum(len(p["access"]) for p in pages),
        "lighthouse_runs": sum(len(p["runs"]) for p in pages),
        "public_sha256": digest,
        "certificate_sha256": hashlib.sha256(certificate.read_bytes()).hexdigest(),
    }
    (run_dir / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
