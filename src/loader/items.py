"""One item of rules/items/, or one ability of rules/abilities/ -> records."""

from __future__ import annotations

import re
from dataclasses import dataclass, replace
from typing import Any

from engine.problems import Loc, suggest
from engine.records import (
    Always,
    Attack,
    Cast,
    Effect,
    ItemRule,
    Once,
    Skip,
    Toggle,
    Unpriced,
    When,
)
from loader.assumptions import OWN, read_assumption
from loader.block import Block, Report, Shape, read_rows
from loader.strict_yaml import YMap

SPAN = ("since", "until")
SIGNS = ("benefit", "cost")
DEFAULTS = ("to", "when", "times")
UNITS = ("flat", "pct", "s")
RECEIVERS = ("self", "ally", "allies", "enemy", "enemies")
CHECKED_BY = ("nobody", "agent", "author")
REASONS = (
    "creeps",
    "buildings",
    "area",
    "timing",
    "visual",
    "resource",
    "cooldown",
    "not_counted",
    "other",
)

ITEM = Shape(
    "an item",
    ("checked_by",),
    ("also", "text", "note", "assumptions", "stats", "abilities", "skip"),
)
STAT = Shape(
    "a stat (always on, for the owner)",
    ("unit", "amount"),
    (*SIGNS, "text", "note", "variant_why", *SPAN),
)
SHARED_ABILITY = Shape("a shared ability", (), (*DEFAULTS, "effects", "unpriced", "skip"))
ABILITY = Shape("an ability", (), ("use", *SHARED_ABILITY.optional, *SPAN))
EFFECT = Shape(
    "an effect", ("unit", "amount"), (*SIGNS, *DEFAULTS, "text", "note", "variant_why", *SPAN)
)
UNPRICED = Shape("an unpriced record", ("why",), ("keys", *SPAN))
SKIP = Shape("a skip record", ("keys", "reason"), ("covered_by", "note", *SPAN))

WHEN = {
    "cast": Shape("when: cast", ("cast",), ("lasts",)),
    "attack": Shape("when: attack", ("attack",)),
    "toggle": Shape("when: toggle", ("toggle",)),
}
WHEN_HELP = (
    "'when' is one of {cast: COOLDOWN, lasts: DURATION}, {cast: COOLDOWN}, {attack: CHANCE}, "
    "{toggle: ASSUMPTION}, once, always"
)
_TOGGLE = re.compile(r"(1\s*-\s*)?([A-Za-z_]\w*)")


@dataclass(frozen=True)
class Defaults:
    to: str = ""
    when: When | None = None
    times: tuple[str, ...] = ()


@dataclass(frozen=True)
class Records:
    effects: tuple[Effect, ...] = ()
    skips: tuple[Skip, ...] = ()
    unpriced: tuple[Unpriced, ...] = ()

    def __add__(self, other: Records) -> Records:
        return Records(
            self.effects + other.effects,
            self.skips + other.skips,
            self.unpriced + other.unpriced,
        )

    def used_as(self, ability: str, patches: tuple[str, ...]) -> Records:
        """The records of a shared ability inside an item."""

        def within(own: tuple[str, ...]) -> tuple[str, ...]:
            return tuple(p for p in own if p in patches)

        return Records(
            tuple(replace(e, ability=ability, patches=within(e.patches)) for e in self.effects),
            tuple(replace(s, ability=ability, patches=within(s.patches)) for s in self.skips),
            tuple(replace(u, ability=ability, patches=within(u.patches)) for u in self.unpriced),
        )


@dataclass(frozen=True)
class SharedAbility:
    defaults: Defaults
    records: Records


def read_shared_ability(raw: YMap, report: Report, window: tuple[str, str]) -> SharedAbility:
    block = Block(raw, SHARED_ABILITY, report, raw.loc)
    defaults = _defaults(block)
    return SharedAbility(defaults, _records(block, "", defaults, window, window))


def read_item(
    item: str,
    raw: Any,
    loc: Loc,
    shared: dict[str, SharedAbility],
    report: Report,
    window: tuple[str, str],
) -> tuple[tuple[str, ...], dict[str, ItemRule]]:
    """All items of the rule, and patch -> rule. `rule.item` is the first item."""
    block = Block(raw, ITEM, report, loc)

    def stat(row: Block) -> Effect | None:
        return _effect(row, "", Defaults("self", Always()), window, window)

    records = Records(effects=tuple(read_rows(block, "stats", STAT, stat)))
    records += Records(skips=_skips(block, "", window, window))
    abilities = block.map("abilities")
    for name, body in abilities.items():
        ability = Block(body, ABILITY, report, abilities.key_loc[name])
        records += _ability(name, ability, shared, window)

    own = block.map("assumptions")
    assumptions = {
        name: read_assumption(name, row, OWN, report, own.key_loc[name])
        for name, row in own.items()
    }
    read = {n for e in records.effects for n in (*e.formula_names, *e.assumption_names)}
    for name in own:
        if name not in read and not report.problems:
            report.add(f"no effect reads it; {suggest(name, read)}", own.key_loc[name], name)

    rule = ItemRule(
        item,
        block.one_of("checked_by", CHECKED_BY),
        loc,
        assumptions=assumptions,
        text=block.text("text"),
        note=block.text("note"),
    )
    rules = {
        patch: replace(
            rule,
            effects=tuple(e for e in records.effects if patch in e.patches),
            skips=tuple(s for s in records.skips if patch in s.patches),
            unpriced=tuple(u for u in records.unpriced if patch in u.patches),
        )
        for patch in window
    }
    return (item, *block.names("also")), rules


