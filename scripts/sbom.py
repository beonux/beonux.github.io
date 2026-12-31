#!/usr/bin/env python3
"""Deterministic SPDX 2.3 JSON SBOM generator for `beonux/beonux.github.io`."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

SPDX_VERSION = "SPDX-2.3"
SCHEMA_VERSION = "beonux.sbom.v1"
REPO_NAME = "beonux.github.io"
# A name that belongs to us and to this repository. Nothing has to stand at that address.
NAMESPACE_BASE = "https://github.com/beonux"


def list_tracked_files(root: Path) -> list[Path]:
    """Return sorted regular tracked files (falling back to tree scan)."""
    git_bin = shutil.which("git")
    if git_bin:
        res = subprocess.run(
            [git_bin, "-C", str(root), "ls-files", "-z"],
            capture_output=True,
            check=False,
        )
        if res.returncode == 0 and res.stdout:
            rels = [p for p in res.stdout.decode("utf-8").split("\0") if p]
            files = [root / r for r in sorted(rels) if (root / r).is_file()]
            return [f for f in files if not f.is_symlink()]
    out = [p for p in sorted(root.rglob("*")) if p.is_file() and not p.is_symlink() and ".git" not in p.parts]
    return out


def moment(root: Path) -> str:
    """The time of the last commit, or the one that SOURCE_DATE_EPOCH names. Without both it is 1970."""
    said = os.environ.get("SOURCE_DATE_EPOCH")
    if said is None:
        call = ["git", "-C", str(root), "log", "-1", "--format=%ct"]
        said = subprocess.run(call, capture_output=True, text=True, check=False).stdout  # noqa: S603
    return datetime.fromtimestamp(int(said.strip() or 0), UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path) -> str:
    """Compute lowercase hexadecimal SHA-256 digest of `path`."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_spdx_document(root: Path) -> dict[str, object]:
    """Construct a deterministic SPDX 2.3 JSON document for `root`."""
    files = list_tracked_files(root)
    entries: list[dict[str, object]] = []
    agg = hashlib.sha256()
    for idx, fpath in enumerate(files, start=1):
        rel = fpath.relative_to(root).as_posix()
        digest = sha256_file(fpath)
        agg.update(f"{rel}:{digest}\n".encode())
        entries.append(
            {
                "SPDXID": f"SPDXRef-File-{idx}",
                "fileName": rel,
                "checksums": [{"algorithm": "SHA256", "checksumValue": digest}],
            }
        )
    tree_hash = agg.hexdigest()
    return {
        "spdxVersion": SPDX_VERSION,
        "dataLicense": "CC0-1.0",
        "SPDXID": "SPDXRef-DOCUMENT",
        "name": f"beonux-{REPO_NAME}",
        "documentNamespace": f"{NAMESPACE_BASE}/{REPO_NAME}/spdx/{tree_hash[:16]}",
        "creationInfo": {
            "created": moment(root),
            "creators": ["Tool: beonux-sbom-0.0.1"],
        },
        "beonuxSchema": SCHEMA_VERSION,
        "repository": f"beonux/{REPO_NAME}",
        "fileCount": len(entries),
        "treeSha256": tree_hash,
        "files": entries,
    }


def serialize_spdx(doc: dict[str, object]) -> str:
    """Serialize an SPDX document deterministically."""
    return json.dumps(doc, indent=2, sort_keys=True) + "\n"


def compared_builds(root: Path) -> tuple[bool, int, str]:
    """Build the SBOM twice and assert byte-for-byte reproducibility."""
    first = serialize_spdx(build_spdx_document(root))
    second_doc = build_spdx_document(root)
    second = serialize_spdx(second_doc)
    return first == second, int(second_doc["fileCount"]), str(second_doc["treeSha256"])


def main(argv: list[str] | None = None) -> int:
    """CLI entry point supporting `--verify` and `--output <path>`."""
    args = argv if argv is not None else sys.argv[1:]
    root = Path(__file__).resolve().parents[1]
    if "--verify" in args:
        ok, count, digest = compared_builds(root)
        if not ok:
            print("[sbom] FAIL: non-deterministic SBOM output", file=sys.stderr)
            return 1
        print(f"[sbom] PASS: beonux/{REPO_NAME} SPDX-2.3 deterministic (files={count}, tree_sha256={digest[:16]}...)")
        return 0
    payload = serialize_spdx(build_spdx_document(root))
    if "--output" in args:
        out_path = Path(args[args.index("--output") + 1])
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload, encoding="utf-8")
        return 0
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
