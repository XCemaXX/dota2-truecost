#!/usr/bin/env python3
"""Minute and hero level of item purchases, from a snapshot of opendota_item_timings.py.

Levels come from data/xp_per_level.yaml, not from `avg_level` of the snapshot: OpenDota may
serve the XP table of an older patch.

Usage:  uv run python research/queries/purchase_levels.py research/raw/<snapshot>.json
Output: data/purchase_levels_<patch>.json
"""

import json
import sys
from itertools import accumulate
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def level_at(xp: float, xp_steps: list[int]) -> int:
    return 1 + sum(xp >= total for total in accumulate(xp_steps))


def main() -> None:
    snapshot = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    patch = snapshot["patch"]
    tables = yaml.safe_load((ROOT / "data/xp_per_level.yaml").read_text(encoding="utf-8"))
    rows = {
        f"item_{i['item']}": {
            "n": i["n"],
            "minute": i["avg_minute"],
            "level": level_at(i["avg_xp"], tables[patch]),
        }
        for i in snapshot["items"]
    }
    out = ROOT / "data" / f"purchase_levels_{patch}.json"
    lines = [f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in sorted(rows.items())]
    out.write_text("{\n" + ",\n".join(lines) + "\n}\n", encoding="utf-8")
    print(f"{len(rows)} items -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
