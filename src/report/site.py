"""ItemResult -> the record of effective_costs.json that the page generators read."""

import re
from typing import Any, Sequence

from engine.candle import NOTHING, Candle
from engine.evaluate import ItemResult, PricedEffect, Quantity, mean_over
from engine.price_rules import PriceBook
from engine.prices import Buyer, Price, price_context
from engine.records import Cast, Once, Toggle, Unpriced, side
from facts.heroes import Hero, Heroes
from facts.valve import Item

MAIN_CAUSES = 5
GROUPS = ("allies", "enemies")
_AT_LEVEL = (
    "Here: the mean hero at a usual level, {}. An item takes the level at which it is bought, "
    "if it is bought often enough, and adds its own stats."
)
_TYPES = {"str": "strength", "agi": "agility", "int": "intellect", "universal": "universal"}


def item_record(
    result: ItemResult, item: Item, name: str, is_stat: Sequence[bool]
) -> dict[str, Any]:
    """`is_stat`: one flag for each effect."""
    total, cost = result.total, result.cost
    groups = effect_groups(result, item, is_stat)
    rule = result.rule
    percent = total / cost * 100
    return {
        "id": item.id,
        "name": name,
        "real_cost": cost,
        "effective_cost": round(total, 2),
        "difference": round(total - cost, 2),
        "difference_pct": round((total - cost) / cost * 100, 2),
        "efficiency_pct": round(percent, 2),
        "stat_breakdown": [
            row
            for g in groups
            for row in g["stats"]
            if g["group_type"] != "ignored" and row.get("type") != "info"
        ],
        "quality": item.fields.get("ItemQuality", "unknown"),
        "drops_on_death": item.drops_on_death,
        "drop_risk": -result.drop_risk,
        "comment": filled(rule.text, item),
        "not_checked": rule.checked_by == "nobody",
        "ability_not_evaluated": bool(rule.unpriced),
        "stat_groups": groups,
    }


def candle_record(result: ItemResult, candle: Candle, heroes: Heroes) -> dict[str, Any]:
    """Percent of the cost."""

    def percent(gold: float) -> float:
        return _percent(gold, result)

    return {
        "candle": _five_values(result, candle),
        "candle_causes": [
            {
                "assumption": c.assumption.name,
                "name": c.assumption.title or c.assumption.name.replace("_", " ").capitalize(),
                "low": c.assumption.low,
                "middle": c.assumption.mid,
                "high": c.assumption.high,
                "down": percent(c.down),
                "up": percent(c.up),
            }
            for c in candle.causes[:MAIN_CAUSES]
        ],
        "by_hero_type": _percents(by_hero_type(result), result),
        "best_heroes": best_heroes(result, candle),
        "hero_level": heroes.level(result.rule.item),
        "hero_level_is_usual": result.rule.item not in heroes.levels,
    }


def stats_record(result: ItemResult, candle: Candle, without_price: list[str]) -> dict[str, Any]:
    """The same item with its stats only. `result` and `candle` hold no ability."""
    return {
        "has_stats": bool(result.effects),
        "without_price": without_price,
        "effective_cost": round(result.total, 2),
        "candle": _five_values(result, candle),
        "by_hero_type": _percents(by_hero_type(result), result),
        "best_heroes": best_heroes(result, candle),
        # For the reader only. Never the price of an ability: the item would always show 100%.
        "price_minus_stats": round(result.cost - result.total, 2),
    }


def _percent(gold: float, result: ItemResult) -> float:
    return round(gold / result.cost * 100, 2)


def _five_values(result: ItemResult, candle: Candle) -> dict[str, float]:
    names = ("whisker_low", "body_low", "middle", "body_high", "whisker_high")
    return {name: _percent(gold, result) for name, gold in zip(names, candle.values)}


