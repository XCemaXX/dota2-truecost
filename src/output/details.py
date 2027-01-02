"""What a click on an item shows, the same on the chart and in the table."""

from html import escape
from typing import Any

HERO_TYPES = {
    "strength": "Strength",
    "agility": "Agility",
    "intellect": "Intelligence",
    "universal": "Universal",
}
VISIBLE = 0.05  # percent points, the rounding of the page


def badges(item: dict[str, Any]) -> str:
    found = []
    if item["not_checked"]:
        found.append(("warn", "not checked", "Nobody has checked the rule of this item yet."))
    if item["ability_not_evaluated"]:
        found.append(("part", "part without a price", "Something of this item has no price."))
    if item["sets_price"]:
        found.append(("", "sets a price", "The price of a stat comes from this item."))
    return "".join(f' <span class="badge {c}" title="{t}">{name}</span>' for c, name, t in found)


def details(item: dict[str, Any]) -> str:
    comment = f'<p class="comment">{escape(item["comment"])}</p>' if item["comment"] else ""
    return (
        f'<div class="details">{comment}'
        f'<div class="columns"><div>{_summary(item)}{_heroes(item)}{_causes(item)}</div>'
        f"<div>{breakdown(item)}</div></div></div>"
    )


def _summary(item: dict[str, Any]) -> str:
    candle, stats = item["candle"], item["stats"]
    rows = [
        ("Price", f'{item["real_cost"]} g'),
        ("Value, mean of all heroes", f'{item["effective_cost"]:.0f} g'),
        ("Value minus price", f'{item["difference"]:+.0f} g'),
        ("Value / price, mean", f'{candle["middle"]:.0f}%'),
    ]
    if candle["body_low"] < candle["body_high"]:
        rows.append(("Different heroes", _range(candle["body_low"], candle["body_high"])))
        rows.append(("The best heroes for it", item["best_heroes"]))
    if item["candle_causes"]:
        rows.append(("With our guesses", _range(candle["whisker_low"], candle["whisker_high"])))
    notes = []
    if only_stats(item):
        notes.append("The item has only stats.")
    elif stats["has_stats"]:
        rows.append(("Value of the stats alone", f'{stats["effective_cost"]:.0f} g'))
        rows.append(("Price minus stats", f'{stats["price_minus_stats"]:.0f} g'))
        notes.append(_price_minus_stats(stats))
    if item["drops_on_death"]:
        notes.append("The item drops on death, so the value loses its full price. Stats do not.")
    if item["ability_not_evaluated"]:
        notes.append("Something of the item has no price, so the value is not complete.")
    return table(rows) + paragraphs(notes)


def _range(low: float, high: float) -> str:
    return f"{low:.0f}% to {high:.0f}%"


def only_stats(item: dict[str, Any]) -> bool:
    rows = [r for g in item["stat_groups"] if g["group_type"] != "ignored" for r in g["stats"]]
    return all(row.get("is_stat") for row in rows)


def _price_minus_stats(stats: dict[str, Any]) -> str:
    if stats["without_price"]:
        return "A stat has no price, so price minus stats is not only the price of the abilities."
    if stats["price_minus_stats"] <= 0:
        return "The stats alone are worth the whole price."
    return (
        "Price minus stats is what a buyer pays for everything except the stats. "
        "It is not the value of the ability, and the model does not use it."
    )


def _heroes(item: dict[str, Any]) -> str:
    """The mean of each type, for the whole item and for its stats."""
    whole, stats = item["by_hero_type"], item["stats"]
    rows = "".join(
        f"<tr><td>{name}</td><td>{whole[key]:.0f}%</td>"
        + (f'<td>{stats["by_hero_type"][key]:.0f}%</td>' if stats["has_stats"] else "<td>-</td>")
        + "</tr>"
        for key, name in HERO_TYPES.items()
    )
    level = f'Counted at hero level {item["hero_level"]}, '
    level += (
        "a general level: the data has few purchases of this item."
        if item["hero_level_is_usual"]
        else "the level at which the item is usually bought."
    )
    return (
        "<h3>Value / price by hero type</h3><table><tr><th></th><th>Whole item</th>"
        f"<th>Stats only</th></tr>{rows}</table>" + paragraphs([level])
    )


