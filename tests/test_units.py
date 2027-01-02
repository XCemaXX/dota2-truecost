"""Units of item stats: the data file and the way it is made."""

import json
from pathlib import Path

import pytest

from facts.window import read_patches
from tools.fetch_units import (
    FLAT,
    PERCENT,
    UNKNOWN,
    apply_manual_units,
    item_units,
    shop_item_stats,
    stat_block,
)


@pytest.fixture(scope="module")
def units(project_root: Path) -> dict:
    _, version = read_patches()
    return json.loads((project_root / "data" / f"units_{version}.json").read_text("utf-8"))


def test_every_item_stat_has_an_entry(units: dict):
    stats = shop_item_stats(read_patches()[1])
    assert not [item for item, names in stats.items() if set(names) != set(units.get(item, {}))]


# From the datafeed of Valve, patch 7.41e: the same key with opposite units.
@pytest.mark.parametrize(
    ("item_id", "stat", "unit"),
    [
        ("item_boots", "bonus_movement_speed", FLAT),
        ("item_manta", "bonus_movement_speed", PERCENT),
        ("item_phase_boots", "phase_movement_speed", PERCENT),
        ("item_mask_of_madness", "berserk_slow_resist", PERCENT),
        ("item_mask_of_madness", "berserk_bonus_attack_speed", FLAT),
    ],
)
def test_units_match_datafeed(units: dict, item_id: str, stat: str, unit: str):
    assert units[item_id][stat] == unit


def test_stat_block_holds_lines_of_stats_only():
    prefix = "dota_tooltip_ability_item_x_"
    tokens = {
        prefix + "evasion": "%+$evasion",
        prefix + "damage": "+$damage",
        prefix + "slow": "%MOVEMENT SLOW:",
    }
    assert stat_block("item_x", ["evasion", "Damage", "slow", "time"], tokens) == [
        "evasion",
        "Damage",
    ]


def test_unit_sources():
    prefix = "dota_tooltip_ability_item_x_"
    tokens = {
        prefix + "evasion": "%+$evasion",
        prefix + "damage": "+$damage",
        prefix + "description": "Slows by %slow_melee%%% for %time% s. %both% or %both%%%.",
        prefix + "lore": "%secret%%%",
    }
    stats = ["evasion", "damage", "slow_melee", "slow_ranged", "time", "both", "secret"]
    assert item_units("item_x", stats, tokens) == {
        "evasion": PERCENT,
        "damage": FLAT,
        "slow_melee": PERCENT,
        "slow_ranged": PERCENT,
        "time": FLAT,
        "both": UNKNOWN,
        "secret": UNKNOWN,
    }


def test_manual_unit_fills_only_unknown():
    units = {"item_x": {"a": UNKNOWN, "b": FLAT}}
    apply_manual_units(units, {"item_x": {"a": PERCENT}})
    assert units == {"item_x": {"a": PERCENT, "b": FLAT}}
    for stat in ("b", "gone"):
        with pytest.raises(SystemExit):
            apply_manual_units(units, {"item_x": {stat: PERCENT}})