def best_heroes(result: ItemResult, candle: Candle) -> str:
    """Who gets the top of the body or more: what these heroes have in common."""
    if candle.body_high - candle.body_low < NOTHING:
        return "all heroes"
    best = [o.hero for o in result.owners if o.total >= candle.body_high - NOTHING]
    types = [name for primary, name in _TYPES.items() if any(h["primary"] == primary for h in best)]
    attacks = {h["attack_type"] for h in best}
    words = [" or ".join(types).replace("intellect", "intelligence")] if len(types) <= 2 else []
    return ", ".join(words + (list(attacks) if len(attacks) == 1 else [])) or "various"


def by_hero_type(result: ItemResult) -> dict[str, float]:
    """Gold, the mean of each type that can own the item."""
    means = {}
    for primary, name in _TYPES.items():
        some = [o for o in result.owners if o.hero["primary"] == primary]
        if some:
            means[name] = mean_over(some, [o.total for o in some])
    return means


def _percents(golds: dict[str, float], result: ItemResult) -> dict[str, float]:
    return {name: _percent(gold, result) for name, gold in golds.items()}


def filled(text: str, item: Item) -> str:
    """{key} -> its value"""

    def value(match: re.Match[str]) -> str:
        number = item.keys[match[1]].value
        return match[1] if number is None else f"{abs(number):g}"

    return re.sub(r"\{(\w+)\}", value, text)


def effect_groups(result: ItemResult, item: Item, is_stat: Sequence[bool]) -> list[dict[str, Any]]:
    rule = result.rule
    groups = []
    names = dict.fromkeys([e.ability for e in rule.effects] + [u.ability for u in rule.unpriced])
    for ability in names:
        flagged = [
            (e, s)
            for e, s in zip(result.effects, is_stat, strict=True)
            if e.effect.ability == ability
        ]
        effects = [e for e, _ in flagged]
        unpriced = [u for u in rule.unpriced if u.ability == ability]
        rows = [_effect_row(e, item) | {"is_stat": s} for e, s in flagged] + _unpriced_rows(
            unpriced, item
        )
        group = _group(ability or "Stats", _group_type(effects), rows)
        group.update(_cast_times(effects, item))
        groups.append(group)
    if result.drop_risk:
        row = {
            "stat": "drop_risk",
            "display_name": "Drop Risk",
            "amount": -1,
            "gold_per_point": result.cost,
            "total_value": result.drop_risk,
        }
        groups.append(_group("Drop Risk", "risk", [row]))
    skipped = [
        {
            "stat": key,
            "display_name": key,
            "amount": item.keys[key].value,
            "total_value": 0,
            "reason": ": ".join(x for x in (skip.reason, skip.note) if x),
        }
        for skip in rule.skips
        for key in skip.keys
    ]
    if skipped:
        groups.append(_group("Ignored", "ignored", skipped))
    return groups


def _group(name: str, kind: str, rows: list[dict[str, Any]]) -> dict[str, Any]:
    total = round(sum(row["total_value"] for row in rows), 2)
    return {"group_name": name, "group_type": kind, "total_value": total, "stats": rows}


def _group_type(effects: list[PricedEffect]) -> str:
    if not effects:
        return "unpriced"
    if any(isinstance(e.effect.when, (Cast, Once, Toggle)) for e in effects):
        return "active"
    if all(e.effect.to in GROUPS for e in effects):
        return "aura"
    return "passive"


def _cast_times(effects: list[PricedEffect], item: Item) -> dict[str, float]:
    """Cooldown and duration of the first cast, when they are plain keys."""
    casts = [e.effect.when for e in effects if isinstance(e.effect.when, Cast)]
    if not casts:
        return {}
    names = {"cooldown": casts[0].cooldown, "duration": casts[0].lasts}
    values = {field: item.keys[key].value for field, key in names.items() if key in item.keys}
    return {field: value for field, value in values.items() if value is not None}


def _effect_row(priced: PricedEffect, item: Item) -> dict[str, Any]:
    effect = priced.effect
    sides = [side(effect.amount, melee) for melee in (True, False)]
    title = _title(effect.concept.replace("_", " ").title(), effect.unit)
    gold = priced.price.gold if effect.sign == "benefit" else -priced.price.gold
    return {
        "stat": " / ".join(dict.fromkeys(s for s in sides if s)),
        "concept": effect.concept,
        "display_name": title if effect.to == "self" else f"{title} ({effect.to})",
        "amount": priced.amount,
        "gold_per_point": gold,
        "total_value": round(priced.gold, 2),
        "calc_str": _calculation(priced.melee, priced.ranged, gold),
        "text": filled(effect.text, item),
    }


