#!/usr/bin/env python3
"""Make the files of a release, and rehearse the whole way there. Nothing is sent anywhere.

    scripts/release.py files     write the files into dist/, or into the folder that DIST names
    scripts/release.py notes     print the text beside the files; with a file behind it, what GitHub says has changed
    scripts/release.py try       do both twice, and compare: the same commit has to give the same bytes

`release.toml` names the project, what `make` is asked for, and the folder that this fills. The result is built from the
packed source and not from the working folder, so the source is known to be complete. release.yml publishes the files,
only for a signed tag, and only as a draft.

Standard library only.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import os
import subprocess
import sys
import tarfile
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def said_by(*call: str, **more: object) -> bytes:
    """What a program prints. A fault of it stops the release."""
    return subprocess.run(call, cwd=ROOT, stdout=subprocess.PIPE, check=True, **more).stdout


def plan() -> tuple[dict, str]:
    """What release.toml says, and the version."""
    return tomllib.loads((ROOT / "release.toml").read_text(encoding="utf-8")), said_by(
        sys.executable, "-I", "scripts/check_versions.py", "--print"
    ).decode().strip()


def packed(folder: Path, name: str, moment: int) -> bytes:
    """A folder as one archive, with fixed names, owners, rights and times."""

    def plain(entry: tarfile.TarInfo) -> tarfile.TarInfo:
        """Take away what differs from one computer to the next."""
        entry.uid, entry.gid, entry.uname, entry.gname, entry.mtime = 0, 0, "", "", moment
        entry.mode = 0o755 if entry.isdir() or entry.mode & 0o100 else 0o644
        return entry

    whole = io.BytesIO()
    with tarfile.open(fileobj=whole, mode="w", format=tarfile.PAX_FORMAT) as archive:
        for path in [folder, *sorted(folder.rglob("*"))]:
            archive.add(path, f"{name}/{path.relative_to(folder)}".removesuffix("/."), recursive=False, filter=plain)
    return gzip.compress(whole.getvalue(), 9, mtime=0)


def files(dist: Path) -> None:
    """Write the source, the list of parts in both its languages, the result and the checksums."""
    asked, version = plan()
    # GitHub gives a file that begins with a dot another name, so a project can name its files itself.
    name = f"{asked.get('files', asked['name'])}-{version}"
    moment = int(said_by("git", "log", "-1", "--format=%ct"))
    inside = {**os.environ, "SOURCE_DATE_EPOCH": str(moment)}
    source = said_by("git", "archive", "--format=tar", f"--prefix={name}/", "HEAD")
    made = {f"{name}.tar.gz": gzip.compress(source, 9, mtime=0)}
    with tempfile.TemporaryDirectory() as work:
        with tarfile.open(fileobj=io.BytesIO(source)) as archive:
            archive.extractall(work, filter="data")
        unpacked = Path(work, name)
        made[f"{name}.spdx.json"] = said_by(sys.executable, "scripts/sbom.py", env=inside)
        words = ("scripts/cyclonedx.py", asked["name"], version)
        made[f"{name}.cdx.json"] = said_by(sys.executable, "-I", *words, input=made[f"{name}.spdx.json"])
        said_by("make", "--no-print-directory", "-C", str(unpacked), *asked["make"], env=inside)
        if folder := asked.get("folder"):
            made[f"{name}-{asked['holds']}.tar.gz"] = packed(unpacked / folder, f"{name}-{asked['holds']}", moment)
    dist.mkdir(parents=True, exist_ok=True)
    for file, content in made.items():
        (dist / file).write_bytes(content)
    sums = "".join(f"{hashlib.sha256(content).hexdigest()}  {file}\n" for file, content in sorted(made.items()))
    (dist / "SHA256SUMS").write_text(sums, encoding="utf-8")


def notes(dist: Path, *changes: str) -> str:
    """The text beside the files."""
    asked, version = plan()
    call = (sys.executable, "-I", "scripts/release_notes.py", asked["name"], version, *changes)
    return said_by(*call, env={**os.environ, "DIST": str(dist)}).decode()


def rehearse() -> str:
    """Make everything twice, and compare."""
    with tempfile.TemporaryDirectory() as work:
        turns = [Path(work, turn) for turn in ("first", "second")]
        texts = []
        for turn in turns:
            files(turn)
            texts.append(notes(turn))
        sums = [(turn / "SHA256SUMS").read_text(encoding="utf-8").splitlines() for turn in turns]
        sizes = "\n".join(f"{path.stat().st_size / 1e6:8.2f} MB  {path.name}" for path in sorted(turns[0].iterdir()))
    differ = sorted({line.split("  ")[1] for line in {*sums[0]} ^ {*sums[1]}})
    if differ or texts[0] != texts[1]:
        raise SystemExit("release: not the same twice: " + ", ".join(differ or ["the notes"]))
    return f"{texts[0]}\n{sizes}\nrelease: made twice from the packed source, and the same."


def main(part: str = "try", *more: str) -> int:
    """Do one part."""
    dist = Path(os.environ.get("DIST", ROOT / "dist")).resolve()
    if part == "files":
        files(dist)
        print((dist / "SHA256SUMS").read_text(encoding="utf-8"), end="")
    else:
        print({"notes": lambda: notes(dist, *more), "try": rehearse}[part]())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
