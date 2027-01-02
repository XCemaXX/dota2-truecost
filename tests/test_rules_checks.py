"""Rules against data: one test per check, and the bugs that the old format let through."""

import re
from pathlib import Path

import pytest

from checks.run import check_rules, keys_without_unit
from engine.evaluate import evaluate_item
from engine.prices import Concepts, Price
from facts.heroes import load_heroes
from facts.units import load_units
from facts.valve import load_patch
from facts.window import Window
from loader.rules import load_rules
from tests.small_world import CONCEPTS, World, item, stats

ROOT = Path(__file__).parent.parent
STAT = "benefit: armor, unit: flat, amount: a"


def found(world: World) -> list[tuple[str, str, str]]:
    return [(p.item, p.key, p.message) for p in world.problems()]


def only(world: World, key: str, words: str) -> None:
    """Exactly one error, with this key and these words."""
    assert [(k, words in m) for _, k, m in found(world)] == [(key, True)], found(world)


def has(world: World, key: str, words: str) -> None:
    assert any(k == key and words in m for _, k, m in found(world)), found(world)


def effect(text: str) -> str:
    return item(f"effects:\n  - {{{text}}}")


# Names


def test_unknown_concept(tmp_path):
    rules = stats("benefit: armour, unit: flat, amount: a")
    only(World(tmp_path, rules, {"item_a": {"a": 1}}), "a", "did you mean 'armor'?")


def test_concept_without_a_price_in_this_unit(tmp_path):
    rules = stats("benefit: armor, unit: pct, amount: a")
    world = World(tmp_path, rules, {"item_a": {"a": 1}}, percent=("a",))
    only(world, "a", "no price per 'pct'; use flat")


def test_unknown_multiplier(tmp_path):
    rules = effect(f"{STAT}, to: self, when: always, times: [discont]")
    only(World(tmp_path, rules, {"item_a": {"a": 1}}), "discont", "did you mean 'discount'?")


def test_name_that_valve_removed(tmp_path):
    world = World(tmp_path, stats(STAT), {"item_a": {}}, {"item_a": {"a": 1}})
    only(world, "a", "1.10 has no such key; mark the record 'until: 1.0'")


# Roles


def test_key_without_a_role(tmp_path):
    world = World(tmp_path, stats(STAT), {"item_a": {"a": 1, "b": 25}})
    line = 1 + (tmp_path / "data/items_1.10.txt").read_text().splitlines().index('"b" "25"')
    messages = [m for _, k, m in found(world) if k == "b"]
    assert any(f"no role, 25 at data/items_1.10.txt:{line}" in m for m in messages)


def test_field_without_a_role(tmp_path):
    world = World(
        tmp_path, stats(STAT), {"item_a": {"a": 1, "AbilityManaCost": 50, "AbilityCastRange": 600}}
    )
    assert {k for _, k, _ in found(world)} == {"AbilityManaCost"}


def test_two_roles(tmp_path):
    rules = stats(STAT) + "  skip:\n    - {keys: [a], reason: area}\n"
    only(World(tmp_path, rules, {"item_a": {"a": 1}}), "a", "two roles: effect at")


def test_zero_key_needs_no_role_until_it_wakes_up(tmp_path):
    asleep, awake = {"item_a": {"a": 1, "b": 0}}, {"item_a": {"a": 1, "b": 5}}
    assert not World(tmp_path / "1", stats(STAT), asleep).problems()
    only(World(tmp_path / "2", stats(STAT), awake, asleep), "b", "no role, 5 at")


@pytest.mark.parametrize("record", ["effect", "skip", "unpriced"])
def test_record_on_a_key_that_is_zero_in_both_patches(tmp_path, record):
    rules = {
        "effect": effect("benefit: armor, unit: flat, amount: b, to: self, when: always"),
        "skip": item("skip:\n  - {keys: [b], reason: area}"),
        "unpriced": item("unpriced:\n  - {keys: [b], why: w}"),
    }[record]
    zero, five = {"item_a": {"b": 0}}, {"item_a": {"b": 5}}
    only(World(tmp_path / "1", rules, zero), "b", "zero in every patch of the window")
    assert not World(tmp_path / "2", rules, five, zero).problems()


# Units and signs


def test_flat_number_for_a_percent_key(tmp_path):
    rules = stats("benefit: move_speed, unit: flat, amount: a")
    world = World(tmp_path, rules, {"item_a": {"a": 20}}, percent=("a",))
    only(world, "a", "is a percent in the Valve data, here it must be flat")


