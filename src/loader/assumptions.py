"""Assumptions: the shared file, and the own ones of an item."""

from __future__ import annotations

from typing import Any

from engine.problems import Loc
from engine.records import Assumption, HeroNumber
from facts.heroes import STAT_NAMES
from loader.block import Block, Report, Shape

KINDS = ("fact", "measured", "judgement")
SHARED = Shape("an assumption", ("mid", "kind", "why", "name"), ("low", "high", "range"))
OWN = Shape("an assumption", ("mid", "kind", "why"), ("low", "high", "range", "name"))

HERO_NUMBER = Shape("a hero number", ("stat", "name", "why"), ("of",))


def read_assumption(name: str, raw: Any, shape: Shape, report: Report, loc: Loc) -> Assumption:
    before = len(report.problems)
    block = Block(raw, shape, report, loc)
    kind = block.one_of("kind", KINDS)
    mid = _number(block, "mid")
    missing = [side for side in ("low", "high") if side not in block]
    if len(missing) == 1 or (missing and kind in ("measured", "judgement")):
        report.add(f"add {' and '.join(missing)}: only a fact can be one number", loc, name)
    low = _number(block, "low") if "low" in block else mid
    high = _number(block, "high") if "high" in block else mid
    if len(report.problems) == before and not low <= mid <= high:
        report.add(f"low, mid and high must grow, got {low:g}, {mid:g}, {high:g}", loc, name)
    if low < 0:
        report.add("an assumption is not negative; the sign is 'benefit' or 'cost'", loc, name)
    return Assumption(
        name, low, mid, high, kind, block.text("why"), loc, block.text("name"), block.text("range")
    )


def read_hero_number(name: str, raw: Any, report: Report, loc: Loc) -> HeroNumber:
    block = Block(raw, HERO_NUMBER, report, loc)
    of_enemy = block.one_of("of", ("enemy",)) != ""
    stat = block.one_of("stat", STAT_NAMES)
    return HeroNumber(name, stat, of_enemy, block.text("why"), loc, block.text("name"))


def _number(block: Block, name: str) -> float:
    text = block.text(name)
    try:
        return float(text or 0)
    except ValueError:
        block.error(f"'{name}: {text}' is not a number", name)
        return 0.0
