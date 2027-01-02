"""The real rules: they load, and snapshots/ hold their numbers."""

import json
from itertools import product

import pytest

from engine.prices import Buyer, price_context
from engine.records import Cast
from facts.heroes import hero_stats
from pipeline.model import ROOT, Model, load_model
from report.snapshots import snapshot


@pytest.fixture(scope="module")
def model() -> Model:
    return load_model()


@pytest.mark.parametrize("which", [0, 1])
def test_snapshots_match_the_rules(model: Model, which: int):
    patch = model.window.patches[which]
    assert (ROOT / "snapshots" / f"{patch}.txt").read_text("utf-8") == snapshot(model, patch)


def test_anchor_costs_its_price(model: Model):
    """An item that sets a price is worth exactly its cost."""
    for (concept, unit), rule in model.prices.table.rules.items():
        if rule.kind in ("shop", "rest"):
            for patch in model.window.patches:
                result = model.result(rule.source, patch)
                assert result.total == pytest.approx(result.cost), (concept, unit, patch)


def test_page_of_prices_lists_each_price(model: Model):
    page = json.loads((ROOT / "output" / "calculated_axioms.json").read_text("utf-8"))
    assert len(page["axioms"]) == len(model.prices.table.rules)
    assert set(page["settings"]) == {*model.assumptions, *model.rules.hero_numbers}


@pytest.mark.parametrize(
    "hero, strength, agility, intellect",
    [("axe", 162.2, 51.2, 64.7), ("antimage", 95.6, 117.9, 64.7), ("bane", 125.6, 81.2, 94.7)],
)
def test_attributes_of_each_type_of_hero(
    model: Model, hero: str, strength: float, agility: float, intellect: float
):
    """Worked out by hand from the prices of 7.42a."""
    window = model.window
    context = price_context(model.rules, window, "7.42a", Buyer(window.heroes.heroes[hero]))
    got = [
        model.prices.price(x, "flat", context).gold for x in ("strength", "agility", "intellect")
    ]
    assert got == pytest.approx([strength, agility, intellect], abs=0.1)


# Starts by itself or lives on charges, so a player cannot be late with it: item -> abilities.
WITHOUT_HABIT = {
    "item_echo_sabre": {"Echo Strike"},
    "item_harpoon": {"Echo Strike"},
    "item_aeon_disk": {"Combo Breaker"},
    "item_witch_blade": {"Witch Blade"},
    "item_devastator": {"Witch Blade"},
    "item_phylactery": {"Empower Spell"},
    "item_caduceus": {"Empower Spell"},
    "item_consecrated_wraps": {"Hallowed"},
    "item_orb_of_venom": {"Poison Attack"},
    "item_urn_of_shadows": {"Soul Release"},
    "item_spirit_vessel": {"Soul Release"},
    "item_essence_distiller": {"Soul Release"},
    "item_holy_locket": {"Energy Charge"},
    "item_hand_of_midas": {"Transmute"},
    "item_magic_stick": {"Energy Charge"},
    "item_magic_wand": {"Energy Charge"},
}


HABITS = {"cast_often", "cast_in_fight", "cast_on_target", "cast_when_ready"}


def test_every_cast_has_one_habit(model: Model):
    for patch in model.window.patches:
        for item, rule in model.rules.items[patch].items():
            for e in rule.effects:
                player = isinstance(e.when, Cast)
                expected = player and e.ability not in WITHOUT_HABIT.get(item, ())
                assert len(HABITS & {*e.times}) == expected, (item, e.ability)


@pytest.mark.parametrize(
    "item, amount",
    [
        ("item_witch_blade", 249.9),  # 0.75 x (71 + 12.3 of other items) intellect x 4 s
        ("item_devastator", 448.0),  # 0.85 x (113.5 + 18.2) intellect x 4 s
        ("item_overwhelming_blink", 330.4),  # 100 + 150% of (115.3 + 38.3) strength
    ],
)
def test_damage_from_the_attributes_of_the_hero(model: Model, item: str, amount: float):
    effects = model.result(item, "7.42a").effects
    (damage,) = [e for e in effects if e.effect.concept == "spell_damage"]
    assert damage.melee.amount == pytest.approx(amount, abs=0.1)


