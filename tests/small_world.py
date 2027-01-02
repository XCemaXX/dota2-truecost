"""A tiny window of two patches, written to disk and read by the real code."""

import json
from pathlib import Path

from checks.run import load_checked
from engine.evaluate import ItemResult, evaluate_item
from engine.prices import Concepts, Price, PriceContext
from engine.problems import Problem, RulesError
from engine.records import Rules
from facts.units import Units, load_units
from facts.window import Window, load_window

ASSUMPTIONS = """
aura_avg_targets: {low: 1, mid: 1.5, high: 2, kind: judgement, name: "Targets", why: "Test."}
half_time: {low: 0.1, mid: 0.4, high: 0.5, kind: judgement, name: "Half time", why: "Test."}
discount: {low: 0.1, mid: 0.5, high: 0.9, kind: judgement, name: "Discount", why: "Test."}
"""

HEROES = {
    name: {
        "primary": primary,
        "attack_type": attack_type,
        **{key: 20 for key in ("str", "agi", "int")},
        **{f"{key}_gain": 2 for key in ("str", "agi", "int")},
        **{"damage_min": 28, "damage_max": 32, "attack_speed": 100, "attack_time": 1.7},
        **{"armor": 0, "magic_resistance": 25, "move_speed": 300},
        **{"health": 200, "health_regen": 1, "mana": 75, "mana_regen": 0},
    }
    for name, primary, attack_type in (
        ("strong", "str", "melee"),
        ("smart", "int", "ranged"),
        ("mixed", "universal", "melee"),
        ("quick", "agi", "ranged"),
    )
}
CONVERSIONS = """
health_per_str: [{since: 1.0, value: 22}, {since: 1.10, value: 20}]
health_regen_per_str: [{since: 1.0, value: 0.1}]
armor_per_agi: [{since: 1.0, value: 1/6}]
attack_speed_per_agi: [{since: 1.0, value: 1}]
mana_per_int: [{since: 1.0, value: 12}]
mana_regen_per_int: [{since: 1.0, value: 0.05}]
magic_resistance_pct_per_int: [{since: 1.0, value: 0.125}]
damage_per_primary_attribute: [{since: 1.0, value: 1}]
damage_per_attribute_universal: [{since: 1.0, value: 0.45}]
"""

GOLD = {
    ("armor", "flat"): 100.0,
    ("health_regen", "flat"): 20.0,
    ("move_speed", "flat"): 10.0,
    ("move_speed", "pct"): 40.0,
    ("attack_damage", "flat"): 50.0,
    ("attack_damage", "pct"): 90.0,
    ("spell_damage", "flat"): 8.0,
    ("silence", "s"): 1000.0,
    ("invisibility", "flat"): 1300.0,
}
CONCEPTS = Concepts(
    {c: tuple(u for d, u in GOLD if d == c) for c, _ in GOLD},
    one_time=frozenset({"invisibility"}),
    per_second=frozenset({"spell_damage"}),
)


def price(concept: str, unit: str, context: PriceContext) -> Price:
    return Price(GOLD[concept, unit], "judgement")


class World:
    """`old` and `new` are items of the patches A and B: name -> key -> value.

    A key that starts with a capital letter is a field outside AbilityValues.
    """

    def __init__(
        self,
        root: Path,
        rules: str,
        new: dict[str, dict],
        old: dict[str, dict] | None = None,
        percent: tuple[str, ...] = (),
        assumptions: str = ASSUMPTIONS,
        **files: str,
    ):
        self.root = root
        old = new if old is None else old
        self.write("data/window.yaml", "previous: 1.0\ncurrent: 1.10\n")
        self.write("data/items_1.0.txt", _valve_file(old))
        self.write("data/items_1.10.txt", _valve_file(new))
        units = {
            item: {k: "percent" if k in percent else "flat" for k in keys if k[0].islower()}
            for item, keys in new.items()
        }
        self.write("data/units_1.10.json", json.dumps(units))
        self.write("data/heroes_1.10.json", json.dumps(HEROES))
        self.write("data/attribute_conversions.yaml", CONVERSIONS)
        levels = {
            "item_b": {"n": 500, "minute": 10, "level": 11},
            "item_rare": {"n": 5, "minute": 40, "level": 30},
        }
        self.write("data/purchase_levels_1.0.json", json.dumps(levels))
        self.write("data/hero_items_1.0.json", "{}")
        self.write("rules/items/test.yaml", rules)
        self.write("assumptions/assumptions.yaml", assumptions)
        for name, text in files.items():
            self.write(f"rules/{name.replace('__', '/')}.yaml", text)

    def write(self, name: str, text: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    @property
    def window(self) -> Window:
        return load_window(self.root / "data")

    @property
    def units(self) -> Units:
        return load_units(self.root / "data", *self.window.patches)

    def load(self) -> Rules:
        return load_checked(self.root, self.window, self.units, CONCEPTS)

    def problems(self) -> list[Problem]:
        try:
            self.load()
        except RulesError as e:
            return e.problems
        return []

    def result(self, item: str = "item_a", patch: str = "1.10") -> ItemResult:
        return evaluate_item(self.load(), self.window, patch, item, price)


def _valve_file(items: dict[str, dict]) -> str:
    lines = ['"DOTAAbilities"', "{"]
    for name, keys in items.items():
        fields = {"ItemCost": 1000, **{k: v for k, v in keys.items() if k[0].isupper()}}
        lines += [f'"{name}"', "{", *(f'"{k}" "{v}"' for k, v in fields.items())]
        lines += ['"AbilityValues"', "{"]
        lines += [f'"{k}" "{v}"' for k, v in keys.items() if k[0].islower()]
        lines += ["}", "}"]
    return "\n".join([*lines, "}"]) + "\n"


def item(body: str, name: str = "item_a") -> str:
    """A rule with one ability `Use`, `body` holds its fields."""
    return f"{name}:\n  checked_by: agent\n  abilities:\n    Use:\n" + _indent(body, 6)


def stats(*rows: str, name: str = "item_a") -> str:
    lines = "".join(f"    - {{{row}}}\n" for row in rows)
    return f"{name}:\n  checked_by: agent\n  stats:\n{lines}"


def _indent(text: str, size: int) -> str:
    return "".join(" " * size + line + "\n" for line in text.strip().splitlines())
