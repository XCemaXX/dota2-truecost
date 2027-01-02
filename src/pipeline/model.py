"""Everything that prices an item: rules, data of both patches, prices."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Mapping, Sequence

import yaml

from checks.run import load_checked
from engine.candle import Candle, candle, target_type
from engine.evaluate import ItemResult, evaluate_item, part_of
from engine.price_rules import PriceBook
from engine.problems import Problem, RulesError
from engine.records import Rules
from facts.units import Units, load_stat_block, load_units
from facts.window import DATA_DIR, Window, load_window
from loader.prices import load_prices

ROOT = DATA_DIR.parent


@dataclass(frozen=True)
class Model:
    units: Units
    prices: PriceBook
    names: dict[str, str]
    stat_block: dict[str, frozenset[str]]  # of the current patch
    _results: dict[tuple[str, str, str], ItemResult] = field(
        default_factory=dict, init=False, repr=False
    )

    _candles: dict[tuple[str, str], Candle] = field(default_factory=dict, init=False, repr=False)

    @property
    def window(self) -> Window:
        return self.prices.window

    @property
    def rules(self) -> Rules:
        return self.prices.rules

    @property
    def assumptions(self) -> dict[str, float]:
        return {name: a.mid for name, a in self.rules.assumptions.items()}

    def items(self, patch: str) -> list[str]:
        """Priced shop items in the order of the Valve file."""
        rules = self.rules.items[patch]
        items = self.window.data(patch).items
        return [name for name, item in items.items() if item.in_shop and name in rules]

    def name(self, item: str) -> str:
        """Name for the site; an item without a record gets one from its id."""
        return self.names.get(item, item.removeprefix("item_").replace("_", " ").title())

    def candle(self, item: str, patch: str) -> Candle:
        if (item, patch) not in self._candles:
            self._candles[item, patch] = self.candle_of_part(item, patch)
        return self._candles[item, patch]

    def candle_of_part(self, item: str, patch: str, keep: Sequence[bool] | None = None) -> Candle:
        """`keep`: one flag for each effect of the rule. None: the whole item."""

        def evaluate(changed: Mapping[str, float]) -> ItemResult:
            result = evaluate_item(
                self.rules, self.window, patch, item, self.prices.price, changed=changed
            )
            return result if keep is None else part_of(result, keep)

        own = self.rules.items[patch][item].assumptions
        target = target_type(self.window.heroes.melee_share)
        return candle(evaluate, {**self.rules.assumptions, **own, target.name: target})

    def result(self, item: str, patch: str, price_patch: str | None = None) -> ItemResult:
        """`price_patch`: take the prices of another patch of the window."""
        key = (item, patch, price_patch or patch)
        if key not in self._results:
            self._results[key] = evaluate_item(
                self.rules, self.window, patch, item, self.prices.price, price_patch
            )
        return self._results[key]


def load_model(root: Path = ROOT) -> Model:
    """`root` holds rules/ and assumptions/. All errors come together in one `RulesError`."""
    window = load_window()
    units = load_units(DATA_DIR, *window.patches)
    problems: list[Problem] = []
    table = load_prices(root, problems)
    if problems:
        raise RulesError(problems)
    prices = PriceBook(table, load_checked(root, window, units, table.concepts), window)
    if found := prices.problems():
        raise RulesError(found)
    names = yaml.safe_load((DATA_DIR / "item_names.yaml").read_text("utf-8"))
    return Model(units, prices, names, load_stat_block(DATA_DIR, window.current.patch))
