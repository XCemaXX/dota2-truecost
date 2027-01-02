# Queries

Runnable scripts behind the numbers in `../findings/`. Nothing here is part of the
pipeline — these are research tools, run by hand, writing dated snapshots to `../raw/`.

**A number in this folder's output is only worth keeping if the script that produced it
is here too.** A result nobody can re-run is a rumour.

| Script | Produces | Cost |
|---|---|---|
| `opendota_item_timings.py <patch>` | purchase minute + hero level per item, match duration | ~10 API calls, ~1 min |
| `hero_items.py <snapshot>` | `data/hero_items_<patch>.json`: what items add to the stats of a hero at each level | none |
| `purchase_levels.py <snapshot>` | `data/purchase_levels_<patch>.json`: minute and level with the XP table of the patch | none |
| `opendota_item_uses.py <patch> ...` | items, spells, attacks and team fights of up to 3000 pro matches of a patch; the snapshot is not in git | about 80 requests for 3000 matches; stops at the limit of a day, the same command goes on |
| `item_usage.py <snapshot> ...` | how often each item is used | none |
| `damage_split.py <snapshot>` | attacks, spells and items in the damage to heroes, fights, stuns | none |
| `hero_spell_damage.py` | `raw/hero_spells_<patch>.json`: damage and disables of hero spells. An estimate, many spells are entered by hand | 130 small downloads |
| `validate_vs_winrate.py` | de-confounded correlation of model efficiency vs pro win rate, plus the disagreement worklist | none (reads snapshots) |

```bash
source src/src/venv/bin/activate
python research/queries/opendota_item_timings.py 7.41
python research/queries/validate_vs_winrate.py
```

`validate_vs_winrate.py` needs a datdota snapshot in `../raw/`; the fetch command is in
[../README.md](../README.md).

## Gotchas both scripts guard against

**OpenDota `/explorer`** has a hard 15,000 ms statement timeout and a 2-connection pool.
Chunk by `match_id` and halve on timeout — matches are not spread evenly over the id
range, so a fixed split fails unpredictably. Take patch boundaries from `match_patch`,
never hardcode them.

**OpenDota `/constants/xp_level`** can lag behind the patch: on 2026-12-30 it held the 7.41 table. Take levels from
`purchase_levels.py`.

**datdota** silently returns all-time data when the `patch` parameter is unrecognised —
`7.41` works, `7.41e` returns a decade of matches across dozens of patches with no error.
`validate_vs_winrate.py` asserts row count and total purchases for exactly this reason.

**Win rate is confounded by purchase time** at +0.69. Never correlate against it raw.
