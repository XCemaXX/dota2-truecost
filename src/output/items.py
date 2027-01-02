"""What the chart and the table share: the data of an item for the scripts, the filters, the legend."""

from html import escape
from typing import Any

VIEWS = ("all", "stats")
PRICES = {
    "all": (0, 100000),
    "up to 1000": (0, 1000),
    "1000 to 2500": (1000, 2500),
    "2500 to 4500": (2500, 4500),
    "over 4500": (4500, 100000),
}
# What the chart draws, the first is the default. The last four are the mean of the heroes of one type.
MODES = {
    "middle": "Mean of all heroes",
    "candles": "Candles",
    "strength": "Strength heroes",
    "agility": "Agility heroes",
    "intellect": "Intelligence heroes",
    "universal": "Universal heroes",
}
LEGEND = """<p><b>Body</b>: different heroes. One hero in ten gets more than its upper end, one in ten gets less
than its lower end. <b>Line inside</b>: mean of all heroes. <b>Whiskers</b>: our guesses, from low to high. No body:
every hero gets the same. Only a line: no guess either. On the dashed line the value equals the price. An arrow: the
candle goes on past the edge.</p>"""


def candle_of(item: dict[str, Any], view: str) -> dict[str, float]:
    candle: dict[str, float] = (item if view == "all" else item["stats"])["candle"]
    return candle


def best_heroes(item: dict[str, Any], view: str) -> str:
    return str((item if view == "all" else item["stats"])["best_heroes"])


def group(item: dict[str, Any], view: str) -> str:
    """ranked, part: something has no price, none: nothing to count in this view."""
    if view == "all":
        return "part" if item["ability_not_evaluated"] else "ranked"
    if not item["stats"]["has_stats"]:
        return "none"
    return "part" if item["stats"]["without_price"] else "ranked"


def attributes(item: dict[str, Any]) -> str:
    """data-* of one item. The numbers of a candle are percent of the price."""
    data = {"id": item["id"], "name": item["name"], "price": item["real_cost"]}
    for view in VIEWS:
        candle = candle_of(item, view)
        data |= {
            f"{view}-group": group(item, view),
            f"{view}-low": candle["whisker_low"],
            f"{view}-bottom": candle["body_low"],
            f"{view}-middle": candle["middle"],
            f"{view}-top": candle["body_high"],
            f"{view}-high": candle["whisker_high"],
            f"{view}-who": best_heroes(item, view),
        }
        by_type = (item if view == "all" else item["stats"])["by_hero_type"]
        data |= {f"{view}-{name}": by_type[name] for name in MODES if name in by_type}
    return " ".join(f'data-{name}="{escape(str(value))}"' for name, value in data.items())


def controls(more: str = "") -> str:
    prices = "".join(
        f'<option value="{low}-{high}">{title}</option>' for title, (low, high) in PRICES.items()
    )
    return f"""<div class="controls">
<label>Count <select autocomplete="off" id="view">
<option value="all">everything</option>
<option value="stats">stats only</option>
</select></label>
<label>Price <select autocomplete="off" id="price">{prices}</select></label>
<label>Find <input autocomplete="off" id="search" type="search" placeholder="Item name"></label>{more}
</div>"""
