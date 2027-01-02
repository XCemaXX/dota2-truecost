"""Shared parts of the pages."""

from html import escape
from pathlib import Path

from common.shared_styles import COMPACT_CSS
from common.shared_styles import SHARED_CSS as _BASE_CSS

SHARED_CSS = _BASE_CSS + COMPACT_CSS

ABOUT = (
    "The model prices every stat and ability of an item by the shop prices of basic items. "
    "<strong>100% is neither the norm nor the goal.</strong> A number far from 100% is a decision "
    "of the game designers, and this page shows it. It does not tell how strong an item is or "
    "how often it wins."
)


IMAGES = Path(__file__).resolve().parents[2] / "docs" / "images" / "items"


def has_picture(item_id: str) -> bool:
    return (IMAGES / f"{item_id.removeprefix('item_')}.png").is_file()


def picture(item_id: str) -> str:
    """The name stands next to it, so `alt` is empty. No file: an empty place of the same size."""
    name = item_id.removeprefix("item_")
    if not has_picture(item_id):
        return '<span class="picture"></span>'
    return (
        f'<img class="picture" src="../images/items/{name}.png" width="44" height="32" '
        'alt="" loading="lazy">'
    )


def position(candle: dict[str, float]) -> str:
    """Where the whole candle stands. A middle alone does not compare items."""
    if candle["whisker_low"] > 100:
        return "above"
    return "below" if candle["whisker_high"] < 100 else "crosses"


def get_nav_html(active: str) -> str:
    """Generate navigation HTML."""
    pages = [
        ("axioms_table.html", "Axioms"),
        ("items_table.html", "Items"),
        ("interactive_chart.html", "Chart"),
        ("neutral_items.html", "Neutral items"),
    ]
    links = []
    for href, label in pages:
        cls = "active" if href == active else ""
        links.append(f'<a href="{href}" class="{cls}">{label}</a>')
    return f'<div class="nav">{" ".join(links)}</div>'


def page(title: str, heading: str, css: str, body: str, script: str) -> str:
    """publish.py adds the patch selector to <style>, <body> and the nav."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(title)}</title>
<style>
{SHARED_CSS}{css}</style>
</head>
<body>
<div class="container">
<h1>{escape(heading)}</h1>
{body}
</div>
<script>
{script}</script>
</body>
</html>
"""
