#!/usr/bin/env python3
"""What players did with items, spells and attacks in every match and every team fight, from OpenDota /explorer.

Professional matches only: /explorer holds no public ones. Patch 7.42 means 7.42 and 7.42a.
The rows are kept as they came, item_usage.py reads them. The file is saved after every step: the same command
goes on from there, for example on the next day when the limit of requests is over.

Usage:  uv run python research/queries/opendota_item_uses.py 7.42 [7.41 ...]
Output: research/raw/opendota_matches_<patch>_<date>.json.gz
"""

import gzip
import json
import subprocess
import sys
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from typing import Any

API = "https://api.opendota.com/api/explorer"
ROOT = Path(__file__).resolve().parents[2]

# Matches in one request; halved when the server runs out of its 15 s. The day has a limit of requests.
PLAYERS_CHUNK, FIGHTS_CHUNK = 60, 100
WORKERS = 2  # the size of the connection pool of the server
MAX_MATCHES = 3000  # the newest ones
RETRIES = 6
WAIT = 60  # seconds, when the server is busy or the limit of a minute is reached

ROWS = """
select pm.match_id, pm.player_slot, pm.hero_id, pm.kills, pm.deaths, pm.assists, pm.item_uses, {more}
       array(select (e->>'key') || ':' || (e->>'time') from unnest(pm.purchase_log) e) purchases
from player_matches pm
where pm.match_id in ({ids}) and pm.item_uses is not null and pm.purchase_log is not null
"""
FIGHTS = """
select match_id, duration,
       array(select (f->>'start') || ':' || (f->>'end') || ':' || (f->>'deaths')
             from unnest(teamfights) f) fights,
       (select json_agg((select json_agg(json_build_array(
                  p->'item_uses', p->'damage', p->'healing', p->'deaths',
                  (select coalesce(sum(v::int), 0) from json_each_text(p->'ability_uses') a(k, v))
                ) order by slot)
                from json_array_elements(f->'players') with ordinality s(p, slot)) order by n)
        from unnest(teamfights) with ordinality t(f, n)) fight_players
from matches where match_id in ({ids})
"""
# Column -> what to select. The script asks the server which columns exist.
# "null" in damage_inflictor is the damage of attacks. A fight player is
# [item_uses, damage, healing, deaths, casts], in the order of the ten slots.
MORE = {
    "hero_healing": "pm.hero_healing",
    "hero_damage": "pm.hero_damage",
    "damage_inflictor": "pm.damage_inflictor",
    "damage_inflictor_received": "pm.damage_inflictor_received",
    "damage_targets": "pm.damage_targets->'null' attack_targets",
    "stuns": "pm.stuns",
    "hero_hits": "pm.hero_hits",
    "ability_uses": "pm.ability_uses",
    "life_state": "pm.life_state",
    "item_0": "array[pm.item_0, pm.item_1, pm.item_2, pm.item_3, pm.item_4, pm.item_5] final_items",
    "xp_t": "array(select pm.xp_t[i] from generate_series(1, array_length(pm.xp_t, 1), 5) i) xp_5min",
    "kills_log": "array(select (e->>'time') || ':' || replace(e->>'key', 'npc_dota_hero_', '')"
    " from unnest(pm.kills_log) e) kill_times",
    "neutral_item_history": "array(select (e->>'time') || ':' || coalesce(e->>'item_neutral', '') || ':'"
    " || coalesce(e->>'item_neutral_enhancement', '') from unnest(pm.neutral_item_history) e) neutrals",
}


class Failed(Exception):
    pass


class Timeout(Failed):
    pass


class DayIsOver(Exception):
    """The limit of requests of a day. What is collected stays in the file."""


def sql(query: str) -> list[dict[str, Any]]:
    """curl, not urllib: the venv has no CA bundle for this host."""
    url = f"{API}?{urllib.parse.urlencode({'sql': query})}"
    problem = ""
    for _ in range(RETRIES):
        out = subprocess.run(["curl", "-sS", "--max-time", "60", url], capture_output=True)
        try:
            body = json.loads(out.stdout)
        except json.JSONDecodeError:
            problem = out.stderr.decode().strip() or f"not JSON: {out.stdout[:200]!r}"
            time.sleep(3)
            continue
        error = body.get("error") or body.get("err")
        if not error:
            return list(body["rows"])
        problem = str(error)
        if "daily" in problem.lower():
            raise DayIsOver(problem)
        if "timeout" in problem.lower():
            raise Timeout(problem)
        if not any(word in problem.lower() for word in ("rate limit", "busy")):
            break
        print(f"  {problem}, waiting {WAIT} s", flush=True)
        time.sleep(WAIT)
    raise Failed(problem)


