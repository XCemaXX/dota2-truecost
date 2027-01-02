"""Numbers of a published page."""

import json
import re

from facts.window import DATA_DIR

DOCS = DATA_DIR.parent / "docs"


def published(patch: str) -> dict[str, float]:
    """item -> effective cost as a percent of the cost."""
    text = (DOCS / f"patch_{patch}" / "data.js").read_text("utf-8")
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match is None:
        raise ValueError(f"no data in docs/patch_{patch}/data.js")
    items = json.loads(match[0])["items"]
    return {i["id"]: i["effective_cost"] / i["real_cost"] * 100 for i in items}
