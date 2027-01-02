"""The report of `compare` -> the record that the comparison page reads."""

from typing import Any

from pipeline.model import Model
from report.compare import SMALL, Report, Shift, compare


def change_record(model: Model) -> dict[str, Any]:
    """Only items that moved. Percent of the cost and percent points."""
    report = compare(model)
    return {
        "previous": report.previous,
        "current": report.current,
        "items": [_item(model, report, s) for s in report.shifts if s.moved],
        "not_moved": [
            {"id": s.item, "name": model.name(s.item)} for s in report.shifts if not s.moved
        ],
        "new": [
            {"id": item, "name": model.name(item), "percent": round(percent, 2)}
            for item, percent in report.new.items()
        ],
        "gone": [{"id": item, "name": model.name(item)} for item in report.gone],
        "incomparable": [
            {"id": item, "name": model.name(item), "why": why}
            for item, why in report.incomparable.items()
        ],
    }


def _item(model: Model, report: Report, shift: Shift) -> dict[str, Any]:
    def points(value: float) -> float:
        return 0.0 if abs(value) <= SMALL else round(value, 2)

    rule = model.rules.items[report.current][shift.item]
    return {
        "id": shift.item,
        "name": model.name(shift.item),
        "cost_before": shift.costs[0],
        "cost_after": shift.costs[1],
        "published": round(shift.a, 2),
        "before": round(shift.b, 2),
        "after": round(shift.d, 2),
        "by_model": points(shift.b - shift.a),
        "by_item": points(shift.c - shift.b),
        "by_price": points(shift.d - shift.c),
        "by_valve": points(shift.d - shift.b),
        "melee": points(shift.sides["melee"]),
        "ranged": points(shift.sides["ranged"]),
        "why_model": shift.model,
        "why_item": shift.content,
        "why_price": shift.anchors,
        "part_without_price": bool(rule.unpriced),
    }