def test_number_takes_the_unit_of_its_neighbour(tmp_path):
    text = "benefit: attack_damage, unit: pct, amount: crit - 100, to: self, when: {attack: odds}"
    keys = {"item_a": {"crit": 160, "odds": 30}}
    world = World(tmp_path / "1", effect(text), keys, percent=("crit", "odds"))
    assert not world.problems()
    assert world.result().total == pytest.approx(60 * 0.3 * 90)
    only(
        World(tmp_path / "2", effect(text), keys, percent=("odds",)), "crit", "'crit - 100' is flat"
    )


@pytest.mark.parametrize("percent, slot", [((), "attack"), (("odds", "a"), "amount")])
def test_unit_of_each_slot(tmp_path, percent, slot):
    rules = effect(f"{STAT}, to: self, when: {{attack: odds}}")
    world = World(tmp_path, rules, {"item_a": {"a": 1, "odds": 30}}, percent=percent)
    assert [m.split()[0] for _, _, m in found(world)] == [slot]


def test_root_of_a_percent_is_not_flat(tmp_path):
    rules = stats("benefit: armor, unit: flat, amount: sqrt(a)")
    world = World(tmp_path, rules, {"item_a": {"a": 4}}, percent=("a",))
    only(world, "a", "is percent to the power 0.5")


def test_unknown_unit_is_listed_and_is_not_an_error(tmp_path):
    world = World(tmp_path, stats(STAT), {"item_a": {"a": 1}})
    world.write("data/units_1.10.json", '{"item_a": {"a": "unknown"}}')
    rules = world.load()
    assert keys_without_unit(rules, world.window, world.units, CONCEPTS) == {"item_a": ["a"]}


def test_negative_amount(tmp_path):
    text = "benefit: move_speed, unit: flat, amount: {}, to: enemy, when: always"
    data = {"item_a": {"slow": -8}}
    only(
        World(tmp_path / "1", effect(text.format("slow")), data),
        "slow",
        "write a negative Valve key",
    )
    assert not World(tmp_path / "2", effect(text.format("-slow")), data).problems()


@pytest.mark.parametrize(
    "key, bad",
    [
        ("health_drain_per_second", True),
        ("berserk_armor_reduction", True),
        ("AbilityHealthCost", True),
        ("mana_loss_reduction", False),
        ("manacost_reduction", False),
        ("glossy", False),
    ],
)
def test_cost_word_in_a_benefit_for_the_owner(tmp_path, key, bad):
    text = f"unit: flat, amount: {key}, to: self, when: always"
    data = {"item_a": {key: 45}}
    benefit = World(tmp_path / "1", effect(f"benefit: armor, {text}"), data)
    if bad:
        only(benefit, key, "the name says a cost")
    else:
        assert not benefit.problems()
    assert not World(tmp_path / "2", effect(f"cost: armor, {text}"), data).problems()
    noted = World(tmp_path / "3", effect(f"benefit: armor, {text}, note: checked"), data)
    assert not noted.problems()


# Melee and ranged


def test_melee_key_on_the_ranged_side(tmp_path):
    rules = stats("benefit: armor, unit: flat, amount: {melee: a_ranged, ranged: a_melee}")
    world = World(tmp_path, rules, {"item_a": {"a_melee": 5, "a_ranged": 3}})
    assert [(k, "swap the sides" in m) for _, k, m in found(world)] == [
        ("a_ranged", True),
        ("a_melee", True),
    ]


@pytest.mark.parametrize("ranged", ["a_ranged", "a_range"])
@pytest.mark.parametrize("melee", ["a_melee", "a"])
def test_two_twins_in_full(tmp_path, melee, ranged):
    data = {"item_a": {melee: 5, ranged: 3}}
    rows = [f"benefit: armor, unit: flat, amount: {k}" for k in (melee, ranged)]
    has(World(tmp_path / "1", stats(*rows), data), ranged, "write one record with {melee:")
    pair = stats(f"benefit: armor, unit: flat, amount: {{melee: {melee}, ranged: {ranged}}}")
    assert not World(tmp_path / "2", pair, data).problems()


