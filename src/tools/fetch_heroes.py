"""
Download hero files of the active patch and write data/heroes_<version>.json.

Usage:
    cd src
    uv run python -m tools.fetch_heroes
    uv run python -m tools.fetch_heroes --version 7.41e --ref <commit>
"""

import json
import logging
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import numpy as np

sys.dont_write_bytecode = True

from facts.heroes import hero_stats, load_conversions
from tools.mirror import DATA_DIR, download, parse_args, parse_vdf, require_patch

logger = logging.getLogger(__name__)

BASE_HERO = "npc_dota_hero_base"
HEROES_DIR = "scripts/npc"

NUMERIC_FIELDS = {
    "id": "HeroID",
    "str": "AttributeBaseStrength",
    "str_gain": "AttributeStrengthGain",
    "agi": "AttributeBaseAgility",
    "agi_gain": "AttributeAgilityGain",
    "int": "AttributeBaseIntelligence",
    "int_gain": "AttributeIntelligenceGain",
    "damage_min": "AttackDamageMin",
    "damage_max": "AttackDamageMax",
    "attack_time": "AttackRate",
    "attack_speed": "BaseAttackSpeed",
    "attack_range": "AttackRange",
    "armor": "ArmorPhysical",
    "magic_resistance": "MagicalResistance",
    "move_speed": "MovementSpeed",
    "health": "StatusHealth",
    "health_regen": "StatusHealthRegen",
    "mana": "StatusMana",
    "mana_regen": "StatusManaRegen",
}
PRIMARY = {
    "DOTA_ATTRIBUTE_STRENGTH": "str",
    "DOTA_ATTRIBUTE_AGILITY": "agi",
    "DOTA_ATTRIBUTE_INTELLECT": "int",
    "DOTA_ATTRIBUTE_ALL": "universal",
}
ATTACK_TYPE = {
    "DOTA_UNIT_CAP_MELEE_ATTACK": "melee",
    "DOTA_UNIT_CAP_RANGED_ATTACK": "ranged",
}


def _number(text: str) -> int | float:
    value = float(text)
    return int(value) if value.is_integer() else value


def build_heroes(blocks: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Merge every enabled hero with the base hero and keep only the used fields."""
    base = blocks[BASE_HERO]
    heroes = {}
    for name, block in blocks.items():
        # A hero file lists only its overrides; without the base the rest reads as missing.
        merged = {**base, **block}
        if name == BASE_HERO or merged["Enabled"] != "1":
            continue
        heroes[name.removeprefix("npc_dota_hero_")] = {
            "primary": PRIMARY[merged["AttributePrimary"]],
            "attack_type": ATTACK_TYPE[merged["AttackCapabilities"]],
            **{field: _number(merged[key]) for field, key in NUMERIC_FIELDS.items()},
        }
    return dict(sorted(heroes.items(), key=lambda pair: pair[1]["id"]))


def percentiles(values: list[float]) -> tuple[float, float, float]:
    """p10, median and p90. "lower" returns a value of a real hero, not a mix of two."""
    low, mid, high = np.percentile(values, [10, 50, 90], method="lower")
    return float(low), float(mid), float(high)


SUMMARY = [("health_regen", 13), ("mana_regen", 13), ("mana", 7), ("damage", 19), ("move_speed", 1)]


def summary_lines(heroes: dict[str, dict[str, Any]], conv: dict[str, float]) -> list[str]:
    lines = [f"{'without items':<14} {'level':>5} {'p10':>7} {'median':>7} {'p90':>7}"]
    for stat, level in SUMMARY:
        low, mid, high = percentiles([hero_stats(h, level, conv)[stat] for h in heroes.values()])
        lines.append(f"{stat:<14} {level:>5} {low:>7.1f} {mid:>7.1f} {high:>7.1f}")
    return lines


def download_hero_blocks(ref: str) -> dict[str, dict[str, Any]]:
    index = download(f"{HEROES_DIR}/npc_heroes.txt", ref).decode("utf-8-sig")
    paths = re.findall(r'^#base\s+"([^"]+)"', index, re.MULTILINE)
    with ThreadPoolExecutor(8) as pool:
        files = list(
            pool.map(lambda p: download(f"{HEROES_DIR}/{p}", ref).decode("utf-8-sig"), paths)
        )
    blocks: dict[str, dict[str, Any]] = {}
    for text in files:
        root = parse_vdf(text)["DOTAHeroes"]
        blocks.update({k: v for k, v in root.items() if isinstance(v, dict)})
    return blocks


def dump(heroes: dict[str, dict[str, Any]]) -> str:
    """One hero per line: a patch diff then shows which heroes changed."""
    rows = [f"  {json.dumps(name)}: {json.dumps(hero)}" for name, hero in heroes.items()]
    return "{\n" + ",\n".join(rows) + "\n}\n"


def main() -> None:
    args = parse_args("Fetch hero base stats of a patch")
    require_patch(args.version, args.ref)
    heroes = build_heroes(download_hero_blocks(args.ref))
    output = DATA_DIR / f"heroes_{args.version}.json"
    output.write_text(dump(heroes), encoding="utf-8")
    logger.info("%d heroes -> data/%s\n", len(heroes), output.name)
    logger.info("\n".join(summary_lines(heroes, load_conversions(args.version))))


if __name__ == "__main__":
    main()
