"""Names and order of patches."""

from __future__ import annotations

import re
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def order(patch: str) -> tuple[int, int, str]:
    """7.42 < 7.42a < 7.42b < 7.43"""
    match = re.fullmatch(r"(\d+)\.(\d+)([a-z]?)", patch)
    if match is None:
        raise ValueError(f"'{patch}' is not a patch, write it as 7.42 or 7.42a")
    return int(match[1]), int(match[2]), match[3]
