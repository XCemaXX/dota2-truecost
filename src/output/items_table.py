"""Table of all items with a small candle, and the details of an item by click."""

from html import escape
from pathlib import Path
from typing import Any, Callable

from common.shared_styles import template
from output.common import ABOUT, get_nav_html, page, picture
from output.details import badges, details, only_stats
from output.items import LEGEND, VIEWS, attributes, best_heroes, candle_of, controls, group

AXIS_END = 300  # percent; a few cheap items end past it and get an arrow
COLUMNS = {
    "name": ("Item", ""),
    "price": ("Price", "Gold"),
    "value": ("Value", "Gold, mean of all heroes"),
    "difference": ("Value minus price", "Gold, mean of all heroes"),
    "candle": ("", ""),
    "middle": ("Value / price", "Mean of all heroes"),
    "bottom": ("Worst heroes", "One hero in ten gets this or less"),
    "top": ("Best heroes", "One hero in ten gets this or more, and who they are"),
    "stats": ("", ""),
}
SECTIONS = {
    "ranked": "",
    "part": "A part has no price: the number is not complete, so these items are not in the ranking",
    "none": "No stats that always work, only abilities",
}


def generate_items_table(items: list[dict[str, Any]], patch: str, output_file: Path) -> None:
    rows = "".join(map(_row, sorted(items, key=lambda i: i["name"])))
    bodies = "".join(
        f'<tbody id="{key}">'
        + (f'<tr class="title"><td colspan="{len(COLUMNS)}">{title}</td></tr>' if title else rows)
        + "</tbody>"
        for key, title in SECTIONS.items()
    )
    body = f"""{get_nav_html("items_table.html")}
<p class="about">{ABOUT}</p>
{controls()}
<details class="legend"><summary>How to read a candle</summary>{LEGEND}</details>
<div class="table-container"><table id="items" class="view-all">
<thead><tr>{"".join(map(_head, COLUMNS))}</tr></thead>
{bodies}</table></div>
<p id="empty" hidden>No item found.</p>"""
    css = (
        template("details.css")
        + template("filters.css")
        + template("candle.css")
        + template("items.css")
    )
    script = template("filters.js") + template("items.js")
    title = f"Items - Dota 2 Item Analysis (Patch {patch})"
    html = page(title, f"{patch}: value of items", css, body, script)
    output_file.write_text(html, encoding="utf-8")


def _head(key: str) -> str:
    title, tip = COLUMNS[key]
    if key == "candle":
        marks = "".join(
            f'<span style="left:{_x(tick)}">{tick}%</span>' for tick in range(0, AXIS_END + 1, 100)
        )
        return f'<th class="candle"><div class="marks">{marks}</div></th>'
    if key == "stats":
        title = _views("Stats only", "Price minus stats")
        tip = "Stats / price, or what a buyer pays for the rest. * a stat has no price"
    return f'<th class="{key}" data-sort="{key}" title="{tip}">{title}</th>'


def _row(item: dict[str, Any]) -> str:
    cells = {
        "name": f'<div>{picture(item["id"])}<span><strong>{escape(item["name"])}</strong>{badges(item)} '
        f'<a href="interactive_chart.html?item={item["id"]}" title="Show on the chart">chart</a>'
        "</span></div>",
        "price": f'{item["real_cost"]} g',
        "value": _each(item, lambda view: f"{_gold(item, view):.0f} g"),
        "difference": _each(item, lambda view: f'{_gold(item, view) - item["real_cost"]:+.0f} g'),
        "candle": _each(item, lambda view: _candle(candle_of(item, view)), "div"),
        "middle": _each(item, lambda view: f'{candle_of(item, view)["middle"]:.0f}%'),
        "bottom": _each(item, lambda view: f'{candle_of(item, view)["body_low"]:.0f}%'),
        "top": _each(
            item,
            lambda view: f'{candle_of(item, view)["body_high"]:.0f}%'
            f"<small>{best_heroes(item, view)}</small>",
        ),
        "stats": _stats(item),
    }
    left = item["stats"]["price_minus_stats"]
    row = "".join(f'<td class="{key}">{cell}</td>' for key, cell in cells.items())
    return (
        f'<tr class="item" tabindex="0" {attributes(item)} data-left="{left}">{row}</tr>'
        f'<tr class="more" hidden><td colspan="{len(COLUMNS)}">{details(item)}</td></tr>\n'
    )


def _gold(item: dict[str, Any], view: str) -> float:
    return float((item if view == "all" else item["stats"])["effective_cost"])


def _stats(item: dict[str, Any]) -> str:
    stats = item["stats"]
    if not stats["has_stats"]:
        return "-"
    star = "*" if stats["without_price"] else ""
    left = "-" if only_stats(item) else f'{stats["price_minus_stats"]:.0f} g{star}'
    return _views(f'{stats["candle"]["middle"]:.0f}%{star}', left)


def _each(item: dict[str, Any], cell: Callable[[str], str], tag: str = "span") -> str:
    whole, stats = ("-" if group(item, view) == "none" else cell(view) for view in VIEWS)
    return _views(whole, stats, tag)


def _views(whole: str, stats: str, tag: str = "span") -> str:
    return f'<{tag} class="for-all">{whole}</{tag}><{tag} class="for-stats">{stats}</{tag}>'


def _candle(candle: dict[str, float]) -> str:
    low, body_low, middle, body_high, high = candle.values()
    parts = [f'<i class="unit" style="left:{_x(100)}"></i>']
    if high > low:
        parts.append(f'<i class="whisker" style="{_span(low, high)}"></i>')
    if body_high > body_low:
        parts.append(f'<i class="body" style="{_span(body_low, body_high)}"></i>')
    if middle <= AXIS_END:
        parts.append(f'<i class="mean" style="left:{_x(middle)}"></i>')
    if high > AXIS_END:
        parts.append(f'<b class="more" title="ends at {high:.0f}%">&#9654;</b>')
    return f'<div class="track">{"".join(parts)}</div>'


def _x(percent: float) -> str:
    return f"{min(max(percent, 0), AXIS_END) / AXIS_END * 100:.2f}%"


def _span(low: float, high: float) -> str:
    return f"left:{_x(low)};right:{100 - float(_x(high)[:-1]):.2f}%"
