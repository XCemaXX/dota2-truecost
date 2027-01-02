#!/usr/bin/env python3
"""How often items are used, from a snapshot of opendota_item_uses.py. Changes nothing in the model.

An item counts from its first purchase to the end of the match or to the purchase of an item made of it.
A sale, a death, the backpack and other cooldown reductions are not visible.

match: uses / (time with the item / cooldown).
fight: the same inside the team fights: uses in them / (their seconds / cooldown). It can pass 1: the cooldown
runs between fights too. OpenDota counts a fight from three deaths on, small ones are outside.

Several snapshots add up. A cooldown is read from the newest file of items of that patch, so 7.41 means 7.41e;
an item that the old file does not have, or whose rule reads a new key, is left out of that patch.

Usage:  uv run python research/queries/item_usage.py research/raw/opendota_matches_*.json.gz
"""

import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from engine import formula
from engine.evaluate import item_values
from engine.records import Cast
from facts.patches import DATA_DIR, order
from facts.valve import PatchData, load_patch
from pipeline.model import Model, load_model

SHORT = 300  # seconds with an item: less says nothing about a habit
FEW = 100  # owners
SOME = 30  # enough for the mean of a group
HABITS = ("cast_often", "cast_in_fight", "cast_on_target", "cast_when_ready")
SOULS = ("urn_of_shadows", "spirit_vessel", "essence_distiller")


def made_of(blocks: dict[str, Any]) -> dict[str, set[str]]:
    """Item -> everything that is built from it, over all steps."""
    direct = defaultdict(set)
    for block in blocks.values():
        if not isinstance(block, dict) or "ItemResult" not in block:
            continue
        needs = block.get("ItemRequirements")
        for row in needs.values() if isinstance(needs, dict) else ():
            for part in row.split(";"):
                direct[part.strip("*")].add(block["ItemResult"])

    def all_from(item: str, seen: set[str]) -> set[str]:
        for up in direct[item] - seen:
            seen.add(up)
            all_from(up, seen)
        return seen

    return {item: all_from(item, set()) for item in list(direct)}


def data_of(patch: str) -> PatchData:
    """7.41 -> the newest of 7.41, 7.41b, 7.41e."""
    names = [p.stem.removeprefix("items_") for p in DATA_DIR.glob(f"items_{patch}*.txt")]
    if not names:
        raise SystemExit(f"no items file for {patch}")
    return load_patch(DATA_DIR, max(names, key=order))


def cooldowns(model: Model, data: PatchData) -> dict[str, tuple[float, str]]:
    """Item -> cooldown of its cast in a patch, and the habit that the rule names there, or nothing."""
    current = model.window.current.patch
    out: dict[str, tuple[float, str]] = {}
    for item in model.items(current):
        if item not in data.items:
            continue
        rule = model.rules.items[current][item]
        names = item_values(model.assumptions, rule, data.items[item])
        for effect in rule.effects:
            if isinstance(effect.when, Cast) and isinstance(effect.when.cooldown, str):
                if effect.when.cooldown in model.rules.assumptions:  # measured here, not a cooldown
                    continue
                habit = next((name for name in HABITS if name in effect.times), "")
                if item in out and not habit:
                    continue
                try:
                    out[item] = (formula.evaluate(effect.when.cooldown, names), habit)
                except formula.FormulaError:
                    continue
        # A jump has no time in the rule, its cooldown is inside the price.
        if item not in out and names.get("AbilityCooldown"):
            out[item] = (names["AbilityCooldown"], "")
    return out


def percentile(values: list[float], q: float) -> float:
    return sorted(values)[int((len(values) - 1) * q)]


def collect(model: Model, path: Path, rows: dict[str, list[dict[str, float]]]) -> tuple[int, int]:
    raw = json.loads(gzip.decompress(path.read_bytes()))
    data = data_of(raw["patch"])
    upgrades = made_of(data.blocks)
    known = cooldowns(model, data)
    matches = {int(m["match_id"]): m for m in raw["matches"]}
    for player in raw["players"]:
        match = matches.get(int(player["match_id"]), {})
        # Without the match row: the seconds in all states of life, they add up to the match.
        end = int(match.get("duration") or sum((player.get("life_state") or {}).values()))
        if not end:
            continue
        fights = [[float(x or 0) for x in f.split(":")] for f in match.get("fights") or []]
        inside = [f[player["player_slot"] % 123][0] or {} for f in match.get("fight_players") or []]
        first: dict[str, int] = {}
        last: dict[str, int] = {}
        for entry in player["purchases"]:
            name, _, when = entry.rpartition(":")
            item = "item_" + name.removeprefix("item_")
            first.setdefault(item, int(when))
            last[item] = int(when)
        uses = {"item_" + k.removeprefix("item_"): v for k, v in player["item_uses"].items()}
        for item, bought in first.items():
            if item not in known:
                continue
            start = max(0, bought)
            made = [first[up] for up in upgrades.get(item, ()) if first.get(up, 0) > start]
            if made and last[item] > min(made):
                continue  # bought again after the upgrade: the uses cannot be divided
            stop = min([end, *made])
            if stop - start < SHORT:
                continue
            cooldown = known[item][0]
            during = [
                (f[1] - f[0], used.get(item.removeprefix("item_"), 0))
                for f, used in zip(fights, inside)
                if f[0] >= start and f[1] <= stop
            ]
            row = {
                "uses": int(uses.get(item, 0)),
                "time": stop - start,
                "cooldown": cooldown,
                "possible": (stop - start) / cooldown,
                "fights": len(during),
                "in_fights": sum(used for _, used in during),
                "fight_possible": sum(seconds for seconds, _ in during) / cooldown,
                "takedowns": (int(player["kills"]) + int(player["assists"])) / end * 2100,
            }
            if player.get("hero_healing") is not None:
                row["healing"] = float(player["hero_healing"]) / end
            rows[item].append(row)
    return len(raw["matches"]), len(raw["players"])


