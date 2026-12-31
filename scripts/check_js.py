#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Hold every JavaScript function, and every JavaScript file, to a size that a person can still follow.

    scripts/check_js.py          every JavaScript file that Git knows
    scripts/check_js.py --all    also print the highest numbers

The limits and the way of counting are those of check_complexity.py, which reads our Python. Cyclomatic
complexity, 10 at most, is counted here too, because ruff reads no JavaScript: one, and one more for each branch,
loop, case, `catch`, `?`, `&&`, `||` and `??`. A function inside another also counts in the outer one, except there.
What stands loose in a file, or in the one function that wraps it, counts
as "the file itself".

This reads the JavaScript that we write, with a semicolon after each statement. What it does not know, such as a
class, is a fault, so that nothing goes unmeasured in silence. Standard library only.
"""

from __future__ import annotations

import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

LIMITS = {"cyclomatic": 10, "cognitive": 15, "difficulty": 30, "lines": 60}
FILE_LINES = 500
LOGICAL = {"&&", "||", "??"}
OPERATORS = LOGICAL | {"+", "-", "*", "/", "%", "**", "!", "~", "&", "|", "^", "<<", ">>", ">>>", "<", ">", "<=", ">="}
OPERATORS |= {"==", "!=", "===", "!==", "+=", "-=", "*=", "/=", "%=", "++", "--"}
OPERATORS |= {"typeof", "in", "instanceof", "delete", "void"}
CLOSES = {"(": ")", "[": "]", "{": "}"}
UNKNOWN = {"class", "with", "yield"}
# A slash after one of these divides. Anywhere else it begins a regular expression.
ENDS_A_VALUE = re.compile(r"[\w$)\]}\"'`]$")
BEFORE_A_VALUE = {"return", "typeof", "case", "in", "of", "delete", "void", "else", "do", "instanceof", "await"}
TOKEN = re.compile(
    r"""(?P<skip>\s+|//[^\n]*|/\*.*?\*/)
      | (?P<text>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')
      | (?P<word>[A-Za-z_$][\w$]*|\d[\w.]*)
      | (?P<mark>>>>=|\.\.\.|===|!==|\*\*=|<<=|>>=|>>>|&&=|\|\|=|\?\?=|=>|==|!=|<=|>=|&&|\|\||\?\?|\?\.(?!\d)|\+\+|--
          |\+=|-=|\*=|/=|%=|&=|\|=|\^=|<<|>>|\*\*|[-+*/%=<>!~&|^?:;,.(){}\[\]])""",
    re.VERBOSE | re.DOTALL,
)
PATTERN = re.compile(r"/(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\[\n])+/\w*")
PLAIN = re.compile(r"(?:\\.|\$(?!\{)|[^`\\$])*", re.DOTALL)


class UnreadError(ValueError):
    """The file holds something that this program does not know."""


@dataclass
class Function:
    """One function, and what has been counted in it so far."""

    name: str
    line: int
    first: int
    depth: int
    cyclomatic: int = 1
    cognitive: int = 0


@dataclass
class Words:
    """The words and marks of one file, each with its line."""

    source: str
    tokens: list[str] = field(default_factory=list)
    lines: list[int] = field(default_factory=list)

    def add(self, token: str, at: int) -> None:
        """Keep one word or mark."""
        self.tokens.append(token)
        self.lines.append(self.source.count("\n", 0, at) + 1)

    def read(self, at: int = 0, inside: bool = False) -> int:
        """Read on from here. Inside a template, stop at the brace that closes its expression."""
        depth = 0
        while at < len(self.source):
            if self.source[at] == "`":
                at = self.template(at)
                continue
            found = self.pattern(at) or TOKEN.match(self.source, at)
            if not found:
                raise UnreadError(f"{self.source.count(chr(10), 0, at) + 1}: cannot read {self.source[at]!r}")
            word = found[0]
            depth += (word == "{") - (word == "}")
            if inside and depth < 0:
                return at
            if found.lastgroup != "skip":
                self.add(word, at)
            at = found.end()
        return at

    def pattern(self, at: int) -> re.Match[str] | None:
        """A regular expression, where a slash cannot divide."""
        if self.source[at] != "/" or self.source[at + 1 : at + 2] in {"/", "*"}:
            return None
        last = self.tokens[-1] if self.tokens else ""
        return None if ENDS_A_VALUE.search(last) and last not in BEFORE_A_VALUE else PATTERN.match(self.source, at)

    def template(self, at: int) -> int:
        """A template counts as one text, and each expression in it as a pair of brackets behind that text."""
        self.add("`", at)
        at = PLAIN.match(self.source, at + 1).end()
        while self.source[at : at + 2] == "${":
            self.add("(", at)
            at = self.read(at + 2, inside=True)
            self.add(")", at)
            at = PLAIN.match(self.source, at + 1).end()
        return at + 1


class Reader:
    """Walks through the statements of one file, and counts in each function that is open."""

    def __init__(self, source: str):
        words = Words(source)
        words.read()
        self.tokens, self.lines = [*words.tokens, ""], [*words.lines, source.count("\n") + 1]
        self.at, self.depth = 0, 0
        self.open: list[Function] = []
        self.file = Function("the file itself", 1, 0, 0)
        self.done: list[tuple[str, dict[str, float]]] = []
        while self.tokens[self.at]:
            self.statement()
        whole = {"cyclomatic": self.file.cyclomatic, "cognitive": self.file.cognitive}
        self.done.append((f"{self.file.line}: {self.file.name}", whole))

    def peek(self) -> str:
        """The next word."""
        return self.tokens[self.at]

    def take(self, *wanted: str) -> str:
        """The next word, which must be one of these."""
        word = self.tokens[self.at]
        if (wanted and word not in wanted) or word in UNKNOWN or not word:
            raise UnreadError(f"{self.lines[self.at]}: cannot read {word or 'the end of the file'!r}")
        self.at += 1
        return word

    def count(self, cyclomatic: int, cognitive: int, deeper: bool = False) -> None:
        """Count a branch. If it opens a level, it costs one more for each level around it."""
        around = self.open or [self.file]
        for function in around:
            function.cognitive += cognitive + (self.depth - function.depth if deeper else 0)
        around[-1].cyclomatic += cyclomatic

    def inner(self) -> None:
        """A statement that stands one level deeper."""
        self.depth += 1
        self.statement()
        self.depth -= 1

    def statement(self) -> None:
        """Read one statement."""
        word = self.peek()
        if word in {"if", "for", "while", "do", "switch", "try", "function"}:
            self.at += 1
            getattr(self, f"read_{word}")()
        elif word == "{":
            self.block()
        else:
            first = self.at
            self.expression({";", "}", ""})
            if self.peek() == ";" or self.at == first:
                self.take(";")

    def block(self) -> None:
        """Statements between braces."""
        self.take("{")
        while self.peek() != "}":
            self.statement()
        self.take("}")

    def group(self) -> None:
        """An expression between brackets."""
        close = CLOSES[self.take(*CLOSES)]
        while self.peek() != close:
            self.expression({close, ";", ","})
            if self.peek() != close:
                self.take(";", ",")
        self.take(close)

    def read_if(self, cost_of_level: bool = True) -> None:
        """An `else if` costs one, and nothing for its level."""
        self.count(1, 1, deeper=cost_of_level)
        self.group()
        self.inner()
        if self.peek() == "else":
            self.at += 1
            if self.peek() == "if":
                self.at += 1
                self.read_if(cost_of_level=False)
            else:
                self.count(0, 1)
                self.inner()

    def read_for(self) -> None:
        """A loop, also one that waits for each of its values."""
        self.count(1, 1, deeper=True)
        if self.peek() == "await":
            self.at += 1
        self.group()
        self.inner()

    read_while = read_for

    def read_do(self) -> None:
        """A loop that asks at its end."""
        self.count(1, 1, deeper=True)
        self.inner()
        self.take("while")
        self.group()

    def read_switch(self) -> None:
        """The whole costs its reader one, and each case is a way through."""
        self.count(0, 1, deeper=True)
        self.group()
        self.take("{")
        self.depth += 1
        while self.peek() != "}":
            if self.peek() in {"case", "default"}:
                self.count(self.take() == "case", 0)
                self.expression({":"})
                self.take(":")
            else:
                self.statement()
        self.depth -= 1
        self.take("}")

    def read_try(self) -> None:
        """Only the part that catches is a branch."""
        self.block()
        if self.peek() == "catch":
            self.at += 1
            self.count(1, 1, deeper=True)
            if self.peek() == "(":
                self.group()
            self.inner()
        if self.peek() == "finally":
            self.at += 1
            self.block()

    def read_function(self) -> None:
        """A function with that word, with or without a name."""
        first = self.at - 1
        name = self.take() if self.peek() != "(" else ""
        after = self.at
        self.group()
        self.body(first, name, after)

    def body(self, first: int, name: str = "", parameters: int = 0) -> None:
        """What a function does, counted in it and in the functions around it."""
        if self.wraps(first):
            self.block()
            return
        name = name or self.name_before(first)
        self.depth += 1
        self.open.append(Function(name, self.lines[first], first, self.depth))
        # A default value for a parameter is a way through as well.
        self.open[-1].cyclomatic += self.tokens[parameters or first : self.at].count("=")
        if self.peek() == "{":
            self.block()
        else:
            self.expression({",", ")", "]", "}", ";", ":"})
        self.depth -= 1
        self.close(self.open.pop())

    def wraps(self, first: int) -> bool:
        """Whether this is the function around the whole file, which is called where it stands."""
        first -= self.tokens[first - 1 : first] == ["async"]
        before = self.tokens[max(0, first - 2) : first]
        called = before[-1:] == ["("] and not (len(before) > 1 and ENDS_A_VALUE.search(before[0]))
        return called and not self.open and self.peek() == "{"

    def name_before(self, first: int) -> str:
        """The name that a function without one is given: `name = …` or `name: …`."""
        while first and self.tokens[first - 1] == "async":
            first -= 1
        return self.tokens[first - 2] if first > 1 and self.tokens[first - 1] in {"=", ":"} else "without a name"

    def close(self, function: Function) -> None:
        """Keep the numbers of a function that has ended."""
        numbers = {
            "cyclomatic": function.cyclomatic,
            "cognitive": function.cognitive,
            "difficulty": round(difficulty(self.tokens[function.first : self.at]), 1),
            "lines": self.lines[self.at - 1] - function.line + 1,
        }
        self.done.append((f"{function.line}: {function.name}", numbers))

    def expression(self, stops: set[str]) -> None:
        """Read until one of these marks, which stays."""
        level, last, start = self.depth, "", self.at
        while self.peek() not in stops:
            word, here = self.peek(), self.at
            if word in LOGICAL:
                self.count(1, word != last)
                last = word
            if word == "?":
                self.count(1, 1, deeper=True)
                self.depth += 1
                last = ""
            if word in CLOSES:
                start = self.brackets(start)
            elif word == "=>":
                self.at += 1
                self.body(start)
            elif word == "function":
                self.at += 1
                self.read_function()
            else:
                start = here
                self.take()
        self.depth = level

    def brackets(self, start: int) -> int:
        """Brackets, or the body of a method. The answer is where a function would begin whose parameters they hold."""
        here = self.at
        if self.peek() == "{" and self.tokens[here - 1] == ")":
            self.body(start, self.tokens[start])
            return self.at
        self.group()
        if self.peek() == "{":
            return here - 1
        return here


def value_before(tokens: list[str], at: int) -> str:
    """What stands on the left of an operator: a name with all that hangs on it."""
    end, depth = at, 0
    while at > 0:
        word = tokens[at - 1]
        if depth == 0 and at < end and tokens[at] not in {".", "?.", "(", "["} and word not in {".", "?."}:
            break
        depth += (word in CLOSES.values()) - (word in CLOSES)
        if depth < 0 or (depth == 0 and not (word in {".", "?.", *CLOSES} or ENDS_A_VALUE.search(word))):
            break
        at -= 1
    return " ".join(tokens[at:end])


def value_after(tokens: list[str], at: int) -> str:
    """What stands on the right of an operator."""
    start, depth = at, 0
    while at < len(tokens):
        word = tokens[at]
        if depth == 0 and at > start and word not in {".", "?.", "(", "["} and tokens[at - 1] not in {".", "?."}:
            break
        depth += (word in CLOSES) - (word in CLOSES.values())
        if depth < 0:
            break
        at += 1
    return " ".join(tokens[start:at])


def difficulty(tokens: list[str]) -> float:
    """How hard the expressions are to keep in mind: half the kinds of operators, times how often each value returns."""
    kinds, values = set(), []
    for at, word in enumerate(tokens):
        if word in OPERATORS:
            kinds.add(word)
            values += filter(None, [value_before(tokens, at), value_after(tokens, at + 1)])
    return len(kinds) / 2 * len(values) / len(set(values)) if values else 0.0


def report(name: str, text: str) -> tuple[list[tuple[str, dict[str, float]]], list[str]]:
    """The functions of one file, and what is over a limit in it."""
    length = text.count("\n")
    faults = [f"{name}: {length} lines, {FILE_LINES} at most"] if length > FILE_LINES else []
    try:
        found = Reader(text).done
    except UnreadError as unread:
        return [], [*faults, f"{name}:{unread}"]
    for place, numbers in found:
        faults += [f"{name}:{place}: {key} {n}, {LIMITS[key]} at most" for key, n in numbers.items() if n > LIMITS[key]]
    return found, faults


def main(*words: str) -> int:
    """Measure every file, and name what is over a limit."""
    asked = ["git", "ls-files", "-z", "--", "*.js", "*.mjs"]
    names = subprocess.run(asked, capture_output=True, text=True, check=True).stdout.split("\0")
    faults, highest, count = [], dict.fromkeys(LIMITS, (0, "")), 0
    for name in filter(None, names):
        found, wrong = report(name, Path(name).read_text(encoding="utf-8"))
        faults += wrong
        count += len(found)
        for place, numbers in found:
            for key, number in numbers.items():
                highest[key] = max(highest[key], (number, f"{name}:{place}"))
    if "--all" in words:
        print("\n".join(f"highest {key}: {number} in {place}" for key, (number, place) in highest.items()))
    print("\n".join([*faults, f"JavaScript: {count} functions, {len(faults)} faults"]))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
