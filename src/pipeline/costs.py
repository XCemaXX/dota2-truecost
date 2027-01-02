"""Costs and prices of the current patch -> the JSON files that the pages read."""

import json
import logging
from typing import Any

from pipeline.model import ROOT, Model
from pipeline.neutral import Neutrals
from report.changes import change_record
from report.neutral import neutral_records
from report.site import candle_record, item_record, price_records, stats_record
from report.stats import stat_flags, stats_result, stats_without_price

logger = logging.getLogger(__name__)

OUTPUT_PATH = ROOT / "output"


def item_records(model: Model) -> list[dict[str, Any]]:
    """The highest value for the price first."""
    records = [_record(model, item) for item in model.items(model.window.current.patch)]
    return sorted(records, key=lambda r: r["difference_pct"], reverse=True)


def _record(model: Model, item: str) -> dict[str, Any]:
    current = model.window.current
    result, stats = model.result(item, current.patch), stats_result(model, item)
    is_stat = stat_flags(model, item)
    stats_candle = model.candle_of_part(item, current.patch, is_stat)
    return {
        **item_record(result, current.items[item], model.name(item), is_stat),
        "sets_price": item in model.prices.table.anchors,
        **candle_record(result, model.candle(item, current.patch), model.window.heroes),
        "stats": stats_record(stats, stats_candle, stats_without_price(model, item)),
    }


def write_costs(model: Model, neutrals: Neutrals) -> None:
    OUTPUT_PATH.mkdir(exist_ok=True)
    records = item_records(model)
    prices = price_records(model.prices, model.window.current.patch)
    files = {
        "effective_costs": records,
        "calculated_axioms": prices,
        "changes": change_record(model),
        "neutral_items": neutral_records(neutrals),
    }
    for name, data in files.items():
        text = json.dumps(data, indent=2, ensure_ascii=False)
        (OUTPUT_PATH / f"{name}.json").write_text(text, encoding="utf-8")
    parts = sum(r["ability_not_evaluated"] for r in records)
    logger.info("Patch %s: %d items", model.window.current.patch, len(records))
    logger.info("  a part of the item has no price: %d", parts)
