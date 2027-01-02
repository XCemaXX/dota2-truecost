# When items are actually bought

## Patch 7.42 (current)

**Source:** OpenDota `/explorer`, professional matches, fetched 2026-12-30: 851 matches, 470,754 purchase events.
**Derived data:** `data/purchase_levels_7.42.json`, written by `research/queries/purchase_levels.py` from
`research/raw/opendota_item_timings_7.42_2026-12-30.json`.

- **Do not use `avg_level` and `xp_table` of that snapshot.** OpenDota still served the 7.41 XP table, which makes
  164 of 194 levels 1-2 too high. Levels below use `data/xp_per_level.yaml` from the 7.42 patch notes.
- Match duration: mean 41.3 min, median 40.1 (7.41: 36.1 and 33.6). Many items are bought later.
- The sample is 8 times smaller than for 7.41. All 177 priced items are present, but 29 have fewer than 100
  purchases; Dagon 1-5, Ethereal Blade, Arcane Blink and Crimson Guard have fewer than 10.

```
item                     n  minute  lvl   (7.41: minute, lvl)
magic_wand            6959     7.9    5        6.4    5
power_treads          2890     8.7    6        7.9    6
desolator              468    17.9   12       19.1   13
kaya                   585    18.4   12       17.6   12
manta                  607    22.0   14       21.1   14
blink                 4418    23.7   14       22.2   13
sange                  535    25.2   16       25.8   17
black_king_bar        3518    27.6   17       28.2   18
force_staff            867    29.3   15       26.4   15
vladmir                463    31.9   16       21.2   12
heart                  679    33.1   21       31.7   21
lesser_crit            578    34.0   21       27.9   19
butterfly              130    36.4   23       30.4   20
greater_crit           445    37.3   23       32.2   21
satanic                162    40.0   25       37.0   23
rapier                  79    56.5   28       54.5   28
```

## Patch 7.41

Everything below was measured on 7.41.

**Source:** OpenDota `/explorer`, patch 7.41, professional matches.
**Reproduce:** `python research/queries/opendota_item_timings.py 7.41`
**Snapshot:** `research/raw/opendota_item_timings_7.41_2026-08-01.json` (192 items,
3,178,919 purchase events, 6,907 matches).

Match duration 7.41: **mean 36.1 min, median 33.6 min**. Average final level 20.5.

## Why this matters

Every `expected_*` constant in `axiom_rules.yaml` is justified by a phrase like
"STR hero at Sange timing" or "carry hero at crit item timing (~level 15-20)". Those
timings were asserted. They are now measured, per item.

```
item                        n  minute  lvl   avg XP
magic_wand              52197     6.4    5     1876
power_treads            23245     7.9    6     2665
radiance                 2856    16.1   11     7374
desolator                2816    19.1   13    10300
manta                    5876    21.1   14    12356
blink                   28402    22.2   13    10739
glimmer_cape             6633    24.6   12     8939
force_staff              9686    26.4   15    12784
travel_boots             4100    28.1   18    19120
black_king_bar          17346    28.2   18    17946
butterfly                2936    30.4   20    23294
heart                    1180    31.7   21    24101
assault                  2201    33.2   21    24571
octarine_core            2877    35.2   21    25835
satanic                  2019    37.0   23    31276
abyssal_blade            1035    39.8   24    34021
sheepstick               2214    41.0   22    27224
rapier                    489    54.5   28    49934
```

## Direct consequences for specific constants

**`expected_attack_damage = 200`** is documented as "carry hero total damage at crit item
timing (~level 15-20)". Crystalys is bought at 33 min / level ~19, Daedalus later. But
the same constant also prices Vladmir's Offering — a support aura item. One number cannot
describe both a level-19 carry and the support who bought Vladmir. **Split it, or scope
it per item using this table.**

**`expected_hp_regen = 10`** — "STR hero base at Sange timing". Sange's real timing is now
lookup-able instead of assumed.

**`expected_move_speed = 365`** — the deeper problem is not the number but its definition.
The comment says "base + boots", implying a boots-timing hero. The axiom uses it to
convert 1% MS into flat MS for items like Yasha and Manta, bought at 20+ min when the
hero also has boots, a Yasha and possibly Drums. Purchase timing tells you which
population to average over. See [hero_constants.md](hero_constants.md).

**`cooldown_efficiency = 0.75`** — this table does not settle it, but the same source
does: `player_matches.item_uses` gives real cast counts, and match duration ÷ item
cooldown gives the theoretical maximum. The ratio is a measurement per item, replacing
one number that currently stands in for 39 different usage patterns.

## Caveats that must travel with these numbers

1. **Professional matches only.** OpenDota's `/explorer` contains zero public matches —
   verified by direct query, every year 2021–2026. Pro item timings are earlier and
   sharper than pub timings. If the site's audience plays pubs, this is the wrong
   reference class and must be labelled.
2. **Patch granularity is major version.** `match_patch` knows `7.41`, not `7.41e`.
3. **Purchase time, not completion time.** `purchase_log` records component purchases too;
   an entry for `black_king_bar` is the moment the full item was assembled, but low-tier
   entries include buys that were later consumed into upgrades.
4. **Small n at the tail.** Divine Rapier n=489, Abyssal Blade n=1035. Fine for a mean
   minute, too thin for anything conditional.
5. **Ingest lag.** Recent months are underrepresented in OpenDota's pro data.

## Method notes

`/explorer` runs read-only SQL with a hard 15,000 ms statement timeout and a pool of 2
connections, so the scan is chunked by `match_id`; chunks halve on timeout. Patch
boundaries come from the `match_patch` table rather than being hardcoded:

```sql
select min(match_id) lo, max(match_id) hi from match_patch where patch = '7.41'
-- → 8744109859 .. 8923383691
```

Level is derived by indexing each player's per-minute `xp_t` array at the purchase
minute, then mapping through `/constants/xp_level`. **That table starts at 0**
(`[0, 240, 640, 1160, ...]`), so its index is level − 1 — an off-by-one here inflates
every level by 1.

No API key. The free tier is 3000 calls/day, 60/min, per IP; this whole run costs ~10.
A key removes the limits but bills from the first call, so it would be a waste here.
