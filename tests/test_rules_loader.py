"""Reading of the YAML files: what is an error, and where the error points."""

import pytest

from engine.records import Toggle
from tests.small_world import ASSUMPTIONS, World, item, stats

KEYS = {"AbilityCooldown": 10, "a": 3, "b": 4}
GOOD = """item_a:
  checked_by: agent
  stats:
    - {benefit: armor, unit: flat, amount: a}
  abilities:
    Use:
      to: self
      when: {cast: AbilityCooldown}
      effects:
        - {benefit: armor, unit: flat, amount: b}
"""


def test_good_rule(tmp_path):
    world = World(tmp_path, GOOD, {"item_a": KEYS})
    assert world.problems() == []
    assert set(world.load().items) == {"1.0", "1.10"}


@pytest.mark.parametrize(
    "old, new, line, key, words",
    [
        ("checked_by:", "checkd_by:", 2, "checkd_by", "did you mean 'checked_by'?"),
        ("  checked_by: agent\n", "", 2, "checked_by", "add it"),
        ("checked_by: agent", "checked_by: me", 2, "checked_by", "nobody"),
        ("amount: a}", "amount: a, when: always}", 4, "when", "a stat (always on"),
        ("amount: a}", "amount: 5}", 4, "amount", "make it an assumption"),
        ("amount: a}", "amount: 100}", 4, "amount", "reads nothing"),
        ("amount: a}", "amount: a * 0.5}", 4, "amount", "0.5 in 'a * 0.5' is a guess"),
        ("amount: a}", "amount: a / 2}", 4, "amount", "2 can only divide a sum"),
        ("amount: a}", "amount: {melee: a}}", 4, "ranged", "add it"),
        ("amount: a}", "amount: {melee: null, ranged: null}}", 4, "amount", "both sides"),
        ("benefit: armor", "benefit: armor, cost: armor", 4, "", "as the owner sees it"),
        ("unit: flat", "unit: gold", 4, "unit", "flat"),
        ("{cast: AbilityCooldown}", "{cast: 10}", 8, "cast", "make it an assumption"),
        ("{cast: AbilityCooldown}", "{attack: {melee: 1, ranged: b}}", 8, "melee", "reads nothing"),
        ("{cast: AbilityCooldown}", "sometimes", 8, "when", "'when' is one of"),
        ("{cast: AbilityCooldown}", "{toggle: half_time / 2}", 8, "toggle", "1 - ASSUMPTION"),
        ("      when: {cast: AbilityCooldown}\n", "", 9, "when", "no time; write 'when'"),
        ("      to: self\n", "", 9, "to", "nobody gets the effect"),
        ("to: self", "to: team", 7, "to", "allies"),
        ("      to: self\n", "      to: self\n      to: ally\n", 8, "to", "first at line 7"),
        ("to: self", "use: blast", 7, "use", "'use: blast' is unknown"),
        ("amount: a}", "amount: a, since: 1.0}", 4, "since", "delete the mark"),
        ("amount: a}", "amount: a, until: 0.9}", 4, "until", "delete the whole record"),
        ("amount: a}", "amount: a, until: 1.0, since: 1.10}", 4, "", "never holds"),
        ("item_a:", "item_aa:", 1, "item_aa", "did you mean 'item_a'?"),
        ("checked_by: agent", "checked_by: [", 4, "", "YAML syntax"),
    ],
)  # fmt: skip
def test_error_names_the_place_and_the_fix(tmp_path, old, new, line, key, words):
    assert old in GOOD
    problems = World(tmp_path, GOOD.replace(old, new, 1), {"item_a": KEYS}).problems()
    found = [p for p in problems if p.key == key and words in p.message]
    assert found, [str(p) for p in problems]
    assert (found[0].loc.file, found[0].loc.line) == ("rules/items/test.yaml", line)
    assert found[0].item == ("" if "YAML" in words or "first at" in words else new[:-1] if line == 1 else "item_a")  # fmt: skip


def test_errors_of_all_files_come_together(tmp_path):
    items = {"item_a": KEYS, "item_b": {"a": 1, "extra": 5}, "item_c": {}}
    rules = GOOD.replace("unit:", "unt:", 1) + stats(
        "benefit: armor, unit: flat, amount: a", name="item_b"
    )
    world = World(tmp_path, rules, items, patch="patch: 1.10\nmodel_changes:\n  - {what: item_a}\n")
    world.write("rules/items/lost.yml", "")
    found = {(p.loc.file, p.item, p.key) for p in world.problems()}
    assert found >= {
        ("rules/items/test.yaml", "item_a", "unt"),
        ("rules/items/test.yaml", "item_a", "unit"),
        ("rules/items/test.yaml", "item_b", "extra"),
        ("rules/patch.yaml", "", "why"),
        ("rules/items/lost.yml", "", ""),
    }


