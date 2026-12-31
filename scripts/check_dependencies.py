#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Hold the number of packages from other people, which may only get smaller.

`dependency-baseline.json` gives the number for each lock file. More packages
fail, because a new one needs the owner's yes by name. Fewer fail as well,
until the smaller number is written down. Each package that we ask for
ourselves stands in docs/DEPENDENCIES.md with its reason.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PINNED = re.compile(r"^([A-Za-z0-9._-]+)==", re.MULTILINE)


def packages_in(path: Path) -> tuple[int, list[str]]:
    """How many packages a lock file holds, and those that we ask for ourselves."""
    text = path.read_text(encoding="utf-8")
    if path.suffix != ".json":
        names = PINNED.findall(text)
        return len(names), names
    packages = json.loads(text)["packages"]
    asked = packages[""]
    names = [*asked.get("dependencies", {}), *asked.get("devDependencies", {})]
    return sum(1 for name in packages if name), names


def faults_in(name: str, allowed: int, reasons: str) -> list[str]:
    """What is wrong with one lock file."""
    count, asked = packages_in(ROOT / name)
    faults = [f"docs/DEPENDENCIES.md does not name {package}" for package in asked if f"`{package}`" not in reasons]
    if count > allowed:
        faults.append(f"{name}: {count} packages, {allowed} allowed. A new one needs the owner's yes by name.")
    if count < allowed:
        faults.append(f"{name}: {count} packages, {allowed} allowed. Write the smaller number down.")
    return faults


def main() -> int:
    """Compare each lock file with its number."""
    baseline = json.loads((ROOT / "dependency-baseline.json").read_text(encoding="utf-8"))
    reasons = (ROOT / "docs" / "DEPENDENCIES.md").read_text(encoding="utf-8")
    faults = [fault for name, allowed in baseline.items() for fault in faults_in(name, allowed, reasons)]
    print("\n".join(faults) or f"dependencies: {sum(baseline.values())} from other people, none new")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
