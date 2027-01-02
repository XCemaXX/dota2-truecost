"""Neutral items: levels, tiers, and that they never touch the shop."""

import re
import shutil

import pytest

from engine.evaluate import owned_by
from facts.heroes import Purchase
from facts.neutral import Enchantment, NeutralItem, Tier, hero_level, neutral_window
from output.neutral_table import Axis, generate_neutral_table
from pipeline.model import ROOT, Model, load_model
from pipeline.neutral import Neutrals, load_neutrals
from report.neutral import neutral_records
from report.snapshots import snapshot


@pytest.fixture(scope="module")
def shop() -> Model:
    return load_model()


@pytest.fixture(scope="module")
def neutrals(shop: Model) -> Neutrals:
    return load_neutrals(shop)


@pytest.fixture(scope="module")
def records(neutrals: Neutrals) -> dict:
    return {r["id"]: r for r in neutral_records(neutrals)}


def test_shop_does_not_see_neutral_items(shop: Model, records: dict):
    alone = load_model()
    for patch in shop.window.patches:
        assert snapshot(shop, patch) == snapshot(alone, patch)
    assert not {r["source"] for r in records.values()} & {*shop.items(shop.window.current.patch)}


def test_an_enchantment_has_the_numbers_of_its_tier(neutrals: Neutrals):
    items = neutrals.window.current.items
    health = [items[f"item_enhancement_brawny@{t}"].keys["health_bonus"].value for t in (1, 2, 3)]
    assert health == [110, 170, 230]
    # The first level of this one comes in the second tier.
    assert items["item_enhancement_nimble@2"].keys["bonus_damage"].value == 12


def test_a_missing_level_is_an_error(shop: Model):
    tier = Tier(1, 0, (), {})
    item = NeutralItem("item_x@1", "item_enhancement_crude", tier, Enchantment(3, ("global",)))
    with pytest.raises(ValueError, match="no value for level 3"):
        neutral_window(shop.window, {item.id: item}, {"item_a": Purchase(0, 1)})


def test_hero_level_is_the_median_of_the_nearest_purchases():
    bought = {str(m): Purchase(m, m // 2) for m in range(1, 41)}
    assert hero_level(20, bought) == 10
    # No purchases are near this minute, the latest ones stand for it.
    assert hero_level(60, bought) == 18


def test_hero_level_grows_with_the_tier(neutrals: Neutrals):
    levels = {i.tier.number: neutrals.window.heroes.level(i.id) for i in neutrals.items.values()}
    assert [levels[n] for n in sorted(levels)] == sorted(set(levels.values()))


def test_a_bonus_of_a_higher_tier_is_not_shown(records: dict):
    def rows(item: str) -> list[str]:
        return [r["stat"] for g in records[item]["stat_groups"] for r in g["stats"]]

    assert rows("item_enhancement_tough@1") == ["bonus_damage"]
    assert not records["item_enhancement_tough@1"]["part_without_price"]
    assert "knockback_resist" in rows("item_enhancement_tough@3")
    assert records["item_enhancement_tough@3"]["part_without_price"]


def test_rows_sum_to_the_value(records: dict):
    for record in records.values():
        total = sum(row["total_value"] for g in record["stat_groups"] for row in g["stats"])
        assert total == pytest.approx(record["value"], abs=0.05), record["id"]


def test_universal_heroes_get_every_attribute_of_evolved(records: dict):
    by_type = records["item_enhancement_evolved@4"]["by_hero_type"]
    assert by_type["universal"] > by_type["strength"]


def test_page_has_every_item_once(tmp_path, records: dict):
    path = tmp_path / "neutral_items.html"
    generate_neutral_table([*records.values()], "1.0", path)
    html = path.read_text("utf-8")
    assert len(re.findall(r'<tr class="item"', html)) == len(records)
    assert html.index("<h2>Artifacts") < html.index("<h2>Enchantments")
    assert not re.search(r"\bnan\b", html)


def test_axis_holds_negative_values():
    axis = Axis([{"whisker_low": -3000.0, "whisker_high": 2500.0}])
    assert 0 <= axis.x(-3000) < axis.x(0) < axis.x(2500) <= 100


def test_only_heroes_that_can_get_an_enchantment_are_counted(neutrals: Neutrals, records: dict):
    hulking = records["item_enhancement_hulking@4"]
    assert hulking["pools"] == ["strength"]
    assert list(hulking["by_hero_type"]) == ["strength"]
    assert hulking["by_hero_type"]["strength"] == hulking["value"]
    owners = neutrals.result("item_enhancement_brawny@1").owners
    assert {o.hero["primary"] for o in owners} == {"str", "agi"}
    everybody = neutrals.result("item_enhancement_vital@1").owners
    assert sum(o.count for o in everybody) == len(neutrals.window.heroes.heroes)
    assert records["item_enhancement_vital@1"]["pools"] == []


def test_shown_amounts_are_those_of_valve(neutrals: Neutrals, records: dict):
    amounts = [
        (e.effect.concept, e.amount) for e in neutrals.result("item_enhancement_brawny@3").effects
    ]
    assert amounts == [
        ("health", pytest.approx(230)),
        ("health_regen", pytest.approx(8)),
        ("lifesteal", pytest.approx(16)),
    ]


def test_a_pair_keeps_its_two_sides(shop: Model):
    whole = shop.result("item_power_treads", shop.window.current.patch)
    part = owned_by(whole, ["agi"])
    speed, old = part.effects[0], whole.effects[0]
    assert speed.effect.concept == "move_speed"
    assert speed.melee.amount == pytest.approx(old.melee.amount)
    assert speed.ranged.amount == pytest.approx(old.ranged.amount)


def test_axis_of_a_tier_without_prices():
    assert Axis([]).marks()


def test_a_new_item_waits_for_its_rule(shop: Model, tmp_path, caplog):
    for folder in ("rules", "assumptions"):
        shutil.copytree(ROOT / folder, tmp_path / folder, ignore=shutil.ignore_patterns(".*"))
    (tmp_path / "rules" / "neutral" / "tier_4.yaml").unlink()
    found = load_neutrals(shop, tmp_path)
    assert "item_fallen_sky" not in found.items and "item_imp_claw" in found.items
    assert "without a rule" in caplog.text and "item_fallen_sky" in caplog.text
    assert neutral_records(found)


def test_every_neutral_item_of_this_patch_has_a_rule(neutrals: Neutrals):
    assert {*neutrals.items} == {*neutrals.window.current.items}
