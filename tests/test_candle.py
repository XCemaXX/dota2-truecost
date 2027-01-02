"""The candle: hand-computed whiskers in a small world, and the invariants on the real items."""

import json
from dataclasses import replace
from math import hypot
from pathlib import Path
from types import SimpleNamespace

import pytest

from engine.candle import Candle, body, candle
from engine.evaluate import OwnerResult, evaluate_item, part_of
from engine.prices import Buyer, price_context
from pipeline.model import Model, load_model
from tests.small_world import World, item, price, stats

TEN_HEROES = 10


def small(world: World) -> Candle:
    rules = world.load()
    own = rules.items["1.10"]["item_a"].assumptions

    def evaluate(changed):
        return evaluate_item(rules, world.window, "1.10", "item_a", price, changed=changed)

    return candle(evaluate, {**rules.assumptions, **own})


def test_whiskers_add_up_by_the_root_of_squares(tmp_path: Path):
    row = "benefit: armor, unit: flat, amount: a, to: enemies, when: {toggle: half_time}"
    rules = item(f"effects:\n  - {{{row}, times: [aura_avg_targets]}}")
    got = small(World(tmp_path, rules, {"item_a": {"a": 10}}))
    # 10 x 100 gold; targets 1 / 1.5 / 2, share of the time 0.1 / 0.4 / 0.5
    middle = 1000 * 1.5 * 0.4
    assert got.body_low == got.middle == got.body_high == pytest.approx(middle)
    assert got.whisker_low == pytest.approx(middle - hypot(1000 * 0.4 * 0.5, 1000 * 1.5 * 0.3))
    assert got.whisker_high == pytest.approx(middle + hypot(1000 * 0.4 * 0.5, 1000 * 1.5 * 0.1))
    assert [c.assumption.name for c in got.causes] == ["half_time", "aura_avg_targets"]


def test_own_assumption_hides_the_shared_one(tmp_path: Path):
    row = "benefit: armor, unit: flat, amount: a, to: self, when: {toggle: half_time}"
    own = (
        "  assumptions:\n    half_time: {low: 0.2, mid: 0.3, high: 0.3, kind: judgement, why: w}\n"
    )
    got = small(World(tmp_path, item(f"effects:\n  - {{{row}}}") + own, {"item_a": {"a": 10}}))
    assert got.values == pytest.approx((200, 300, 300, 300, 300))


def test_body_holds_real_heroes(tmp_path: Path):
    rules = stats("benefit: armor, unit: flat, amount: {melee: a, ranged: b}")
    world = World(tmp_path, rules, {"item_a": {"a": 10, "b": 4}})
    path = tmp_path / "data" / "heroes_1.10.json"
    heroes = json.loads(path.read_text())
    crowd = {f"hero_{i}": heroes["strong" if i < 9 else "smart"] for i in range(TEN_HEROES)}
    path.write_text(json.dumps(crowd))
    got = small(world)
    assert (got.body_low, got.middle, got.body_high) == pytest.approx((400, 940, 1000))


def test_part_of_an_item_has_its_own_candle(tmp_path: Path):
    rules = item(
        "effects:\n"
        "  - {benefit: armor, unit: flat, amount: a, to: self, when: {toggle: half_time}}\n"
        "  - {benefit: armor, unit: flat, amount: {melee: a, ranged: b}, to: self, when: always}"
    )
    result = World(tmp_path, rules, {"item_a": {"a": 10, "b": 4}}).result()
    second = part_of(result, [False, True])
    assert (second.melee_total, second.ranged_total, second.total) == (1000, 400, 700)
    assert candle(lambda _: second, {}).values == (400, 400, 700, 1000, 1000)
    assert part_of(result, [False, False]).total == 0
    assert part_of(replace(result, drop_risk=-1000.0), [False, True]).drop_risk == 0


def test_edges_of_the_body_are_percentiles():
    owners = [OwnerResult({}, 1, (), (), float(total)) for total in (*range(1, 10), 0, 1000)]
    result = SimpleNamespace(owners=owners, total=95.0)
    assert body(result) == (1, 9)