def _ability(
    name: str, block: Block, shared: dict[str, SharedAbility], window: tuple[str, str]
) -> Records:
    patches = _patches(block, window, window)
    if "use" not in block:
        if not any(f in block for f in ("effects", "unpriced", "skip")):
            block.error(f"ability '{name}' says nothing; add effects, unpriced, skip or use")
        return _records(block, name, _defaults(block), patches, window)
    for field in DEFAULTS:
        if field in block:
            block.error("the file of the shared ability sets it; write it there", field)
    used = block.one_of("use", shared)
    if used not in shared:
        return Records()
    base = shared[used]
    return base.records.used_as(name, patches) + _records(
        block, name, base.defaults, patches, window
    )


def _records(
    block: Block,
    ability: str,
    defaults: Defaults,
    outer: tuple[str, ...],
    window: tuple[str, str],
) -> Records:
    def effect(row: Block) -> Effect | None:
        return _effect(row, ability, defaults, outer, window)

    def unpriced(row: Block) -> Unpriced:
        return Unpriced(
            row.names("keys"), row.text("why"), row.loc, _patches(row, outer, window), ability
        )

    return Records(
        tuple(read_rows(block, "effects", EFFECT, effect)),
        _skips(block, ability, outer, window),
        tuple(read_rows(block, "unpriced", UNPRICED, unpriced)),
    )


def _skips(
    block: Block, ability: str, outer: tuple[str, ...], window: tuple[str, str]
) -> tuple[Skip, ...]:
    def skip(row: Block) -> Skip:
        return Skip(
            row.names("keys"),
            row.one_of("reason", REASONS),
            row.loc,
            _patches(row, outer, window),
            ability,
            row.text("covered_by"),
            row.text("note"),
        )

    return tuple(read_rows(block, "skip", SKIP, skip))


def _effect(
    row: Block,
    ability: str,
    defaults: Defaults,
    outer: tuple[str, ...],
    window: tuple[str, str],
) -> Effect | None:
    signs = [s for s in SIGNS if s in row]
    if len(signs) != 1:
        row.error("write one of 'benefit: CONCEPT' and 'cost: CONCEPT', as the owner sees it")
        return None
    own = _defaults(row)
    to, when = own.to or defaults.to, own.when or defaults.when
    if not to:
        row.error("nobody gets the effect; write 'to' here or on the ability", "to")
    if when is None:
        row.error("no time; write 'when' here or on the ability", "when")
        return None
    times = defaults.times + own.times
    for name in sorted({n for n in times if times.count(n) > 1}):
        row.error(f"'{name}' multiplies twice, 'times' adds to the ability; delete one", "times")
    return Effect(
        row.text(signs[0]),
        row.one_of("unit", UNITS),
        signs[0],
        to,
        row.amount("amount"),
        when,
        row.loc,
        _patches(row, outer, window),
        ability,
        times,
        row.text("text"),
        row.text("note"),
        row.text("variant_why"),
    )


def _defaults(block: Block) -> Defaults:
    when = _when(block) if "when" in block else None
    return Defaults(block.one_of("to", RECEIVERS), when, block.names("times"))


def _when(block: Block) -> When:
    """A broken field becomes `Always`, so reading goes on."""
    raw = block.raw["when"]
    if raw == "always":
        return Always()
    if raw == "once":
        return Once()
    kinds = [k for k in WHEN if isinstance(raw, YMap) and k in raw]
    if len(kinds) != 1:
        block.error(WHEN_HELP, "when")
        return Always()
    when = Block(raw, WHEN[kinds[0]], block.report, block.at("when"))
    if kinds[0] == "cast":
        return Cast(when.formula("cast"), when.formula("lasts") or None)
    if kinds[0] == "attack":
        return Attack(when.amount("attack"))
    share = _TOGGLE.fullmatch(when.text("toggle").strip())
    if share is None:
        when.error("write {toggle: ASSUMPTION} or {toggle: 1 - ASSUMPTION}", "toggle")
        return Always()
    return Toggle(share[2], rest=share[1] is not None)


def _patches(block: Block, outer: tuple[str, ...], window: tuple[str, str]) -> tuple[str, ...]:
    """Patches where the record holds. `outer`: the same for the block around it."""
    previous, current = window
    out = outer
    for name, allowed, stale in (
        ("since", current, "delete the mark"),
        ("until", previous, "delete the whole record"),
    ):
        value = block.text(name)
        if value == allowed:
            out = tuple(p for p in out if p == allowed)
        elif value:
            block.error(
                f"'{name}: {value}' does not split the window {previous} -> {current}; "
                f"{stale} if the window moved, else write '{name}: {allowed}'",
                name,
            )
    if not out:
        block.error("the record never holds: its marks exclude each other; delete it")
    return out
