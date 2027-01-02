"""Checks of the two patches together, and of the lists that name items."""

from __future__ import annotations

from typing import Iterator

from checks.case import Case
from engine.prices import Concepts
from engine.problems import Loc, Problem, suggest
from engine.records import TYPE_SHARES, Rules
from facts.window import Window


def check_variants(case: Case) -> Iterator[Problem]:
    """A record of one patch is a change of Valve. If all its keys live in both, it is ours."""
    if case.other_item is None:
        return
    here, there = case.item.keys, case.other_item.keys
    for effect in case.rule.effects:
        if effect.variant_why or case.other_patch in effect.patches:
            continue
        keys = [n for n in effect.formula_names if n in here or n in there]
        if all(k in x and x[k].value != 0 for k in keys for x in (here, there)):
            message = (
                f"only for {case.patch}, and {case.other_patch} has the same keys; "
                "delete the mark, or explain it in 'variant_why'"
            )
            yield case.problem(message, effect.loc, ", ".join(keys))


def check_assumption_names(case: Case) -> Iterator[Problem]:
    for name, assumption in case.assumptions.items():
        if name in case.item.keys or name in TYPE_SHARES:
            message = "the same name is an item key or a share of melee or ranged heroes; rename the assumption"
            yield case.problem(message, assumption.loc, name)


def check_lists(rules: Rules, window: Window, concepts: Concepts) -> Iterator[Problem]:
    """patch.yaml and excluded.yaml name things that exist."""
    previous, current = window.previous.items, window.current.items
    own = {n for by_item in rules.items.values() for r in by_item.values() for n in r.assumptions}
    known = {
        *rules.assumptions,
        *rules.hero_numbers,
        *own,
        *concepts.units,
        *previous,
        *current,
        "heroes",
    }
    for change in rules.model_changes:
        for name in change.what:
            if name not in known:
                message = f"no such assumption, concept or item; {suggest(name, known)}"
                yield Problem(message, change.loc, key=name)
    for record in rules.incomparable:
        if record.item not in previous or record.item not in current:
            message = "it is not in both patches, there is nothing to compare; delete the record"
            yield Problem(message, record.loc, record.item)
    for excluded in rules.excluded:
        if excluded.item not in previous and excluded.item not in current:
            message = "no such item in the window; delete the line"
            yield Problem(message, excluded.loc, excluded.item)
        if any(excluded.item in by_item for by_item in rules.items.values()):
            message = "it is excluded and has a rule; delete one"
            yield Problem(message, excluded.loc, excluded.item)


def check_shop(rules: Rules, window: Window) -> Iterator[Problem]:
    from_rules = {*rules.items[window.current.patch], *(e.item for e in rules.excluded)}
    for name, item in window.current.items.items():
        if item.in_shop and name not in from_rules:
            message = (
                f"a shop item without a rule; run `uv run python -m tools.draft_rule {name}` "
                "from src/, or add it to rules/excluded.yaml"
            )
            yield Problem(message, Loc(window.current.file, item.line), name)
