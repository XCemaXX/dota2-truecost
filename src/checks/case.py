"""One item in one patch, with everything that a check reads."""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cached_property

from engine.evaluate import item_values
from engine.prices import Buyer, Concepts, price_context
from engine.problems import Loc, Problem
from engine.records import Assumption, ItemRule, Rules
from facts.units import Units
from facts.valve import Item
from facts.window import Window

_COOLDOWN = re.compile(r"(^|_)(cooldown|charge_restore_time|charge_gain_timer)(_|$)")


def snake(key: str) -> str:
    """AbilityManaCost -> ability_mana_cost"""
    return re.sub(r"(?<=[a-z])(?=[A-Z])", "_", key).lower()


@dataclass(frozen=True)
class Case:
    rules: Rules
    window: Window
    units: Units
    concepts: Concepts
    patch: str
    rule: ItemRule

    @cached_property
    def item(self) -> Item:
        return self.window.data(self.patch).items[self.rule.item]

    @property
    def other_patch(self) -> str:
        previous, current = self.window.patches
        return previous if self.patch == current else current

    @cached_property
    def other_item(self) -> Item | None:
        return self.window.data(self.other_patch).items.get(self.rule.item)

    @cached_property
    def assumptions(self) -> dict[str, Assumption]:
        return {**self.rules.assumptions, **self.rule.assumptions}

    @cached_property
    def values(self) -> dict[str, float]:
        level = self.window.heroes.level(self.rule.item)
        owner = price_context(self.rules, self.window, self.patch, Buyer(level=level))
        return item_values(owner.values, self.rule, self.item)

    def unit(self, key: str) -> str | None:
        return self.units.get(self.patch, self.rule.item, key)

    def is_cooldown(self, key: str) -> bool:
        # A percent is a bonus to cooldowns, not a time.
        return _COOLDOWN.search(snake(key)) is not None and self.unit(key) != "pct"

    def is_last(self, patches: tuple[str, ...]) -> bool:
        """The site shows a record as it is in its last patch."""
        held = [p for p in patches if self.rule.item in self.window.data(p).items]
        return held[-1:] == [self.patch]

    def problem(self, message: str, loc: Loc, key: str = "") -> Problem:
        return Problem(message, loc, self.rule.item, key)

    def no_key(self, key: str, loc: Loc) -> Problem:
        if key in self.item.keys:
            return self.problem(f"its value in {self.patch} is not a number", loc, key)
        if self.other_item and key in self.other_item.keys:
            mark = "since" if self.other_patch == self.window.patches[1] else "until"
            fix = f"mark the record '{mark}: {self.other_patch}'"
        else:
            fix = "check the spelling, or delete it"
        return self.problem(f"{self.patch} has no such key; {fix}", loc, key)
