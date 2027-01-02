"""Every non-zero key of an item has exactly one role: read by an effect, skipped or unpriced."""

from __future__ import annotations

from typing import Iterator

from checks.case import Case
from engine.problems import Loc, Problem
from engine.records import ItemRule

NEED_NOTE = ("cooldown", "not_counted", "other")


def key_records(rule: ItemRule) -> Iterator[tuple[str, str, Loc]]:
    """(name, role, place). The names of an effect can also be assumptions."""
    for effect in rule.effects:
        for name in effect.formula_names:
            yield name, "effect", effect.loc
    for skip in rule.skips:
        for name in skip.keys:
            yield name, "skip", skip.loc
    for unpriced in rule.unpriced:
        for name in unpriced.keys:
            yield name, "unpriced", unpriced.loc


def check_roles(case: Case) -> Iterator[Problem]:
    keys = case.item.keys
    first: dict[str, tuple[str, Loc]] = {}
    for name, role, loc in key_records(case.rule):
        if name not in keys:
            if role != "effect":
                yield case.no_key(name, loc)
            continue
        other, place = first.setdefault(name, (role, loc))
        if role != other or (role != "effect" and place != loc):
            yield case.problem(f"two roles: {other} at {place}, and {role}; keep one", loc, name)
    for name, key in keys.items():
        if key.needs_role and key.value != 0 and name not in first:
            value = "not a number" if key.value is None else f"{key.value:g}"
            place = Loc(case.window.data(case.patch).file, key.line)
            message = f"no role, {value} at {place}; add it to stats, effects, skip or unpriced"
            yield case.problem(message, case.rule.loc, name)
    yield from _skips(case)


def _skips(case: Case) -> Iterator[Problem]:
    for skip in case.rule.skips:
        cooldowns = [k for k in skip.keys if case.is_cooldown(k)]
        if not skip.note and (skip.reason in NEED_NOTE or cooldowns):
            what = f"reason '{skip.reason}'" if skip.reason in NEED_NOTE else "a skipped cooldown"
            message = f"{what} needs a 'note' why it does not matter"
            yield case.problem(message, skip.loc, (cooldowns or list(skip.keys))[0])
        if "AbilityChannelTime" in skip.keys and not (skip.covered_by or skip.note):
            message = "a channel is a cost; name its discount in 'covered_by', or add a 'note'"
            yield case.problem(message, skip.loc, "AbilityChannelTime")
        same_ability = [e for e in case.rule.effects if skip.ability and e.ability == skip.ability]
        if skip.covered_by and not any(skip.covered_by in e.times for e in same_ability):
            message = (
                f"'{skip.covered_by}' multiplies no effect of the same ability; "
                "add it to 'times', or delete 'covered_by'"
            )
            yield case.problem(message, skip.loc, skip.keys[0])


def check_zero_keys(cases: list[Case]) -> Iterator[Problem]:
    """A record on a zero key would hide the day when Valve gives it a value."""
    alive: dict[tuple[Loc, str], bool] = {}
    items: dict[tuple[Loc, str], str] = {}
    for case in cases:
        for name, _, loc in key_records(case.rule):
            if name in case.item.keys:
                place = (loc, name)
                alive[place] = alive.get(place, False) or case.item.keys[name].value != 0
                items.setdefault(place, case.rule.item)
    for (loc, name), is_alive in alive.items():
        if not is_alive:
            message = "it is zero in every patch of the window; a zero key needs no role, delete it"
            yield Problem(message, loc, items[loc, name], name)
