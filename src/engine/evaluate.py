"""Rule + data + prices -> gold."""

from __future__ import annotations

from dataclasses import dataclass, replace
from types import MappingProxyType
from typing import Any, Mapping, Sequence

from engine import formula
from engine.prices import Buyer, Price, PriceContext, PriceFn, price_context
from engine.records import Amount, Effect, ItemRule, Rules, side
from facts.heroes import ATTRIBUTES, Hero, from_attributes, is_melee
from facts.valve import Item
from facts.window import Window
from mechanics.time import time_factor

# Concept -> stat of `hero_stats`
STATS = {
    "health": "health",
    "health_regen": "health_regen",
    "mana": "mana",
    "mana_regen": "mana_regen",
    "attack_damage": "damage",
    "attack_speed": "attack_speed",
}
GAINS = {
    **{concept: (stat,) for concept, stat in STATS.items()},
    **{"strength": ("str",), "agility": ("agi",), "intellect": ("int",), "all_stats": ATTRIBUTES},
}


@dataclass(frozen=True)
class Quantity:
    """How much of the concept one hero gets on average."""

    amount: float
    time: float
    times: float  # product of the assumptions in `times`
    text: str

    @property
    def value(self) -> float:
        return self.amount * self.time * self.times


@dataclass(frozen=True)
class PricedEffect:
    effect: Effect
    price: Price
    melee: Quantity  # of the mean hero
    ranged: Quantity
    amount: float  # mean by the share of melee heroes
    melee_gold: float  # quantity x price, signed as the other gold fields
    ranged_gold: float
    gold: float  # mean of all heroes


@dataclass(frozen=True)
class ItemResult:
    rule: ItemRule
    patch: str
    cost: int
    effects: tuple[PricedEffect, ...]
    drop_risk: float  # minus the cost when the item drops on death
    melee_total: float  # mean of the melee heroes
    ranged_total: float
    total: float  # mean of all heroes
    owners: tuple["OwnerResult", ...]


@dataclass(frozen=True)
class OwnerResult:
    """The item on one hero, or on `count` equal heroes."""

    hero: Hero
    count: int
    prices: tuple[Price, ...]  # one for each effect of the rule, as `gold`
    gold: tuple[float, ...]
    total: float


def item_values(shared: Mapping[str, float], rule: ItemRule, item: Item) -> dict[str, float]:
    """Every name that a formula of the item can read. `shared`: values of a price context."""
    return {
        **shared,
        **{name: a.mid for name, a in rule.assumptions.items()},
        **{name: key.value for name, key in item.keys.items() if key.value is not None},
    }


def quantity(effect: Effect, melee: bool, values: Mapping[str, float]) -> Quantity:
    def read(amount: Amount) -> float:
        text = side(amount, melee)
        return 0.0 if text is None else formula.evaluate(text, values)

    amount = read(effect.amount)
    time, time_text = time_factor(effect.when, read)
    text = f"{amount:g}{time_text}"
    times = 1.0
    for name in effect.times:
        times *= values[name]
        text += f" x {values[name]:g} {name}"
    return Quantity(amount, time, times, text)


def item_stats(
    rule: ItemRule,
    values: Mapping[str, float],
    per_point: Mapping[str, float],
    melee_share: float,
) -> dict[str, float]:
    """What the permanent stats of the item add to the stats of its owner, as in `hero_stats`."""
    total = dict.fromkeys((*STATS.values(), *ATTRIBUTES), 0.0)
    for effect in rule.effects:
        if effect.ability or effect.unit != "flat" or effect.to != "self":
            continue
        amount = _between(*_sides(effect, values), melee_share)
        for stat in GAINS.get(effect.concept, ()):
            total[stat] += amount if effect.sign == "benefit" else -amount
    gained = from_attributes(total, per_point)
    return {name: total.get(name, 0) + gained.get(name, 0) for name in {**total, **gained}}


