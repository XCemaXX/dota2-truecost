"""JSON files of output/ -> pages of output/."""

import json
from typing import Any

from output.axioms_table import generate_axioms_table
from output.csv_export import generate_csv
from output.interactive_chart import generate_interactive_chart
from output.items_table import generate_items_table
from output.neutral_table import generate_neutral_table
from output.png_chart import generate_png_chart
from pipeline.costs import OUTPUT_PATH


def write_pages(patch: str) -> None:
    items: list[dict[str, Any]] = _read("effective_costs")
    prices: dict[str, Any] = _read("calculated_axioms")
    generate_axioms_table(prices, patch, OUTPUT_PATH / "axioms_table.html")
    generate_items_table(items, patch, OUTPUT_PATH / "items_table.html")
    generate_interactive_chart(items, patch, OUTPUT_PATH / "interactive_chart.html")
    generate_neutral_table(_read("neutral_items"), patch, OUTPUT_PATH / "neutral_items.html")
    generate_csv(items, OUTPUT_PATH / "item_costs.csv")
    generate_png_chart(items, patch, OUTPUT_PATH / "price_comparison.png", OUTPUT_PATH)


def _read(name: str) -> Any:
    return json.loads((OUTPUT_PATH / f"{name}.json").read_text("utf-8"))
