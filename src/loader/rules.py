"""rules/ and assumptions/ -> `Rules`. The files are read once for both patches."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from engine.problems import Loc, Problem, suggest
from engine.records import (
    Assumption,
    Excluded,
    HeroNumber,
    Incomparable,
    ItemRule,
    ModelChange,
    Rules,
)
from facts.window import Window
from loader.assumptions import SHARED, read_assumption, read_hero_number
from loader.block import Block, Report, Shape, read_rows
from loader.items import SharedAbility, read_item, read_shared_ability
from loader.strict_yaml import load_yaml

PATCH_FILE = Shape("the patch file", ("patch",), ("model_changes", "incomparable"))
MODEL_CHANGE = Shape("a model change", ("what", "why"))
INCOMPARABLE = Shape("an incomparable item", ("item", "why"))
FOLDERS = ("items", "abilities", "neutral")
OTHER_FILES = ("excluded.yaml", "patch.yaml", "known_keys.yaml")


def load_rules(root: Path, window: Window) -> tuple[Rules, list[Problem]]:
    """`root` holds rules/ and assumptions/. An item with a problem is not in the result."""
    problems: list[Problem] = []
    assumptions = _assumptions(root, problems)
    hero_numbers = _hero_numbers(root, assumptions, problems)
    shared = _shared_abilities(root, window, problems)
    common_is_broken = bool(problems)
    _unread_files(root, problems)
    items = _items(root, "items", window, shared, problems)
    if common_is_broken:
        # The checks would repeat the same error for each item.
        items = {patch: {} for patch in window.patches}
    model_changes, incomparable = _patch_file(root, window.current.patch, problems)
    excluded = _excluded(root, problems)
    rules = Rules(assumptions, items, model_changes, incomparable, excluded, hero_numbers)
    return rules, problems


def _assumptions(root: Path, problems: list[Problem]) -> dict[str, Assumption]:
    raw = load_yaml(root / "assumptions" / "assumptions.yaml", root, problems)
    report = Report("", problems)
    return {
        name: read_assumption(name, row, SHARED, report, raw.key_loc[name])
        for name, row in raw.items()
    }


def _hero_numbers(
    root: Path, assumptions: dict[str, Assumption], problems: list[Problem]
) -> dict[str, HeroNumber]:
    path = root / "assumptions" / "hero_numbers.yaml"
    if not path.exists():
        return {}
    raw = load_yaml(path, root, problems)
    report = Report("", problems)
    for name in raw:
        if name in assumptions:
            report.add("an assumption has the same name; delete one", raw.key_loc[name], name)
    return {
        name: read_hero_number(name, row, report, raw.key_loc[name]) for name, row in raw.items()
    }


def _unread_files(root: Path, problems: list[Problem]) -> None:
    for path in sorted((root / "rules").rglob("*")):
        name = path.relative_to(root / "rules")
        in_folder = str(name.parent) in FOLDERS and name.suffix == ".yaml"
        if path.is_dir() or path.suffix == ".md" or in_folder or str(name) in OTHER_FILES:
            continue
        message = (
            "nobody reads this file; move it to rules/items/, abilities/ or neutral/ as *.yaml"
        )
        problems.append(Problem(message, Loc(path.relative_to(root).as_posix(), 1)))


def _shared_abilities(
    root: Path, window: Window, problems: list[Problem]
) -> dict[str, SharedAbility]:
    return {
        path.stem: read_shared_ability(
            load_yaml(path, root, problems), Report(path.stem, problems), window.patches
        )
        for path in sorted((root / "rules" / "abilities").glob("*.yaml"))
    }


def load_neutral_rules(root: Path, window: Window, shop: Rules) -> tuple[Rules, list[Problem]]:
    """rules/neutral/ for a neutral window. Guesses come from the shop rules, so prices stay the same."""
    problems: list[Problem] = []
    shared = _shared_abilities(root, window, problems)
    items = _items(root, "neutral", window, shared, problems)
    return Rules(shop.assumptions, items, (), (), (), shop.hero_numbers), problems


def _items(
    root: Path,
    folder: str,
    window: Window,
    shared: dict[str, SharedAbility],
    problems: list[Problem],
) -> dict[str, dict[str, ItemRule]]:
    items: dict[str, dict[str, ItemRule]] = {patch: {} for patch in window.patches}
    owners: dict[str, Loc] = {}
    for path in sorted((root / "rules" / folder).glob("*.yaml")):
        file = load_yaml(path, root, problems)
        for first, raw in file.items():
            loc = file.key_loc[first]
            report = Report(first, [])
            written, rules = read_item(first, raw, loc, shared, report, window.patches)
            names = [name for w in written for name in _tiers_of(w, window)]
            for name in names:
                if name in owners:
                    report.add(f"it has a rule already at {owners[name]}; delete one", loc, name)
                owners[name] = loc
                if not any(name in window.data(p).items for p in window.patches):
                    known = window.current.items
                    report.add(f"no such item in the window; {suggest(name, known)}", loc, name)
            problems += report.problems
            if report.problems:
                continue
            for patch in window.patches:
                for name in names:
                    if name in window.data(patch).items:
                        items[patch][name] = replace(rules[patch], item=name)
    return items


def _tiers_of(name: str, window: Window) -> list[str]:
    """One rule of an enchantment serves all its tiers: `name@1`, `name@2`."""
    return [i for i in window.current.items if i.startswith(f"{name}@")] or [name]


def _patch_file(
    root: Path, current: str, problems: list[Problem]
) -> tuple[tuple[ModelChange, ...], tuple[Incomparable, ...]]:
    def model_change(row: Block) -> ModelChange:
        one = isinstance(row.raw.get("what"), str)
        what = (row.text("what"),) if one else row.names("what")
        return ModelChange(what, row.text("why"), row.loc)

    def incomparable(row: Block) -> Incomparable:
        return Incomparable(row.text("item"), row.text("why"), row.loc)

    path = root / "rules" / "patch.yaml"
    if not path.exists():
        return (), ()
    raw = load_yaml(path, root, problems)
    block = Block(raw, PATCH_FILE, Report("", problems), raw.loc)
    if block.text("patch") not in ("", current):
        message = "the records explain edits of an old window"
        block.error(f"{message}; delete both lists and write 'patch: {current}'", "patch")
    return (
        tuple(read_rows(block, "model_changes", MODEL_CHANGE, model_change)),
        tuple(read_rows(block, "incomparable", INCOMPARABLE, incomparable)),
    )


def _excluded(root: Path, problems: list[Problem]) -> tuple[Excluded, ...]:
    path = root / "rules" / "excluded.yaml"
    if not path.exists():
        return ()
    raw = load_yaml(path, root, problems)
    for item, why in raw.items():
        if not isinstance(why, str):
            problems.append(Problem("write the reason as a text", raw.key_loc[item], item))
    return tuple(Excluded(item, str(why), raw.key_loc[item]) for item, why in raw.items())
