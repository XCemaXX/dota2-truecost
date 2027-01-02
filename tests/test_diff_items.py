"""
Tests for the items.txt diff tool.
"""

from tools.diff_items import diff_items


def test_reports_added_removed_and_changed():
    old = {"item_a": {"ItemCost": "100"}, "item_gone": {"ItemCost": "1"}}
    new = {"item_a": {"ItemCost": "150"}, "item_new": {"ItemCost": "2"}}
    lines = diff_items(old, new)
    assert lines[0] == "ADDED: item_new"
    assert lines[1] == "REMOVED: item_gone"
    assert "  ItemCost: 100 -> 150" in lines


def test_value_block_equals_plain_value():
    old = {"item_a": {"AbilityValues": {"slow": "25"}}}
    new = {"item_a": {"AbilityValues": {"slow": {"value": "25"}}}}
    assert not any("slow" in line for line in diff_items(old, new))
