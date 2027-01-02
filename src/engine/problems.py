"""An error in the rules: where it is, what is wrong, how to fix it."""

from __future__ import annotations

import difflib
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Loc:
    file: str
    line: int

    def __str__(self) -> str:
        return f"{self.file}:{self.line}"


@dataclass(frozen=True)
class Problem:
    message: str  # what is wrong; how to fix it
    loc: Loc
    item: str = ""
    key: str = ""

    def __str__(self) -> str:
        return " ".join(x for x in (f"{self.loc}:", self.item, self.key, "-", self.message) if x)


class RulesError(Exception):
    def __init__(self, problems: list[Problem]):
        self.problems = problems
        super().__init__("\n".join(str(p) for p in problems))


def suggest(name: str, known: Iterable[str]) -> str:
    """Fix for a wrong name."""
    names = sorted(known)
    near = difflib.get_close_matches(name, names, 1)
    if near:
        return f"did you mean '{near[0]}'?"
    return f"allowed: {', '.join(names)}" if len(names) <= 20 else "check the spelling"
