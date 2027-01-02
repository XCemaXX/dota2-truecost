"""
What moved between the two patches of the window, and why.

A  published page of the previous patch
B  previous item, previous prices, model of today     A -> B  we changed the model
C  current item, previous prices                      B -> C  Valve changed the item
D  current item, current prices                       C -> D  Valve changed an item that sets a price

The order of the steps is a choice: another order splits the same shift in another way.
"""

from collections import defaultdict
from dataclasses import dataclass, field

from engine.evaluate import ItemResult
from engine.records import Toggle
from facts.valve import Change, changes
from pipeline.model import Model
from report.published import published

SMALL = 0.05  # percent points
NO_REASON = "NO REASON"


@dataclass
class Shift:
    item: str
    a: float
    b: float
    c: float
    d: float
    costs: tuple[int, int]  # previous, current
    sides: dict[str, float] = field(default_factory=dict)  # B -> D of melee and ranged heroes
    model: list[str] = field(default_factory=list)
    content: list[str] = field(default_factory=list)
    anchors: list[str] = field(default_factory=list)

    @property
    def moved(self) -> bool:
        steps = (self.b - self.a, self.c - self.b, self.d - self.c, *self.sides.values())
        return any(abs(x) > SMALL for x in steps)


@dataclass
class Report:
    previous: str
    current: str
    shifts: list[Shift]
    new: dict[str, float]  # item -> percent of its cost
    gone: list[str]
    incomparable: dict[str, str]
    flags: dict[str, list[str]]  # "flag apply_effectiveness added" -> item.key

    @property
    def without_reason(self) -> list[str]:
        return [s.item for s in self.shifts if NO_REASON in s.model]


def compare(model: Model) -> Report:
    previous, current = model.window.patches
    before, after = _shop(model, previous), _shop(model, current)
    incomparable = {r.item: r.why for r in model.rules.incomparable}
    pages = published(previous)
    shifts = [
        _shift(model, item, pages.get(item))
        for item in after
        if item in before and item not in incomparable
    ]
    flags: dict[str, list[str]] = defaultdict(list)
    for item in after:
        if item in before:
            for change in _changes(model, item):
                if change.kind == "flag":
                    key, flag = change.name.split(".", 1)
                    word = (
                        "added"
                        if change.old is None
                        else "removed" if change.new is None else "changed"
                    )
                    flags[f"flag {flag} {word}"].append(f"{item}.{key}")
                elif change.kind == "field" and change.name != "AbilityValues":
                    flags[f"field {change.name} changed"].append(item)
    return Report(
        previous,
        current,
        shifts,
        {i: _percent(model.result(i, current)) for i in after if i not in before},
        [i for i in before if i not in after],
        incomparable,
        dict(flags),
    )


def _shift(model: Model, item: str, page: float | None) -> Shift:
    """`page`: percent on the published page. None: the page did not price the item, so the model did not move it."""
    previous, current = model.window.patches

    def percent(patch: str, prices: str) -> float:
        return _percent(model.result(item, patch, prices))

    own = percent(previous, previous)
    a = own if page is None else page
    shift = Shift(
        item,
        a,
        own,
        percent(current, previous),
        percent(current, current),
        (model.result(item, previous).cost, model.result(item, current).cost),
    )
    valve = _changes(model, item)
    b, d = model.result(item, previous), model.result(item, current)
    shift.sides = {
        "melee": (d.melee_total / d.cost - b.melee_total / b.cost) * 100,
        "ranged": (d.ranged_total / d.cost - b.ranged_total / b.cost) * 100,
    }
    if abs(shift.b - a) > SMALL:
        names = _names(b) | {item}
        why = [c.why for c in model.rules.model_changes if names & set(c.what)]
        shift.model = why or [NO_REASON]
    if b.cost != d.cost:
        shift.content.append(f"cost {b.cost} -> {d.cost}")
    shift.content += [
        f"{c.name} {c.old or '-'} -> {c.new or '-'}"
        for c in valve
        if c.kind in ("key", "value") and c.name != "ItemCost"
    ]
    if abs(shift.d - shift.c) > SMALL:
        shift.anchors = _price_changes(model.result(item, current, previous), d, model)
    return shift


