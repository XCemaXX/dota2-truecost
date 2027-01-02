"""The window moves from patches 1.0 -> 1.10 to 1.10 -> 1.20: what the author must edit, and nothing else."""

import json
from pathlib import Path

import pytest

from checks.run import load_checked
from engine.evaluate import evaluate_item
from engine.problems import RulesError
from engine.records import Rules
from facts.units import load_units
from facts.window import load_window, move_window
from tests.small_world import CONCEPTS, HEROES, World, _valve_file, item, price, stats
from tools.draft_rule import draft

KNOWN = {"a": "armor", "speed": "move_speed"}
STAT = "benefit: armor, unit: flat, amount: a"

RULES = (
    stats(STAT)
    + stats(
        "benefit: armor, unit: flat, amount: old_key, until: 1.0",
        "benefit: armor, unit: flat, amount: new_key, since: 1.10",
        name="item_b",
    )
    + item("since: 1.10\neffects:\n  - {" + STAT + ", to: self, when: always}", "item_c")
    + stats(STAT, name="item_gone")
)
FIRST = {"item_a": {"a": 1}, "item_b": {"old_key": 2}, "item_c": {}, "item_gone": {"a": 5}}
SECOND = {"item_a": {"a": 1}, "item_b": {"new_key": 3}, "item_c": {"a": 4}, "item_gone": {"a": 5}}
THIRD = {
    "item_a": {"a": 2},
    "item_b": {"new_key": 3},
    "item_c": {"a": 4},
    "item_new": {"a": 7, "speed": 10},
}


@pytest.fixture
def world(tmp_path: Path) -> World:
    world = World(tmp_path, RULES, SECOND, FIRST)
    assert not world.problems()
    units = {name: {key: "flat" for key in keys} for name, keys in THIRD.items()}
    world.write("data/items_1.20.txt", _valve_file(THIRD))
    world.write("data/units_1.20.json", json.dumps(units))
    world.write("data/stat_block_1.20.json", "{}")
    world.write("data/heroes_1.20.json", json.dumps(HEROES))
    world.write("data/neutral_items_1.20.txt", "")
    world.write("data/units_neutral_1.20.json", "{}")
    move_window("1.20", tmp_path / "data")
    return world


def load(world: World) -> Rules:
    return load_checked(world.root, world.window, world.units, CONCEPTS)


def write_draft(world: World, new: str) -> str:
    text = draft(new, world.window, world.units, CONCEPTS, KNOWN)
    world.write(f"rules/items/{new}.yaml", text)
    return text


def test_window_moves(world: World):
    assert world.window.patches == ("1.10", "1.20")
    messages = [(p.item, p.key, p.message) for p in world.problems()]
    assert [(i, k) for i, k, _ in messages] == [
        ("item_b", "until"),
        ("item_b", "since"),
        ("item_c", "since"),
    ]
    assert "delete the whole record" in messages[0][2]
    assert all("delete the mark" in m for _, _, m in messages[1:])

    rows = [line for line in RULES.splitlines(keepends=True) if "until: 1.0" not in line]
    fixed = "".join(rows).replace(", since: 1.10", "").replace("      since: 1.10\n", "")
    world.write("rules/items/test.yaml", fixed)
    ((name, message),) = [(p.item, p.message) for p in world.problems()]
    assert name == "item_new" and "tools.draft_rule item_new" in message

    write_draft(world, "item_new")
    rules = load(world)
    result = evaluate_item(rules, world.window, "1.20", "item_new", price)
    assert result.total == pytest.approx(7 * 100 + 10 * 10)
    assert result.rule.checked_by == "nobody"
    # The previous patch still needs the rule of the item that left.
    assert "item_gone" in rules.items["1.10"] and "item_gone" not in rules.items["1.20"]


def test_item_that_left_needs_no_rule(world: World):
    world.write("rules/items/test.yaml", stats(STAT))
    assert "item_gone" not in {p.item for p in world.problems()}


def test_draft_does_not_guess_an_unknown_key(tmp_path: Path):
    data = {"item_x": {"a": 1, "speed": 20, "mystery": 3, "zero": 0, "AbilityManaCost": 50}}
    world = World(tmp_path, stats(STAT), {"item_a": {"a": 1}, **data}, percent=("speed",))
    text = write_draft(world, "item_x")
    assert "amount: speed" in text and "unit: pct" in text
    assert "# no role yet: AbilityManaCost, mystery" in text
    with pytest.raises(RulesError) as error:
        load(world)
    assert {p.key for p in error.value.problems} == {"AbilityManaCost", "mystery"}


def test_draft_leaves_a_unit_without_a_price(tmp_path: Path):
    world = World(tmp_path, stats(STAT), {"item_a": {"a": 1}, "item_x": {"a": 5}}, percent=("a",))
    window = load_window(tmp_path / "data")
    text = draft("item_x", window, load_units(tmp_path / "data", *window.patches), CONCEPTS, KNOWN)
    assert "stats" not in text and "no role yet: a" in text
