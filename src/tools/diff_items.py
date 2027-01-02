"""
Print differences between two items.txt files, item by item.

Usage:
    cd src
    python -m tools.diff_items ../data/items_7.41e.txt ../data/items_7.42a.txt
"""

import argparse
import sys
from pathlib import Path
from typing import Any

from facts.valve import parse_kv

sys.dont_write_bytecode = True


def flatten(block: dict[str, Any], prefix: str = "") -> dict[str, str]:
    """Flatten nested blocks to 'path/to/key' -> value."""
    flat: dict[str, str] = {}
    for key, value in block.items():
        # Valve often turns `key "5"` into `key { value "5" }`; treat both as the same key.
        path = prefix.rstrip("/") if key == "value" and prefix else prefix + key
        if isinstance(value, dict):
            flat.update(flatten(value, path + "/"))
        else:
            flat[path] = str(value)
    return flat


def diff_items(old: dict[str, Any], new: dict[str, Any]) -> list[str]:
    """Return report lines for added, removed and changed items."""
    old_items = {k: v for k, v in old.items() if isinstance(v, dict)}
    new_items = {k: v for k, v in new.items() if isinstance(v, dict)}
    lines = [
        "ADDED: " + ", ".join(sorted(new_items.keys() - old_items.keys())),
        "REMOVED: " + ", ".join(sorted(old_items.keys() - new_items.keys())),
    ]
    for item in sorted(new_items):
        before, after = flatten(old_items.get(item, {})), flatten(new_items[item])
        changed = [k for k in sorted(before.keys() | after.keys()) if before.get(k) != after.get(k)]
        if changed:
            lines.append(f"\n## {item}")
            lines += [f"  {k}: {before.get(k, '-')} -> {after.get(k, '-')}" for k in changed]
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description="Diff two items.txt files")
    parser.add_argument("old")
    parser.add_argument("new")
    args = parser.parse_args()

    old, new = (
        parse_kv(Path(p).read_text("utf-8"))[0]["DOTAAbilities"] for p in (args.old, args.new)
    )
    print("\n".join(diff_items(old, new)))


if __name__ == "__main__":
    main()
