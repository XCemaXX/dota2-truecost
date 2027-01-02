# Hero constants derived from game files

> **Patch 7.42a, 2026-12-30.** The live data is now `data/heroes_7.42a.json`, written by
> `src/tools/fetch_heroes.py`. Attribute conversions: `data/attribute_conversions.yaml`.
> The numbers below are from the 7.41e snapshot. Recomputed on 7.42a: 128 heroes, base move speed
> min 275 / p25 290 / median 300 / p75 310 / max 330 / mean 299.6; 62 melee, 66 ranged by
> `AttackCapabilities`, melee share 0.484.

**Source:** a snapshot that is not kept here
(`dotabuff/d2vpkr` mirror of `dota/scripts/npc/npc_heroes.txt`, fetched 2026-08-01).
126 hero blocks parsed, 125 enabled with a movement speed.

**These are facts plus arithmetic, not opinions.** Anything below can be recomputed
from the snapshot.

## Base movement speed

```
min 275   p25 290   median 300   p75 310   max 330   mean 299.6
```

The model's `expected_move_speed = 365` is documented as "base hero MS (~315) + boots
(~50)". Both terms are wrong:

- real base mean is **299.6**, not 315
- Boots of Speed give **45** in 7.41e (`items_parsed.json`), not 50

A like-for-like replacement is **345**, i.e. 5.5% below the current value.

That is not the whole story. The constant answers "how much flat MS does 1% buy", so
the right reference is the move speed of a hero *when the percent-MS item is equipped*,
which is later than boots-only. A hero with Boots + Yasha + Drums sits nearer 400. So
the correct value depends on when the item is bought — which is exactly what
[03_data_sources.md](../03_data_sources.md) can supply (datdota per-item purchase time).

**Do not just swap 365 → 345.** Decide first whether the constant means "base + boots"
or "typical MS at the timing of the item being priced". Today the comment claims the
first and the axiom is used as if it were the second.

Affects 21 items, up to 32 pp of efficiency.

## Melee / ranged split

Classified by `AttackRange` ≤ 350 = melee:

```
melee 63   ranged 62   melee share 0.504
```

The model applies `multiplier: 0.5` to melee-only stats in 24 `switchable_stats`
entries across 10 items, described as "averaged for hero type distribution".

**This assumption is correct** — 0.504 versus the assumed 0.500.

Two caveats before treating it as settled:

1. Hero *population* is not hero *pick rate*, and not "which heroes buy this item". A
   melee-only stat on an item that only melee carries buy should be weighted ~1.0, not
   0.5. `npc_popular_items.txt` (also mirrored, first-party) gives Valve's own per-hero
   item relevance list and would let this be weighted per item instead of globally.
2. It should be one named setting, not 24 copies. Right now a correct global assumption
   is indistinguishable from 24 independent per-item guesses.

## Fields available for further work

Per hero, from the same file:

| Key | Meaning |
|---|---|
| `AttributeBaseStrength` / `Agility` / `Intelligence` | level-1 attributes |
| `AttributeStrengthGain` / `AgilityGain` / `IntelligenceGain` | per-level growth |
| `AttributePrimary` | primary attribute |
| `MovementSpeed` | base MS |
| `ArmorPhysical` | base armor (before agility) |
| `AttackDamageMin` / `AttackDamageMax` | base damage before attributes |
| `AttackRate` | base attack time |
| `AttackRange` | attack range |
| `StatusHealthRegen` / `StatusManaRegen` | base regen |

Combined with a level-at-minute curve and per-item purchase timings, this yields an
analytic distribution of hero stats at the moment an item is bought — which is what
`expected_hp_regen`, `expected_mana_regen`, `expected_attack_damage`,
`expected_mana_pool` and `expected_move_speed` all claim to represent and currently
assert without evidence.

## Reproducing

Current patch, from the repository root:

```python
import json, statistics
heroes = json.load(open('data/heroes_7.42a.json', encoding='utf-8')).values()
speeds = [h['move_speed'] for h in heroes]
print(min(speeds), statistics.quantiles(speeds, n=4), max(speeds), statistics.mean(speeds))
print(sum(h['attack_type'] == 'melee' for h in heroes), len(heroes))
```

The 7.41e snapshot in `raw/` holds all heroes in one file. Since 7.42 `npc_heroes.txt` is only a list
of includes, so the old regex over that file finds no heroes.