def main() -> None:
    model = load_model()
    rows: dict[str, list[dict[str, float]]] = defaultdict(list)
    for name in sys.argv[1:]:
        matches, players = collect(model, Path(name), rows)
        print(f"{Path(name).name}: {matches} matches, {players} players")
    known = cooldowns(model, model.window.current)
    print()
    print(
        "| Item | Habit | Owners | Cooldown | Uses in 10 min | match | p10 | p90 | Owners in fights | fight | Uses in fights |"
    )
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    table: list[Any] = []
    for item, (cooldown, habit) in known.items():
        owners = rows.get(item, [])
        if not owners:
            continue
        uses, time = sum(o["uses"] for o in owners), sum(o["time"] for o in owners)
        possible = sum(o["possible"] for o in owners)
        each = [o["uses"] / o["possible"] for o in owners]
        seen = [o for o in owners if o["fights"]]
        fight = sum(o["in_fights"] for o in seen) / (sum(o["fight_possible"] for o in seen) or 1)
        inside = sum(o["in_fights"] for o in seen) / (sum(o["uses"] for o in seen) or 1)
        table.append(
            (
                uses / possible,
                item,
                habit,
                owners,
                cooldown,
                uses,
                time,
                each,
                fight,
                inside,
                len(seen),
            )
        )
    for share, item, habit, owners, cooldown, uses, time, each, fight, inside, n in sorted(
        table, key=lambda row: row[0], reverse=True
    ):
        print(
            f"| {item[5:]}{' (few)' if len(owners) < FEW else ''} | {habit} | {len(owners)} "
            f"| {cooldown:g} | {uses / time * 600:.1f} | {share:.2f} | {percentile(each, 0.1):.2f} "
            f"| {percentile(each, 0.9):.2f} | {n} | {f'{fight:.2f}' if n else '-'} | {f'{inside:.2f}' if n else '-'} |"
        )
    print()
    for habit in HABITS:
        for title, column, count in (
            ("match", 0, lambda row: len(row[3])),
            ("fight", 8, lambda row: row[10]),
        ):
            shares = sorted(
                row[column] for row in table if row[2] == habit and count(row) >= SOME and row[5]
            )
            if shares:
                print(
                    f"{habit}, {title}, {len(shares)} items with {SOME} owners: mean {mean(shares):.2f}, "
                    f"median {percentile(shares, 0.5):.2f}, from {shares[0]:.2f} to {shares[-1]:.2f}"
                )
    for name in SOULS:
        if some := rows.get(f"item_{name}"):
            near = [o["takedowns"] for o in some]
            print(
                f"{name}: kills and assists of the owner in 35 min: mean {mean(near):.1f}, "
                f"p10 {percentile(near, 0.1):.1f}, p90 {percentile(near, 0.9):.1f}, n={len(near)}"
            )
    if some := rows.get("item_hand_of_midas"):
        charge = (
            model.window.current.items["item_hand_of_midas"].keys["AbilityChargeRestoreTime"].value
            or 0
        )
        # The first charge comes with the item, the model does not count it.
        used = [max(0, o["uses"] - 1) * charge for o in some]
        print(
            f"transmute_time: mean {mean(used):.0f}, p10 {percentile(used, 0.1):.0f}, "
            f"p90 {percentile(used, 0.9):.0f}, n={len(used)}"
        )
    if heal := [o["healing"] for o in rows.get("item_holy_locket", []) if "healing" in o]:
        print(
            f"healing_per_second: mean {mean(heal):.1f}, p10 {percentile(heal, 0.1):.1f}, "
            f"p90 {percentile(heal, 0.9):.1f}, n={len(heal)}"
        )


if __name__ == "__main__":
    main()
