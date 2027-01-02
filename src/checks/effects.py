"""Checks of one effect: names, units, signs, time."""

from __future__ import annotations

import re
from dataclasses import replace
from typing import Callable, Iterator

from checks.case import Case, snake
from engine import formula
from engine.evaluate import quantity
from engine.problems import Loc, Problem, suggest
from engine.records import TYPE_SHARES, Always, Amount, Attack, Cast, Effect, Once, Pair, side

TARGETS = "aura_avg_targets"
GROUPS = ("allies", "enemies")

_COST_WORD = re.compile(
    r"(^|_)(drain|cost|penalty|loss(?!_reduction)|sacrifice|armor_reduction|speed_reduction)(_|$)"
)
_PLACE = re.compile(r"\{([^{}]*)\}")


def check_effects(case: Case) -> Iterator[Problem]:
    for effect in case.rule.effects:
        keys = ", ".join(_amount_keys(case, effect))
        for problem in _check_effect(case, effect):
            yield problem if problem.key else replace(problem, key=keys)
    yield from _sides(case)
    yield from _repeats(case)


def _check_effect(case: Case, effect: Effect) -> Iterator[Problem]:
    yield from _concept(case, effect)
    yield from _targets(case, effect)
    yield from _signs(case, effect)
    unknown = list(_unknown_names(case, effect))
    yield from unknown
    if not unknown:
        yield from _units(case, effect)
        yield from _quantity(case, effect)


def _concept(case: Case, effect: Effect) -> Iterator[Problem]:
    units = case.concepts.units.get(effect.concept)
    if units is None:
        fix = suggest(effect.concept, case.concepts.units)
        yield case.problem(f"no concept '{effect.concept}'; {fix}", effect.loc)
    elif effect.unit not in units:
        message = f"'{effect.concept}' has no price per '{effect.unit}'; use {' or '.join(units)}"
        yield case.problem(message, effect.loc)
    if effect.concept in case.concepts.one_time and isinstance(effect.when, Always):
        message = f"'{effect.concept}' is a one-time effect, never 'always'; write a cast or 'once'"
        yield case.problem(message, effect.loc)
    if effect.concept in case.concepts.per_second and isinstance(effect.when, Once):
        message = f"the price of '{effect.concept}' is for a point every second, never 'once'"
        yield case.problem(f"{message}; divide it by the cooldown, or write 'always'", effect.loc)
    if effect.unit == "s" and isinstance(effect.when, Cast) and effect.when.lasts:
        message = "'amount' in seconds is the duration already; delete 'lasts'"
        yield case.problem(message, effect.loc)
    if isinstance(effect.when, Once) and not effect.note:
        yield case.problem("'once' needs a 'note' why time does not divide it", effect.loc)


def _repeats(case: Case) -> Iterator[Problem]:
    first: dict[tuple[object, ...], Loc] = {}
    for effect in case.rule.effects:
        what = (effect.concept, effect.unit, effect.sign, effect.to, effect.amount, effect.when)
        place = first.setdefault(what, effect.loc)
        if place != effect.loc:
            keys = ", ".join(_amount_keys(case, effect))
            yield case.problem(f"the same effect is at {place}; delete one", effect.loc, keys)


def _targets(case: Case, effect: Effect) -> Iterator[Problem]:
    if effect.to in GROUPS and TARGETS not in effect.times:
        yield case.problem(f"'to: {effect.to}' needs {TARGETS} in 'times'", effect.loc)
    if effect.to not in GROUPS and TARGETS in effect.times:
        message = f"{TARGETS} counts a group, 'to: {effect.to}' is one hero; change one of them"
        yield case.problem(message, effect.loc)


def _signs(case: Case, effect: Effect) -> Iterator[Problem]:
    for key in _amount_keys(case, effect):
        # A proc has no cast: its own cooldown is a part of the chance.
        if case.is_cooldown(key) and not isinstance(effect.when, Attack):
            yield case.problem("a cooldown in 'amount'; move it to 'when'", effect.loc, key)
        own_benefit = effect.sign == "benefit" and effect.to == "self"
        if own_benefit and not effect.note and _COST_WORD.search(snake(key)):
            message = "the name says a cost, the rule says a benefit; write 'cost', or add a 'note'"
            yield case.problem(message, effect.loc, key)


def _amount_keys(case: Case, effect: Effect) -> list[str]:
    both = dict.fromkeys(effect.amount_names(True) + effect.amount_names(False))
    return [n for n in both if n in case.item.keys]


def _unknown_names(case: Case, effect: Effect) -> Iterator[Problem]:
    for name in effect.formula_names:
        if name not in case.values:
            yield case.no_key(name, effect.loc)
    for name in effect.assumption_names:
        if name not in case.assumptions:
            fix = suggest(name, case.assumptions)
            yield case.problem(f"no such assumption; {fix}", effect.loc, name)


def _unit_reader(case: Case) -> Callable[[str], str | None]:
    return lambda name: case.unit(name) if name in case.item.keys else "any"


