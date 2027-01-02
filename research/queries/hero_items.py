#!/usr/bin/env python3
"""What the items of a hero add to its stats at each level, mean of all heroes, every hero alike.

Bags are rebuilt from the purchases: an assembled item takes its parts away, the six dearest items count.
Not seen: sales, neutral items, consumed upgrades, talents, the attribute of Power Treads. Values are from the Valve file, no prices.
Only for the patch of the file: health per strength and the XP table differ between patches.

Usage:  uv run python research/queries/hero_items.py research/raw/opendota_matches_7.42_<date>.json.gz
Output: data/hero_items_<patch>.json: level -> stat -> amount; attributes stay attributes
"""

import gzip
import json
import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from itertools import accumulate
from pathlib import Path
from statistics import mean

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from engine.evaluate import GAINS, item_values, quantity
from pipeline.model import Model, load_model

STEP = 300  # seconds between two values of xp_5min
SLOTS = 6
LEVELS = range(1, 31)


def recipes(blocks: dict) -> dict[str, list[Counter]]:
    """Item -> the ways to build it."""
    out: dict[str, list[Counter]] = defaultdict(list)
    for block in blocks.values():
        needs = block.get("ItemRequirements") if isinstance(block, dict) else None
        for row in needs.values() if isinstance(needs, dict) else ():
            out[block["ItemResult"]].append(Counter(p.strip("*") for p in row.split(";") if p))
    return out


def flat_stats(model: Model) -> dict[str, tuple[int, dict[bool, dict[str, float]]]]:
    """Item -> cost and its permanent flat stats, for a melee and for a ranged hero."""
    patch = model.window.current.patch
    out = {}
    for name, rule in model.rules.items[patch].items():
        item = model.window.current.items[name]
        values = item_values(model.assumptions, rule, item)
        sides: dict[bool, dict[str, float]] = {}
        for melee in (True, False):
            total: dict[str, float] = defaultdict(float)
            for e in rule.effects:
                if e.ability or e.unit != "flat" or e.to != "self":
                    continue
                amount = quantity(e, melee, values).value * (1 if e.sign == "benefit" else -1)
                for stat in GAINS.get(e.concept, ()):
                    total[stat] += amount
            sides[melee] = dict(total)
        out[name] = (item.cost, sides)
    return out


def time_of_level(xp: list[int], steps: list[int]) -> dict[int, float]:
    """Level -> second when the hero gets it, between two values of the experience."""
    out = {1: 0.0}
    for level, need in enumerate(accumulate(steps), start=2):
        after = next((i for i, value in enumerate(xp) if value >= need), None)
        if after is None:
            break
        before = xp[after - 1] if after else 0
        part = (need - before) / (xp[after] - before) if after and xp[after] > before else 0
        out[level] = max(0.0, (after - 1 + part) * STEP if after else 0.0)
    return out


def bags(purchases: list[str], ways: dict[str, list[Counter]]) -> tuple[list[int], list[Counter]]:
    """Times of purchases and the bag after each of them."""
    events = sorted((int(t), "item_" + n) for n, _, t in (p.rpartition(":") for p in purchases))
    bag: Counter = Counter()
    times, states = [], []
    for when, item in events:
        best = max(ways.get(item, []), key=lambda way: sum((way & bag).values()), default=Counter())
        bag = bag - best
        bag[item] += 1
        times.append(when)
        states.append(bag.copy())
    return times, states


def main() -> None:
    raw = json.loads(gzip.decompress(Path(sys.argv[1]).read_bytes()))
    model = load_model()
    ways = recipes(model.window.current.blocks)
    items = flat_stats(model)
    steps = yaml.safe_load((ROOT / "data/xp_per_level.yaml").read_text("utf-8"))[raw["patch"]]
    melee = {h["id"]: h["attack_type"] == "melee" for h in model.window.heroes.heroes.values()}
    ids = {int(k): v for k, v in raw["item_names"].items()}

    rows: dict[int, dict[int, list[dict[str, float]]]] = defaultdict(lambda: defaultdict(list))
    right = kept = 0
    for player in raw["players"]:
        if player["hero_id"] not in melee:
            continue
        times, states = bags(player["purchases"], ways)
        for level, second in time_of_level(player["xp_5min"], steps).items():
            if level not in LEVELS:
                continue
            i = bisect_right(times, second)
            bag = states[i - 1] if i else Counter()
            # Boots of Travel, wards and food have no rule or no stats: they still take no slot here.
            known = sorted((n for n in bag.elements() if n in items), key=lambda n: -items[n][0])
            total: dict[str, float] = defaultdict(float)
            for name in known[:SLOTS]:
                for stat, amount in items[name][1][melee[player["hero_id"]]].items():
                    total[stat] += amount
            rows[level][player["hero_id"]].append(total)
        final = {ids.get(i) or "" for i in player["final_items"] if i} & set(items)
        last = {n for n in states[-1].elements() if n in items} if states else set()
        right += len(final & last)
        kept += len(final)

    names = sorted({s for by in rows.values() for r in by.values() for t in r for s in t})
    out = {}
    for level in LEVELS:
        by = [r for r in rows[level].values() if r]
        if len(by) >= 100:  # heroes
            out[level] = {
                s: round(mean(mean(t.get(s, 0) for t in r) for r in by), 2) for s in names
            }
    path = ROOT / "data" / f"hero_items_{raw['patch']}.json"
    if "--dry" not in sys.argv:
        lines = [f'  "{k}": {json.dumps(v)}' for k, v in out.items()]
        path.write_text("{\n" + ",\n".join(lines) + "\n}\n", encoding="utf-8")
    print(f"{right / kept:.0%} of the items in the final slots are in the rebuilt bags")
    for level in (5, 10, 15, 20, 25):
        print(level, len(rows[level]), "heroes", out.get(level))


if __name__ == "__main__":
    main()
