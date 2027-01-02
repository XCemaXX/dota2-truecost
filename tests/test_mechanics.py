"""Tests for the table of mechanics."""

from engine.problems import Loc
from engine.records import Cast, Effect
from tools.mechanics import formula_text, lines, way

BUFF = Effect("armor", "flat", "benefit", "allies", "bonus", Cast("cd", "time"), Loc("a", 1), ())


def test_way_does_not_depend_on_the_names_of_keys_or_the_order_of_assumptions():
    other = Effect("armor", "flat", "benefit", "allies", "x", Cast("a", "b"), Loc("a", 1), ())
    assert way(BUFF) == way(other) == "allies, cast, lasts"
    assert formula_text(BUFF) == "bonus * time / cd"


def test_only_concepts_with_two_ways_by_default():
    table = {"benefit a flat": {"self, once": ["x"]}, "benefit b s": {"p": ["x"], "q": ["y"]}}
    assert "\n## benefit a flat" not in list(lines(table, [], False))
    assert "\n## benefit a flat" in list(lines(table, [], True))
    assert "\n## benefit b s" not in list(lines(table, ["a"], False))