@pytest.mark.parametrize(
    "item, concept, unit, gold",
    [
        # Mean hero at the purchase level + its usual items + the item.
        ("item_greater_crit", "attack_damage", "pct", (127.2 + 66.8 + 88) * 0.6667),
        ("item_lesser_crit", "attack_damage", "pct", (120.5 + 55.9 + 32) * 0.6667),
        # A hit of an enemy, without the damage of Blade Mail. A rare item takes the usual level.
        ("item_blade_mail", "damage_reflection", "pct", (100.6 + 34.0) * 0.6667 * 0.5),
        ("item_sange", "health_regen_amp", "pct", (6.7 + 2.84 + 1.6) * 1.5556),
        ("item_heart", "max_health_regen", "pct", (1686.9 + 555.3 + 40 * 20) * 1.5556),
        ("item_heart", "missing_health_regen", "pct", (1686.9 + 555.3 + 40 * 20) * 0.3 * 1.5556),
    ],
)
def test_expected_stats_of_an_item(model: Model, item: str, concept: str, unit: str, gold: float):
    prices = {
        e.price.gold
        for e in model.result(item, "7.42a").effects
        if (e.effect.concept, e.effect.unit) == (concept, unit)
    }
    assert sorted(prices) == [pytest.approx(gold, rel=2e-3)]


@pytest.mark.parametrize(
    "item, damage",
    [("item_vladmir", 103.9 + 36.9 - 22.95), ("item_ristuls_devotion", 161.0 - 30.12)],
)
def test_damage_aura_has_no_flat_damage_of_items(model: Model, item: str, damage: float):
    """18% of all damage of the mean hero minus the flat damage of its items, data/hero_items_7.42.json."""
    effects = model.result(item, "7.42a").effects
    aura = next(e for e in effects if e.effect.concept == "attack_damage")
    assert aura.melee.amount == pytest.approx(0.18 * damage, rel=2e-3)


def test_measured_assumptions_match_the_hero_files(model: Model):
    heroes = model.window.heroes
    # Both are without items: the edges of the assumptions stand for the items.
    conv = heroes.conversions["7.42a"]
    stats = [hero_stats(hero, 17, conv) for hero in heroes.heroes.values()]
    rates = [s["attack_speed"] / 100 / s["attack_time"] for s in stats]
    speeds = [s["move_speed"] + 45 for s in stats]  # Boots of Speed
    for name, values in (("attacks_per_second", rates), ("expected_move_speed", speeds)):
        assumption = model.rules.assumptions[name]
        assert assumption.mid == pytest.approx(sum(values) / len(values), rel=0.01)
        assert assumption.kind == "measured"


def test_parts_of_a_disable_add_up(model: Model):
    def gold(item: str, concept: str) -> float:
        # All three are bought at the same level, so the enemy is the same.
        (found,) = [e for e in model.result(item, "7.42a").effects if e.effect.concept == concept]
        return found.price.gold

    assert {model.window.heroes.level(i) for i in PARTS} == {15}
    parts = sum(gold(item, concept) for item, concept in PARTS.items())
    assert parts == pytest.approx(gold("item_starforge", "stun"))


PARTS = {"item_orchid": "silence", "item_rod_of_atos": "root", "item_heavens_halberd": "disarm"}


def test_bash_waits_for_its_cooldown(model: Model):
    """1.2 s, 25%, then 2.3 s without a bash, 0.92 attacks per second: one bash in 6.65 s."""
    stun, damage = model.result("item_basher", "7.42a").effects[-2:]
    period = 2.3 + 1 / (0.25 * 0.92)
    assert stun.melee.value == pytest.approx(1.2 / period * 0.4)  # attack_uptime
    assert damage.melee.value == pytest.approx(100 / period / 0.92)


DAMAGE_OF_HITS = {"attack_damage", "mana_burn", "spell_damage", "armor_reduction"}
FROM_HITS = ("skadi", "orb_of_frost", "orb_of_corrosion", "witch_blade", "devastator", "echo_sabre")
FROM_HITS += ("harpoon", "mage_slayer", "bloodthorn", "basher", "abyssal_blade", "hydras_breath")
FROM_HITS += ("diffusal_blade", "disperser", "desolator", "blight_stone")


def test_states_from_hits_work_only_while_the_owner_attacks(model: Model):
    """Damage of a hit has no such factor: attack damage works only on hits too."""
    for patch, item in product(model.window.patches, FROM_HITS):
        for e in model.rules.items[patch][f"item_{item}"].effects:
            by_itself = e.ability and e.to == "enemy" and not HABITS & {*e.times}
            expected = bool(by_itself) and e.concept not in DAMAGE_OF_HITS
            assert ("attack_uptime" in e.times) == expected, (item, e.concept)
