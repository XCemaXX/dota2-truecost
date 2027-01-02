import json

import pytest
import yaml

from facts.units import load_units
from facts.valve import changes, load_patch, parse_kv
from facts.window import load_window, read_patches
from tests.small_world import World, stats

RULES = stats("benefit: armor, unit: flat, amount: a")


@pytest.mark.parametrize("patch", ["7.40c", "7.41b", "7.41e", "7.42a"])
def test_every_shop_item_is_read(project_root, patch):
    data = load_patch(project_root / "data", patch)
    shop = [item for item in data.items.values() if item.in_shop]
    assert len(shop) > 150
    not_numbers = {(i.id, k.name) for i in shop for k in i.keys.values() if k.value is None}
    assert not not_numbers


def test_value_of_the_item_level(project_root):
    items = load_patch(project_root / "data", "7.42a").items
    assert [items[i].keys["damage"].value for i in ("item_dagon", "item_dagon_5")] == [400, 800]
    assert items["item_dagon_5"].keys["AbilityCooldown"].value == 15


def test_priced_items_are_the_shop_items(project_root, effective_costs):
    _, patch = read_patches()
    items = load_patch(project_root / "data", patch).items
    excluded = set(yaml.safe_load((project_root / "rules" / "excluded.yaml").read_text("utf-8")))
    shop = {name for name, item in items.items() if item.in_shop}
    assert shop - excluded == {i["id"] for i in effective_costs}


def test_lines():
    _, lines = parse_kv('"A"\n{\n// "no" "1"\n"b"\n{\n"c" "1"\n}\n}\n')
    assert lines == {("A",): 1, ("A", "b"): 4, ("A", "b", "c"): 6}


def test_patch_name_is_text(tmp_path):
    window = World(tmp_path, RULES, {"item_a": {"a": 1}}).window
    assert window.patches == ("1.0", "1.10")


@pytest.mark.parametrize("text", ["previous: 1.0\n", "previous: 1.0\ncurrent: 1.0\n", ""])
def test_wrong_window(tmp_path, text):
    (tmp_path / "window.yaml").write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match="window.yaml"):
        load_window(tmp_path)


def test_old_patch_without_a_unit_file_takes_the_units_of_the_new_one(tmp_path):
    def write(patch: str, unit: str) -> None:
        text = json.dumps({"item_a": {"a": unit, "b": "unknown"}})
        (tmp_path / f"units_{patch}.json").write_text(text, encoding="utf-8")

    write("1.10", "percent")
    units = load_units(tmp_path, "1.0", "1.10")
    assert [units.get("1.0", "item_a", k) for k in ("a", "b", "gone")] == ["pct", None, None]
    assert units.get("1.0", "item_a", "AbilityCooldown") == "flat"
    write("1.0", "flat")
    units = load_units(tmp_path, "1.0", "1.10")
    assert (units.get("1.0", "item_a", "a"), units.get("1.10", "item_a", "a")) == ("flat", "pct")


def test_changes_of_a_patch(tmp_path):
    old = {"item_a": {"a": 1, "b": 2}, "item_gone": {}}
    new = {"item_a": {"a": 5, "c": 0, "ItemKillable": 0}}
    window = World(tmp_path, RULES, new, old).window
    found = changes(window.previous, window.current, "item_a")
    assert {(c.kind, c.name, c.old, c.new) for c in found} == {
        ("value", "a", "1", "5"),
        ("key", "b", "2", None),
        ("key", "c", None, "0"),
        ("field", "ItemKillable", None, "0"),
    }
    gone = changes(window.previous, window.current, "item_gone")
    assert [(c.kind, c.old, c.new) for c in gone] == [("item", "1000", None)]


def test_flag_changes(project_root):
    old, new = (load_patch(project_root / "data", p) for p in ("7.41e", "7.42a"))
    flags = {c.name.partition(".")[2] for i in new.items for c in changes(old, new, i)}
    assert "apply_effectiveness" in flags