def _sides(effect: Effect, values: Mapping[str, float]) -> tuple[float, float]:
    return quantity(effect, True, values).value, quantity(effect, False, values).value


def _between(melee: float, ranged: float, melee_share: float) -> float:
    return melee * melee_share + ranged * (1 - melee_share)


@dataclass(frozen=True)
class Sale:
    """An item of a patch in the prices of a patch. Everything about it that no hero changes."""

    rules: Rules
    window: Window
    patch: str
    item_id: str
    price: PriceFn
    price_patch: str
    changed: Mapping[str, float]  # another value of an assumption, own or shared

    @property
    def rule(self) -> ItemRule:
        return self.rules.items[self.patch][self.item_id]

    @property
    def item(self) -> Item:
        return self.window.data(self.patch).items[self.item_id]

    def _values(self, context: PriceContext) -> dict[str, float]:
        # An own assumption of an item does not move prices.
        return {**item_values(context.values, self.rule, self.item), **self.changed}

    def owner(self, hero: Hero | None) -> tuple[PriceContext, dict[str, float]]:
        """Prices for the owner with the stats of the item, and the names that formulas read."""
        heroes, level = self.window.heroes, self.window.heroes.level(self.item_id)
        share = heroes.melee_share if hero is None else float(is_melee(hero))
        per_point = heroes.per_point(self.window.current.patch, hero)
        bare = self._values(self._context(Buyer(hero, level)))
        context = self._context(Buyer(hero, level, item_stats(self.rule, bare, per_point, share)))
        return context, self._values(context)

    def other(self) -> PriceContext:
        """An effect on another hero has the price for the mean hero, who does not wear the item."""
        return self._context(Buyer(level=self.window.heroes.level(self.item_id)))

    def _context(self, buyer: Buyer) -> PriceContext:
        own = self.rule.assumptions
        shared = {name: value for name, value in self.changed.items() if name not in own}
        return price_context(self.rules, self.window, self.price_patch, buyer, shared)

    def on(self, hero: Hero, count: int = 1) -> OwnerResult:
        owner, values = self.owner(hero)
        other = self.other()
        prices, golds = [], []
        for effect in self.rule.effects:
            price = self.price(effect.concept, effect.unit, owner if effect.to == "self" else other)
            sign = 1 if effect.sign == "benefit" else -1
            prices.append(price)
            golds.append(sign * price.gold * quantity(effect, is_melee(hero), values).value)
        return OwnerResult(hero, count, tuple(prices), tuple(golds), sum(golds) + self.drop_risk)

    @property
    def drop_risk(self) -> float:
        return float(-self.item.cost) if self.item.drops_on_death else 0.0

    def on_all(self) -> tuple[OwnerResult, ...]:
        """Every hero of the game; equal ones are computed once."""
        owner, _ = self.owner(None)
        reads: set[str] = set()
        for effect in self.rule.effects:
            reads |= {*effect.formula_names}
            if effect.to == "self":
                reads |= {*self.price(effect.concept, effect.unit, owner).uses}
        numbers = self.rules.hero_numbers
        by_type = not any(name in numbers and not numbers[name].of_enemy for name in reads)
        return tuple(self.on(hero, n) for hero, n in self.window.heroes.groups(by_type))


