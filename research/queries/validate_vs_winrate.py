#!/usr/bin/env python3
"""Correlate model efficiency against pro win rate, de-confounded.

Raw win rate is dominated by *when* an item is bought — expensive items are
purchased in games already being won. Comparing against it directly produces a
strong, spurious result. Purchase time and item cost are regressed out first.

Usage:  python research/queries/validate_vs_winrate.py
        (expects research/raw/datdota_items_averages_*.json — see research/README.md)
"""

import glob
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
MIN_PURCHASES = 300  # below this, win rate noise is ±5pp


def resid(y: np.ndarray, *xs: np.ndarray) -> np.ndarray:
    X = np.vstack([np.ones(len(y))] + [np.asarray(x, float) for x in xs]).T
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]


def main() -> None:
    snap = sorted(glob.glob(str(ROOT / "research/raw/datdota_items_averages_*.json")))[-1]
    raw = json.loads(Path(snap).read_text())["data"]

    # An unrecognised patch string makes datdota silently return all-time data
    # instead of erroring. Without this the comparison spans a decade of patches.
    assert len(raw) < 200, f"{len(raw)} rows — patch filter was ignored"
    assert sum(r["purchases"] for r in raw) < 5e6, "purchase count implies all-time data"

    dd = {r["name"]: r for r in raw}
    costs = {c["id"]: c for c in json.loads((ROOT / "output/effective_costs.json").read_text())}

    rows = [
        (
            costs[k]["name"],
            costs[k]["efficiency_pct"],
            costs[k]["real_cost"],
            dd[k]["winrate"],
            dd[k]["mean"] / 60,
        )
        for k in set(dd) & set(costs)
        if dd[k]["purchases"] >= MIN_PURCHASES
    ]
    name = [r[0] for r in rows]
    eff = np.array([r[1] for r in rows])
    cost = np.array([r[2] for r in rows], float)
    wr = np.array([r[3] for r in rows])
    t = np.array([r[4] for r in rows])

    print(f"snapshot: {Path(snap).name}")
    print(
        f"joined {len(set(dd) & set(costs))}/{len(costs)} items, "
        f"{len(rows)} with >={MIN_PURCHASES} purchases\n"
    )
    print(
        f"raw    corr(efficiency, winrate)                  = " f"{np.corrcoef(eff, wr)[0, 1]:+.3f}"
    )
    print(
        f"       corr(purchase_time, winrate)               = "
        f"{np.corrcoef(t, wr)[0, 1]:+.3f}   <- the confound"
    )
    print(
        f"resid  corr(efficiency, winrate | time)           = "
        f"{np.corrcoef(eff, resid(wr, t))[0, 1]:+.3f}"
    )

    eff_r, wr_r = resid(eff, t, np.log(cost)), resid(wr, t, np.log(cost))
    print(
        f"resid  corr(efficiency, winrate | time, log cost) = "
        f"{np.corrcoef(eff_r, wr_r)[0, 1]:+.3f}"
    )
    print(
        f"\nsanity corr(efficiency, log real_cost)           = "
        f"{np.corrcoef(eff, np.log(cost))[0, 1]:+.3f}   <- anchor artifact"
    )

    z = (eff_r - eff_r.mean()) / eff_r.std() - (wr_r - wr_r.mean()) / wr_r.std()
    order = np.argsort(-z)
    for label, idx in (
        ("model says efficient, game says weak", order[:6]),
        ("model says weak, game says strong", order[-6:]),
    ):
        print(f"\n{label}:")
        for i in idx:
            print(f"  {name[i]:<26} eff={eff[i]:6.1f}%  wr={wr[i]:.3f}  " f"buy@{t[i]:5.1f}min")


if __name__ == "__main__":
    main()