def test_twins_in_parts(tmp_path):
    data = {"item_a": {"a_melee": 5, "a_ranged": 3}}
    half = stats("benefit: armor, unit: flat, amount: (a_melee + a_ranged) / 2")
    has(World(tmp_path / "1", half, data), "a_ranged", "write one record with {melee:")
    wrong = stats(
        "benefit: armor, unit: flat, amount: a_melee * melee_share + a_ranged * melee_share"
    )
    has(World(tmp_path / "3", wrong, data), "a_ranged", "a ranged key without 'ranged_share'")
    shares = "a_melee * melee_share + a_ranged * ranged_share"
    world = World(tmp_path / "2", stats(f"benefit: armor, unit: flat, amount: {shares}"), data)
    assert not world.problems()
    assert world.result().total == pytest.approx(400)


def test_range_can_be_a_distance(tmp_path):
    rules = stats(STAT, "benefit: move_speed, unit: flat, amount: blink_range")
    assert not World(tmp_path, rules, {"item_a": {"a": 1, "blink_range": 1200}}).problems()


# Time


@pytest.mark.parametrize("key", ["AbilityCooldown", "AbilityChargeRestoreTime", "proc_cooldown"])
def test_cooldown_in_the_amount(tmp_path, key):
    rules = effect(f"benefit: armor, unit: flat, amount: a / {key}, to: self, when: always")
    only(World(tmp_path, rules, {"item_a": {"a": 5, key: 10}}), key, "move it to 'when'")


def test_percent_of_cooldown_is_not_a_time(tmp_path):
    rules = stats("benefit: move_speed, unit: pct, amount: bonus_cooldown")
    world = World(tmp_path, rules, {"item_a": {"bonus_cooldown": 20}}, percent=("bonus_cooldown",))
    assert not world.problems()


def test_one_time_effect_is_never_permanent(tmp_path):
    text = "benefit: invisibility, unit: flat, amount: a, to: enemy, when: "
    data = {"item_a": {"a": 5}}
    only(World(tmp_path / "1", effect(text + "always"), data), "a", "one-time effect")
    only(World(tmp_path / "2", effect(text + "once"), data), "a", "'once' needs a 'note'")
    assert not World(tmp_path / "3", effect(text + "once, note: n"), data).problems()


def test_flow_is_never_counted_once(tmp_path):
    text = "benefit: spell_damage, unit: flat, amount: a, to: enemy, when: "
    data = {"item_a": {"a": 5, "AbilityCooldown": 10}}
    skip = "  skip:\n    - {keys: [AbilityCooldown], reason: cooldown, note: n}\n"
    only(World(tmp_path / "1", effect(text + "once, note: n") + skip, data), "a", "never 'once'")
    assert not World(tmp_path / "2", effect(text + "always") + skip, data).problems()
    assert not World(tmp_path / "3", effect(text + "{cast: AbilityCooldown}"), data).problems()


@pytest.mark.parametrize(
    "key, reason", [("AbilityCooldown", "timing"), ("proc_cooldown", "timing"), ("b", "other")]
)
def test_skip_that_needs_a_note(tmp_path, key, reason):
    data = {"item_a": {"a": 1, key: 50}}
    skip = stats(STAT) + f"  skip:\n    - {{keys: [{key}], reason: {reason}}}\n"
    only(World(tmp_path / "1", skip, data), key, "needs a 'note'")
    noted = skip.replace(f"reason: {reason}", f"reason: {reason}, note: n")
    assert not World(tmp_path / "2", noted, data).problems()


def test_covered_by_must_multiply_the_same_ability(tmp_path):
    rules = """item_a:
  checked_by: agent
  abilities:
    Channel:
      effects:
        - {benefit: armor, unit: flat, amount: a, to: self, when: always}
      skip:
        - {keys: [AbilityChannelTime], reason: timing, covered_by: discount}
    Other:
      times: [discount]
      effects:
        - {benefit: armor, unit: flat, amount: b, to: self, when: always}
"""
    data = {"item_a": {"a": 1, "b": 2, "AbilityChannelTime": 2}}
    only(World(tmp_path / "1", rules, data), "AbilityChannelTime", "'discount' multiplies no")
    fixed = rules.replace("Channel:\n", "Channel:\n      times: [discount]\n", 1)
    assert not World(tmp_path / "2", fixed, data).problems()


@pytest.mark.parametrize(
    "to, times, ok",
    [
        ("allies", "discount", False),
        ("enemies", "discount", False),
        ("ally", "aura_avg_targets", False),
        ("allies", "aura_avg_targets", True),
        ("ally", "discount", True),
    ],
)
def test_group_and_number_of_targets(tmp_path, to, times, ok):
    rules = effect(f"{STAT}, to: {to}, when: always, times: [{times}]")
    world = World(tmp_path, rules, {"item_a": {"a": 1}})
    if ok:
        assert not world.problems()
    else:
        only(world, "a", "aura_avg_targets")


