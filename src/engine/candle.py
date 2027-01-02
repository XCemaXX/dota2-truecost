"""Five values of an item: the body is the spread of the heroes, the whiskers are our assumptions."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Mapping

from engine.evaluate import ItemResult
from engine.problems import Loc
from engine.records import MELEE_SHARE, Assumption

NOTHING = 1e-9  # gold

# Assumptions with another value -> the item. No change: the middle.
Evaluate = Callable[[Mapping[str, float]], ItemResult]


@dataclass(frozen=True)
class Cause:
    """How far one assumption moves the middle, in gold."""

    assumption: Assumption
    down: float
    up: float


@dataclass(frozen=True)
class Candle:
    """Gold. `middle` is the mean of all heroes. The whiskers start at the edges of the body."""

    whisker_low: float
    body_low: float
    middle: float
    body_high: float
    whisker_high: float
    causes: tuple[Cause, ...]  # the largest first

    @property
    def values(self) -> tuple[float, ...]:
        return self.whisker_low, self.body_low, self.middle, self.body_high, self.whisker_high


def candle(evaluate: Evaluate, assumptions: Mapping[str, Assumption]) -> Candle:
    """`assumptions`: shared ones and those of the item."""
    result = evaluate({})
    causes = []
    for name in used_names(result):
        assumption = assumptions.get(name)
        if assumption is None or assumption.low == assumption.high:
            continue
        # One at a time, so a cause does not hide another one.
        shifts = [
            evaluate({name: value}).total - result.total
            for value in (assumption.low, assumption.high)
        ]
        down, up = max(0.0, -min(shifts)), max(0.0, *shifts)
        if max(down, up) > NOTHING:
            causes.append(Cause(assumption, down, up))
    low, high = body(result)
    return Candle(
        low - math.hypot(*(c.down for c in causes)),
        low,
        result.total,
        high,
        high + math.hypot(*(c.up for c in causes)),
        tuple(sorted(causes, key=lambda c: max(c.down, c.up), reverse=True)),
    )


def target_type(melee_share: float) -> Assumption:
    """Who is hit: the body shows the types of the owner, so the type of the target is a whisker."""
    return Assumption(
        name=MELEE_SHARE,
        low=0,
        mid=melee_share,
        high=1,
        kind="fact",
        why="Share of melee heroes among the targets, all heroes of the game.",
        loc=Loc("data/heroes", 0),
        title="Melee targets",
        range="Low: every target is ranged. High: every target is melee.",
    )


def body(result: ItemResult) -> tuple[float, float]:
    """p10 and p90 of the heroes. Each edge is the value of a real hero."""
    totals = sorted(o.total for o in result.owners for _ in range(o.count))
    if totals[-1] - totals[0] < NOTHING:
        return result.total, result.total
    last = len(totals) - 1
    return totals[int(last * 0.1)], totals[int(last * 0.9)]


def used_names(result: ItemResult) -> list[str]:
    """Names that the effects and their prices read: assumptions, concepts and keys."""
    names = [
        name
        for priced in result.effects
        for name in (
            *priced.effect.assumption_names,
            *priced.effect.formula_names,
            *priced.price.uses,
        )
    ]
    return list(dict.fromkeys(names))
