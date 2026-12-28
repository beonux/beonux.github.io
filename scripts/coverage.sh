#!/usr/bin/env bash
# Fail when a statement in scripts/*.py is run by no test. Standard library only.
# Imports, docstrings and the `if __name__ == "__main__"` guard are not counted.
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
PY_CMD=(python3)

"${PY_CMD[@]}" - <<'PY'
import ast
import sys
import threading
import trace
import unittest
from pathlib import Path

def executable_lines(path: Path) -> set[int]:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    lines: set[int] = set()
    doc_lines: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.body and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant) and isinstance(node.body[0].value.value, str):
                for ln in range(node.body[0].lineno, (node.body[0].end_lineno or node.body[0].lineno) + 1):
                    doc_lines.add(ln)
    # Exclude __main__ guard line from unit-test import tracing
    main_guard_lines: set[int] = set()
    for node in tree.body:
        if isinstance(node, ast.If):
            seg = ast.get_source_segment(src, node.test) or ""
            if "__main__" in seg:
                for ln in range(node.lineno, (node.end_lineno or node.lineno) + 1):
                    main_guard_lines.add(ln)
    for node in ast.walk(tree):
        if isinstance(node, ast.stmt) and not isinstance(node, (ast.Import, ast.ImportFrom)):
            ln = getattr(node, "lineno", None)
            if ln and ln not in doc_lines and ln not in main_guard_lines:
                lines.add(ln)
    return lines

tracer = trace.Trace(count=1, trace=0)
def _run_traced():
    loader = unittest.TestLoader()
    suite = loader.discover("tests")
    return unittest.TextTestRunner(verbosity=1).run(suite)
threading.settrace(tracer.globaltrace)  # some scripts work in threads
result = tracer.runfunc(_run_traced)
if not result.wasSuccessful():
    sys.exit(1)

counts = tracer.results().counts
mods = sorted(str(p) for p in Path("scripts").glob("*.py"))
if not mods:
    sys.exit("[coverage] FAIL: no scripts found")
all_ok = True
for mod in mods:
    p = Path(mod)
    resolved = p.resolve()
    hit_lines = {ln for (fn, ln), c in counts.items() if Path(fn).resolve() == resolved and c > 0}
    req_lines = executable_lines(p)
    covered = req_lines & hit_lines
    pct = 100.0 if not req_lines else (100.0 * len(covered) / len(req_lines))
    missed = sorted(req_lines - hit_lines)
    print(f"[coverage] {mod}: {len(covered)}/{len(req_lines)} lines ({pct:.2f}%)")
    if missed:
        print(f"[coverage] FAIL {mod} missed lines: {missed}", file=sys.stderr)
        all_ok = False
if not all_ok:
    sys.exit(1)
print(f"[coverage] PASS: tests run every counted line of the {len(mods)} modules in scripts/. Browser JavaScript and shell are not measured.")
PY