def test_guess_inside_a_price_moves_a_whisker(effective_costs: list):
    """Orchid: silence for 5 s, cooldown 18 s. The guess of 26 / 51 / 77 spell damage is in two parts of its price."""
    (orchid,) = [r for r in effective_costs if r["id"] == "item_orchid"]
    (cause,) = [c for c in orchid["candle_causes"] if c["assumption"] == "enemy_spell_damage"]
    spell_damage = 2000 / 30 / 0.92
    attacks_share, disabled = 0.35, 0.12
    point = spell_damage * (1 - attacks_share + disabled / (1 - disabled))
    share = 5 / 18 * 0.4 / orchid["real_cost"] * 100
    assert (cause["down"], cause["up"]) == pytest.approx(
        (25 * point * share, 26 * point * share), abs=0.01
    )


def test_item_without_guesses_has_no_candle(tmp_path: Path):
    world = World(tmp_path, stats("benefit: armor, unit: flat, amount: a"), {"item_a": {"a": 3}})
    got = small(world)
    assert got.values == (300,) * 5 and not got.causes


@pytest.fixture(scope="module")
def model() -> Model:
    return load_model()


def test_order_of_the_five_values(effective_costs: list):
    for record in effective_costs:
        low, body_low, middle, body_high, high = record["candle"].values()
        assert low <= body_low <= middle <= body_high <= high, record["id"]
        assert middle == record["efficiency_pct"], record["id"]


def test_plain_item_is_a_point(effective_costs: list):
    items = {record["id"]: record for record in effective_costs}
    for name in ("item_vitality_booster", "item_broadsword", "item_refresher"):
        assert len(set(items[name]["candle"].values())) == 1, name


def test_types_of_heroes(effective_costs: list):
    """Worked out by hand."""
    items = {record["id"]: record["by_hero_type"] for record in effective_costs}
    assert list(items["item_ogre_axe"].values()) == pytest.approx(
        [162.2, 95.6, 95.6, 125.6], abs=0.1
    )
    assert list(items["item_blade_of_alacrity"].values()) == pytest.approx(
        [51.2, 117.9, 51.2, 81.2], abs=0.1
    )


def test_mean_of_heroes_is_the_sum_of_effects(model: Model):
    for name in model.items("7.42a"):
        result = model.result(name, "7.42a")
        gold = sum(e.gold for e in result.effects) + result.drop_risk
        assert result.total == pytest.approx(gold), name
        assert sum(o.count for o in result.owners) == len(model.window.heroes.heroes)


def test_price_for_the_mean_hero_is_the_mean_of_prices(model: Model):
    """An effect on an ally or an enemy takes the mean hero. That is right only for a price without
    a product of two hero numbers."""
    given = {
        (e.concept, e.unit)
        for rule in model.rules.items["7.42a"].values()
        for e in rule.effects
        if e.to != "self"
    }
    heroes = list(model.window.heroes.heroes.values())
    for concept, unit in given:

        def gold(buyer: Buyer) -> float:
            context = price_context(model.rules, model.window, "7.42a", buyer)
            return model.prices.price(concept, unit, context).gold

        golds = [gold(Buyer(hero)) for hero in heroes]
        assert gold(Buyer()) == pytest.approx(sum(golds) / len(golds)), concept


def test_type_of_the_target_is_a_whisker(model: Model):
    """Orb of Frost by hand: seconds under the slow x a percent of speed, all targets ranged or melee."""
    causes = model.candle("item_orb_of_frost", "7.42a").causes
    cause = next(c for c in causes if c.assumption.title == "Melee targets")
    keys = model.window.data("7.42a").items["item_orb_of_frost"].keys
    melee, ranged = (-keys[f"slow_{kind}"].value for kind in ("melee", "ranged"))
    gold = 0.4 * 345 * 500 / 45 / 100
    # 62 of 128 heroes are melee, a ranged target is slowed more.
    edges = ((ranged - melee) * 66 / 128 * gold, (ranged - melee) * 62 / 128 * gold)
    assert (cause.down, cause.up) == pytest.approx(edges, rel=1e-3)


def test_every_guess_has_a_reason_for_its_edges(model: Model):
    own = [a for r in model.rules.items["7.42a"].values() for a in r.assumptions.values()]
    for assumption in (*model.rules.assumptions.values(), *own):
        if assumption.kind == "judgement":
            assert assumption.low < assumption.high and assumption.range, assumption.name
