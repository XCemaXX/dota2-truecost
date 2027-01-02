"""
Checks of the hero data and of the attribute conversions.
"""

import json
from dataclasses import replace
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest
import yaml

from facts.heroes import Heroes, hero_stats, load_conversions, load_heroes, load_purchases
from facts.window import DATA_DIR, read_patches
from tools.fetch_heroes import NUMERIC_FIELDS, build_heroes

# dota2.com/datafeed/herodata, 2026-12-30, patch 7.42a. The feed adds attribute bonuses itself,
# except the damage of universal heroes.
HERODATA = {
    "antimage": (620, 3.6000001, 219, 0.6, 6.166667, 54, 58),
    "axe": (700, 4.5, 291, 0.90000004, 3, 56, 60),
    "crystal_maiden": (540, 1.95, 315, 1, 2.6666667, 48, 54),
    "zuus": (620, 2.3500001, 351, 1.15, 2.8333335, 52, 68),
    "bane": (660, 2.55, 351, 1.15, 3.8333335, 24, 30),
}

# Zero in the hero's own file, not a lost field.
REAL_ZEROS = {
    "tiny": {"agi", "agi_gain"},
    "ogre_magi": {"int", "int_gain"},
    "medusa": {"str", "str_gain"},
    "huskar": {"int_gain", "mana"},
}


@pytest.fixture(scope="module")
def heroes(project_root: Path) -> dict:
    _, version = read_patches()
    return json.loads((project_root / "data" / f"heroes_{version}.json").read_text("utf-8"))


def test_every_hero_has_base_stats(heroes: dict):
    assert len(heroes) > 100
    nonzero = ["str", "agi", "int", "str_gain", "agi_gain", "int_gain", "damage_min", "damage_max"]
    nonzero += ["move_speed", "attack_time", "attack_speed", "attack_range", "health", "mana"]
    zeros = {name: {f for f in nonzero if h[f] <= 0} for name, h in heroes.items()}
    assert {name: fields for name, fields in zeros.items() if fields} == REAL_ZEROS
    assert {h["attack_type"] for h in heroes.values()} == {"melee", "ranged"}
    assert {h["primary"] for h in heroes.values()} == {"str", "agi", "int", "universal"}


@pytest.mark.parametrize("name", HERODATA)
def test_conversions_reproduce_herodata(project_root: Path, name: str):
    data = json.loads((project_root / "data" / "heroes_7.42a.json").read_text("utf-8"))
    conv = load_conversions("7.42a") | {"damage_per_attribute_universal": 0.0}
    stats = hero_stats(data[name], 1, conv)
    *expected, damage_min, damage_max = HERODATA[name]
    fields = ("health", "health_regen", "mana", "mana_regen", "armor")
    assert [stats[f] for f in fields] == pytest.approx(expected, abs=1e-5)
    assert stats["damage"] == pytest.approx((damage_min + damage_max) / 2)


def test_conversions_of_each_patch():
    old, new = load_conversions("7.41e"), load_conversions("7.42")
    assert new == load_conversions("7.42a")
    changed = {name: (old[name], new[name]) for name in old if old[name] != new[name]}
    assert changed == {"health_per_str": (22, 20), "magic_resistance_pct_per_int": (0.1, 0.125)}
    with pytest.raises(ValueError, match="no value for 7.19"):
        load_conversions("7.19")


def test_universal_hero_gets_damage_from_all_attributes(heroes: dict):
    bane = heroes["bane"]
    attributes = bane["str"] + bane["agi"] + bane["int"]
    base = (bane["damage_min"] + bane["damage_max"]) / 2
    conv = load_conversions("7.42a")
    expected = base + attributes * conv["damage_per_attribute_universal"]
    assert hero_stats(bane, 1, conv)["damage"] == pytest.approx(expected)


def test_hero_inherits_base_and_disabled_heroes_are_dropped():
    base = {key: "1" for key in NUMERIC_FIELDS.values()} | {
        "Enabled": "0",
        "AttributePrimary": "DOTA_ATTRIBUTE_STRENGTH",
        "AttackCapabilities": "DOTA_UNIT_CAP_RANGED_ATTACK",
        "StatusMana": "75",
    }
    blocks = {
        "npc_dota_hero_base": base,
        "npc_dota_hero_dummy": {"HeroID": "9"},
        "npc_dota_hero_x": {"Enabled": "1", "StatusManaRegen": "0.5"},
    }
    heroes = build_heroes(blocks)
    assert list(heroes) == ["x"]
    assert heroes["x"]["mana"] == 75
    assert heroes["x"]["mana_regen"] == 0.5


def test_xp_tables_match_totals_from_patch_notes(project_root: Path):
    tables = yaml.safe_load((project_root / "data" / "xp_per_level.yaml").read_text("utf-8"))
    assert {patch: sum(steps) for patch, steps in tables.items()} == {"7.41": 64400, "7.42": 66600}
    assert {len(steps) for steps in tables.values()} == {29}


def test_level_of_a_rare_item_is_the_usual_one(tmp_path: Path):
    rows = {"item_a": (500, 9), "item_b": (100, 12), "item_c": (900, 20), "item_rare": (99, 28)}
    table = {item: {"n": n, "minute": 10, "level": level} for item, (n, level) in rows.items()}
    (tmp_path / "purchase_levels_7.42.json").write_text(json.dumps(table))
    (tmp_path / "purchase_levels_7.43.json").write_text("{}")
    found = Heroes({}, {}, {i: p.level for i, p in load_purchases(tmp_path, "7.42a").items()})
    assert [found.level(item) for item in ("item_a", "item_rare", None)] == [9, 12, 12]


def test_usual_items_give_attributes_by_the_type_of_the_hero():
    """10 strength is damage for a strength hero, a part of it for a universal one, nothing for a mage."""
    files = load_heroes(DATA_DIR, ("7.41e", "7.42a"))
    conv = files.conversions["7.42a"]
    one = replace(files, items={1: {"str": 10.0, "damage": 5.0}})
    bare = replace(files, items={})
    for primary, share in (
        ("str", conv["damage_per_primary_attribute"]),
        ("universal", conv["damage_per_attribute_universal"]),
        ("int", 0),
    ):
        hero = next(h for h in files.heroes.values() if h["primary"] == primary)
        # Above the last known level the last row stands.
        added = {k: v - bare.stats(9, hero)[k] for k, v in one.stats(9, hero).items()}
        assert added["damage"] == pytest.approx(5 + 10 * share)
        assert added["main_damage"] == pytest.approx(10 * share)
        assert added["str"] == pytest.approx(10)


def test_table_of_items_starts_at_level_one():
    """The first experience step leads to level 2."""
    path = DATA_DIR.parent / "research/queries/hero_items.py"
    spec = spec_from_file_location("hero_items", path)
    assert spec and spec.loader
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.time_of_level([0, 500], [250, 250]) == {1: 0.0, 2: 150.0, 3: 300.0}
