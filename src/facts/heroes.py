"""Heroes: base stats, and what an attribute point gives in a patch."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from statistics import median
from typing import Any, Mapping

import yaml

from facts.patches import DATA_DIR, order

ATTRIBUTES = ("str", "agi", "int")
CONVERSIONS_FILE = "attribute_conversions.yaml"
BASE_STATS = (
    *("health", "health_regen", "mana", "mana_regen", "armor", "attack_speed"),
    *("magic_resistance", "move_speed", "attack_time"),
)
# main_damage: without the flat damage of items, the base of a percent bonus of an aura.
STAT_NAMES = (*ATTRIBUTES, *BASE_STATS, "damage", "main_damage")  # what `hero_stats` returns
ENOUGH_PURCHASES = 100  # fewer purchases do not show the usual level of an item

Hero = Mapping[str, Any]  # a record of heroes_<patch>.json


@dataclass(frozen=True)
class Heroes:
    """Heroes of the current patch. Both patches of the window use them."""

    heroes: Mapping[str, Hero]
    conversions: Mapping[str, Mapping[str, float]]  # patch -> name -> value
    levels: Mapping[str, int]  # item -> hero level at the purchase, only with enough purchases
    items: Mapping[int, Mapping[str, float]] = field(
        default_factory=dict
    )  # level -> what items add

    def per_point(self, patch: str, hero: Hero | None = None) -> dict[str, float]:
        """What one attribute point gives to `hero`. None: the mean of all heroes."""
        return self._per_point[patch] if hero is None else _per_point(hero, self.conversions[patch])

    def level(self, item: str | None = None) -> int:
        """Hero level when the item is bought. A rare item or None: the level of a usual item."""
        return self.levels.get(item or "", self._usual_level)

    @cached_property
    def _usual_level(self) -> int:
        return int(median(self.levels.values()))

    def stats(self, level: int, hero: Hero | None = None) -> dict[str, float]:
        """`hero_stats` of one hero. None: the mean of all heroes."""
        if hero is None:
            return self._mean_stats[level]
        # The heroes are of the current patch, so are the conversions.
        conv = list(self.conversions.values())[-1]
        return _add(hero_stats(hero, level, conv), self._item_stats(level), _per_point(hero, conv))

    def _item_stats(self, level: int) -> Mapping[str, float]:
        # Few heroes reach the last levels: the highest known one stands for them.
        return self.items[min(level, max(self.items))] if self.items else {}

    @cached_property
    def _mean_stats(self) -> dict[int, dict[str, float]]:
        return {
            level: mean([self.stats(level, hero) for hero in self.heroes.values()])
            for level in {*self.levels.values(), self._usual_level}
        }

    @cached_property
    def melee_share(self) -> float:
        return sum(is_melee(hero) for hero in self.heroes.values()) / len(self.heroes)

    def groups(self, by_type: bool) -> list[tuple[Hero, int]]:
        """Heroes with their numbers. by_type: heroes with one primary attribute and one attack type
        stand together, as one of them."""
        if not by_type:
            return [(hero, 1) for hero in self.heroes.values()]
        same: dict[tuple[str, str], list[Hero]] = {}
        for hero in self.heroes.values():
            same.setdefault((hero["primary"], hero["attack_type"]), []).append(hero)
        return [(heroes[0], len(heroes)) for heroes in same.values()]

    @cached_property
    def _per_point(self) -> dict[str, dict[str, float]]:
        return {
            patch: mean([_per_point(hero, conv) for hero in self.heroes.values()])
            for patch, conv in self.conversions.items()
        }


def load_heroes(data_dir: Path, patches: tuple[str, str]) -> Heroes:
    path = data_dir / f"heroes_{patches[1]}.json"
    if not path.exists():
        fix = f"run `uv run python -m tools.fetch_heroes --version {patches[1]}` from src/"
        raise FileNotFoundError(f"no {path}; {fix}")
    conversions = {patch: load_conversions(patch, data_dir) for patch in patches}
    return Heroes(
        json.loads(path.read_text("utf-8")),
        conversions,
        {item: p.level for item, p in load_purchases(data_dir, patches[1]).items()},
        load_item_stats(data_dir, patches[1]),
    )


@dataclass(frozen=True)
class Purchase:
    """When an item is usually bought."""

    minute: float
    level: int  # of the hero


def load_purchases(data_dir: Path, patch: str) -> dict[str, Purchase]:
    """Items with enough purchases, from the newest file that is not newer than the patch."""
    prefix = "purchase_levels_"
    files = {p.stem.removeprefix(prefix): p for p in data_dir.glob(f"{prefix}*.json")}
    known = [name for name in files if order(name) <= order(patch)]
    if not known:
        raise FileNotFoundError(f"no {data_dir}/{prefix}<patch>.json for {patch}")
    table = json.loads(files[max(known, key=order)].read_text("utf-8"))
    return {
        item: Purchase(row["minute"], row["level"])
        for item, row in table.items()
        if row["n"] >= ENOUGH_PURCHASES
    }


def load_item_stats(data_dir: Path, patch: str) -> dict[int, dict[str, float]]:
    """Level -> what the usual items of a hero add. From the newest file that is not newer than the patch."""
    prefix = "hero_items_"
    files = {p.stem.removeprefix(prefix): p for p in data_dir.glob(f"{prefix}*.json")}
    known = [name for name in files if order(name) <= order(patch)]
    if not known:
        raise FileNotFoundError(f"no {data_dir}/{prefix}<patch>.json for {patch}")
    table = json.loads(files[max(known, key=order)].read_text("utf-8"))
    return {int(level): row for level, row in table.items()}


def _add(
    stats: Mapping[str, float], extra: Mapping[str, float], per_point: Mapping[str, float]
) -> dict[str, float]:
    gained = from_attributes({a: extra.get(a, 0) for a in ATTRIBUTES}, per_point)
    return {name: v + extra.get(name, 0) + gained.get(name, 0) for name, v in stats.items()}


def is_melee(hero: Hero) -> bool:
    return bool(hero["attack_type"] == "melee")


def mean(rows: list[dict[str, float]]) -> dict[str, float]:
    return {name: sum(row[name] for row in rows) / len(rows) for name in rows[0]}


def _per_point(hero: Hero, conv: Mapping[str, float]) -> dict[str, float]:
    universal = hero["primary"] == "universal"
    damage = {
        f"damage_per_{a}": (
            conv["damage_per_attribute_universal"]
            if universal
            else conv["damage_per_primary_attribute"] * (hero["primary"] == a)
        )
        for a in ATTRIBUTES
    }
    # A universal hero has no primary attribute. Strength gives it the most.
    best = "str" if universal else hero["primary"]
    primary = {f"primary_{a}": float(best == a) for a in ATTRIBUTES}
    # Its mean over all heroes is their share, so a formula can split an amount by the type.
    return {**conv, **damage, **primary, "universal_hero": float(universal)}


def load_conversions(patch: str, data_dir: Path = DATA_DIR) -> dict[str, float]:
    path = data_dir / CONVERSIONS_FILE
    # BaseLoader keeps text: as a number, patch 7.20 would become 7.2.
    table = yaml.load(path.read_text("utf-8"), Loader=yaml.BaseLoader)
    values = {}
    for name, rows in table.items():
        known = [row for row in rows if order(row["since"]) <= order(patch)]
        if not known:
            raise ValueError(f"{path}: '{name}' has no value for {patch}")
        values[name] = _fraction(max(known, key=lambda row: order(row["since"]))["value"])
    return values


def _fraction(text: str) -> float:
    """Accept '1/6' next to plain numbers."""
    top, _, bottom = text.partition("/")
    return float(top) / float(bottom or 1)


def from_attributes(attrs: Mapping[str, float], per_point: Mapping[str, float]) -> dict[str, float]:
    """Stats that the attributes give."""
    damage = sum(attrs[a] * per_point[f"damage_per_{a}"] for a in ATTRIBUTES)
    return {
        "health": attrs["str"] * per_point["health_per_str"],
        "health_regen": attrs["str"] * per_point["health_regen_per_str"],
        "armor": attrs["agi"] * per_point["armor_per_agi"],
        "attack_speed": attrs["agi"] * per_point["attack_speed_per_agi"],
        "mana": attrs["int"] * per_point["mana_per_int"],
        "mana_regen": attrs["int"] * per_point["mana_regen_per_int"],
        "magic_resistance": attrs["int"] * per_point["magic_resistance_pct_per_int"],
        "damage": damage,
        "main_damage": damage,
    }


def hero_stats(hero: Hero, level: int, conv: Mapping[str, float]) -> dict[str, float]:
    """Stats of a hero without items and talents."""
    attrs = {a: hero[a] + (level - 1) * hero[f"{a}_gain"] for a in ATTRIBUTES}
    # INT raises the base resistance, so the two add up instead of multiplying.
    damage = (hero["damage_min"] + hero["damage_max"]) / 2
    base = {
        **attrs,
        **{name: hero[name] for name in BASE_STATS},
        "damage": damage,
        "main_damage": damage,
    }
    gained = from_attributes(attrs, _per_point(hero, conv))
    return {name: value + gained.get(name, 0) for name, value in base.items()}