# Two patches


def test_mark_on_a_record_whose_keys_live_in_both_patches(tmp_path):
    rules = stats(STAT, "benefit: move_speed, unit: flat, amount: b, since: 1.10")
    data = {"item_a": {"a": 1, "b": 50}}
    problems = found(World(tmp_path / "1", rules, data))
    assert ("b", True) in [(k, "variant_why" in m) for _, k, m in problems]
    # The other patch reads the same key in another way, and says why.
    why = "variant_why: Valve gave it another meaning"
    explained = stats(
        STAT,
        f"benefit: move_speed, unit: flat, amount: b, since: 1.10, {why}",
        f"benefit: armor, unit: flat, amount: b, until: 1.0, {why}",
    )
    assert not World(tmp_path / "2", explained, data).problems()


def test_mark_of_the_ability_needs_the_same_reason(tmp_path):
    rules = item(f"since: 1.10\neffects:\n  - {{{STAT}, to: self, when: always}}")
    rules += "  skip:\n    - {keys: [a], reason: area, until: 1.0}\n"
    only(World(tmp_path, rules, {"item_a": {"a": 1}}), "a", "variant_why")


def test_mark_is_free_when_the_key_was_zero(tmp_path):
    rules = stats(STAT, "benefit: move_speed, unit: flat, amount: b, since: 1.10")
    old = {"item_a": {"a": 1, "b": 0}}
    assert not World(tmp_path, rules, {"item_a": {"a": 1, "b": 50}}, old).problems()


# Site texts


def test_text_reads_a_key(tmp_path):
    rules = stats(f'{STAT}, text: "Lasts {{duration}} s, gives {{a}}."')
    only(World(tmp_path, rules, {"item_a": {"a": 1}}), "duration", "the site text reads a key")


def test_digits_in_a_text(tmp_path):
    world = World(tmp_path, stats(f'{STAT}, text: "Gives 30, {{a}}."'), {"item_a": {"a": 1}})
    only(world, "", "a number in the site text")


# Lists of items


def test_shop_item_without_a_rule(tmp_path):
    data = {"item_a": {"a": 1}, "item_b": {}, "item_c": {"ItemRecipe": 1}, "item_d": {}}
    world = World(tmp_path, stats(STAT), data, excluded='item_d: "Not for sale."\n')
    ((name, _, message),) = found(world)
    assert name == "item_b" and "tools.draft_rule item_b" in message


def test_lists_name_things_that_exist(tmp_path):
    patch = """patch: 1.10
model_changes:
  - {what: [item_a, armor, discount, heroes], why: w}
  - {what: discont, why: w}
incomparable:
  - {item: item_new, why: w}
"""
    excluded = 'item_a: "w"\nitem_lost: "w"\nitem_new: "w"\n'
    new = {"item_a": {"a": 1}, "item_new": {}}
    world = World(tmp_path, stats(STAT), new, {"item_a": {"a": 1}}, patch=patch, excluded=excluded)
    assert {(i, k, m.split(";")[0]) for i, k, m in found(world)} == {
        ("", "discont", "no such assumption, concept or item"),
        ("item_new", "", "it is not in both patches, there is nothing to compare"),
        ("item_lost", "", "no such item in the window"),
        ("item_a", "", "it is excluded and has a rule"),
    }


# Bugs of the old format


def test_bloodthorn_reads_a_removed_key(tmp_path):
    text = "benefit: attack_damage, unit: flat, amount: proc_damage, to: self, when: {attack: odds}"
    old = {"item_a": {"proc_damage": 60, "odds": 40}}
    world = World(tmp_path, effect(text), {"item_a": {}}, old, percent=("odds",))
    assert {(k, "until: 1.0" in m) for _, k, m in found(world)} == {
        ("proc_damage", True),
        ("odds", True),
    }


def test_phase_boots_adds_the_speeds_of_both_types(tmp_path):
    keys = ("bonus_movement_speed_melee", "bonus_movement_speed_ranged")
    rules = stats(*(f"benefit: move_speed, unit: flat, amount: {k}" for k in keys))
    has(World(tmp_path, rules, {"item_a": dict(zip(keys, (55, 45)))}), keys[1], "one hero gets")


