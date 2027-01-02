"""The report previous patch -> current patch names a cause of every shift."""

import shutil
from dataclasses import replace
from pathlib import Path

import pytest
import yaml

from pipeline.model import ROOT, Model, load_model
from report.changes import change_record
from report.compare import NO_REASON, SMALL, Report, compare, text


@pytest.fixture(scope="module")
def model() -> Model:
    return load_model()


@pytest.fixture(scope="module")
def report(model: Model) -> Report:
    return compare(model)


def test_every_edit_of_the_model_has_a_reason(report: Report):
    assert not report.without_reason


def test_anchor_shows_its_own_edit(report: Report, model: Model):
    """An anchor is always 100% in its own prices, so only C can show the edit of Valve."""
    anchors = {r.source for r in model.prices.table.rules.values() if r.kind in ("shop", "rest")}
    found = [s for s in report.shifts if s.item in anchors]
    assert found
    for shift in found:
        assert (shift.b, shift.d) == (pytest.approx(100), pytest.approx(100)), shift.item
        if abs(shift.c - 100) > SMALL:
            assert shift.content, shift.item


def test_mean_is_between_melee_and_ranged(report: Report):
    for shift in report.shifts:
        low, high = sorted(shift.sides.values())
        assert low - 1e-6 <= shift.d - shift.b <= high + 1e-6, shift.item


def test_every_step_has_a_cause(report: Report):
    for shift in report.shifts:
        assert shift.content or abs(shift.c - shift.b) <= SMALL, shift.item
        assert shift.anchors or abs(shift.d - shift.c) <= SMALL, shift.item


def test_text_lists_moved_items(report: Report):
    causes = text(report).split("Causes\n")[1]
    for shift in report.shifts:
        name = shift.item.removeprefix("item_")
        assert (f"\n{name}\n" in f"\n{causes}") == shift.moved, name


def _copy(folder: Path, what: str = "") -> Path:
    for name in ("rules", "assumptions"):
        shutil.copytree(ROOT / name, folder / name)
    path = folder / "assumptions" / "assumptions.yaml"
    old = path.read_text("utf-8")
    new = old.replace("{low: 1, mid: 1.5, high: 2.5,", "{low: 1, mid: 2, high: 2.5,")
    assert new != old
    path.write_text(new, "utf-8")
    # Only the record under test: the real ones explain the same items.
    changes = [{"what": what, "why": "Test."}] if what else []
    path = folder / "rules" / "patch.yaml"
    data = yaml.safe_load(path.read_text("utf-8")) | {"model_changes": changes}
    path.write_text(yaml.safe_dump({k: v for k, v in data.items() if v}), "utf-8")
    return folder


def test_edit_of_an_assumption_needs_one_record(tmp_path: Path):
    auras = {"item_vladmir", "item_mekansm"}
    silent = compare(load_model(_copy(tmp_path / "1")))
    assert auras <= set(silent.without_reason)
    assert NO_REASON in text(silent)

    explained = compare(load_model(_copy(tmp_path / "2", "aura_avg_targets")))
    assert not auras & set(explained.without_reason)


def test_conversion_is_a_cause_of_a_price_shift(report: Report, model: Model):
    conversions = model.window.heroes.conversions
    previous = model.window.previous.patch
    old = conversions[previous] | {"damage_per_attribute_universal": 0.6}
    heroes = replace(model.window.heroes, conversions={**conversions, previous: old})
    window = replace(model.window, heroes=heroes)
    shifts = compare(replace(model, prices=replace(model.prices, window=window))).shifts
    (blade,) = [s for s in shifts if s.item == "item_blade_of_alacrity"]
    assert "damage_per_agi" in blade.anchors[0]
    (ogre,) = [s for s in report.shifts if s.item == "item_ogre_axe"]
    assert "health_per_str 22 -> 20" in ogre.anchors[0]


def test_page_keeps_the_three_causes_apart(report: Report, model: Model):
    record = change_record(model)
    assert (record["previous"], record["current"]) == model.window.patches
    assert {r["id"] for r in record["items"]} == {s.item for s in report.shifts if s.moved}
    assert [r["id"] for r in record["new"]] == list(report.new)
    assert [r["id"] for r in record["gone"]] == report.gone
    shifts = {s.item: s for s in report.shifts}
    current = model.window.current.patch
    for row in record["items"]:
        shift = shifts[row["id"]]
        costs = (model.result(row["id"], p).cost for p in model.window.patches)
        assert (row["cost_before"], row["cost_after"]) == tuple(costs)
        for side in ("melee", "ranged"):
            assert row[side] == pytest.approx(shift.sides[side], abs=0.06)
        assert row["part_without_price"] == bool(model.rules.items[current][row["id"]].unpriced)
        valve = pytest.approx(row["by_valve"], abs=0.12)
        assert row["by_item"] + row["by_price"] == valve, row["id"]
        assert row["after"] - row["before"] == valve, row["id"]
        assert row["before"] - row["published"] == pytest.approx(row["by_model"], abs=0.06)
        for step, why in (
            ("by_item", "why_item"),
            ("by_price", "why_price"),
            ("by_model", "why_model"),
        ):
            assert row[why] or not row[step], row["id"]


def test_excluded_item_is_not_gone(model: Model):
    record = change_record(model)
    names = {r["id"] for key in ("items", "new", "gone") for r in record[key]}
    assert "item_gem" not in names
