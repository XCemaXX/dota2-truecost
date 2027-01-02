"""docs/comparison.html: one page for every pair of published patches. It loads their data."""

from common.shared_styles import template
from output.common import page

NAV = (
    '<div class="nav"><a href="index.html">Chart</a> '
    '<a href="comparison.html" class="active">Comparison</a></div>'
)


def generate_comparison() -> str:
    body = f"""{NAV}
<div class="controls">
<label>Old <select autocomplete="off" id="old"></select></label>
<label>New <select autocomplete="off" id="new"></select></label>
<label>Find <input autocomplete="off" id="search" type="search" placeholder="Item name"></label>
</div>
<div id="results"></div>
<script src="patches.js"></script>"""
    return page(
        "Patch Comparison - Dota 2 Item Analysis",
        "What moved between patches",
        template("comparison.css"),
        body,
        template("comparison.js"),
    )
