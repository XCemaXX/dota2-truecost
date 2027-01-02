"""Prices: hand-computed gold for each kind, and an error with a name instead of a zero."""

from pathlib import Path

import pytest

from checks.run import load_checked
from engine.price_rules import PriceBook
from engine.prices import Buyer, price_context
from engine.problems import Problem
from loader.prices import load_prices
from tests.small_world import HEROES, World, item, stats

PRICES = """
armor: {name: "Armor", group: defense, flat: {shop: item_mail, why: "w"}}
move_speed:
  name: "Speed"
  group: movement
  flat: {shop: item_boots, why: "w"}
  pct: {link: move_speed * 100 / 100 * discount, why: "w"}
health_regen: {name: "Regen", group: sustain, flat: {rest: item_big, why: "w"}}
silence: {name: "Silence", group: disable, s: {judgement: {low: 1, mid: 900, high: 1000}, why: "w"}}
invisibility: {name: "Hidden", group: special, one_time: true, flat: {link: cost(item_mail) + armor, why: "w"}}
"""
RULES = (
    stats("benefit: armor, unit: flat, amount: a", name="item_mail")
    + stats("benefit: move_speed, unit: flat, amount: {melee: s, ranged: null}", name="item_boots")
    + item(
        "effects:\n"
        "  - {benefit: armor, unit: flat, amount: a, to: self, when: always}\n"
        "  - {cost: move_speed, unit: flat, amount: s, to: self, when: always}\n"
        "  - {benefit: health_regen, unit: flat, amount: r, to: self, when: {attack: odds}}",
        "item_big",
    )
)
ITEMS = {
    "item_mail": {"a": 10, "ItemCost": 500},
    "item_boots": {"s": 40, "ItemCost": 400},
    "item_big": {"a": 4, "s": 5, "r": 8, "odds": 25, "ItemCost": 1000},
}


def book(tmp_path: Path, prices: str = PRICES, rules: str = RULES, old: dict | None = None):
    world = World(tmp_path, rules, ITEMS, old, percent=("odds",))
    world.write("assumptions/prices.yaml", prices)
    problems: list[Problem] = []
    table = load_prices(tmp_path, problems)
    if problems:
        return problems
    loaded = load_checked(tmp_path, world.window, world.units, table.concepts)
    result = PriceBook(table, loaded, world.window)
    return result.problems() or result


def test_each_kind(tmp_path: Path):
    prices = book(tmp_path)
    context = price_context(prices.rules, prices.window, "1.10")
    armor, speed = 500 / 10, 400 / (40 * 0.5)
    for concept, unit, gold in (
        ("armor", "flat", armor),
        ("move_speed", "flat", speed),
        ("move_speed", "pct", speed * 0.5),
        ("health_regen", "flat", (1000 - 4 * armor + 5 * speed) / (8 * 0.25)),
        ("silence", "s", 900),
        ("invisibility", "flat", 500 + armor),
    ):
        assert prices.price(concept, unit, context).gold == pytest.approx(gold), concept
    regen = prices.price("health_regen", "flat", context)
    assert regen.anchors == ("item_big", "item_boots", "item_mail")
    assert regen.uses == ("armor", "move_speed")


@pytest.mark.parametrize(
    "old, new, words",
    [
        ("link: cost(item_mail) + armor", "link: invisibility", "invisibility -> invisibility"),
        ("shop: item_mail", "link: health_regen", "armor -> health_regen -> armor"),
        ("rest: item_big", "shop: item_big", "sells armor, move_speed too"),
        ("shop: item_boots", "shop: item_mail", "sells 'move_speed' 0 times"),
        ("cost(item_mail)", "cost(item_male)", "did you mean 'item_mail'?"),
        ("shop: item_mail", "shop: item_axe", "1.10 has no item_axe"),
        ("discount, why", "discount / (discount - discount), why", "division by zero"),
        ("mid: 900, high: 1000", "mid: 900, high: inf", "must grow"),
        ("+ armor", "+ armour", "did you mean 'armor'?"),
        ("+ armor", "- 100 * armor", "must be more than zero"),
        ("armor: {name", "armor_pct: {name", "cannot end with '_pct'"),
        ("mid: 900", "mid: 2", ""),
        ("shop: item_mail, why", "shop: item_mail, rest: item_big, why", "write one of"),
        ("low: 1, mid: 900", "low: 1000, mid: 900", "must grow"),
        ("+ armor", "+ 5 * armor", "is a guess without a name"),
    ],
)
def test_error_names_the_price(tmp_path: Path, old: str, new: str, words: str):
    assert old in PRICES
    found = book(tmp_path, PRICES.replace(old, new, 1))
    if not words:
        assert isinstance(found, PriceBook)
        return
    assert any(words in p.message for p in found), [str(p) for p in found]
    assert all(p.loc.file == "assumptions/prices.yaml" for p in found)


def test_anchor_that_is_not_in_the_old_patch(tmp_path: Path):
    old = {name: keys for name, keys in ITEMS.items() if name != "item_boots"}
    found = book(tmp_path, old=old)
    assert {p.key for p in found} >= {"move_speed"}
    assert any("1.0 has no item_boots" in p.message for p in found)


def test_anchor_that_left_the_shop(tmp_path: Path, monkeypatch):
    monkeypatch.setitem(ITEMS, "item_mail", {**ITEMS["item_mail"], "IsObsolete": 1})
    found = book(tmp_path)
    assert any("item_mail is not in the shop" in p.message for p in found)


def test_anchor_that_takes_the_stat(tmp_path: Path):
    found = book(tmp_path, rules=RULES.replace("- {benefit: armor", "- {cost: armor", 1))
    assert any("takes 'armor' from the owner" in p.message for p in found)


def test_price_names_the_assumptions_of_its_anchor(tmp_path: Path):
    rules = RULES.replace("when: {attack: odds}}", "when: {attack: odds}, times: [discount]}")
    prices = book(tmp_path, rules=rules)
    context = price_context(prices.rules, prices.window, "1.10")
    assert "discount" in prices.price("health_regen", "flat", context).uses


def test_price_of_an_attribute_depends_on_the_hero_and_on_the_patch(tmp_path: Path):
    text = "strength: {name: s, group: g, flat: {link: health_per_str + damage_per_str * armor, why: w}}"
    prices = book(tmp_path, PRICES + text)

    def gold(patch: str, hero: str | None) -> float:
        owner = Buyer(None if hero is None else HEROES[hero])
        context = price_context(prices.rules, prices.window, patch, owner)
        return prices.price("strength", "flat", context).gold

    armor = 500 / 10
    assert gold("1.10", "strong") == pytest.approx(20 + armor)
    assert gold("1.10", "smart") == pytest.approx(20)
    assert gold("1.10", "mixed") == pytest.approx(20 + 0.45 * armor)
    assert gold("1.10", None) == pytest.approx(20 + 1.45 / 4 * armor)
    assert gold("1.0", "smart") == pytest.approx(22)
