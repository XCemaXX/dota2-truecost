"""
Find out which item stats are percentages and which ones stand in the stat block of the tooltip.
Writes data/units_<version>.json and data/stat_block_<version>.json. For the neutral items:
data/neutral_items_<version>.txt (the file of the mirror) and data/units_neutral_<version>.json.

items.txt does not hold units. The tooltip texts do: the label of a percentage starts with "%",
and a description writes it as %stat%%%. The Valve datafeed builds `is_percentage`, `heading_loc`
and `desc_loc` from the same texts.

Usage:
    cd src
    uv run python -m tools.fetch_units
"""

import json
import logging
import re
import sys
from collections import Counter
from typing import Any, Mapping

import yaml

sys.dont_write_bytecode = True

from facts.neutral import load_tiers
from facts.valve import load_patch
from tools.mirror import DATA_DIR, download, parse_args, parse_vdf, require_patch

logger = logging.getLogger(__name__)

MANUAL_UNITS_PATH = DATA_DIR / "units_manual.yaml"
EXCLUDED_PATH = DATA_DIR.parent / "rules" / "excluded.yaml"
LOCALIZATION = "resource/localization/abilities_english.txt"
PREFIX = "dota_tooltip_ability_"
# Text tokens of an item; every other token is the label of a stat.
TEXT_TOKEN = re.compile(r"_(description|note\d+)$")
HERO_TYPE = re.compile(r"_(melee|ranged|range)$")

PERCENT, FLAT, UNKNOWN = "percent", "flat", "unknown"


def unit_from_text(stat: str, text: str) -> str:
    """`%stat%` is a flat number, `%stat%%%` is a percentage."""
    tails = re.findall(rf"%{re.escape(stat)}%(%%)?", text, re.IGNORECASE)
    units = {PERCENT if tail else FLAT for tail in tails}
    return units.pop() if len(units) == 1 else UNKNOWN


def item_units(item_id: str, stats: list[str], tokens: dict[str, str]) -> dict[str, str]:
    """Unit of every stat of an item. `tokens` has lower-case keys."""
    prefix = PREFIX + item_id + "_"
    text = " ".join(
        value
        for key, value in tokens.items()
        if key.startswith(prefix) and TEXT_TOKEN.fullmatch(key[len(prefix) - 1 :])
    )
    units = {}
    for stat in stats:
        label = tokens.get(prefix + stat.lower())
        if label:
            units[stat] = PERCENT if label.startswith("%") else FLAT
        else:
            units[stat] = unit_from_text(stat, text)
    return _fill_from_twins(units)


def stat_block(item_id: str, stats: list[str], tokens: dict[str, str]) -> list[str]:
    """Stats with a line as "+$health" or "%+Cast Speed" in the tooltip. "%SLOW:" describes an ability."""
    labels = {stat: tokens.get(f"{PREFIX}{item_id}_{stat.lower()}", "") for stat in stats}
    return [stat for stat, label in labels.items() if label.removeprefix("%").startswith("+")]


def _fill_from_twins(units: dict[str, str]) -> dict[str, str]:
    """A melee stat and its ranged twin have the same unit."""
    known: dict[str, set[str]] = {}
    for stat, unit in units.items():
        if unit != UNKNOWN:
            known.setdefault(HERO_TYPE.sub("", stat), set()).add(unit)
    filled = {}
    for stat, unit in units.items():
        twins = known.get(HERO_TYPE.sub("", stat), set())
        filled[stat] = next(iter(twins)) if unit == UNKNOWN and len(twins) == 1 else unit
    return filled


def apply_manual_units(units: dict[str, dict[str, str]], manual: dict[str, dict[str, str]]) -> None:
    """Fill unknown units. Fail on an entry that a new patch made useless or wrong."""
    for item, stats in manual.items():
        for stat, unit in stats.items():
            if units.get(item, {}).get(stat) != UNKNOWN:
                sys.exit(
                    f"{MANUAL_UNITS_PATH.name}: {item}.{stat} is gone or has a unit, remove it"
                )
            units[item][stat] = unit


def shop_item_stats(version: str) -> dict[str, list[str]]:
    excluded = yaml.safe_load(EXCLUDED_PATH.read_text(encoding="utf-8"))
    return {
        name: list(item.fields.get("AbilityValues", {}))
        for name, item in load_patch(DATA_DIR, version).items.items()
        if item.in_shop and name not in excluded
    }


def neutral_item_stats(version: str) -> dict[str, list[str]]:
    items = load_patch(DATA_DIR, version).items
    ids = {item for t in load_tiers(DATA_DIR, version) for item in (*t.artifacts, *t.enchantments)}
    return {name: list(items[name].fields.get("AbilityValues", {})) for name in sorted(ids)}


def dump(units: Mapping[str, Any]) -> str:
    """One item per line, to keep a patch diff readable."""
    rows = [f"  {json.dumps(item)}: {json.dumps(stats)}" for item, stats in units.items()]
    return "{\n" + ",\n".join(rows) + "\n}\n"


def main() -> None:
    args = parse_args("Fetch units of item stats of a patch")
    require_patch(args.version, args.ref)

    text = download(LOCALIZATION, args.ref).decode("utf-8-sig")
    tokens = {k.lower(): v for k, v in parse_vdf(text)["lang"]["Tokens"].items()}
    (DATA_DIR / f"neutral_items_{args.version}.txt").write_bytes(
        download("scripts/npc/neutral_items.txt", args.ref)
    )

    def units_of(items: dict[str, list[str]]) -> dict[str, dict[str, str]]:
        return {i: item_units(i, stats, tokens) for i, stats in sorted(items.items()) if stats}

    units = units_of(shop_item_stats(args.version))
    neutral = units_of(neutral_item_stats(args.version))
    manual = yaml.safe_load(MANUAL_UNITS_PATH.read_text(encoding="utf-8"))
    # The tables of the items are shared, so this fills both.
    apply_manual_units({**units, **neutral}, manual)
    (DATA_DIR / f"units_neutral_{args.version}.json").write_text(dump(neutral), encoding="utf-8")
    output = DATA_DIR / f"units_{args.version}.json"
    output.write_text(dump(units), encoding="utf-8")
    blocks = {
        item: block
        for item, stats in sorted(shop_item_stats(args.version).items())
        if (block := stat_block(item, stats, tokens))
    }
    (DATA_DIR / f"stat_block_{args.version}.json").write_text(dump(blocks), encoding="utf-8")
    counts = Counter(unit for stats in units.values() for unit in stats.values())
    logger.info("%d items -> data/%s: %s", len(units), output.name, dict(counts))


if __name__ == "__main__":
    main()
