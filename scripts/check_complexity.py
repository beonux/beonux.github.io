#!/usr/bin/env python3
"""Hold every Python function, and every Python file, to a size that a person can still follow.

    scripts/check_complexity.py          every Python file that Git knows
    scripts/check_complexity.py --all    also print the highest numbers

- Cognitive complexity, 15 at most: each branch counts one, and one more for each level that it stands in. So do an
  `else`, a row of `and` or `or`, and a call of the function to itself. This follows the paper of SonarSource. A
  comprehension is not in the paper, and is not counted.
- Halstead difficulty, 30 at most: half the kinds of operators, times how often each operand comes back on average.
- 60 lines for a function, and 500 for a file.

ruff holds the fourth limit, a cyclomatic complexity of 10. Standard library only.
"""

from __future__ import annotations

import ast
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path

LIMITS = {"cognitive": 15, "difficulty": 30, "lines": 60}
FILE_LINES = 500
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
DEEPER = (ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.Match, ast.If, ast.IfExp)


def branch(node: ast.AST, depth: int, name: str) -> int:
    """What a statement costs that opens a new level."""
    score = 1 + depth
    follows = getattr(node, "orelse", [])
    for field, value in ast.iter_fields(node):
        if field != "orelse":
            level = depth if field in {"test", "iter", "target", "subject"} else depth + 1
            score += sum(cognitive(child, level, name) for child in (value if isinstance(value, list) else [value]))
    if isinstance(node, ast.IfExp):
        return score + cognitive(node.orelse, depth + 1, name)
    if isinstance(node, ast.If) and len(follows) == 1 and isinstance(follows[0], ast.If):
        # An elif costs one and stays on its level: take off what its level would add.
        return score + branch(follows[0], depth, name) - depth
    return score + bool(follows) + sum(cognitive(child, depth + 1, name) for child in follows)


def cognitive(node: object, depth: int, name: str) -> int:
    """What a piece of code costs its reader, `depth` levels down in the function `name`."""
    if not isinstance(node, ast.AST):
        return 0
    if isinstance(node, DEEPER):
        return branch(node, depth, name)
    own = isinstance(node, ast.BoolOp)
    own += isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == name
    inside = depth + isinstance(node, (*FUNCTIONS, ast.Lambda))
    return own + sum(cognitive(child, inside, name) for child in ast.iter_child_nodes(node))


def pieces(node: ast.AST) -> tuple[list[ast.AST], list[ast.AST]]:
    """The operators of one expression, and what they work on."""
    match node:
        case ast.BinOp(left=left, op=op, right=right) | ast.AugAssign(target=left, op=op, value=right):
            return [op], [left, right]
        case ast.UnaryOp(op=op, operand=operand):
            return [op], [operand]
        case ast.BoolOp(op=op, values=values):
            return [op], values
        case ast.Compare(left=left, ops=ops, comparators=others):
            return ops, [left, *others]
    return [], []


def difficulty(function: ast.AST) -> float:
    """How hard the expressions are to keep in mind."""
    kinds, operands = set(), []
    for node in ast.walk(function):
        operators, values = pieces(node)
        kinds.update(type(operator) for operator in operators)
        operands += [ast.unparse(value) for value in values]
    return len(kinds) / 2 * len(operands) / len(set(operands)) if operands else 0.0


def functions(tree: ast.AST) -> Iterator[tuple[str, dict[str, float]]]:
    """Each function with its three numbers."""
    for node in ast.walk(tree):
        if isinstance(node, FUNCTIONS):
            read = sum(cognitive(child, 0, node.name) for child in node.body)
            yield (
                f"{node.lineno}: {node.name}",
                {
                    "cognitive": read,
                    "difficulty": round(difficulty(node), 1),
                    "lines": node.end_lineno - node.lineno + 1,
                },
            )


def main(*words: str) -> int:
    """Measure every file, and name what is over a limit."""
    said = subprocess.run(["git", "ls-files", "-z", "--", "*.py"], capture_output=True, text=True, check=True).stdout
    faults, highest, count = [], dict.fromkeys(LIMITS, (0, "")), 0
    for name in filter(None, said.split("\0")):
        text = Path(name).read_text(encoding="utf-8")
        if (length := text.count("\n")) > FILE_LINES:
            faults.append(f"{name}: {length} lines, {FILE_LINES} at most")
        for place, numbers in functions(ast.parse(text)):
            count += 1
            for key, number in numbers.items():
                highest[key] = max(highest[key], (number, f"{name}:{place}"))
                if number > LIMITS[key]:
                    faults.append(f"{name}:{place}: {key} {number}, {LIMITS[key]} at most")
    if "--all" in words:
        print("\n".join(f"highest {key}: {number} in {place}" for key, (number, place) in highest.items()))
    print("\n".join([*faults, f"complexity: {count} functions, {len(faults)} faults"]))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
