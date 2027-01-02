"""Neutral items: two lists, artifacts and enchantments, each by tiers. Gold, because they have no price."""

import math
from html import escape
from pathlib import Path
from typing import Any

from common.shared_styles import template
from output.common import get_nav_html, page, picture
from output.details import HERO_TYPES, breakdown, paragraphs, table

LISTS = {"artifact": "Artifacts", "enchantment": "Enchantments"}
COLUMNS = 4
TICKS = 4  # about this many on an axis
ABOUT = """A neutral item has no price, so this page shows the value of its stats and abilities in gold, at the
prices of the shop. <strong>Compare items of one tier only:</strong> a hero never chooses between tiers. The value
does not tell how strong an item is or how often it wins."""
LEGEND = """<p><b>Body</b>: different heroes. One hero in ten gets more than its upper end, one in ten gets less
than its lower end. <b>Line inside</b>: mean of all heroes. <b>Whiskers</b>: our guesses, from low to high. No body:
every hero gets the same. Only a line: no guess either. Every tier has its own scale.</p>
<p>An enchantment stands in every tier where it can come, with the numbers of that tier. Most of them come only for
heroes of some types. The page names them, and only these heroes are counted.</p>"""
PART = "A part has no price: the number is not complete, so these items are not in the ranking"
NONE = "Nothing of these items has a price"


def generate_neutral_table(items: list[dict[str, Any]], patch: str, output_file: Path) -> None:
    lists = "".join(
        f'<section><h2>{title}</h2>{_tiers([i for i in items if i["kind"] == kind])}</section>'
        for kind, title in LISTS.items()
    )
    body = f"""{get_nav_html("neutral_items.html")}
<p class="about">{ABOUT}</p>
<div class="controls"><label>Find <input autocomplete="off" id="search" type="search" placeholder="Item name"></label></div>
<details class="legend"><summary>How to read a candle</summary>{LEGEND}</details>
<div class="lists">{lists}</div>
<p id="empty" hidden>No item found.</p>"""
    css = "".join(map(template, ("details.css", "filters.css", "candle.css", "neutral.css")))
    title = f"Neutral items - Dota 2 Item Analysis (Patch {patch})"
    html = page(title, f"{patch}: value of neutral items", css, body, template("neutral.js"))
    output_file.write_text(html, encoding="utf-8")


def _tiers(items: list[dict[str, Any]]) -> str:
    return "".join(
        _tier([i for i in items if i["tier"] == tier])
        for tier in sorted({i["tier"] for i in items})
    )


def _tier(items: list[dict[str, Any]]) -> str:
    axis = Axis([i["candle"] for i in items if i["has_price"]])
    parts: list[tuple[str, list[dict[str, Any]]]] = [
        ("", [i for i in items if i["has_price"] and not i["part_without_price"]]),
        (PART, [i for i in items if i["has_price"] and i["part_without_price"]]),
        (NONE, [i for i in items if not i["has_price"]]),
    ]
    bodies = "".join(
        "<tbody>"
        + (f'<tr class="title"><td colspan="{COLUMNS}">{title}</td></tr>' if title else "")
        + "".join(_row(item, axis) for item in some)
        + "</tbody>"
        for title, some in parts
        if some
    )
    first = items[0]
    return (
        f'<h3>Tier {first["tier"]} <small>from minute {first["start_minute"]}, '
        f'counted at hero level {first["hero_level"]}</small></h3>'
        f'<table class="neutral"><thead><tr><th class="name">Item</th>'
        f'<th class="value" title="Mean of all heroes that can get it">Value</th>'
        f'<th class="candle"><div class="marks">{axis.marks()}</div></th>'
        f'<th class="heroes" title="One hero in ten gets the top of the body or more">Best heroes</th>'
        f"</tr></thead>{bodies}</table>"
    )


