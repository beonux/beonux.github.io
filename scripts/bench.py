#!/usr/bin/env python3
"""Measure how long the work on this site takes, and fail when a step is clearly slower.

Use: bench.py               measure, and compare with data/bench.json
     bench.py record        measure, and write the result there
     bench.py since COMMIT  measure this version and that one in turn, on this computer

Each step runs several times and the middle time counts. It is divided by the time of a
fixed piece of work, done just before, so that a busy computer matters less. The record
belongs to one computer. Another one, such as GitHub's, compares two versions instead.
"""

import hashlib
import json
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "data/bench.json"
RUNS = 5
# A step may take half as long again before it is a fault: smaller changes are noise.
LIMIT = 1.5


def seconds(work) -> float:
    """The time that one piece of work takes."""
    start = time.perf_counter()
    work()
    return time.perf_counter() - start


def yardstick() -> None:
    """A fixed piece of work, the same on every computer."""
    block = b"beonux" * 200
    for _ in range(100_000):
        block = hashlib.sha256(block).digest() * 40


def run(command: list[str], folder: Path | None = None) -> None:
    """Do a step once. A step that fails has no time."""
    subprocess.run(command, cwd=folder or ROOT, check=True, capture_output=True)


def timed(command: list[str], folder: Path | None = None) -> float:
    """The time of a step, here or in another folder."""
    return seconds(lambda: run(command, folder))


def measure(command: list[str]) -> dict:
    """The middle time of a step, in milliseconds and in yardsticks."""
    pairs = [(seconds(yardstick), timed(command)) for _ in range(RUNS)]
    return {
        "ms": round(1000 * statistics.median(step for _, step in pairs)),
        "yardsticks": round(statistics.median(step / one for one, step in pairs), 3),
    }


def verdict(slow: list[str]) -> int:
    """Name the steps that are clearly slower; 1 when there is one."""
    if slow:
        print(f"[bench] Clearly slower: {', '.join(slow)}")
    return 1 if slow else 0


def compare(before: Path) -> int:
    """Do each step here and in the earlier version, in turn. A step that is new, or done otherwise, only has to work."""
    file, slow = before / "data/bench.json", []
    earlier = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
    for name, step in json.loads(RECORD.read_text(encoding="utf-8")).items():
        command = step["command"]
        if earlier.get(name, {}).get("command") != command:
            print(f"[bench] {name}: {1000 * timed(command):.0f} ms, nothing earlier to compare with")
            continue
        pairs = [(timed(command, before), timed(command)) for _ in range(RUNS)]
        change = statistics.median(now / then for then, now in pairs)
        print(f"[bench] {name}: {1000 * statistics.median(now for _, now in pairs):.0f} ms, {change:.2f} times the earlier version")
        if change > LIMIT:
            slow.append(name)
    return verdict(slow)


def since(commit: str) -> int:
    """Put the earlier version in a folder of its own, compare, and take the folder away again."""
    with tempfile.TemporaryDirectory() as folder:
        before = Path(folder).resolve() / "before"
        run(["git", "worktree", "add", "--detach", str(before), commit])
        try:
            return compare(before)
        finally:
            run(["git", "worktree", "remove", "--force", str(before)])


def main(words: list[str]) -> int:
    """Measure every step; return 1 when one is clearly slower than the record."""
    if words[:1] == ["since"]:
        return since(words[1])
    record, slow = json.loads(RECORD.read_text(encoding="utf-8")), []
    for name, step in record.items():
        now, before = measure(step["command"]), step.get("yardsticks")
        change = now["yardsticks"] / before if before else 1
        print(f"[bench] {name}: {now['ms']} ms, {now['yardsticks']} yardsticks, {change:.2f} times the record")
        if change > LIMIT:
            slow.append(name)
        step.update(now)
    if words == ["record"]:
        RECORD.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        return 0
    return verdict(slow)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
