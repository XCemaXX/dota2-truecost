#!/usr/bin/env python3
"""Empirical purchase minute and hero level per item, from OpenDota /explorer.

Population is professional matches only — /explorer holds zero public matches.
Patch granularity is major version (7.41), not 7.41e.

Usage:  python research/queries/opendota_item_timings.py 7.41
Output: research/raw/opendota_item_timings_<patch>_<date>.json
"""

import json
import subprocess
import sys
import time
import urllib.parse
from datetime import date
from pathlib import Path
from typing import Any

API = "https://api.opendota.com/api"
ROOT = Path(__file__).resolve().parents[2]

# /explorer kills any statement at 15s. Matches are not spread evenly over the
# match_id range, so a fixed split is unreliable — chunks halve on timeout.
CHUNKS = 4
MIN_SPAN = 2_000_000

RATE_LIMIT_RETRIES = 5
RATE_LIMIT_WAIT = 65  # seconds; the limit is per minute


def get(path: str) -> Any:
    """curl, not urllib — the venv has no CA bundle for these hosts."""
    for _ in range(RATE_LIMIT_RETRIES):
        out = subprocess.run(
            ["curl", "-s", "--max-time", "60", f"{API}/{path}"], capture_output=True, check=True
        ).stdout
        body = json.loads(out)
        error = body.get("error") if isinstance(body, dict) else None
        if not error:
            return body
        if "rate limit" not in str(error):
            raise RuntimeError(error)
        print(f"  {error}, waiting {RATE_LIMIT_WAIT} s", flush=True)
        time.sleep(RATE_LIMIT_WAIT)
    raise SystemExit("rate limit did not clear, try later")


def sql(query: str) -> list[dict]:
    body = get(f"explorer?{urllib.parse.urlencode({'sql': query})}")
    if body.get("err"):  # key is present and null on success
        raise RuntimeError(body["err"])
    return body["rows"]


def patch_range(patch: str) -> tuple[int, int]:
    rows = sql(
        "select min(match_id) lo, max(match_id) hi " f"from match_patch where patch = '{patch}'"
    )
    if not rows or rows[0]["lo"] is None:
        raise SystemExit(f"no matches for patch {patch}")
    return rows[0]["lo"], rows[0]["hi"]


def purchases(lo: int, hi: int) -> list[dict]:
    # xp_t is a per-minute array; index it at the purchase minute, clamped to
    # its own length. +1 because Postgres arrays are 1-based.
    return sql("""
        select e->>'key' item, count(*) n,
               sum((e->>'time')::int) sum_t,
               sum(t.xp_t[least(greatest(((e->>'time')::int)/60,0),
                                array_length(t.xp_t,1)-1)+1]) sum_xp
        from (select unnest(pm.purchase_log) e, pm.xp_t
              from player_matches pm
              where pm.match_id >= %d and pm.match_id < %d
                and pm.purchase_log is not null and pm.xp_t is not null) t
        group by 1
        """ % (lo, hi))


def main() -> None:
    patch = sys.argv[1] if len(sys.argv) > 1 else "7.41"
    lo, hi = patch_range(patch)
    print(f"patch {patch}: match_id {lo} .. {hi}")

    # Before the scan: a failure here must not throw away its result.
    # Cumulative XP thresholds, index = level - 1.
    xp_table = get("constants/xp_level")
    dur = sql(
        "select count(*) n, avg(duration)/60 avg_min, "
        f"percentile_cont(0.5) within group (order by duration)/60 median_min "
        f"from matches m join match_patch mp using (match_id) "
        f"where mp.patch = '{patch}'"
    )[0]

    agg: dict[str, dict[str, int]] = {}

    def scan(a: int, b: int, depth: int = 0) -> None:
        try:
            rows = purchases(a, b)
        except RuntimeError as exc:
            if "timeout" not in str(exc).lower() or b - a <= MIN_SPAN:
                raise
            mid = a + (b - a) // 2
            print(f"{'  ' * depth}  timeout, splitting {a}..{b}", flush=True)
            scan(a, mid, depth + 1)
            scan(mid, b, depth + 1)
            return
        for r in rows:
            acc = agg.setdefault(r["item"], {"n": 0, "sum_t": 0, "sum_xp": 0})
            acc["n"] += int(r["n"])
            acc["sum_t"] += int(r["sum_t"] or 0)
            acc["sum_xp"] += int(r["sum_xp"] or 0)

    step = (hi - lo) // CHUNKS + 1
    for i in range(CHUNKS):
        a, b = lo + i * step, min(lo + (i + 1) * step, hi + 1)
        print(f"  chunk {i + 1}/{CHUNKS}: {a} .. {b}", flush=True)
        scan(a, b)

    def level_at(xp: float) -> int:
        # xp_table[0] == 0, so the index is level - 1
        lvl = 1
        for i, threshold in enumerate(xp_table):
            if xp >= threshold:
                lvl = i + 1
        return lvl

    rows = [
        {
            "item": name,
            "n": a["n"],
            "avg_minute": round(a["sum_t"] / a["n"] / 60, 2),
            "avg_level": level_at(a["sum_xp"] / a["n"]),
            "avg_xp": round(a["sum_xp"] / a["n"]),
        }
        for name, a in agg.items()
        if a["n"] > 0
    ]
    rows.sort(key=lambda r: r["avg_minute"])

    out = ROOT / "research/raw" / f"opendota_item_timings_{patch}_{date.today()}.json"
    out.write_text(
        json.dumps(
            {
                "patch": patch,
                "fetched": str(date.today()),
                "population": "professional matches only (/explorer has zero pubs)",
                "match_id_range": [lo, hi],
                "match_duration": dur,
                "xp_table": xp_table,
                "items": rows,
            },
            indent=1,
        )
    )
    print(f"\n{len(rows)} items -> {out.relative_to(ROOT)}")
    print(
        f"match duration: avg {float(dur['avg_min']):.1f} min, "
        f"median {float(dur['median_min']):.1f} min, n={dur['n']}"
    )


if __name__ == "__main__":
    main()
