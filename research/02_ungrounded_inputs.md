# Every hand-set number in the model

**Status:** measured. Sensitivity columns come from patching one value, re-running
`analyse_patch.py --from 1 --to 3`, and diffing `efficiency_pct` against baseline.
26 runs. Baseline: 173 items, 493,303 total effective gold, patch 7.41e.

## Headline

**52% of items (90/173) and 21.7% of all gold (107,085/493,303) depend on a number
someone chose by hand.**

The config does not look that way. There are zero axioms with `method: manual` — the
mechanism exists, is documented at `axiom_rules.yaml:81`, and is never used. The fiat
moved into `formula:` literals, `custom_stats` coefficients, and 24 copies of
`multiplier: 0.5`. An audit by method name finds nothing.

**The single most useful change here is labelling, not tuning.** Every unjustified
coefficient should be a named entry in `settings:` so the sweep covers it and the reader
sees the real assumption count — roughly 40, not 13.

## Ranked by influence

Score = gold controlled × items affected, in thousands.

| # | Input | Where | Gold | Items | Score | Max swing @ ±25% |
|---|---|---|---|---|---|---|
| 1 | `cooldown_efficiency = 0.75` | `axiom_rules.yaml:16`, applied `03_calculate_costs.py:539` | 21,830 | 39 | 851 | 18.4 pp |
| 2 | `aura_avg_targets = 1.5` | `:20` — 15 axioms + 5 override formulas | 19,369 | 14 | 271 | **56.2 pp** |
| 3 | `expected_move_speed = 365` | `:46` | 10,074 | 21 | 212 | 32.1 pp |
| 4 | `base_disable_gold = 2000` + 5 CC type coefficients | `:67`, `:336–390` | 16,250 | 15 | 157 | 11.8 pp |
| 5 | `switchable_stats ×0.5` melee/ranged | 24 entries, 10 items | 14,150 | 10 | 142 | not swept |
| 6 | `ability_not_evaluated` + cleave/proc ignores | 14 + 3 items | unpriced | 17 | — | — |
| 7 | `expected_hp_regen = 10` | `:30` | 5,715 | 12 | 69 | 17.5 pp |
| 8 | `expected_attack_damage = 200` | `:38` | 10,650 | 4 | 43 | 30.7 pp |
| 9 | `custom_stats` magic coefficients | 22 formulas | ~15,000 | 22 | ~330 | not swept |
| 10 | `expected_physical_damage = 150` | `:50` | 2,906 | 3 | 9 | 11.6 pp |
| 11 | `armor_damage_factor = 0.06` | `:24` | 1,817 | 2 | 4 | 11.6 pp |
| 12 | `bonus_gold = 1500 / 90` | `:487` | 2,667 | 1 | 3 | not swept |
| 13 | `ability_value: item_cost:` self-references | `:1860`, `:1921` | 2,400 | 2 | 5 | — |
| 14 | `expected_enemy_hp = 3000` | `:58` | 1,316 | 2 | 3 | 5.3 pp |
| 15 | `manual_uptime` | 9 entries | 2,180 | 6 | 13 | not swept |
| 16 | `expected_missing_hp = 900` | `:54` | 1,890 | 1 (Heart) | 2 | 9.1 pp |
| 17 | attack-range ignore block | `axiom_technical.yaml:186–190` | 0 (leaked) | 4 | — | — |
| 18 | `permanent_dmg_uptime = 0.20` | `:62` | 900 | 1 (Radiance) | 1 | 4.8 pp |
| 19 | `expected_mana_regen = 4` | `:34` | 1,050 | 4 | 4 | 2.4 pp |
| 20 | `expected_mana_pool = 780` | `:42` | 699 | 2 | 1 | 3.7 pp |
| 21 | `max_resolution_iterations = 10` | `:10` | 0 | 0 | 0 | 0 — not a model input, move it out of `settings:` |

## Notes on the top entries

**`cooldown_efficiency = 0.75`** — not one assumption, 39. Applied uniformly to every
`uptime_stats` entry as `uptime = (duration/cooldown) × 0.75`. Arcane Boots' mana
replenish is spammed on cooldown (true efficiency ≈ 1.0); Aeon Disk is a reactive panic
button (≪ 0.75). Both get the same multiplier. Splitting proactive from reactive is a
bigger win than retuning the scalar.