class Axis:
    """Gold of one tier -> place in percent of the width."""

    def __init__(self, candles: list[dict[str, float]]):
        low = min([0.0, *(c["whisker_low"] for c in candles)])
        high = max([0.0, *(c["whisker_high"] for c in candles)])
        if low == high:
            high = 1.0  # nothing in the tier has a price yet
        self.step = _round_step((high - low) / TICKS)
        self.low = math.floor(low / self.step) * self.step
        self.high = math.ceil(high / self.step) * self.step

    def x(self, gold: float) -> float:
        return (gold - self.low) / (self.high - self.low) * 100

    def marks(self) -> str:
        count = round((self.high - self.low) / self.step)
        ticks = [self.low + n * self.step for n in range(count + 1)]
        return "".join(f'<span style="left:{self.x(t):.2f}%">{t:.0f}</span>' for t in ticks)

    def track(self, candle: dict[str, float]) -> str:
        low, body_low, middle, body_high, high = candle.values()
        parts = [f'<i class="unit" style="left:{self.x(0):.2f}%"></i>']
        if high > low:
            parts.append(f'<i class="whisker" style="{self._span(low, high)}"></i>')
        if body_high > body_low:
            parts.append(f'<i class="body" style="{self._span(body_low, body_high)}"></i>')
        parts.append(f'<i class="mean" style="left:{self.x(middle):.2f}%"></i>')
        return f'<div class="track">{"".join(parts)}</div>'

    def _span(self, low: float, high: float) -> str:
        return f"left:{self.x(low):.2f}%;right:{100 - self.x(high):.2f}%"


def _round_step(rough: float) -> float:
    """1, 2 or 5 with zeros, not less than `rough`."""
    power: float = 10 ** math.floor(math.log10(rough))
    return next(n * power for n in (1, 2, 5, 10) if n * power >= rough)


def _row(item: dict[str, Any], axis: Axis) -> str:
    badge = ""
    if item["not_checked"]:
        badge = (
            ' <span class="badge warn" title="Nobody has checked the rule yet.">not checked</span>'
        )
    pools = ", ".join(HERO_TYPES[_pool(p)].lower() for p in item["pools"])
    for_whom = f"<small>for {pools} heroes</small>" if pools else ""
    priced = item["has_price"]
    return (
        f'<tr class="item" tabindex="0" data-name="{escape(item["name"])}">'
        f'<td class="name"><div>{picture(item["source"])}<span><strong>{escape(item["name"])}</strong>'
        f"{badge}{for_whom}</span></div></td>"
        f'<td class="value">{_gold(item["value"]) if priced else "no price"}</td>'
        f'<td class="candle">{axis.track(item["candle"]) if priced else ""}</td>'
        f'<td class="heroes">{_best(item) if priced else ""}</td></tr>'
        f'<tr class="more" hidden><td colspan="{COLUMNS}">{_details(item)}</td></tr>\n'
    )


def _best(item: dict[str, Any]) -> str:
    best = str(item["best_heroes"])
    return "all of them" if best == "all heroes" and item["pools"] else best


def _pool(name: str) -> str:
    """Valve says intelligence, the records of the site say intellect."""
    return "intellect" if name == "intelligence" else name


def _details(item: dict[str, Any]) -> str:
    comment = f'<p class="comment">{escape(item["comment"])}</p>' if item["comment"] else ""
    left = _summary(item) + _causes(item) if item["has_price"] else ""
    return (
        f'<div class="details">{comment}<div class="columns"><div>{left}</div>'
        f"<div>{breakdown(item)}</div></div></div>"
    )


def _summary(item: dict[str, Any]) -> str:
    candle = item["candle"]
    whose = "these" if item["pools"] else "all"
    rows = [(f"Value, mean of {whose} heroes", _gold(item["value"]))]
    if candle["body_low"] < candle["body_high"]:
        rows.append(("Different heroes", _range(candle["body_low"], candle["body_high"])))
        types = item["by_hero_type"]
        if len(types) > 1:
            rows += [(f"{n} heroes", _gold(types[k])) for k, n in HERO_TYPES.items() if k in types]
    if item["causes"]:
        rows.append(("With our guesses", _range(candle["whisker_low"], candle["whisker_high"])))
    return table(rows)


def _causes(item: dict[str, Any]) -> str:
    if not item["causes"]:
        return ""
    rows = "".join(
        f'<tr><td>{escape(c["name"])}</td><td>{c["low"]:g} / {c["middle"]:g} / {c["high"]:g}</td>'
        f'<td>&minus;{c["down"]:.0f}</td><td>+{c["up"]:.0f}</td></tr>'
        for c in item["causes"]
    )
    note = "How far one guess moves the value, in gold. The whiskers join them as the root of the sum of squares."
    return (
        "<h3>Main guesses behind the whiskers</h3><table><tr><th>Guess</th>"
        f"<th>Low / middle / high</th><th>Down</th><th>Up</th></tr>{rows}</table>{paragraphs([note])}"
    )


def _gold(value: float) -> str:
    return f"{round(value)} g"


def _range(low: float, high: float) -> str:
    return f"{round(low)} g to {round(high)} g"