def test_sabatons_counts_a_drain_as_a_gain(tmp_path):
    text = "benefit: health_regen, unit: flat, amount: unholy_health_drain_per_second, to: self"
    rules = effect(f"{text}, when: {{toggle: half_time}}")
    data = {"item_a": {"unholy_health_drain_per_second": 45}}
    only(World(tmp_path / "1", rules, data), "unholy_health_drain_per_second", "write 'cost'")
    fixed = World(tmp_path / "2", rules.replace("benefit", "cost"), data)
    assert fixed.result().total == pytest.approx(-45 * 0.4 * 20)


def test_quarterstaff_speed_is_not_recognized(tmp_path):
    world = World(tmp_path, stats(STAT), {"item_a": {"a": 10, "bonus_speed": 10}})
    assert {(k, m.split(",")[0]) for _, k, m in found(world)} == {("bonus_speed", "no role")}


def test_yasha_adds_the_melee_speed_to_the_common_one(tmp_path):
    keys = ("movement_speed_percent_bonus", "movement_speed_percent_bonus_melee")
    data = {"item_a": dict(zip(keys, (5, 10)))}
    rules = stats(*(f"benefit: move_speed, unit: pct, amount: {k}" for k in keys))
    has(World(tmp_path / "1", rules, data, percent=keys), keys[1], "one hero gets")
    pair = f"benefit: move_speed, unit: pct, amount: {{melee: {keys[1]}, ranged: {keys[0]}}}"
    result = World(tmp_path / "2", stats(pair), data, percent=keys).result()
    assert (result.melee_total, result.ranged_total, result.total) == (400, 200, 300)


def test_phase_boots_active_percent_as_units(tmp_path):
    text = "benefit: move_speed, unit: flat, amount: phase_movement_speed, to: self, when: always"
    keys = {"item_a": {"phase_movement_speed": 20}}
    world = World(tmp_path, effect(text), keys, percent=("phase_movement_speed",))
    only(world, "phase_movement_speed", "is a percent in the Valve data")


def test_hydra_poison_is_priced_and_ignored(tmp_path):
    text = "benefit: spell_damage, unit: flat, amount: poison, to: enemy, when: always"
    rules = effect(text)
    data = {"item_a": {"poison": 30}}
    ignored = rules + "  skip:\n    - {keys: [poison], reason: visual}\n"
    only(World(tmp_path / "1", ignored, data), "poison", "two roles")
    result = World(tmp_path / "2", rules, data).result()
    assert result.total == sum(e.gold for e in result.effects) == 240


# Real files


def test_three_real_rules_on_two_real_patches():
    data = ROOT / "data"
    patches = ("7.41e", "7.42a")
    window = Window(*(load_patch(data, p) for p in patches), load_heroes(data, patches))
    units = load_units(data, *window.patches)
    flat = "strength agility intellect move_speed attack_damage armor mana_regen spell_damage"
    pct = "spell_amp mana_regen_amp move_speed attack_damage lifesteal"
    concepts = {c: ("flat",) for c in flat.split()} | {"stun": ("s",)}
    for c in pct.split():
        concepts[c] = (*concepts.get(c, ()), "pct")
    slice_ = Path(__file__).parent / "fixtures" / "slice"
    rules, problems = load_rules(slice_, window)
    assert not problems + check_rules(rules, window, units, Concepts(concepts))
    assert {patch: set(items) for patch, items in rules.items.items()} == {
        "7.41e": {"item_phase_boots", "item_vladmir"},
        "7.42a": {"item_phase_boots", "item_vladmir", "item_starforge"},
    }
    assert not check_rules(rules, window, units, Concepts(concepts))

    def amounts(patch: str, item_id: str) -> list[tuple[float, float]]:
        result = evaluate_item(rules, window, patch, item_id, lambda *_: Price(1, "shop"))
        return [(e.melee_gold, e.ranged_gold) for e in result.effects]

    active = 20 * 3 / 8 * 0.75, 10 * 3 / 8 * 0.75
    assert amounts("7.41e", "item_phase_boots") == [(50, 50), (18, 12), (4, 4), active]
    assert amounts("7.42a", "item_phase_boots") == [(55, 45), (15, 15), (4, 4), active]
    aura = amounts("7.42a", "item_vladmir")[2:]
    assert aura == [(x * 1.5, x * 1.5) for x in (1, 1, 20, 18)]
    impact = amounts("7.42a", "item_starforge")[6][0]
    assert impact == pytest.approx(150 / 24 * 0.5 * 1.5)