**`aura_avg_targets = 1.5`** — the largest per-item lever in the model. ±25% moves
Vladmir's Offering by ±56 pp. It is also ambiguous: the axioms multiply personal value
by 1.5, i.e. self plus half an ally, which is a materially different claim from "1.5
heroes are in range" and is never stated. Vladmir is 94% fiat-derived and reports 239% —
the least trustworthy number the site publishes.

**`base_disable_gold = 2000`** — three stacked layers of fiat with no anchor anywhere:
a scalar (why 2000?), a functional form (`duration / sqrt(cooldown)` — why sqrt?), and
five type coefficients (hex/stun/immunity 1.0, silence 0.6, root 0.5, cyclone 0.4,
disarm/reflect 0.2) worth 5,770 gold across 10 items. The coefficients are reasonable
opinions, but they are opinions hiding inside `method: formula`.

**`switchable_stats ×0.5`** — a global assumption about the melee/ranged hero population,
smuggled in 24 times as per-item overrides. Worth more gold than every setting except
the top two. **This one is now confirmed correct** — see
[findings/hero_constants.md](findings/hero_constants.md): the real split is 63/62,
melee share 0.504. It should still be one named setting rather than 24 copies.

**`expected_move_speed = 365`** — comment says "base ~315 + boots ~50". Both numbers are
wrong; see the same findings file. Real base mean is 299.6, Boots of Speed give 45.

## Three concrete defects

1. **`armor_damage_factor = 0.06` is described incorrectly.** The comment says "each
   armor reduces phys dmg by ~6%". Dota's formula is `0.06·A / (1 + 0.06·A)` — at 7 armor
   the real reduction is 29.6%, not 42%. The linear inversion in
   `block_damage_melee` / `block_damage_ranged` inherits the error. Low gold (2 items),
   but it is a checkable fact the code gets wrong.

2. **`ability_value: item_cost:<self>` is a tautology.** Shadow Amulet
   (`axiom_rules.yaml:1921`) and Ghost Scepter (`:1860`) reference their own shop price,
   pinning them at exactly 100% forever — they can never register a buff or a nerf.
   This is the same defect already identified and fixed for `spell_amp` (see the note at
   `:599`). It is still live for these two.

3. **`expected_physical_damage = 150` contradicts itself.** Lowering it raises Crimson
   Guard (+11.6 pp) and Vanguard (+10.2) while lowering Blade Mail (−11.3). It enters as
   a divisor in block valuation and a multiplier in reflection valuation. No value is
   right for both, so at least one formula is misspecified. It is also inconsistent with
   `expected_attack_damage = 200` — two constants for the same physical quantity.

## Published outputs that are artifacts, not findings

14 items carry `ability_not_evaluated: true` — their active is worth nothing in the
model. They appear in the ranking next to fully computed items:

```
Travel Boots      40%   (global teleport unpriced)
Gem of True Sight −100% (negative effective cost)
Aeon Disk         66%
Refresher Orb     74%   (the item's entire point is unpriced)
Wind Waker        74%
Overwhelming Blink 84%
Helm of the Dominator 86%
```

Also unpriced: Battle Fury's 65% cleave, Specialist's Array and Hydra's Breath proc
damage. Battle Fury still reads 109%, meaning its base stats alone already overprice it.

These are known gaps, which is fine. The problem is presentation: a reader cannot tell
them apart from computed numbers. The flag already exists in the data — separating them
in the output costs no new assumptions.

## Dead weight found while tracing

Defined, referencing settings, used by zero items:
`aura_movement_speed_pct:801`, `aura_negative_attack_speed:522`,
`heal_amplification:769`, `lifesteal_amplification:777`.

The last two are the only axioms whose comments literally say "ASSUMPTION". The honest
labels ended up on the dead code.

## Attack range — worst justification in the repo

`axiom_technical.yaml:186–190` ignores five attack-range keys with the reason:

> "Attack range bonus — free stat on Dragon Lance/Hurricane Pike (stats > item cost)"

That is an admission the model overprices those items, with the stat dropped so the
number looks less wrong. Hurricane Pike still reads 166%. Four items carry the stat;
+130 attack range is the reason Dragon Lance is bought at all.
