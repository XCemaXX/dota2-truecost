"""Neutral items, priced with the prices of the shop. Nothing here goes back to the shop model."""

import logging
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Mapping

from checks.run import check_rules, keys_without_unit
from engine.candle import Candle, candle, target_type
from engine.evaluate import ItemResult, evaluate_item, owned_by
from engine.problems import RulesError
from engine.records import ItemRule, Rules, Unpriced
from facts.heroes import load_purchases
from facts.neutral import NeutralItem, load_tiers, neutral_items, neutral_units, neutral_window
from facts.window import DATA_DIR, Window
from loader.rules import load_neutral_rules
from pipeline.model import ROOT, Model

logger = logging.getLogger(__name__)


@dataclass(frozen=True, eq=False)
class Neutrals:
    shop: Model
    items: dict[str, NeutralItem]
    window: Window
    rules: Rules
    unknown_units: dict[str, list[str]]

    @property
    def patch(self) -> str:
        return self.window.current.patch

    def rule(self, item: str) -> ItemRule:
        return self.rules.items[self.patch][item]

    def name(self, item: str) -> str:
        return self.shop.name(self.items[item].source)

    def without_price(self, item: str) -> list[Unpriced]:
        """A record whose keys are all zero in this tier is not a part of the item."""
        keys = self.window.current.items[item].keys
        return [
            u for u in self.rule(item).unpriced if not u.keys or any(keys[k].value for k in u.keys)
        ]

    def result(self, item: str) -> ItemResult:
        return self._evaluate(item, {})

    @cache
    def candle(self, item: str) -> Candle:
        target = target_type(self.window.heroes.melee_share)
        own = self.rule(item).assumptions
        return candle(
            lambda changed: self._evaluate(item, changed),
            {**self.rules.assumptions, **own, target.name: target},
        )

    def _evaluate(self, item: str, changed: Mapping[str, float]) -> ItemResult:
        price = self.shop.prices.price
        result = evaluate_item(self.rules, self.window, self.patch, item, price, changed=changed)
        enchantment = self.items[item].enchantment
        if enchantment and enchantment.primaries:
            # Nobody else can get it, so others do not belong in the mean.
            return owned_by(result, enchantment.primaries)
        return result


def load_neutrals(shop: Model, root: Path = ROOT) -> Neutrals:
    """A new item can wait for its rule, a wrong rule is an error. All errors come in one `RulesError`."""
    patch = shop.window.current.patch
    items = neutral_items(load_tiers(DATA_DIR, patch))
    window = neutral_window(shop.window, items, load_purchases(DATA_DIR, patch))
    units = neutral_units(DATA_DIR, patch, items)
    concepts = shop.prices.table.concepts
    rules, problems = load_neutral_rules(root, window, shop.rules)
    problems += check_rules(rules, window, units, concepts)
    if problems:
        raise RulesError(problems)
    ruled = {name: item for name, item in items.items() if name in rules.items[patch]}
    missing = sorted({item.source for name, item in items.items() if name not in ruled})
    if missing:
        logger.warning("neutral items without a rule, not on the page: %s", ", ".join(missing))
    unknown = keys_without_unit(rules, window, units, concepts)
    return Neutrals(shop, ruled, window, rules, unknown)
