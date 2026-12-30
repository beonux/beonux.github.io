#!/usr/bin/env python3
"""ClusterFuzzLite Atheris fuzz target for i18n locale resolution and SHA256SUMS validation."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import i18n_catalog

try:
    import atheris
except ImportError:
    atheris = None


def check(data: bytes) -> None:
    """Property checked on arbitrary byte inputs: panic-free and traversal-proof."""
    text = data.decode("utf-8", errors="replace")
    loc = i18n_catalog.resolve_locale(text)
    if loc not in i18n_catalog.LOCALES:
        raise ValueError(f"unexpected locale: {loc}")
    rendered = i18n_catalog.translate(loc, "status_ok", text[:64])
    if not rendered:
        raise ValueError("empty translation")
    try:
        entries = i18n_catalog.validate_sha256_manifest(text)
    except ValueError:
        return
    for digest, filename in entries:
        if len(digest) != i18n_catalog.SHA256_HEX_LEN:
            raise ValueError("digest length invariant violated")
        if ".." in filename or "/" in filename or "\\" in filename:
            raise ValueError("filename safety invariant violated")


def main() -> None:
    """Run Atheris fuzz loop when invoked under ClusterFuzzLite."""
    if atheris is None:
        return
    atheris.Setup(sys.argv, check)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