def evaluate_item(
    rules: Rules,
    window: Window,
    patch: str,
    item_id: str,
    price: PriceFn,
    price_patch: str | None = None,
    changed: Mapping[str, float] = MappingProxyType({}),
) -> ItemResult:
    """The mean of all heroes, each with its own attack type.

    `price_patch`: take the prices of another patch of the window.
    `changed`: other values of assumptions, for a whisker of a candle.
    """
    sale = Sale(rules, window, patch, item_id, price, price_patch or patch, changed)
    owners = sale.on_all()
    share = window.heroes.melee_share
    _, values = sale.owner(None)

    effects = []
    for i, effect in enumerate(sale.rule.effects):
        unit_price = replace(
            owners[0].prices[i], gold=mean_over(owners, [o.prices[i].gold for o in owners])
        )
        melee, ranged = quantity(effect, True, values), quantity(effect, False, values)
        gold = unit_price.gold if effect.sign == "benefit" else -unit_price.gold
        effects.append(
            PricedEffect(
                effect,
                unit_price,
                melee,
                ranged,
                _between(melee.amount, ranged.amount, share),
                melee.value * gold,
                ranged.value * gold,
                mean_over(owners, [o.gold[i] for o in owners]),
            )
        )
    melee_total, ranged_total = (
        mean_over(some, [o.total for o in some])
        for some in ([o for o in owners if is_melee(o.hero) == side] for side in (True, False))
    )
    return ItemResult(
        rule=sale.rule,
        patch=patch,
        cost=sale.item.cost,
        effects=tuple(effects),
        drop_risk=sale.drop_risk,
        melee_total=melee_total,
        ranged_total=ranged_total,
        total=mean_over(owners, [o.total for o in owners]),
        owners=owners,
    )


def part_of(result: ItemResult, keep: Sequence[bool]) -> ItemResult:
    """The item with some of its effects, `keep` has one flag for each. Prices still see the whole item."""

    def some(values: Sequence[Any]) -> tuple[Any, ...]:
        return tuple(value for value, kept in zip(values, keep, strict=True) if kept)

    owners = tuple(
        replace(o, prices=some(o.prices), gold=some(o.gold), total=sum(some(o.gold)))
        for o in result.owners
    )
    melee, ranged = ([o for o in owners if is_melee(o.hero) == side] for side in (True, False))
    return replace(
        result,
        effects=some(result.effects),
        drop_risk=0.0,
        melee_total=mean_over(melee, [o.total for o in melee]),
        ranged_total=mean_over(ranged, [o.total for o in ranged]),
        total=mean_over(owners, [o.total for o in owners]),
        owners=owners,
    )


def owned_by(result: ItemResult, primaries: Sequence[str]) -> ItemResult:
    """The item for heroes with these primary attributes only. Enemies and allies stay all heroes."""
    owners = tuple(o for o in result.owners if o.hero["primary"] in primaries)
    # A group without one attack type: the whole group stands for it.
    melee, ranged = (
        [o for o in owners if is_melee(o.hero) == side] or owners for side in (True, False)
    )

    def gold_of(some: Sequence[OwnerResult], i: int) -> float:
        return mean_over(some, [o.gold[i] for o in some])

    def shown(old: Quantity, gold: float, price: float) -> Quantity:
        """The amount that gives this gold at the mean price: the site shows their product."""
        other = price * old.time * old.times
        amount = abs(gold) / other if other else 0.0
        return replace(old, amount=amount, text=f"{amount:g}")

    effects = []
    for i, e in enumerate(result.effects):
        price = mean_over(owners, [o.prices[i].gold for o in owners])
        gold = gold_of(owners, i)
        same = e.melee == e.ranged
        sides = [
            shown(old, gold if same else gold_of(some, i), price)
            for old, some in ((e.melee, melee), (e.ranged, ranged))
        ]
        effects.append(
            replace(
                e,
                price=replace(e.price, gold=price),
                melee=sides[0],
                ranged=sides[1],
                amount=shown(e.melee, gold, price).amount,
                melee_gold=gold_of(melee, i),
                ranged_gold=gold_of(ranged, i),
                gold=gold,
            )
        )
    return replace(
        result,
        effects=tuple(effects),
        melee_total=mean_over(melee, [o.total for o in melee]),
        ranged_total=mean_over(ranged, [o.total for o in ranged]),
        total=mean_over(owners, [o.total for o in owners]),
        owners=owners,
    )


def mean_over(owners: Sequence[OwnerResult], values: Sequence[float]) -> float:
    """Every hero has the same weight."""
    return sum(o.count * x for o, x in zip(owners, values)) / sum(o.count for o in owners)
