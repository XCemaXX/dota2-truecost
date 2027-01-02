"""assumptions/prices.yaml -> price rules."""

from __future__ import annotations

import math
import re
from pathlib import Path

from engine.formula import FormulaError, names
from engine.price_rules import COST_OF, PCT, PriceRule, PriceTable
from engine.problems import Problem
from loader.block import Block, Report, Shape
from loader.strict_yaml import load_yaml

UNITS = ("flat", "pct", "s")
KINDS = ("shop", "rest", "link", "judgement")
CONCEPT = Shape("a concept", ("name", "group"), ("one_time", "per_second", *UNITS))
PRICE = Shape("a price", ("why",), KINDS)
JUDGEMENT = Shape("a judgement", ("low", "mid", "high"))
_COST = re.compile(r"cost\((\w+)\)")


def load_prices(root: Path, problems: list[Problem]) -> PriceTable:
    raw = load_yaml(root / "assumptions" / "prices.yaml", root, problems)
    rules: dict[tuple[str, str], PriceRule] = {}
    titles: dict[str, tuple[str, str]] = {}
    marks: dict[str, set[str]] = {"one_time": set(), "per_second": set()}
    for concept, body in raw.items():
        report = Report("", problems)
        block = Block(body, CONCEPT, report, raw.key_loc[concept])
        titles[concept] = (block.text("name"), block.text("group"))
        for mark, marked in marks.items():
            if block.one_of(mark, ("true",)):
                marked.add(concept)
        if concept.endswith(PCT):
            block.error(f"a concept cannot end with '{PCT}'; rename it")
        units = [u for u in UNITS if u in block]
        if not units:
            block.error(f"no price; add {', '.join(UNITS)}")
        for unit in units:
            rule = _price(Block(block.raw[unit], PRICE, report, block.at(unit)))
            if rule:
                rules[concept, unit] = rule
    return PriceTable(rules, titles, *(frozenset(marked) for marked in marks.values()))


def _price(block: Block) -> PriceRule | None:
    kinds = [k for k in KINDS if k in block]
    if len(kinds) != 1:
        block.error(f"write one of {', '.join(KINDS)}")
        return None
    kind = kinds[0]
    if kind != "judgement":
        source = block.text(kind)
        if kind == "link":
            source = _COST.sub(rf"{COST_OF}\1", source)
            try:
                names(source)
            except FormulaError as e:
                block.error(str(e), kind)
                return None
        return PriceRule(kind, source, block.text("why"), block.loc)
    guess = Block(block.raw[kind], JUDGEMENT, block.report, block.at(kind))
    try:
        low, mid, high = (float(guess.text(x) or 0) for x in ("low", "mid", "high"))
    except ValueError:
        guess.error("low, mid and high are numbers")
        return None
    if not 0 < low <= mid <= high < math.inf:
        guess.error("low, mid and high must grow, and be more than zero")
    return PriceRule(kind, guess.text("mid"), block.text("why"), block.loc)