def rows_of(query: str, ids: list[int]) -> tuple[list[int], list[dict[str, Any]]]:
    """`query` has a place for the ids. Returns the ids that the server answered, and their rows."""
    try:
        rows = sql(query.format(ids=",".join(map(str, ids))))
    except Failed as error:
        if isinstance(error, Timeout) and len(ids) > 1:
            half = len(ids) // 2
            one, two = rows_of(query, ids[:half]), rows_of(query, ids[half:])
            return one[0] + two[0], one[1] + two[1]
        print(f"  no answer for {len(ids)} matches: {error}", flush=True)
        return [], []
    return ids, rows


def columns(table: str) -> dict[str, str]:
    """Name -> type."""
    found = sql(
        f"select column_name, data_type from information_schema.columns where table_name = '{table}'"
    )
    return {str(row["column_name"]): str(row["data_type"]) for row in found}


def saved(patch: str) -> tuple[Path, dict[str, Any]]:
    """The newest file of the patch, or a new one."""
    folder = ROOT / "research/raw"
    if files := sorted(folder.glob(f"opendota_matches_{patch}_*.json.gz")):
        data = json.loads(gzip.decompress(files[-1].read_bytes()))
        # A file of the first version has no lists of answered matches.
        data.setdefault("asked_players", sorted({int(p["match_id"]) for p in data["players"]}))
        data.setdefault("asked_matches", [int(m["match_id"]) for m in data["matches"]])
        return files[-1], data
    lists = ("asked_players", "asked_matches", "matches", "players")
    data = {"patch": patch, "fetched": str(date.today()), **{name: [] for name in lists}}
    return folder / f"opendota_matches_{patch}_{date.today()}.json.gz", data


def save(path: Path, data: dict[str, Any]) -> None:
    # Replaced at once: a stop in the middle does not break the file.
    draft = path.with_suffix(".tmp")
    draft.write_bytes(gzip.compress(json.dumps(data).encode(), 6))
    draft.replace(path)


def main() -> None:
    try:
        for patch in sys.argv[1:] or ["7.42"]:
            fetch(patch)
    except DayIsOver as error:
        print(f"{error}. Everything so far is saved, run the same command tomorrow.")


def fetch(patch: str) -> None:
    path, data = saved(patch)
    if "ids" not in data:
        found = sql(
            f"select match_id from match_patch where patch = '{patch}' "
            f"order by match_id desc limit {MAX_MATCHES}"
        )
        data["ids"] = [int(row["match_id"]) for row in found]
        if not data["ids"]:
            raise SystemExit(f"no matches for patch {patch}")
    if "item_names" not in data:
        data["item_names"] = {row["id"]: row["name"] for row in sql("select id, name from items")}
    for query, size, asked, rows in (
        ("players", PLAYERS_CHUNK, "asked_players", "players"),
        ("fights", FIGHTS_CHUNK, "asked_matches", "matches"),
    ):
        done = set(data[asked])
        left = [i for i in data["ids"] if i not in done]
        print(
            f"patch {patch}, {query}: {len(data['ids']) - len(left)} matches of {len(data['ids'])} are here"
        )
        if not left:
            continue
        text = players_query() if query == "players" else FIGHTS
        chunks = [left[i : i + size] for i in range(0, len(left), size)]
        for i in range(0, len(chunks), WORKERS):
            with ThreadPoolExecutor(WORKERS) as pool:
                jobs = [pool.submit(rows_of, text, chunk) for chunk in chunks[i : i + WORKERS]]
            over = next((e for job in jobs if (e := job.exception())), None)
            for job in jobs:
                if not job.exception():
                    data[asked] += job.result()[0]
                    data[rows] += job.result()[1]
            save(path, data)
            if over:
                raise over
            print(f"  {len(data[asked])} matches, {len(data[rows])} rows", flush=True)
    megabytes = path.stat().st_size / 1e6
    print(
        f"patch {patch}: {len(data['players'])} players -> {path.relative_to(ROOT)}, {megabytes:.1f} MB"
    )


def players_query() -> str:
    known = columns("player_matches")
    more = [name for name in MORE if name in known]
    if missing := sorted(set(MORE) - set(more)):
        print(f"  columns that the server does not have: {missing}", flush=True)
    return ROWS.replace("{more}", "".join(f"{MORE[name]}, " for name in more))


if __name__ == "__main__":
    main()