def _causes(item: dict[str, Any]) -> str:
    causes = [c for c in item["candle_causes"] if max(c["down"], c["up"]) >= VISIBLE]
    if not causes:
        return "<h3>Whiskers</h3>" + paragraphs(
            ["No guess changes the value of this item, or it changes less than the rounding."]
        )
    rows = "".join(
        f'<tr><td>{escape(c["name"])}</td>'
        f'<td>{c["low"]:g} / {c["middle"]:g} / {c["high"]:g}</td>'
        f'<td>&minus;{c["down"]:.1f}</td><td>+{c["up"]:.1f}</td></tr>'
        for c in causes
    )
    note = (
        "How far one guess moves the value, in percent points. The whiskers join them as the root "
        "of the sum of squares, so the rows do not add up."
    )
    return (
        "<h3>Main guesses behind the whiskers, whole item</h3><table><tr><th>Guess</th>"
        f"<th>Low / middle / high</th><th>Down</th><th>Up</th></tr>{rows}</table>"
        + paragraphs([note])
    )


def breakdown(item: dict[str, Any]) -> str:
    return "<h3>What the value is made of</h3>" + "".join(map(_group, item["stat_groups"]))


def _group(group: dict[str, Any]) -> str:
    kind = group["group_type"]
    times = [
        f"{name} {group[key]:g} s"
        for key, name in (("cooldown", "cooldown"), ("duration", "duration"))
        if key in group
    ]
    priced = kind not in ("ignored", "unpriced")
    meta = f' <span class="meta">{", ".join([kind, *times])}</span>' if priced else ""
    gold = f'<span>{_gold(group["total_value"])}</span>' if priced else ""
    reasons = [_reason(row) for row in group["stats"]] + [None]
    rows = "".join(
        _row(row, kind, group["group_name"] == "Stats", reasons[i] == reasons[i + 1])
        for i, row in enumerate(group["stats"])
    )
    return (
        f'<div class="group {kind}"><div class="group-name"><span>{escape(group["group_name"])}'
        f"{meta}</span>{gold}</div>{rows}</div>"
    )


def _reason(row: dict[str, Any]) -> str | None:
    return row.get("note") or row.get("reason")


def _row(row: dict[str, Any], kind: str, in_stats: bool, reason_follows: bool) -> str:
    name = row["display_name"]
    if kind == "ignored":
        gold, calculation, text = "not counted", "", row["reason"].replace("_", " ")
    elif row.get("type") == "info":
        gold, calculation, text = "no price", "", row["note"]
        if row["display_name"] == text:
            text = ""
        elif isinstance(row["amount"], (int, float)):
            name += f': {row["amount"]:g}'
    else:
        gold, calculation = _gold(row["total_value"]), row.get("calc_str", "")
        text = row.get("text", "")
        if row.get("is_stat") and not in_stats:
            text = f"{text} Counts as a stat: the tooltip shows it as one.".strip()
    if reason_follows and _reason(row):
        text = ""  # the last row of the same reason shows it
    lines = f'<div class="calc">{escape(calculation)}</div>' if calculation else ""
    lines += f'<div class="text">{escape(text)}</div>' if text else ""
    return (
        f'<div class="row"><div><span>{escape(name)}</span>{lines}</div>'
        f'<div class="gold">{gold}</div></div>'
    )


def _gold(value: float) -> str:
    return f"{round(value)} g"  # an integer has no minus zero


def table(rows: list[tuple[str, str]]) -> str:
    return "<table>" + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows) + "</table>"


def paragraphs(notes: list[str]) -> str:
    return "".join(f'<p class="note">{note}</p>' for note in notes)
