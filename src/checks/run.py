"""Loads the rules and checks them against the data of both patches."""

from __future__ import annotations

from pathlib import Path

from checks.case import Case
from checks.effects import check_effects, check_texts, unknown_units
from checks.roles import check_roles, check_zero_keys
from checks.window import check_assumption_names, check_lists, check_shop, check_variants
from engine.prices import Concepts
from engine.problems import Problem, RulesError
from engine.records import Rules
from facts.units import Units
from facts.window import Window
from loader.rules import load_rules

ITEM_CHECKS = (check_effects, check_roles, check_texts, check_variants, check_assumption_names)


def load_checked(
    root: Path,
    window: Window,
    units: Units,
    concepts: Concepts,
) -> Rules:
    """Rules without errors, or `RulesError` with all of them."""
    rules, problems = load_rules(root, window)
    if not problems:
        # An item with a broken rule is not loaded, it would look like an item without a rule.
        problems += check_shop(rules, window)
    problems += check_rules(rules, window, units, concepts)
    if problems:
        raise RulesError(sorted(problems, key=lambda p: (p.loc.file, p.loc.line)))
    return rules


def check_rules(rules: Rules, window: Window, units: Units, concepts: Concepts) -> list[Problem]:
    cases = _cases(rules, window, units, concepts)
    found = [p for case in cases for check in ITEM_CHECKS for p in check(case)]
    found += check_zero_keys(cases)
    found += check_lists(rules, window, concepts)
    # One record serves two patches and several items: report its error once.
    unique = {(p.loc, p.key, p.message): p for p in reversed(found)}
    return list(reversed(unique.values()))


def keys_without_unit(
    rules: Rules, window: Window, units: Units, concepts: Concepts
) -> dict[str, list[str]]:
    """Item -> keys whose formulas are not checked for units, both patches together."""
    out: dict[str, list[str]] = {}
    for case in _cases(rules, window, units, concepts):
        for key in unknown_units(case):
            if key not in out.setdefault(case.rule.item, []):
                out[case.rule.item].append(key)
    return {item: keys for item, keys in out.items() if keys}


def _cases(rules: Rules, window: Window, units: Units, concepts: Concepts) -> list[Case]:
    return [
        Case(rules, window, units, concepts, patch, rule)
        for patch, by_item in rules.items.items()
        for rule in by_item.values()
    ]
