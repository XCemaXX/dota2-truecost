"""Records of effective_costs.json that the page generators read."""

import json
import re
from pathlib import Path

import pytest

from facts.window import read_patches
from output.common import position
from output.details import HERO_TYPES, badges, details

GROUP_TYPES = {"passive", "active", "aura", "unpriced", "ignored", "risk"}


@pytest.fixture(scope="module")
def items(effective_costs: list) -> dict[str, dict]:
    return {item["id"]: item for item in effective_costs}


def rows(item: dict, *kinds: str) -> list[dict]:
    groups = [g for g in item["stat_groups"] if not kinds or g["group_type"] in kinds]
    return [row for group in groups for row in group["stats"]]


def gold(item: dict, concept: str, *kinds: str) -> list[float]:
    return [r["total_value"] for r in rows(item, *kinds) if r.get("concept") == concept]


@pytest.mark.parametrize("name", ["axioms_table", "items_table", "interactive_chart"])
def test_page_exists(project_root: Path, name: str):
    assert (project_root / "output" / f"{name}.html").exists()


def test_most_undervalued_item_is_first(effective_costs: list):
    shifts = [item["difference_pct"] for item in effective_costs]
    assert shifts == sorted(shifts, reverse=True)


def test_groups_sum_to_the_cost(effective_costs: list):
    for item in effective_costs:
        assert {g["group_type"] for g in item["stat_groups"]} <= GROUP_TYPES
        total = pytest.approx(item["effective_cost"], abs=0.1)
        assert sum(g["total_value"] for g in item["stat_groups"]) == total, item["id"]
        assert sum(r["total_value"] for r in item["stat_breakdown"]) == total, item["id"]


def test_rows_without_a_price_cost_nothing(effective_costs: list):
    for item in effective_costs:
        without = [r for r in rows(item) if r.get("type") == "info"] + rows(item, "ignored")
        assert all(row["total_value"] == 0 for row in without)
        assert item["ability_not_evaluated"] == any(r.get("type") == "info" for r in rows(item))


def test_no_stat_in_the_groups_of_abilities_twice(effective_costs: list):
    for item in effective_costs:
        names = [(r["stat"], r["display_name"]) for r in rows(item, "passive", "active", "aura")]
        assert len(names) == len(set(names)), item["id"]


def test_active_and_passive_groups(items: dict):
    mask = items["item_mask_of_madness"]
    assert gold(mask, "lifesteal", "passive") and gold(mask, "attack_damage", "passive")
    assert gold(mask, "attack_speed", "active") and gold(mask, "move_speed", "active")
    (berserk,) = [g for g in mask["stat_groups"] if g["group_type"] == "active"]
    assert berserk["cooldown"] > 0 and berserk["duration"] > 0
    assert items["item_vladmir"]["stat_groups"][1]["group_type"] == "aura"


@pytest.mark.parametrize(
    "item, concept",
    [
        ("item_mask_of_madness", "armor"),
        ("item_mask_of_madness", "silence"),
        ("item_armlet", "health_regen"),
        ("item_ghost", "magic_resistance"),
        ("item_soul_ring", "heal"),
    ],
)
def test_penalty_is_negative(items: dict, item: str, concept: str):
    assert min(gold(items[item], concept, "active")) < 0


def test_item_that_drops_on_death(items: dict):
    rapier = items["item_rapier"]
    assert [r["total_value"] for r in rows(rapier, "risk")] == [-rapier["real_cost"]]


def test_text_shows_the_value_of_a_key(effective_costs: list):
    assert not [i["id"] for i in effective_costs if "{" in i["comment"]]


def test_ability_without_a_price_is_listed(items: dict):
    assert [r for r in rows(items["item_mjollnir"], "unpriced") if r.get("type")]


def test_text_of_an_effect_reaches_the_page(items: dict):
    texts = [r["text"] for r in rows(items["item_magic_stick"]) if r.get("text")]
    assert any("charge" in text for text in texts)
    assert not [i for i in items if any("{" in r.get("text", "") for r in rows(items[i]))]


def test_stats_only(items: dict):
    """By hand: Force Staff is 10 intellect and 175 health, its push is not a stat."""
    staff = items["item_force_staff"]
    whole, push = staff["effective_cost"], gold(staff, "displacement")
    assert staff["stats"]["effective_cost"] == pytest.approx(whole - sum(push), abs=0.02)
    left = staff["real_cost"] - staff["stats"]["effective_cost"]
    assert staff["stats"]["price_minus_stats"] == pytest.approx(left)
    # Both are stats of the tooltip that the rule keeps under an ability.
    for name in ("item_power_treads", "item_octarine_core"):
        assert items[name]["stats"]["candle"] == items[name]["candle"]
    assert not items["item_blink"]["stats"]["has_stats"]
    # The loss on death is not a stat.
    rapier = items["item_rapier"]
    assert rapier["stats"]["effective_cost"] == gold(rapier, "attack_damage", "passive")[0]


def test_stat_without_a_price_makes_the_stats_incomplete(items: dict):
    assert items["item_aether_lens"]["stats"]["without_price"] == ["cast_range_bonus"]
    # Nullify is an ability, so its part without a price does not touch the stats.
    nullifier = items["item_nullifier"]
    assert nullifier["ability_not_evaluated"] and not nullifier["stats"]["without_price"]


