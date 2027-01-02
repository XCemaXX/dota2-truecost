"""Unit of every item key and the stat block of the tooltip, from data/."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from facts.valve import READABLE_FIELDS, TRACKED_FIELDS

_UNITS = {"percent": "pct", "flat": "flat"}


@dataclass(frozen=True)
class Units:
    tables: dict[str, dict[str, dict[str, str]]]  # patch -> item -> key -> unit in the file

    def get(self, patch: str, item: str, key: str) -> str | None:
        """flat (seconds too), pct, or None when the unit is unknown."""
        if key in TRACKED_FIELDS or key in READABLE_FIELDS:
            return "flat"
        return _UNITS.get(self.tables[patch].get(item, {}).get(key, ""))


def load_units(data_dir: Path, previous: str, current: str) -> Units:
    # Old patches have no file. A key rarely changes its unit.
    old = previous if _path(data_dir, previous).exists() else current
    return Units(
        {p: read_units(_path(data_dir, q), q) for p, q in ((previous, old), (current, current))}
    )


def read_units(path: Path, patch: str) -> dict[str, dict[str, str]]:
    """item -> key -> unit in the file"""
    if not path.exists():
        fix = f"run `uv run python -m tools.fetch_units --version {patch}` from src/"
        raise FileNotFoundError(f"no {path}; {fix}")
    table: dict[str, dict[str, str]] = json.loads(path.read_text("utf-8"))
    return table


def load_stat_block(data_dir: Path, patch: str) -> dict[str, frozenset[str]]:
    """item -> keys that the tooltip shows as stats and not in the text of an ability."""
    path = data_dir / f"stat_block_{patch}.json"
    if not path.exists():
        fix = f"run `uv run python -m tools.fetch_units --version {patch}` from src/"
        raise FileNotFoundError(f"no {path}; {fix}")
    return {item: frozenset(keys) for item, keys in json.loads(path.read_text("utf-8")).items()}


def _path(data_dir: Path, patch: str) -> Path:
    return data_dir / f"units_{patch}.json"
