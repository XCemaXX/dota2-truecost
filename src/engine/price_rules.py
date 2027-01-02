"""Price rules -> gold for one unit of a concept, from the items of a patch."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping

from engine import formula
from engine.evaluate import item_values, quantity
from engine.prices import Concepts, Price, PriceContext, price_context
from engine.problems import Loc, Problem, suggest
from engine.records import MELEE_SHARE, Effect, Rules
from facts.valve import Item
from facts.window import Window

PCT = "_pct"
COST_OF = "cost_of_"  # cost(item_x) in the file


@dataclass(frozen=True)
class PriceRule:
    kind: str  # shop / rest / link / judgement
    source: str  # item, formula or number
    why: str
    loc: Loc


@dataclass(frozen=True)
class PriceTable:
    rules: dict[tuple[str, str], PriceRule]
    titles: dict[str, tuple[str, str]]  # concept -> (name, group), for the site
    one_time: frozenset[str] = frozenset()
    per_second: frozenset[str] = frozenset()

    @property
    def concepts(self) -> Concepts:
        units: dict[str, tuple[str, ...]] = {}
        for concept, unit in self.rules:
            units[concept] = (*units.get(concept, ()), unit)
        return Concepts(units, self.one_time, self.per_second)

    @property
    def anchors(self) -> frozenset[str]:
        """Items that set the price of a stat, so such an item is 100% by definition."""
        return frozenset(r.source for r in self.rules.values() if r.kind in ("shop", "rest"))


class PriceError(Exception):
    def __init__(self, message: str, loc: Loc, key: str):
        super().__init__(message)
        self.problem = Problem(message, loc, key=key)


@dataclass
class PriceBook:
    table: PriceTable
    rules: Rules
    window: Window
    _open: list[tuple[str, str]] = field(default_factory=list)  # prices being computed
    # A price depends only on the names that it uses, so 128 heroes share most prices.
    _reads: dict[tuple[str, str, str], tuple[str, ...]] = field(
        default_factory=dict, init=False, repr=False
    )
    _known: dict[tuple[object, ...], Price] = field(default_factory=dict, init=False, repr=False)

    def price(self, concept: str, unit: str, context: PriceContext) -> Price:
        """A failed price is an error and never a zero."""
        place = (concept, unit, context.patch)
        if place in self._reads:
            price = self._known.get(self._cache_key(place, context))
            if price is not None:
                return price
        key = (concept, unit)
        rule = self.table.rules[key]
        if key in self._open:
            circle = " -> ".join(c for c, _ in [*self._open[self._open.index(key) :], key])
            raise PriceError(
                f"prices need each other: {circle}; break the circle", rule.loc, concept
            )
        self._open.append(key)
        try:
            price = self._compute(concept, unit, rule, context)
        finally:
            self._open.pop()
        if price.gold < 0 or (price.gold == 0 and not context.zero_is_fine):
            message = f"the price in {context.patch} is {price.gold:g}, it must be more than zero"
            raise PriceError(message, rule.loc, concept)
        self._reads[place] = tuple(name for name in price.uses if name in context.values)
        self._known[self._cache_key(place, context)] = price
        return price

    def _cache_key(self, place: tuple[str, str, str], context: PriceContext) -> tuple[object, ...]:
        return (
            *place,
            context.zero_is_fine,
            *(context.values[name] for name in self._reads[place]),
        )

    def problems(self) -> list[Problem]:
        """Every price in both patches."""
        found = {}
        for patch in self.window.patches:
            context = price_context(self.rules, self.window, patch)
            for concept, unit in self.table.rules:
                try:
                    self.price(concept, unit, context)
                except PriceError as e:
                    found[e.problem] = True
        return list(found)

    def _compute(self, concept: str, unit: str, rule: PriceRule, context: PriceContext) -> Price:
        if rule.kind == "judgement":
            return Price(float(rule.source), rule.kind, text=rule.source)
        if rule.kind == "link":
            return self._link(concept, rule, context)
        return self._anchor(concept, unit, rule, context)

    def _link(self, concept: str, rule: PriceRule, context: PriceContext) -> Price:
        values: dict[str, float] = {}
        anchors: set[str] = set()
        uses: set[str] = set()
        shown = rule.source
        for name in formula.names(rule.source):
            if name.startswith(COST_OF):
                item = self._item(name.removeprefix(COST_OF), rule, concept, context.patch)
                values[name] = float(item.cost)
                anchors.add(item.id)
                shown = shown.replace(name, f"cost of {item.id}")
                continue
            other = (name.removesuffix(PCT), "pct" if name.endswith(PCT) else "flat")
            uses.add(other[0] if other in self.table.rules else name)
            if other in self.table.rules:
                price = self.price(*other, context)
                values[name] = price.gold
                anchors |= set(price.anchors)
                uses |= set(price.uses)
            elif name in context.values:
                values[name] = context.values[name]
            else:
                known = [c + (PCT if u == "pct" else "") for c, u in self.table.rules if u != "s"]
                fix = suggest(name, [*known, *context.values])
                raise PriceError(
                    f"no price, assumption or hero number '{name}'; {fix}", rule.loc, concept
                )
        try:
            gold = formula.evaluate(rule.source, values)
        except formula.FormulaError as e:
            raise PriceError(f"{e} in {context.patch}", rule.loc, concept) from e
        return Price(gold, rule.kind, tuple(sorted(anchors)), tuple(sorted(uses)), shown)

    def _anchor(self, concept: str, unit: str, rule: PriceRule, context: PriceContext) -> Price:
        item = self._item(rule.source, rule, concept, context.patch)
        item_rule = self.rules.items[context.patch].get(item.id)
        if item_rule is None:
            raise PriceError(f"{item.id} has no rule; write it", rule.loc, concept)
        own = [e for e in item_rule.effects if (e.concept, e.unit) == (concept, unit)]
        others = [e for e in item_rule.effects if e not in own]
        if len(own) != 1:
            message = f"{item.id} sells '{concept}' {len(own)} times, it must be once"
            raise PriceError(f"{message}; take another item", rule.loc, concept)
        if own[0].sign != "benefit":
            message = f"{item.id} takes '{concept}' from the owner; take another item"
            raise PriceError(message, rule.loc, concept)
        if rule.kind == "shop" and others:
            names = ", ".join(e.concept for e in others)
            message = f"{item.id} sells {names} too; take another item, or write 'rest'"
            raise PriceError(message, rule.loc, concept)
        values = item_values(context.values, item_rule, item)
        rest = float(item.cost)
        uses = {n for e in item_rule.effects for n in _assumptions(e, context.values)}
        anchors = {item.id}
        for effect in others:
            price = self.price(effect.concept, effect.unit, context)
            sign = 1 if effect.sign == "benefit" else -1
            rest -= sign * price.gold * _mean(effect, values, context.values)
            uses |= {effect.concept, *price.uses}
            anchors |= set(price.anchors)
        amount = _mean(own[0], values, context.values)
        if amount <= 0:
            message = f"{item.id} sells {amount:g} of '{concept}' in {context.patch}"
            raise PriceError(f"{message}; take another item", rule.loc, concept)
        text = (
            f"{item.cost} / {amount:g}"
            if not others
            else f"({item.cost} - {item.cost - rest:g}) / {amount:g}"
        )
        return Price(rest / amount, rule.kind, tuple(sorted(anchors)), tuple(sorted(uses)), text)

    def _item(self, name: str, rule: PriceRule, concept: str, patch: str) -> Item:
        items = self.window.data(patch).items
        if name not in items:
            raise PriceError(f"{patch} has no {name}; {suggest(name, items)}", rule.loc, concept)
        if not items[name].in_shop:
            raise PriceError(
                f"{name} is not in the shop of {patch}; take another item", rule.loc, concept
            )
        return items[name]


def _assumptions(effect: Effect, known: Mapping[str, float]) -> set[str]:
    return {n for n in (*effect.assumption_names, *effect.formula_names) if n in known}


def _mean(effect: Effect, values: Mapping[str, float], assumptions: Mapping[str, float]) -> float:
    share = assumptions[MELEE_SHARE]
    melee, ranged = (quantity(effect, side, values).value for side in (True, False))
    return melee * share + ranged * (1 - share)
