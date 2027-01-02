"""
Write a draft rule of an item: stats with keys from rules/known_keys.yaml, the rest as a comment.

An unknown key gets no role, so `analyse_patch.py --check` names it.

Usage:
    cd src
    uv run python -m tools.draft_rule item_x
"""

import argparse
import logging
import sys

import yaml

sys.dont_write_bytecode = True

from engine.prices import Concepts
from facts.units import Units, load_units
from facts.valve import KeyValue
from facts.window import DATA_DIR, Window, load_window
from loader.prices import load_prices

logger = logging.getLogger(__name__)

ROOT = DATA_DIR.parent


def item_keys(item: str, window: Window) -> dict[str, tuple[KeyValue, str]]:
    """Non-zero keys of both patches: key -> (value in its last patch, mark of the patch)."""
    previous, current = (window.data(p).items.get(item) for p in window.patches)
    out = {}
    for name in dict.fromkeys(
        [*(current.keys if current else ()), *(previous.keys if previous else ())]
    ):
        new = current.keys.get(name) if current else None
        old = previous.keys.get(name) if previous else None
        key = new or old
        if key is None or not key.needs_role or not any(k and k.value != 0 for k in (new, old)):
            continue
        mark = ""
        if current and previous and not (new and old):
            mark = f"since: {window.current.patch}" if new else f"until: {window.previous.patch}"
        out[name] = (key, mark)
    return out


def unit_of(item: str, key: str, window: Window, units: Units) -> str | None:
    return units.get(window.current.patch, item, key)


def stat_rows(
    item: str, window: Window, units: Units, concepts: Concepts, known: dict[str, str]
) -> tuple[list[str], list[str]]:
    """YAML records of the known keys, and names of the keys without a role."""
    rows, rest = [], []
    for name, (_, mark) in item_keys(item, window).items():
        concept = known.get(name, "")
        priced = concepts.units.get(concept, ())
        unit = unit_of(item, name, window, units) or (priced[0] if len(priced) == 1 else "")
        if unit not in priced:
            rest.append(name)
            continue
        fields = [f"benefit: {concept}", f"unit: {unit}", f"amount: {name}", mark]
        rows.append(f"    - {{{', '.join(f for f in fields if f)}}}")
    return rows, rest


def draft(
    item: str, window: Window, units: Units, concepts: Concepts, known: dict[str, str]
) -> str:
    rows, rest = stat_rows(item, window, units, concepts, known)
    lines = [f"{item}:", "  checked_by: nobody"]
    if rows:
        lines += ["  stats:", *rows]
    if rest:
        lines.append(f"  # no role yet: {', '.join(rest)}")
    return "\n".join(lines) + "\n"


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser(description="Write a draft rule of an item")
    parser.add_argument("items", nargs="+", metavar="item_x")
    args = parser.parse_args()

    window = load_window()
    units = load_units(DATA_DIR, *window.patches)
    concepts = load_prices(ROOT, []).concepts
    known = yaml.safe_load((ROOT / "rules" / "known_keys.yaml").read_text("utf-8"))
    for item in args.items:
        if not any(item in window.data(p).items for p in window.patches):
            sys.exit(f"{item} is not in {' or '.join(window.patches)}")
        path = ROOT / "rules" / "items" / f"{item.removeprefix('item_')}.yaml"
        if path.exists():
            sys.exit(f"{path} exists, delete it first")
        path.write_text(draft(item, window, units, concepts, known), "utf-8")
        logger.info("%s", path)


if __name__ == "__main__":
    main()