def test_error_in_a_shared_ability_is_reported_once(tmp_path):
    rules = item("use: blast") + item("use: blast", "item_b")
    ability = "to: self\nwhen: alwais\neffects:\n  - {benefit: armor, unit: flat, amount: a}\n"
    items = {"item_a": {"a": 1}, "item_b": {"a": 1}}
    world = World(tmp_path, rules, items, abilities__blast=ability)
    (problem,) = world.problems()
    assert "'when' is one of" in problem.message
    assert (str(problem.loc), problem.item) == ("rules/abilities/blast.yaml:2", "blast")


def test_shared_ability_keeps_its_own_defaults(tmp_path):
    rules = item("use: blast\nto: ally")
    ability = "effects:\n  - {benefit: armor, unit: flat, amount: a, to: self, when: always}\n"
    world = World(tmp_path, rules, {"item_a": {"a": 1}}, abilities__blast=ability)
    assert ["write it there" in p.message for p in world.problems()] == [True]


def test_the_same_multiplier_twice(tmp_path):
    rules = GOOD.replace("to: self", "to: self\n      times: [discount]")
    rules = rules.replace("amount: b}", "amount: b, times: [discount]}")
    (problem,) = World(tmp_path, rules, {"item_a": KEYS}).problems()
    assert problem.key == "times" and "'discount' multiplies twice" in problem.message


def test_two_rules_of_one_item(tmp_path):
    world = World(tmp_path, GOOD, {"item_a": KEYS})
    world.write("rules/items/zz.yaml", GOOD)
    (problem,) = world.problems()
    assert problem.loc.file == "rules/items/zz.yaml"
    assert "a rule already at rules/items/test.yaml:1" in problem.message


@pytest.mark.parametrize(
    "row, key, words",
    [
        ('x: {mid: 1, kind: judgement, name: "x", why: "w"}', "x", "only a fact can be one number"),
        ('x: {low: 2, mid: 1, high: 3, kind: judgement, name: "x", why: "w"}', "x", "must grow"),
        ('x: {mid: 1, kind: guess, name: "x", why: "w"}', "kind", "judgement"),
        ('x: {mid: many, kind: fact, name: "x", why: "w"}', "mid", "not a number"),
        ('x: {mid: 1, kind: fact, name: "x"}', "why", "add it"),
        ('x: {mid: -1, kind: fact, name: "x", why: "w"}', "x", "is not negative"),
        ('melee_share: {mid: 1, kind: fact, name: "x", why: "w"}', "melee_share", "rename"),
        ('a: {mid: 1, kind: fact, name: "x", why: "w"}', "a", "rename"),
    ],
)  # fmt: skip
def test_wrong_assumption(tmp_path, row, key, words):
    world = World(tmp_path, GOOD, {"item_a": KEYS}, assumptions=f"{ASSUMPTIONS}{row}\n")
    assert [(p.key, words in p.message) for p in world.problems()] == [(key, True)]


def test_own_assumption_that_nobody_reads(tmp_path):
    own = "  assumptions:\n    half_tine: {mid: 1, kind: fact, why: w}\n"
    rules = GOOD.replace("{cast: AbilityCooldown}", "{toggle: half_time}") + own
    rules += "  skip:\n    - {keys: [AbilityCooldown], reason: other, note: n}\n"
    (problem,) = World(tmp_path, rules, {"item_a": KEYS}).problems()
    assert problem.key == "half_tine" and "did you mean 'half_time'?" in problem.message


def test_record_of_one_patch(tmp_path):
    rules = stats(
        "benefit: armor, unit: flat, amount: a, until: 1.0",
        "benefit: armor, unit: flat, amount: b, since: 1.10",
    )
    world = World(tmp_path, rules, {"item_a": {"b": 7}}, {"item_a": {"a": 2}})
    assert (world.result(patch="1.0").total, world.result().total) == (200, 700)


def test_new_item_needs_no_mark_and_a_gone_item_needs_no_rule(tmp_path):
    rules = stats("benefit: armor, unit: flat, amount: a")
    world = World(tmp_path, rules, {"item_a": {"a": 1}}, {"item_gone": {"b": 5}})
    assert {patch: list(items) for patch, items in world.load().items.items()} == {
        "1.0": [],
        "1.10": ["item_a"],
    }


def test_toggle_keeps_the_name(tmp_path):
    rules = GOOD.replace("{cast: AbilityCooldown}", "{toggle: 1 - half_time}")
    rules += "  skip:\n    - {keys: [AbilityCooldown], reason: other, note: n}\n"
    effect = World(tmp_path, rules, {"item_a": KEYS}).load().items["1.10"]["item_a"].effects[1]
    assert effect.when == Toggle("half_time", rest=True)


def test_reasons_of_an_old_window(tmp_path):
    patch = "patch: 1.0\nmodel_changes:\n  - {what: item_a, why: w}\n"
    (problem,) = World(tmp_path, GOOD, {"item_a": KEYS}, patch=patch).problems()
    assert problem.key == "patch" and "write 'patch: 1.10'" in problem.message
