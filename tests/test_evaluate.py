"""Gold computed by hand from the prices in small_world."""

import json
from pathlib import Path

import pytest

from engine.evaluate import evaluate_item
from engine.prices import Price, PriceContext
from tests.small_world import HEROES, World, item, price, stats

KEYS = {"AbilityCooldown": 20, "power": 30, "lasts": 5, "chance": 25}


def gold(root: Path, effect: str, keys: dict = KEYS, percent: tuple[str, ...] = ("chance",)):
    """Gold of one effect: melee, ranged, mean."""
    skips = [f"{{keys: [{k}], reason: other, note: n}}" for k in keys if k not in effect]
    skip = f"\nskip: [{', '.join(skips)}]" if skips else ""
    result = World(root, item(f"effects:\n  - {{{effect}}}{skip}"), {"item_a": keys}, None, percent)
    priced = result.result().effects[0]
    return priced.melee_gold, priced.ranged_gold, priced.gold


@pytest.mark.parametrize(
    "when, unit, expected",
    [
        ("{cast: AbilityCooldown, lasts: lasts}", "flat", 30 * 5 / 20 * 100),
        ("{cast: AbilityCooldown}", "flat", 30 / 20 * 100),
        ("{attack: chance}", "flat", 30 * 0.25 * 100),
        ("{toggle: half_time}", "flat", 30 * 0.4 * 100),
        ("{toggle: 1 - half_time}", "flat", 30 * 0.6 * 100),
        ("once, note: n", "flat", 30 * 100),
        ("always", "flat", 30 * 100),
    ],
)
def test_each_kind_of_time(tmp_path, when, unit, expected):
    effect = f"benefit: armor, unit: {unit}, amount: power, to: self, when: {when}"
    assert gold(tmp_path, effect) == pytest.approx((expected,) * 3)


def test_seconds_of_a_disable_are_a_share_of_the_cooldown(tmp_path):
    effect = "benefit: silence, unit: s, amount: power, to: enemy, when: {cast: AbilityCooldown}"
    assert gold(tmp_path, effect)[2] == pytest.approx(30 / 20 * 1000)


def test_pair_in_the_amount_and_in_the_chance(tmp_path):
    keys = {"hit_melee": 10, "hit_ranged": 6, "odds_melee": 20, "odds_ranged": 50}
    effect = (
        "benefit: armor, unit: flat, amount: {melee: hit_melee, ranged: hit_ranged}, to: self, "
        "when: {attack: {melee: odds_melee, ranged: odds_ranged}}"
    )
    melee, ranged = 10 * 0.2 * 100, 6 * 0.5 * 100
    got = gold(tmp_path, effect, keys, ("odds_melee", "odds_ranged"))
    assert got == pytest.approx((melee, ranged, (melee + ranged) / 2))


def test_empty_side_of_a_pair_gives_nothing(tmp_path):
    effect = (
        "benefit: armor, unit: flat, amount: {melee: null, ranged: power}, to: self, when: always"
    )
    assert gold(tmp_path, effect) == pytest.approx((0, 3000, 1500))


def test_melee_share_comes_from_the_heroes(tmp_path):
    rules = stats("benefit: armor, unit: flat, amount: {melee: a, ranged: null}")
    world = World(tmp_path, rules, {"item_a": {"a": 10}})
    names = {"strong": HEROES["strong"], "smart": HEROES["smart"], "quick": HEROES["quick"]}
    world.write("data/heroes_1.10.json", json.dumps(names))
    result = world.result()
    assert result.total == pytest.approx(10 * 100 / 3)
    assert (result.melee_total, result.ranged_total) == (1000, 0)


def test_cost_is_negative(tmp_path):
    effect = "cost: health_regen, unit: flat, amount: power, to: self, when: {toggle: half_time}"
    assert gold(tmp_path, effect)[2] == pytest.approx(-30 * 0.4 * 20)


def test_ability_exists(tmp_path):
    effect = "benefit: invisibility, unit: flat, amount: 1, to: self, when: once, note: n"
    assert gold(tmp_path, effect)[2] == pytest.approx(1300)


def test_effect_replaces_when_and_to_and_adds_times(tmp_path):
    body = """
to: enemies
when: {cast: AbilityCooldown}
times: [discount, aura_avg_targets]
effects:
  - {benefit: armor, unit: flat, amount: power}
  - {benefit: armor, unit: flat, amount: extra, when: always, times: [half_time]}
"""
    keys = {"AbilityCooldown": 20, "power": 30, "extra": 7}
    first, second = World(tmp_path, item(body), {"item_a": keys}).result().effects
    assert first.gold == pytest.approx(30 / 20 * 0.5 * 1.5 * 100)
    assert second.gold == pytest.approx(7 * 0.5 * 1.5 * 0.4 * 100)
    assert second.melee.text == "7 x 0.5 discount x 1.5 aura_avg_targets x 0.4 half_time"


