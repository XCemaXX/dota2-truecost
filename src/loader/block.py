"""Reads the fields of one YAML map. A wrong field is reported, reading goes on."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Iterable

from engine import formula
from engine.problems import Loc, Problem, suggest
from engine.records import Amount, Pair
from loader.strict_yaml import YList, YMap


@dataclass(frozen=True)
class Shape:
    what: str
    required: tuple[str, ...]
    optional: tuple[str, ...] = ()


PAIR = Shape("a melee / ranged pair", ("melee", "ranged"))


@dataclass
class Report:
    """Collects the problems of one item."""

    item: str
    problems: list[Problem]

    def add(self, message: str, loc: Loc, key: str = "") -> None:
        self.problems.append(Problem(message, loc, self.item, key))


class Block:
    def __init__(self, raw: Any, shape: Shape, report: Report, loc: Loc):
        self.report = report
        self.loc: Loc = getattr(raw, "loc", loc)
        self.raw = raw if isinstance(raw, YMap) else YMap()
        fields = (*shape.required, *shape.optional)
        if not isinstance(raw, YMap):
            self.error(f"{shape.what} must be a map with the fields {', '.join(fields)}")
            return
        for name in raw:
            if name not in fields:
                self.error(f"{shape.what} has no such field; {suggest(name, fields)}", name)
        for name in shape.required:
            if name not in raw:
                self.error(f"{shape.what} needs the field '{name}'; add it", name)

    def __contains__(self, name: str) -> bool:
        return name in self.raw

    def at(self, name: str) -> Loc:
        return self.raw.key_loc[name] if name in self.raw else self.loc

    def error(self, message: str, name: str = "") -> None:
        self.report.add(message, self.at(name), name)

    def text(self, name: str) -> str:
        """Empty when the field is absent."""
        value = self.raw.get(name, "")
        if name in self.raw and (not isinstance(value, str) or not value.strip()):
            self.error(f"'{name}' must be a text; write it, or delete the field", name)
            return ""
        return str(value)

    def one_of(self, name: str, allowed: Iterable[str]) -> str:
        value = self.text(name)
        if value and value not in allowed:
            self.error(f"'{name}: {value}' is unknown; {suggest(value, allowed)}", name)
        return value

    def names(self, name: str) -> tuple[str, ...]:
        value = self.raw.get(name, [])
        good = isinstance(value, YList) and value and all(isinstance(x, str) for x in value)
        if name in self.raw and not good:
            self.error(f"'{name}' must be a list of names, {name}: [a, b]", name)
            return ()
        return tuple(value)

    def rows(self, name: str) -> list[Any]:
        value = self.raw.get(name, [])
        if name in self.raw and not (isinstance(value, YList) and value):
            self.error(f"'{name}' must be a list of records; write them, or delete it", name)
            return []
        return list(value)

    def map(self, name: str) -> YMap:
        value = self.raw.get(name)
        if isinstance(value, YMap) and value:
            return value
        if name in self.raw:
            self.error(f"'{name}' must be a map 'name: ...'; write it, or delete it", name)
        return YMap()

    def formula(self, name: str, one: bool = False) -> str:
        """Empty when the field is absent. A broken formula becomes `1`, so reading goes on.

        one: the formula may be the plain number 1.
        """
        if name not in self.raw:
            return ""
        text = self.text(name)
        try:
            if not text or formula.names(text):
                return text or "1"
            if one and text == "1":
                return text
            self.error(f"'{text}' reads nothing; write an item key or an assumption", name)
        except formula.FormulaError as e:
            self.error(str(e), name)
        return "1"

    def amount(self, name: str) -> Amount:
        """A formula, or a pair of formulas."""
        value = self.raw.get(name)
        one = name == "amount"
        if not isinstance(value, YMap):
            return self.formula(name, one)
        pair = Block(value, PAIR, self.report, self.at(name))
        melee, ranged = (
            None if pair.raw.get(s) is None else pair.formula(s, one) for s in ("melee", "ranged")
        )
        if melee is None and ranged is None:
            self.error("both sides of the pair are empty; delete the record", name)
        return Pair(melee, ranged)


def read_rows[T](
    block: Block, name: str, shape: Shape, make: Callable[[Block], T | None]
) -> list[T]:
    """One record per row. A row with an error gives no record."""
    out = []
    for raw in block.rows(name):
        before = len(block.report.problems)
        record = make(Block(raw, shape, block.report, block.at(name)))
        if record is not None and len(block.report.problems) == before:
            out.append(record)
    return out
