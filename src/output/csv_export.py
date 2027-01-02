"""CSV export generator."""

import csv
from pathlib import Path
from typing import Any

from output.common import position


def generate_csv(items: list[dict[str, Any]], output_file: Path) -> None:
    """Percent columns are parts of the price."""
    rows = [
        {
            "ID": item["id"],
            "Name": item["name"],
            "Price (gold)": item["real_cost"],
            "Value (gold)": item["effective_cost"],
            "Difference (gold)": item["difference"],
            "Value (%)": item["efficiency_pct"],
            **{f"{name} (%)": value for name, value in item["candle"].items()},
            "Stats only (%)": item["stats"]["candle"]["middle"],
            "Candle against the price": position(item["candle"]),
            "Part without a price": "Yes" if item["ability_not_evaluated"] else "",
            "Drops on death": "Yes" if item["drops_on_death"] else "",
        }
        for item in items
    ]
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