def test_effect_replaces_the_receiver(tmp_path):
    body = (
        "to: self\nwhen: always\neffects:\n  - {benefit: armor, unit: flat, amount: a, to: enemy}"
    )
    (one,) = World(tmp_path, item(body), {"item_a": {"a": 1}}).result().effects
    assert one.effect.to == "enemy"


def test_own_effects_beside_a_shared_ability(tmp_path):
    ability = "when: {cast: AbilityCooldown}\nto: enemy\neffects:\n" + (
        "  - {benefit: spell_damage, unit: flat, amount: hit}\n"
    )
    body = "use: blast\nuntil: 1.0\neffects:\n  - {benefit: armor, unit: flat, amount: a}"
    keys = {"hit": 100, "a": 4, "AbilityCooldown": 10}
    new = {"item_a": {"b": 1}}
    rules = item(body) + "  stats:\n    - {benefit: armor, unit: flat, amount: b, since: 1.10}\n"
    world = World(tmp_path, rules, new, {"item_a": keys}, abilities__blast=ability)
    shared, own = world.result(patch="1.0").effects
    assert (own.effect.to, own.gold) == ("enemy", pytest.approx(4 / 10 * 100))
    assert [e.effect.concept for e in world.result().effects] == ["armor"]


def test_share_of_ranged_allies(tmp_path):
    rules = stats("benefit: armor, unit: flat, amount: a * ranged_share")
    world = World(tmp_path, rules, {"item_a": {"a": 8}})
    world.write("data/heroes_1.10.json", json.dumps({k: HEROES[k] for k in ("strong", "smart")}))
    assert world.result().total == pytest.approx(8 * 0.5 * 100)


def test_item_that_drops_on_death_loses_its_cost(tmp_path):
    rules = stats("benefit: armor, unit: flat, amount: a")
    result = World(tmp_path, rules, {"item_a": {"a": 3, "ItemKillable": 0}}).result()
    assert (result.drop_risk, result.total) == (-1000, 3 * 100 - 1000)
    assert result.melee_total == result.ranged_total == result.total


def test_own_assumption_moves_one_item_and_no_price(tmp_path):
    row = "- {benefit: armor, unit: flat, amount: power, to: self, when: {toggle: half_time}}"
    own = "  assumptions:\n    half_time: {mid: 0.1, kind: fact, why: w}\n"
    rules = item(f"effects:\n  {row}") + own + item(f"effects:\n  {row}", "item_b")
    world = World(tmp_path, rules, {"item_a": {"power": 30}, "item_b": {"power": 30}})
    seen = []

    def spy(concept: str, unit: str, context: PriceContext) -> Price:
        seen.append((context.patch, context.values["half_time"]))
        return price(concept, unit, context)

    rules_ = world.load()
    a = evaluate_item(rules_, world.window, "1.10", "item_a", spy)
    b = evaluate_item(rules_, world.window, "1.10", "item_b", spy, price_patch="1.0")
    assert (a.total, b.total) == pytest.approx((300, 1200))
    assert set(seen) == {("1.10", 0.4), ("1.0", 0.4)}


def test_shared_ability_reads_the_numbers_of_each_item(tmp_path):
    ability = "when: {cast: AbilityCooldown}\nto: enemy\neffects:\n" + (
        "  - {benefit: spell_damage, unit: flat, amount: hit}\n"
    )
    rules = item("use: blast") + item("use: blast", "item_b")
    items = {
        "item_a": {"hit": 100, "AbilityCooldown": 10},
        "item_b": {"hit": 60, "AbilityCooldown": 20},
    }
    world = World(tmp_path, rules, items, abilities__blast=ability)
    assert world.result("item_a").total == pytest.approx(100 / 10 * 8)
    assert world.result("item_b").total == pytest.approx(60 / 20 * 8)
    assert world.result("item_b").effects[0].effect.ability == "Use"


def test_family_has_one_rule_and_own_numbers(tmp_path):
    rules = stats("benefit: armor, unit: flat, amount: a").replace(
        "  checked_by", "  also: [item_b]\n  checked_by"
    )
    world = World(tmp_path, rules, {"item_a": {"a": 1}, "item_b": {"a": 4}})
    assert world.result("item_a").total == 100
    assert world.result("item_b").total == 400
    assert world.result("item_b").rule.item == "item_b"
