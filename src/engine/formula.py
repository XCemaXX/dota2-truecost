"""Short formulas: names, the numbers 0 1 2 100, + - * /, a minus before a name, sqrt(x)."""

from __future__ import annotations

import ast
import math
from functools import lru_cache
from typing import Callable, Mapping

_BINARY = (ast.Add, ast.Sub, ast.Mult, ast.Div)
_NUMBERS = (0, 1, 2, 100)


class FormulaError(ValueError):
    pass


class UnknownUnit(Exception):
    """The unit of this key is not known, so the formula cannot be checked."""


@lru_cache(maxsize=None)
def parse(text: str) -> ast.expr:
    try:
        node = ast.parse(text.strip(), mode="eval").body
    except SyntaxError as e:
        raise FormulaError(f"cannot read the formula '{text}'") from e
    _validate(node, text)
    return node


def _validate(node: ast.expr, text: str) -> None:
    if isinstance(node, ast.BinOp) and isinstance(node.op, _BINARY):
        if not any(isinstance(n, ast.Name) for n in ast.walk(node)):
            raise FormulaError(
                f"a sum of plain numbers in '{text}' is a guess without a name; make it an assumption"
            )
        _validate(node.left, text)
        halved = isinstance(node.op, ast.Div) and _is_number(node.right, 2)
        if not (halved and _is_sum_of_two(node.left)):
            _validate(node.right, text)
    elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        if not isinstance(node.operand, ast.Name):
            raise FormulaError(f"a minus stands only before a name: '{text}'")
        _validate(node.operand, text)
    elif isinstance(node, ast.Call):
        if not _is_sqrt(node.func) or len(node.args) != 1 or node.keywords:
            raise FormulaError(f"only sqrt(x) can be called: '{text}'")
        _validate(node.args[0], text)
    elif isinstance(node, ast.Constant):
        if _is_number(node, 2):
            raise FormulaError(
                f"2 can only divide a sum, (a + b) / 2: '{text}'; make another number an assumption"
            )
        if not any(_is_number(node, n) for n in _NUMBERS):
            raise FormulaError(
                f"{node.value!r} in '{text}' is a guess without a name; make it an assumption"
            )
    elif not isinstance(node, ast.Name) or _is_sqrt(node):
        raise FormulaError(f"'{text}' has more than names, + - * / and sqrt(x)")


def _is_number(node: ast.expr, value: int) -> bool:
    return (
        isinstance(node, ast.Constant) and type(node.value) in (int, float) and node.value == value
    )


def _is_sum_of_two(node: ast.expr) -> bool:
    """a + b with two different parts, so `/ 2` is a mean and not a hidden half. 100 is a full percent."""
    if not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Add):
        return False
    parts = (node.left, node.right)
    plain = not any(isinstance(p, ast.BinOp) and isinstance(p.op, ast.Add) for p in parts)
    named = all(
        _is_number(p, 100) or any(isinstance(n, ast.Name) for n in ast.walk(p)) for p in parts
    )
    return plain and named and ast.dump(parts[0]) != ast.dump(parts[1])


def _is_sqrt(node: ast.expr) -> bool:
    return isinstance(node, ast.Name) and node.id == "sqrt"


def names(text: str) -> list[str]:
    found = [n.id for n in ast.walk(parse(text)) if isinstance(n, ast.Name) and not _is_sqrt(n)]
    return list(dict.fromkeys(found))


def multiplied(text: str, name: str, by: str) -> bool:
    """`by` multiplies a part of the formula with `name`: `a * by`, not `a + by`."""

    def reads(node: ast.expr, wanted: str) -> bool:
        return any(isinstance(n, ast.Name) and n.id == wanted for n in ast.walk(node))

    return any(
        isinstance(n, ast.BinOp)
        and isinstance(n.op, ast.Mult)
        and any(reads(a, name) and reads(b, by) for a, b in ((n.left, n.right), (n.right, n.left)))
        for n in ast.walk(parse(text))
    )


def evaluate(text: str, values: Mapping[str, float]) -> float:
    def go(node: ast.expr) -> float:
        if isinstance(node, ast.Name):
            if node.id not in values:
                raise FormulaError(f"no value for '{node.id}' in '{text}'")
            return values[node.id]
        if isinstance(node, ast.UnaryOp):
            return -go(node.operand)
        if isinstance(node, ast.Call):
            x = go(node.args[0])
            if x < 0:
                raise FormulaError(f"square root of the negative number {x:g} in '{text}'")
            return math.sqrt(x)
        if isinstance(node, ast.BinOp):
            a, b = go(node.left), go(node.right)
            if isinstance(node.op, ast.Add):
                return a + b
            if isinstance(node.op, ast.Sub):
                return a - b
            if isinstance(node.op, ast.Mult):
                return a * b
            if b == 0:
                raise FormulaError(f"division by zero in '{text}'")
            return a / b
        assert isinstance(node, ast.Constant) and isinstance(node.value, (int, float))
        return float(node.value)

    return go(parse(text))


def percent_degree(text: str, unit_of: Callable[[str], str | None]) -> float | None:
    """Power of percent in the result: 1 for a percent, 0 for a flat number or seconds.

    None: the formula has no key, so it fits any unit. `unit_of` returns flat, pct or any.
    """

    def go(node: ast.expr) -> float | None:
        if isinstance(node, ast.Constant):
            return None
        if isinstance(node, ast.Name):
            unit = unit_of(node.id)
            if unit is None:
                raise UnknownUnit(node.id)
            return {"pct": 1.0, "flat": 0.0, "any": None}[unit]
        if isinstance(node, ast.UnaryOp):
            return go(node.operand)
        if isinstance(node, ast.Call):
            inside = go(node.args[0])
            return None if inside is None else inside / 2
        assert isinstance(node, ast.BinOp)
        a = go(node.left)
        if isinstance(node.op, ast.Div) and _is_number(node.right, 100):
            if a is None and any(isinstance(n, ast.Name) for n in ast.walk(node.left)):
                return 0.0
            if a is None or a < 1:
                raise FormulaError(f"'{text}' divides by 100, but there is no percent before it")
            return a - 1
        b = go(node.right)
        if isinstance(node.op, (ast.Add, ast.Sub)):
            if a is not None and b is not None and a != b:
                raise FormulaError(f"'{text}' adds a percent and a flat number")
            return b if a is None else a
        if a is None and b is None:
            return None
        return (a or 0) + (b or 0) * (1 if isinstance(node.op, ast.Mult) else -1)

    return go(parse(text))