def _calculation(melee: Quantity, ranged: Quantity, gold: float) -> str:
    def both(a: float, b: float) -> str:
        return f"{a:.4g}" if a == b else f"({a:.4g} melee / {b:.4g} ranged)"

    parts = [both(melee.amount, ranged.amount), f"{gold:.1f}"]
    parts += [
        both(a, b)
        for a, b in ((melee.time, ranged.time), (melee.times, ranged.times))
        if (a, b) != (1, 1)
    ]
    return " x ".join(parts)


def _unpriced_rows(records: list[Unpriced], item: Item) -> list[dict[str, Any]]:
    rows = []
    for number, record in enumerate(records):
        # Without a key the reason itself is the row.
        named: list[tuple[str, str, float | str | None]] = [
            (k, k.replace("_", " ").title(), item.keys[k].value) for k in record.keys
        ]
        for stat, title, amount in named or [
            (f"{record.ability} {number}", filled(record.why, item), "")
        ]:
            rows.append(
                {
                    "stat": stat,
                    "display_name": title,
                    "amount": amount,
                    "total_value": 0,
                    "type": "info",
                    "note": filled(record.why, item),
                }
            )
    return rows


def price_records(book: PriceBook, patch: str) -> dict[str, Any]:
    """The record of calculated_axioms.json: assumptions and prices."""
    assumptions, numbers = book.rules.assumptions, book.rules.hero_numbers
    context = price_context(book.rules, book.window, patch)
    level = book.window.heroes.level()
    prices = {}
    for (concept, unit), rule in book.table.rules.items():
        price = book.price(concept, unit, context)
        gold = _mean_price(book, patch, concept, unit)
        name, group = book.table.titles[concept]
        anchor = {"reference_item": rule.source} if rule.kind in ("shop", "rest") else {}
        prices[concept if unit == "flat" else f"{concept} {unit}"] = {
            "gold_per_point": gold,
            "display_name": _title(name, unit),
            "category": group,
            "comment": rule.why
            + (f" {_AT_LEVEL.format(level)}" if set(price.uses) & set(numbers) else "")
            + _by_type(book, patch, concept, unit, price),
            "calculation": {"method": rule.kind, "formula": price.text, **anchor},
        }
    return {
        "patch": patch,
        "settings": {
            name: {"value": round(a.mid, 3), "name": a.title, "comment": a.why}
            for name, a in assumptions.items()
        }
        | {
            name: {
                "value": round(context.values[name], 1),
                "name": n.title,
                "comment": f"{n.why} {_AT_LEVEL.format(level)}",
            }
            for name, n in numbers.items()
        },
        "axioms": prices,
    }


def _mean_price(
    book: PriceBook, patch: str, concept: str, unit: str, primary: str | None = None
) -> float:
    """Mean of all heroes, or of the heroes with one primary attribute, at a usual level."""

    def gold(hero: Hero) -> float:
        context = price_context(book.rules, book.window, patch, Buyer(hero))
        return book.price(concept, unit, context).gold

    heroes = book.window.heroes.heroes.values()
    golds = [gold(h) for h in heroes if primary in (None, h["primary"])]
    return sum(golds) / len(golds)


def _by_type(book: PriceBook, patch: str, concept: str, unit: str, price: Price) -> str:
    """The mean of an attribute fits no hero, so the prices of the four types stand next to it."""
    if not any(name.startswith("damage_per_") for name in price.uses):
        return ""
    golds = [
        f"{name} {_mean_price(book, patch, concept, unit, primary):.0f}"
        for primary, name in _TYPES.items()
    ]
    return f" By the type of the hero: {', '.join(golds)}."


def _title(name: str, unit: str) -> str:
    return f"{name} %" if unit == "pct" else name