def _percent(result: ItemResult) -> float:
    return result.total / result.cost * 100


def _names(result: ItemResult) -> set[str]:
    """Concepts and assumptions that the cost of the item reads."""
    names: set[str] = set()
    for priced in result.effects:
        effect = priced.effect
        names |= {effect.concept, *effect.times, *effect.formula_names, *priced.price.uses}
        if isinstance(effect.when, Toggle):
            names.add(effect.when.share)
    if any(p.melee_gold != p.ranged_gold for p in result.effects):
        names.add("heroes")
    return names


def _shop(model: Model, patch: str) -> list[str]:
    """Shop items; one that left the shop has no rule."""
    excluded = {e.item for e in model.rules.excluded}
    items = model.window.data(patch).items
    return [name for name, item in items.items() if item.in_shop and name not in excluded]


def _changes(model: Model, item: str) -> list[Change]:
    return changes(model.window.previous, model.window.current, item)


def _price_changes(before: ItemResult, after: ItemResult, model: Model) -> list[str]:
    """`before` and `after`: the current item in the previous and in the current prices."""
    out = {}
    for x, y in zip(before.effects, after.effects):
        if abs(x.price.gold - y.price.gold) < 1e-9:
            continue
        name = f"{y.effect.concept} {y.effect.unit}"
        edits = []
        for anchor in y.price.anchors:
            changed = [
                f"{c.name} {c.old or '-'} -> {c.new or '-'}"
                for c in _changes(model, anchor)
                if c.kind in ("key", "value")
            ]
            if changed:
                edits.append(f"{anchor.removeprefix('item_')}: {', '.join(changed)}")
        old, new = (model.window.heroes.per_point(p) for p in model.window.patches)
        edits += [
            f"{n} {old[n]:g} -> {new[n]:g}" for n in y.price.uses if n in new and old[n] != new[n]
        ]
        out[name] = f"{name} {x.price.gold:.2f} -> {y.price.gold:.2f} ({'; '.join(edits)})"
    return list(out.values())


def text(report: Report) -> str:
    moved = sorted((s for s in report.shifts if s.moved), key=lambda s: s.d - s.b)
    lines = [
        f"{report.previous} -> {report.current}, effective cost as a percent of the cost",
        *(line for line in (__doc__ or "").strip().splitlines()[2:]),
        "",
        f"{'item':28}{'A':>7}{'B':>7}{'C':>7}{'D':>7}   {'model':>7}{'item':>7}{'price':>7}"
        f"   {'melee':>7}{'ranged':>7}",
    ]
    for s in moved:
        steps = [_points(x) for x in (s.b - s.a, s.c - s.b, s.d - s.c)]
        sides = [_points(x) for x in s.sides.values()]
        numbers = "".join(f"{x:7.1f}" for x in (s.a, s.b, s.c, s.d))
        lines.append(
            f"{s.item.removeprefix('item_'):28}{numbers}   {''.join(f'{x:>7}' for x in steps)}"
            f"   {''.join(f'{x:>7}' for x in sides)}"
        )
    lines += ["", f"Not moved: {len(report.shifts) - len(moved)} items", "", "Causes"]
    for s in moved:
        lines.append(s.item.removeprefix("item_"))
        for name, causes in (("model", s.model), ("item", s.content), ("price", s.anchors)):
            if causes:
                lines.append(f"  {name}: {'; '.join(causes)}")
    lines += ["", "New"]
    lines += [
        f"  {item.removeprefix('item_')} {percent:.1f}" for item, percent in report.new.items()
    ]
    lines += [f"Gone: {', '.join(report.gone) or '-'}"]
    lines += [f"Cannot be compared: {i}: {why}" for i, why in report.incomparable.items()]
    for name, places in sorted(report.flags.items()):
        items = list(dict.fromkeys(p.split(".")[0].removeprefix("item_") for p in places))
        lines.append(f"{name}: {len(places)} places, {len(items)} items: {', '.join(items)}")
    return "\n".join(lines) + "\n"


def _points(value: float) -> str:
    return "-" if abs(value) <= SMALL else f"{value:+.1f}"
