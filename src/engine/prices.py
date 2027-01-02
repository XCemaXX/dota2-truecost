"""What the evaluation asks from the prices."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Callable, Mapping

from engine.records import MELEE_SHARE, TYPE_SHARES, Rules
from facts.heroes import Hero
from facts.window import Window


@dataclass(frozen=True)
class PriceContext:
    patch: str
    # Assumptions, and numbers of one hero or of the mean hero. Only here does a price see a hero.
    values: Mapping[str, float]
    # A stat of one hero can be zero: Ogre Magi has no mana regeneration to amplify.
    zero_is_fine: bool = False


@dataclass(frozen=True)
class Price:
    gold: float  # one unit of the concept, for one hero
    kind: str  # shop / rest / link / judgement
    anchors: tuple[str, ...] = ()  # items that set the price
    uses: tuple[str, ...] = ()  # names of other prices and assumptions
    text: str = ""


@dataclass(frozen=True)
class Buyer:
    """Who gets an effect. By default the mean of all heroes, without the item, at a usual level."""

    hero: Hero | None = None
    level: int | None = None
    stats: Mapping[str, float] = field(default_factory=dict)  # what the item adds to `hero_stats`


def price_context(
    rules: Rules,
    window: Window,
    patch: str,
    buyer: Buyer = Buyer(),
    changed: Mapping[str, float] = MappingProxyType({}),
) -> PriceContext:
    """`changed`: other values of shared assumptions, for a whisker of a candle."""
    heroes = window.heroes
    level = heroes.level() if buyer.level is None else buyer.level
    melee = changed.get(MELEE_SHARE, heroes.melee_share)
    own, enemy = heroes.stats(level, buyer.hero), heroes.stats(level)
    return PriceContext(
        patch,
        {
            **{name: a.mid for name, a in rules.assumptions.items()},
            **changed,
            **dict(zip(TYPE_SHARES, (melee, 1 - melee))),
            **heroes.per_point(patch, buyer.hero),
            **{
                name: enemy[n.stat] if n.of_enemy else own[n.stat] + buyer.stats.get(n.stat, 0)
                for name, n in rules.hero_numbers.items()
            },
        },
        zero_is_fine=buyer.hero is not None,
    )


PriceFn = Callable[[str, str, PriceContext], Price]  # (concept, unit, context)


@dataclass(frozen=True)
class Concepts:
    """What has a price."""

    units: Mapping[str, tuple[str, ...]]  # concept -> units with a price
    one_time: frozenset[str] = frozenset()  # never `always` in a rule
    per_second: frozenset[str] = frozenset()  # never `once` in a rule
