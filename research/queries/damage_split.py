#!/usr/bin/env python3
"""Attacks, spells and items in the damage to heroes, and time under stuns.

"null" in damage_inflictor is an attack. Damage is after armor and magic resistance.
An ability that hits with an attack (Enchant Totem) stands under spells, so attacks are a lower bound.

Usage:  uv run python research/queries/damage_split.py research/raw/opendota_item_uses_<patch>_<date>.json.gz
The snapshot is not in the repository: too large.
"""

import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from facts.window import load_window


def main() -> None:
    raw = json.loads(gzip.decompress(Path(sys.argv[1]).read_bytes()))
    items = {name.removeprefix("item_") for name in load_window().current.items}
    total: dict[str, float] = defaultdict(float)
    heroes: dict[int, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for player in raw["players"]:
        for source, damage in (player.get("damage_inflictor") or {}).items():
            kind = "attacks" if source == "null" else "items" if source in items else "spells"
            total[kind] += damage
            heroes[player["hero_id"]][kind] += damage
    everything = sum(total.values())
    print("share of damage to heroes:", {k: round(v / everything, 3) for k, v in total.items()})
    shares = [h["attacks"] / (h["attacks"] + h["spells"]) for h in heroes.values() if h["spells"]]
    print(
        f"attacks / (attacks + spells), all players: "
        f"{total['attacks'] / (total['attacks'] + total['spells']):.3f}"
    )
    shares.sort()
    print(
        f"the same, every hero with one weight, {len(shares)} heroes: mean {mean(shares):.3f}, "
        f"p10 {shares[len(shares) // 10]:.3f}, p90 {shares[len(shares) * 9 // 10]:.3f}"
    )

    fights = [
        [float(x or 0) for x in f.split(":")] for m in raw["matches"] for f in m["fights"] or []
    ]
    seconds = sum(f[1] - f[0] for f in fights) / len(raw["matches"])
    print(
        f"fights: {len(fights) / len(raw['matches']):.1f} a match, "
        f"median length {median(f[1] - f[0] for f in fights):.0f} s, {seconds:.0f} s a match"
    )
    stuns = mean(float(p["stuns"] or 0) for p in raw["players"])
    duration = mean(m["duration"] for m in raw["matches"])
    print(
        f"stuns given by one player: {stuns:.0f} s a match, {stuns / seconds:.3f} of the fights, "
        f"{stuns / duration:.3f} of the match"
    )


if __name__ == "__main__":
    main()
