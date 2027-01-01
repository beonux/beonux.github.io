#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Write styles/r-row.css: how the row of windows glides through both computers of the opening.

    scripts/make_opening.py          write the file
    scripts/make_opening.py check    fail when the file is not what this script writes

The row is one list of windows with their widths, in points of the desktop. It glides once to its end and
once back. The speed grows for 0.236 of the time, holds, and fades for the last 0.382, so that it never
jumps. A window that comes onto a screen opens with a small pop. The file is the same on all our websites.
"""

import sys
from itertools import accumulate, pairwise
from pathlib import Path

SHEET = Path(__file__).resolve().parents[1] / "styles" / "r-row.css"
QUARTER, HALF, WIDE = 433, 845, 1102  # Measured inside the ring, on the pictures of 31 December 2026.
ROW = {
    "notes": QUARTER,
    "songs": HALF,
    "film": HALF,
    "calendar": WIDE,
    "photo": HALF,
    "plan": HALF,
    "calculator": WIDE,
    "balloon": HALF,
    "files": HALF,
    "settings": HALF,
}
GAP = 13
EDGE = 1715  # Where the display goes on: the laptop is 1728 points wide, and both screens show the gap between them.
RIGHT = EDGE + 1920
# Seconds, in steps of the golden ratio: a rest, the way there, a rest, the way back, and a breath.
REST, THERE, STAY, BACK, BREATH = 0.618, 4.236, 1.0, 2.618, 0.382
LEAVES, ARRIVES = REST, REST + THERE
RETURNS = ARRIVES + STAY
HOME = RETURNS + BACK
LENGTH = round(HOME + BREATH, 3)
POP = 0.382
ROOM = 0.22  # A window opens once this much of it has room on the screen.
STEPS = 400
HIDDEN = "opacity: 0; transform: scale(.8); animation-timing-function: cubic-bezier(.2,1.36,.4,1);"
SHOWN = "opacity: 1; transform: none;"
UP = "transform: none; box-shadow: 0 3px 0 var(--line); color: var(--ink);"
DOWN = "transform: translateY(3px); box-shadow: 0 0 0 var(--line); color: var(--accent);"


def soft(part: float) -> float:
    """From 0 to 1 without a jump in speed."""
    part = min(1.0, max(0.0, part))
    return part * part * (3 - 2 * part)


def glide() -> list[float]:
    """The part of the way that is done, at each of the steps."""
    speed = [min(soft(step / STEPS / 0.236), soft((1 - step / STEPS) / 0.382)) for step in range(STEPS + 1)]
    way = list(accumulate(((a + b) / 2 for a, b in pairwise(speed)), initial=0.0))
    return [done / way[-1] for done in way]


def places() -> dict[str, int]:
    """The left edge of each window."""
    starts = accumulate((width + GAP for width in ROW.values()), initial=GAP)
    return dict(zip(ROW, starts, strict=False))


def reached(part: float, begins: float, lasts: float) -> float:
    """The moment at which so much of a way is done."""
    return begins + lasts * next(step for step, done in enumerate(glide()) if done >= part) / STEPS


def at(seconds: float) -> str:
    """A moment as a part of the whole round."""
    return f"{seconds / LENGTH * 100:.2f}%"


def pops(end: int) -> tuple[dict[str, float], dict[str, float]]:
    """When each window opens: on the display on the way there, and on the laptop on the way back."""
    there, back = {}, {}
    for name, left in places().items():
        width = ROW[name]
        if left + width * ROOM > RIGHT:
            there[name] = reached((RIGHT - left - width * ROOM) / end, LEAVES, THERE)
        if left + width + end < 0:
            back[name] = reached(1 + (left + width * (1 - ROOM)) / end, RETURNS, BACK)
    return there, back


def movement(name: str, frames: str, who: str, pace: str = "linear") -> str:
    """One movement and who makes it."""
    return f"  @keyframes {name} {{ {frames} }}\n  .moving {who} {{ animation: {name} {LENGTH}s {pace} infinite; }}"


def in_use(there: dict[str, float]) -> list[str]:
    """The bright ring: on the audio player at rest, and on the newest window on the way."""
    turns = [(name, moment, after) for (name, moment), after in zip(there.items(), [*there.values()][1:] + [RETURNS], strict=True)]
    first = next(iter(there.values()))
    rings = [movement("use-songs", f"0%, {at(RETURNS)} {{ opacity: 1; }} {at(first)} {{ opacity: 0; }}", ".songs::after", "step-end")]
    for name, moment, after in turns:
        frames = f"0%, {at(after)} {{ opacity: 0; }} {at(moment)} {{ opacity: 1; }}"
        rings.append(movement(f"use-{name}", frames, f".{name}::after", "step-end"))
    return rings


def keys() -> list[str]:
    """The keys are held as long as the row is on its way."""
    held = f"{at(LEAVES)}, {at(ARRIVES - 0.618)} {{ {DOWN} }} {at(RETURNS)}, {at(HOME - 0.618)} {{ {DOWN} }}"
    free = f"0%, {at(LEAVES - 0.1)}, {at(ARRIVES - 0.5)}, {at(RETURNS - 0.1)}, {at(HOME - 0.5)}, 100% {{ {UP} }}"
    turn = ARRIVES + REST
    return [
        movement("press", f"{free} {held}", ".press kbd"),
        movement("turn", f"0%, {at(HOME)} {{ opacity: 1; }} {at(turn)} {{ opacity: 0; }}", ".press .there", "step-end"),
        movement("turn-back", f"0%, {at(HOME)} {{ opacity: 0; }} {at(turn)} {{ opacity: 1; }}", ".press .back", "step-end"),
    ]


def sheet() -> str:
    """The whole file."""
    end = RIGHT - GAP - places()["settings"] - ROW["settings"]
    there, back = pops(end)
    pace = "animation-timing-function: linear(" + ", ".join(f"{done:.4f}".rstrip("0").rstrip(".") for done in glide()[::5]) + ");"
    far = f"transform: translateX(calc({end} * var(--u)));"
    way = f"0%, {at(LEAVES)} {{ transform: none; {pace} }} {at(ARRIVES)}, {at(RETURNS)} {{ {far} {pace} }} {at(HOME)}, 100% {{ transform: none; }}"
    moves = [movement("glide", way, ".row")]
    for name, moment in there.items():
        frames = f"0%, {at(moment)} {{ {HIDDEN} }} {at(moment + POP)}, 100% {{ {SHOWN} }}"
        moves.append(movement(f"in-{name}", frames, f".display .{name}"))
    for name, moment in back.items():
        frames = f"0%, {at(RETURNS - 0.02)} {{ {SHOWN} }} {at(RETURNS - 0.01)}, {at(moment)} {{ {HIDDEN} }} {at(moment + POP)}, 100% {{ {SHOWN} }}"
        moves.append(movement(f"back-{name}", frames, f".laptop .{name}"))
    windows = "\n".join(f".win.{name} {{ --x: {left}; --w: {ROW[name]}; }}" for name, left in places().items())
    return "\n".join(
        [
            "/* Written by scripts/make_opening.py of beonux.github.io. Change it there. The same on all our websites. */",
            f".display .pane {{ --at: {EDGE}; }}",
            windows,
            "@media screen and (prefers-reduced-motion: no-preference) {",
            *moves,
            *in_use(there),
            *keys(),
            "}",
            "",
        ]
    )


def main() -> int:
    """Write the file, or compare it."""
    if sys.argv[1:] != ["check"]:
        SHEET.write_text(sheet(), encoding="utf-8")
        return 0
    if SHEET.read_text(encoding="utf-8") == sheet():
        return 0
    print("styles/r-row.css is not what scripts/make_opening.py writes: run the script.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
