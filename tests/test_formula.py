import pytest

from engine.formula import FormulaError, UnknownUnit, evaluate, names, parse, percent_degree

UNITS = {"pct": "pct", "flat": "flat", "crit": "pct", "guess": "any", "new": None}


def test_value():
    values = {"a": 1, "b": 16, "c": 4}
    assert evaluate("-a + sqrt(b) * (c - 1) / 100", values) == pytest.approx(-0.88)
    assert evaluate("(b + c) / 2", values) == 10
    assert evaluate("(100 + b) / 2", {"b": 20}) == 60
    assert names("b + sqrt(a) - b") == ["b", "a"]


@pytest.mark.parametrize(
    "text",
    [
        "a.b", "a if b else c", "f(a)", "sqrt(a, b)", "sqrt", "a ** 2", "'x'", "", "[1]", "True", "a +",
        "a * 0.5", "a / 2", "a * 2", "2 * a", "(a - b) / 2", "a * 3", "-(a + b)", "-1",
        "(a + 0) / 2", "(100 + 100) / 2", "(a + a) / 2", "(a + b + c) / 2",
        "a / (1 + 1)", "a * (1 - 1)",
    ],
)  # fmt: skip
def test_rejected(text):
    with pytest.raises(FormulaError):
        parse(text)


@pytest.mark.parametrize("text, values", [("a / b", {"a": 1, "b": 0}), ("sqrt(-a)", {"a": 1})])
def test_no_value(text, values):
    with pytest.raises(FormulaError):
        evaluate(text, values)


@pytest.mark.parametrize(
    "text, degree",
    [
        ("pct", 1),
        ("pct / 100 * flat", 0),
        ("crit - 100", 1),
        ("1 - pct / 100", 0),
        ("pct * pct / 100", 1),
        ("flat * flat", 0),
        ("pct * guess", 1),
        ("flat * guess / flat", 0),
        ("guess", None),
        ("1", None),
        ("flat * (guess / 100)", 0),
    ],
)
def test_percent_degree(text, degree):
    assert percent_degree(text, UNITS.__getitem__) == degree


@pytest.mark.parametrize("text", ["pct + flat", "flat / 100", "flat * (1 / 100)"])
def test_mixed_units(text):
    with pytest.raises(FormulaError):
        percent_degree(text, UNITS.__getitem__)


def test_unknown_unit():
    with pytest.raises(UnknownUnit, match="new"):
        percent_degree("pct + new", UNITS.__getitem__)
