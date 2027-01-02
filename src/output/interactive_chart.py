"""Price against value of all items, a candle for each. The script draws it from the hidden records."""

from pathlib import Path
from typing import Any

from common.shared_styles import template
from output.common import ABOUT, get_nav_html, page, picture
from output.details import details
from output.items import LEGEND, MODES, attributes, controls

OPTIONS = "".join(f'<option value="{key}">{title}</option>' for key, title in MODES.items())
MORE = f"""
<label>Draw <select autocomplete="off" id="mode">{OPTIONS}</select></label>
<label><input autocomplete="off" id="names" type="checkbox" checked> Names</label>"""
OF_THE_CHART = """<p>A hollow candle or dot: a part of the item has no price. Without candles a dot stands at the mean of all
heroes, or of the heroes of one type; the scale stays the same. Candles that would hide each other stand side by
side, so a candle can be a little off its price and on the wrong side of the dashed line: the details hold the exact
numbers. Tap an item to see them. The same numbers as a table: <a href="items_table.html">Items</a>.</p>"""


def generate_interactive_chart(items: list[dict[str, Any]], patch: str, output_file: Path) -> None:
    records = "\n".join(
        f'<div class="item" {attributes(item)}>{picture(item["id"])}{details(item)}</div>'
        for item in items
    )
    body = "\n".join(
        [
            get_nav_html("interactive_chart.html"),
            f'<p class="about">{ABOUT}</p>',
            controls(MORE),
            '<svg id="plot" role="img" aria-label="Price against value of every item"></svg>',
            '<p id="empty" hidden>No item found.</p>',
            f'<div class="legend"><h2>How to read a candle</h2>{LEGEND}{OF_THE_CHART}</div>',
            '<div id="panel" hidden></div>',
            f'<div id="records" hidden>{records}</div>',
        ]
    )
    css = template("details.css") + template("filters.css") + template("chart.css")
    script = template("filters.js") + template("scatter.js") + template("chart.js")
    title = f"Chart - Dota 2 Item Analysis (Patch {patch})"
    html = page(title, f"{patch}: price and value of items", css, body, script)
    output_file.write_text(html, encoding="utf-8")