def _slots(effect: Effect) -> Iterator[tuple[str, str, int]]:
    """Place in the record, formula, power of percent that it must have."""

    def texts(amount: Amount) -> list[str]:
        return [t for t in dict.fromkeys((side(amount, True), side(amount, False))) if t]

    for text in texts(effect.amount):
        yield "amount", text, int(effect.unit == "pct")
    if isinstance(effect.when, Attack):
        for text in texts(effect.when.chance):
            yield "attack", text, 1
    if isinstance(effect.when, Cast):
        yield "cast", effect.when.cooldown, 0
        if effect.when.lasts:
            yield "lasts", effect.when.lasts, 0


def _units(case: Case, effect: Effect) -> Iterator[Problem]:
    for slot, text, wanted in _slots(effect):
        try:
            degree = formula.percent_degree(text, _unit_reader(case))
        except formula.UnknownUnit:
            continue
        except formula.FormulaError as e:
            yield case.problem(f"{slot}: {e}; fix the formula", effect.loc)
            continue
        if degree is not None and degree != wanted:
            found = {0.0: "flat", 1.0: "a percent"}.get(degree, f"percent to the power {degree:g}")
            need = "a percent" if wanted else "flat"
            fix = "change 'unit' or the formula" if slot == "amount" else "change the formula"
            message = f"{slot} '{text}' is {found} in the Valve data, here it must be {need}; {fix}"
            yield case.problem(message, effect.loc)


def unknown_units(case: Case) -> list[str]:
    """Keys that the effects read and nobody knows the unit of. Not an error."""
    names = [n for e in case.rule.effects for n in e.formula_names if n in case.item.keys]
    return [n for n in dict.fromkeys(names) if case.unit(n) is None]


def _quantity(case: Case, effect: Effect) -> Iterator[Problem]:
    for melee in (True, False):
        try:
            got = quantity(effect, melee, case.values)
        except formula.FormulaError as e:
            yield case.problem(f"{case.patch}: {e}; fix it, or mark the record", effect.loc)
            return
        if got.amount < 0 or got.time < 0:
            message = (
                f"the effect is negative, {got.text}; "
                "the sign is 'benefit' or 'cost', write a negative Valve key with a minus, -key"
            )
            yield case.problem(message, effect.loc)
            return
        if got.time > 1 and not effect.note:
            message = f"more than all the time, {got.text}; fix 'when', or add a 'note'"
            yield case.problem(message, effect.loc)
            return


def _hero_type(key: str, keys: dict[str, object]) -> tuple[str, str]:
    """(name without the type, type). `_range` is a type only next to a twin, else a distance."""
    for ending, hero in (("_melee", "melee"), ("_ranged", "ranged"), ("_range", "ranged")):
        stem = key.removesuffix(ending)
        if stem != key and (ending != "_range" or stem in keys or f"{stem}_melee" in keys):
            return stem, hero
    return key, ""


def _time_formulas(effect: Effect) -> tuple[Amount | None, ...]:
    if isinstance(effect.when, Cast):
        return effect.when.cooldown, effect.when.lasts
    return (effect.when.chance,) if isinstance(effect.when, Attack) else ()


def _sides(case: Case) -> Iterator[Problem]:
    """Every hero gets one of the two keys written for melee and ranged."""
    keys: dict[str, object] = {**case.item.keys}
    for hero in ("melee", "ranged"):
        full: dict[str, str] = {}  # name without the type -> key that counts in full
        for effect in case.rule.effects:
            for amount in (effect.amount, *_time_formulas(effect)):
                text = side(amount, hero == "melee") if amount else None
                if text is None:
                    continue
                read = formula.names(text)
                partly = any(n in TYPE_SHARES for n in read)
                for key in (n for n in read if n in keys):
                    stem, owner = _hero_type(key, keys)
                    if owner and partly and not formula.multiplied(text, key, f"{owner}_share"):
                        message = f"a {owner} key without '{owner}_share'; multiply them"
                        yield case.problem(message, effect.loc, key)
                    if isinstance(amount, Pair) and owner not in ("", hero):
                        message = f"a {owner} key on the {hero} side of the pair; swap the sides"
                        yield case.problem(message, effect.loc, key)
                    if not isinstance(amount, Pair) and owner not in ("", hero):
                        # A formula with the shares of both types reads both on purpose.
                        if not partly and not effect.note:
                            message = (
                                f"a {hero} hero gets it too; write {{melee: ..., ranged: ...}}, "
                                "or explain it in a 'note'"
                            )
                            yield case.problem(message, effect.loc, key)
                    twin = full.setdefault(stem, key) if not partly else key
                    if twin != key:
                        message = (
                            f"one hero gets both it and '{twin}'; "
                            "write one record with {melee: ..., ranged: ...}"
                        )
                        yield case.problem(message, effect.loc, key)


def check_texts(case: Case) -> Iterator[Problem]:
    texts: list[tuple[str, Loc, tuple[str, ...]]]
    texts = [(case.rule.text, case.rule.loc, case.window.patches)]
    texts += [(e.text, e.loc, e.patches) for e in case.rule.effects]
    texts += [(u.why, u.loc, u.patches) for u in case.rule.unpriced]
    for text, loc, patches in texts:
        if not case.is_last(patches):
            continue
        for key in _PLACE.findall(text):
            if key not in case.item.keys:
                fix = suggest(key, case.item.keys)
                yield case.problem(f"the site text reads a key that is not there; {fix}", loc, key)
        if re.search(r"\d", _PLACE.sub("", text)):
            yield case.problem("a number in the site text; write {key} instead", loc)