@pytest.mark.parametrize("package", ["mechanics", "engine", "loader", "checks"])
def test_code_names_no_item(package):
    items = {i for p in ("7.40c", "7.41b", "7.41e", "7.42a") for i in load_patch(ROOT / "data", p).items}  # fmt: skip
    files = list((ROOT / "src" / package).glob("*.py"))
    assert files
    for path in files:
        assert not set(re.findall(r"\bitem_\w+", path.read_text(encoding="utf-8"))) & items, path


def test_same_effect_twice(tmp_path):
    only(World(tmp_path, stats(STAT, STAT), {"item_a": {"a": 1}}), "a", "the same effect is at")


def test_seconds_of_a_disable_are_not_multiplied_by_the_duration(tmp_path):
    rules = effect(
        "benefit: silence, unit: s, amount: a, to: enemy, when: {cast: AbilityCooldown, lasts: a}"
    )
    world = World(tmp_path, rules, {"item_a": {"a": 5, "AbilityCooldown": 10}})
    only(world, "a", "delete 'lasts'")


@pytest.mark.parametrize(
    "row",
    [
        "benefit: armor, unit: flat, amount: a_melee, to: self, when: always",
        "benefit: armor, unit: flat, amount: 1, to: self, when: {attack: a_melee}",
        "benefit: armor, unit: flat, amount: 1, to: self, when: {cast: AbilityCooldown, lasts: a_melee}",
    ],
)
def test_melee_key_for_every_hero(tmp_path, row):
    data = {"item_a": {"a_melee": 5, "a_ranged": 3, "AbilityCooldown": 10}}
    body = f"effects:\n  - {{{row}}}\nskip:\n  - {{keys: [a_ranged], reason: other, note: n}}"
    percent = ("a_melee", "a_ranged") if "attack" in row else ()
    has(World(tmp_path, item(body), data, percent=percent), "a_melee", "a ranged hero gets it too")


def test_negative_amount_on_the_ranged_side(tmp_path):
    rules = stats("benefit: armor, unit: flat, amount: {melee: a_melee, ranged: a_ranged}")
    world = World(tmp_path, rules, {"item_a": {"a_melee": 5, "a_ranged": -3}})
    has(world, "a_melee, a_ranged", "the effect is negative")


def test_cooldown_and_duration_swapped(tmp_path):
    rules = effect(f"{STAT}, to: self, when: {{cast: d, lasts: AbilityCooldown}}")
    world = World(tmp_path, rules, {"item_a": {"a": 1, "d": 5, "AbilityCooldown": 20}})
    only(world, "a", "more than all the time")


def test_percent_as_a_duration(tmp_path):
    rules = effect(f"{STAT}, to: self, when: {{cast: AbilityCooldown, lasts: d}}")
    data = {"item_a": {"a": 1, "d": 5, "AbilityCooldown": 20}}
    only(World(tmp_path, rules, data, percent=("d",)), "a", "lasts 'd' is a percent")


def test_channel_without_its_discount(tmp_path):
    rules = stats(STAT) + "  skip:\n    - {keys: [AbilityChannelTime], reason: timing}\n"
    world = World(tmp_path, rules, {"item_a": {"a": 1, "AbilityChannelTime": 2}})
    only(world, "AbilityChannelTime", "name its discount in 'covered_by'")


def test_one_key_in_two_skips_and_a_skip_of_a_missing_key(tmp_path):
    row = "    - {keys: [b], reason: area}\n"
    rules = stats(STAT) + "  skip:\n" + row * 2
    only(World(tmp_path / "1", rules, {"item_a": {"a": 1, "b": 2}}), "b", "two roles: skip at")
    rules = stats(STAT) + "  skip:\n" + row
    has(World(tmp_path / "2", rules, {"item_a": {"a": 1}}), "b", "has no such key")


def test_item_text_and_reason_of_unpriced_read_keys(tmp_path):
    rules = item('unpriced:\n  - {keys: [b], why: "{lost}"}')
    only(World(tmp_path / "1", rules, {"item_a": {"b": 2}}), "lost", "the site text")
    rules = stats(STAT) + '  text: "{lost}"\n'
    only(World(tmp_path / "2", rules, {"item_a": {"a": 1}}), "lost", "the site text")
