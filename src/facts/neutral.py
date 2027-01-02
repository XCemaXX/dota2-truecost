"""Neutral items: the tiers of a patch, and a window where each level of an enchantment is its own item."""

from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path
from statistics import median
from typing import Any, Mapping

from facts.heroes import Purchase
from facts.units import Units, read_units
from facts.valve import PatchData, parse_kv
from facts.window import Window

NEAREST = 9  # purchases that give the hero level of a tier; 7 and 9 agree, 5 jump
EVERY_HERO = "global"
# Pool of the Valve file -> primary attribute of a hero record.
PRIMARIES = {"strength": "str", "agility": "agi", "intelligence": "int", "universal": "universal"}


@dataclass(frozen=True)
class Enchantment:
    level: int  # from 1
    pools: tuple[str, ...]  # hero types that can get it, or `global`

    @property
    def primaries(self) -> tuple[str, ...]:
        """Heroes that can get it. Empty: every hero."""
        return () if EVERY_HERO in self.pools else tuple(PRIMARIES[p] for p in self.pools)


@dataclass(frozen=True)
class Tier:
    number: int
    start_minute: int
    artifacts: tuple[str, ...]
    enchantments: dict[str, Enchantment]


@dataclass(frozen=True)
class NeutralItem:
    """`id` is its name in the neutral window, `source` in the Valve file."""

    id: str
    source: str
    tier: Tier
    enchantment: Enchantment | None = None


def load_tiers(data_dir: Path, patch: str) -> tuple[Tier, ...]:
    path = data_dir / f"neutral_items_{patch}.txt"
    if not path.exists():
        fix = f"run `uv run python -m tools.fetch_units --version {patch}` from src/"
        raise FileNotFoundError(f"no {path}; {fix}")
    root, _ = parse_kv(path.read_text(encoding="utf-8"))
    tiers = []
    for number, block in root["neutral_items"]["neutral_tiers"].items():
        artifacts = [item for pool in block["item_pools"].values() for item in pool["items"]]
        found: dict[str, Enchantment] = {}
        for pool, group in block["enhancements"].items():
            for item, level in group.items():
                known = found.get(item, Enchantment(int(level), ()))
                if known.level != int(level):
                    raise ValueError(f"{path}: {item} has two levels in tier {number}")
                found[item] = replace(known, pools=(*known.pools, pool))
        minute = int(block["start_time"].split(":")[0])
        tiers.append(Tier(int(number), minute, tuple(artifacts), found))
    return tuple(tiers)


def neutral_items(tiers: tuple[Tier, ...]) -> dict[str, NeutralItem]:
    """An enchantment has other values in each tier, so it is another item there."""
    items = []
    for tier in tiers:
        items += [NeutralItem(name, name, tier) for name in tier.artifacts]
        items += [
            NeutralItem(f"{name}@{tier.number}", name, tier, e)
            for name, e in tier.enchantments.items()
        ]
    return {item.id: item for item in items}


def neutral_window(
    window: Window, items: Mapping[str, NeutralItem], purchases: Mapping[str, Purchase]
) -> Window:
    """Neutral items of the current patch only: the previous patch is empty."""
    shop = window.current
    blocks: dict[str, Any] = {}
    lines = {}
    for item in items.values():
        block = dict(shop.blocks[item.source])
        if item.enchantment:
            block["ItemBaseLevel"] = str(item.enchantment.level)
            _check_level(item, block)
        blocks[item.id] = block
        for path, line in shop.lines.items():
            if path[1:2] == (item.source,):
                lines[(path[0], item.id, *path[2:])] = line
    tiers = {item.tier.number: item.tier for item in items.values()}
    levels = {n: hero_level(minute, purchases) for n, minute in _minutes(tiers).items()}
    return Window(
        PatchData(window.previous.patch, window.previous.file, {}, {}),
        PatchData(shop.patch, shop.file, blocks, lines),
        replace(window.heroes, levels={i.id: levels[i.tier.number] for i in items.values()}),
    )


def _check_level(item: NeutralItem, block: Mapping[str, Any]) -> None:
    """The reader takes the last value for a level past the end, here it would hide an error."""
    assert item.enchantment
    for key, raw in block.get("AbilityValues", {}).items():
        count = len(str(raw.get("value", "") if isinstance(raw, dict) else raw).split())
        if 1 < count < item.enchantment.level:
            raise ValueError(f"{item.id}: {key} has no value for level {item.enchantment.level}")


def _minutes(tiers: Mapping[int, Tier]) -> dict[int, float]:
    """An item is worn until the next tier opens, so its minute is the middle. The last tier has no end."""
    starts = [tiers[n].start_minute for n in sorted(tiers)]
    ends = [*starts[1:], starts[-1]]
    return {n: (a + b) / 2 for n, a, b in zip(sorted(tiers), starts, ends)}


def hero_level(minute: float, purchases: Mapping[str, Purchase]) -> int:
    """Median hero level at the purchases of shop items nearest to this minute."""
    near = sorted(purchases.values(), key=lambda p: abs(p.minute - minute))[:NEAREST]
    return int(median(p.level for p in near))


def neutral_units(data_dir: Path, patch: str, items: Mapping[str, NeutralItem]) -> Units:
    table = read_units(data_dir / f"units_neutral_{patch}.json", patch)
    return Units({patch: {item.id: table.get(item.source, {}) for item in items.values()}})