def test_not_checked_item_has_a_mark(items: dict):
    item = items["item_blink"]
    assert "not checked" not in badges(item)
    assert "not checked" in badges({**item, "not_checked": True})


@pytest.fixture(scope="module", params=["interactive_chart", "items_table"])
def page(request: pytest.FixtureRequest, project_root: Path) -> str:
    return (project_root / "output" / f"{request.param}.html").read_text("utf-8")


def test_item_with_a_part_without_a_price_is_not_in_the_ranking(page: str, items: dict):
    def groups(view: str) -> dict[str, str]:
        return dict(re.findall(rf'data-id="(\w+)".*?data-{view}-group="(\w+)"', page))

    part = {name for name, item in items.items() if item["ability_not_evaluated"]}
    assert {n for n, g in groups("all").items() if g == "part"} == part
    assert {n for n, g in groups("all").items() if g == "ranked"} == set(items) - part
    stats = groups("stats")
    assert (stats["item_aether_lens"], stats["item_nullifier"]) == ("part", "ranked")
    assert (stats["item_blink"], stats["item_tranquil_boots"]) == ("none", "none")


def test_page_holds_the_candle_of_both_views(page: str, items: dict):
    assert "100% is neither the norm nor the goal" in page
    row = re.search(r'data-id="item_basher"[^>]*>', page)
    assert row
    names = {
        "low": "whisker_low",
        "bottom": "body_low",
        "middle": "middle",
        "top": "body_high",
        "high": "whisker_high",
    }
    basher = items["item_basher"]
    for view, candle in (("all", basher["candle"]), ("stats", basher["stats"]["candle"])):
        for name, key in names.items():
            assert f'data-{view}-{name}="{candle[key]}"' in row[0]
    for view, types in (("all", basher), ("stats", basher["stats"])):
        for name in ("strength", "agility", "intellect", "universal"):
            assert f'data-{view}-{name}="{types["by_hero_type"][name]}"' in row[0]


def test_chart_starts_with_the_mean(project_root: Path):
    chart = (project_root / "output" / "interactive_chart.html").read_text("utf-8")
    assert re.search(r'id="mode"><option value="(\w+)"', chart)[1] == "middle"  # type: ignore[index]


def test_small_candle_of_the_table(project_root: Path, items: dict):
    table = (project_root / "output" / "items_table.html").read_text("utf-8")
    row = re.search(r'<tr class="item"[^>]*data-id="item_basher".*?</tr>', table, re.DOTALL)
    assert row
    candle = items["item_basher"]["candle"]
    # The axis ends at 300%.
    left, right = candle["body_low"] / 3, 100 - candle["body_high"] / 3
    assert f'class="body" style="left:{left:.2f}%;right:{right:.2f}%"' in row[0]
    assert f'<td class="price">{items["item_basher"]["real_cost"]} g</td>' in row[0]


def test_details_of_an_item(items: dict):
    html = details(items["item_orchid"])
    for name, value in items["item_orchid"]["by_hero_type"].items():
        assert f"<td>{HERO_TYPES[name]}</td><td>{value:.0f}%</td>" in html
    assert items["item_orchid"]["candle_causes"][0]["name"] in html
    assert "at which the item is usually bought" in html
    rare = next(i for i in items.values() if i["hero_level_is_usual"])
    assert "few purchases" in details(rare)
    assert "Pushes a hero." in details(items["item_force_staff"])
    assert "what a buyer pays" in details(items["item_force_staff"])
    # Six keys with one reason show it once.
    hammer = details(items["item_mjollnir"])
    assert hammer.count("Works when enemies hit the shielded hero") == 1
    # Only stats: there is nothing else to pay for.
    assert "Price minus stats" not in details(items["item_eagle"])


def test_best_heroes_have_a_name(items: dict):
    """The attack type counts too: Echo Strike and the block of Vanguard are for melee heroes."""
    expected = {
        "item_ogre_axe": "strength",
        "item_echo_sabre": "strength, melee",
        "item_hurricane_pike": "agility or universal, ranged",
        "item_kaya": "intelligence, ranged",
        "item_vanguard": "melee",
        "item_greater_crit": "various",
        "item_radiance": "all heroes",
    }
    assert {name: items[name]["best_heroes"] for name in expected} == expected
    # Without Echo Strike the attack type does not matter.
    assert items["item_echo_sabre"]["stats"]["best_heroes"] == "strength"


def test_item_that_sets_a_price(items: dict):
    assert items["item_broadsword"]["sets_price"] and not items["item_basher"]["sets_price"]


def test_site_knows_which_pair_has_a_report(project_root: Path):
    patches = json.loads((project_root / "docs" / "patches.json").read_text("utf-8"))
    previous, current = read_patches()
    assert patches["reports"][current] == previous
    for patch in patches["reports"]:
        assert (project_root / "docs" / f"patch_{patch}" / "changes.js").exists()


def test_position_of_the_candle():
    def at(low: float, high: float) -> str:
        return position({"whisker_low": low, "whisker_high": high})

    assert (at(101, 150), at(90, 110), at(50, 99)) == ("above", "crosses", "below")
    assert at(100, 100) == "crosses"
