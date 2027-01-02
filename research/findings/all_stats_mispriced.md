# `bonus_all_stats` is priced at 1× a single attribute; Valve prices it at 5/3

**Status:** confirmed defect, isolated from every other issue in this folder.
**Affects:** 21 items.

## The defect

`src/axioms/axiom_rules.yaml:122`

```yaml
bonus_all_stats:
  method: formula
  formula: "(bonus_strength + bonus_agility + bonus_intellect) / 3"
  comment: |
    +1 all stats = +1 STR + +1 AGI + +1 INT. Average of three
```

The comment states the mechanic correctly and the formula then contradicts it. All three
attributes arrive **simultaneously**; averaging them prices the bundle as if only one
were received. Resolved value: `bonus_all_stats = 100.0`, identical to
`bonus_strength = 100.0`.

## What Valve actually charges

Pure-attribute items against pure-all-stats items at the same price tier:

| Single attribute | g/pt | All stats | g/pt | ratio |
|---|---|---|---|---|
| Gauntlets of Strength (140) | 46.67 | Circlet (155) | 77.50 | 1.661 |
| Belt of Strength (450) | 75.00 | Crown (450) | 112.50 | 1.500 |
| Ogre Axe (1000) | 100.00 | Diadem (1000) | 166.67 | **1.667** |
| Reaver (2800) | 112.00 | Ultimate Orb (2800) | 186.67 | **1.667** |

Three of four land on exactly **5/3**. The config uses 1.0.

Note that 3× — the naive "you receive all three" reading — is also wrong. +1 all stats
gives three attribute bundles but only **one** point of attack damage, because damage
comes from the primary attribute alone. Valve's 5/3 is a revealed price reflecting that
off-attributes are worth less, not a derivable constant.

## Decisive check

Reaver and Ultimate Orb both cost 2800 and are both pure attributes of the top tier.
They should read the same efficiency. Today they do not:

```
Reaver         2800g   25 STR         89.3%
Ultimate Orb   2800g   15 all stats   53.6%
```

Applying 5/3: Ultimate Orb → **89.3%**. Exact match.

Diadem (1000g, 6 all stats) → **100.0%**, matching Ogre Axe (1000g, 10 STR) at 100.0%.

Two independent items landing exactly on their single-attribute twins is strong evidence
the coefficient is right, not a curve fit.

## Impact

| Item | pts | real | now | ×5/3 | eff now | eff fixed |
|---|---|---|---|---|---|---|
| Eye of Skadi | 35 | 5900 | 6283 | 8617 | 106.5% | 146.0% |
| Linken's Sphere | 16 | 4800 | 3894 | 4961 | 81.1% | 103.3% |
| Ultimate Orb | 15 | 2800 | 1500 | 2500 | 53.6% | **89.3%** |
| Spirit Vessel | 10 | 2725 | 3164 | 3830 | 116.1% | 140.6% |
| Dagon 5 | 10 | 7400 | 4112 | 4779 | 55.6% | 64.6% |
| Holy Locket | 7 | 2250 | 1940 | 2407 | 86.2% | 107.0% |
| Diadem | 6 | 1000 | 600 | 1000 | 60.0% | **100.0%** |
| Crown | 4 | 450 | 400 | 667 | 88.9% | 148.1% |
| Circlet | 2 | 155 | 200 | 333 | 129.0% | 215.1% |
| Iron Branch | 1 | 55 | 100 | 167 | 181.8% | 303.0% |

Full list: Eye of Skadi, Linken's Sphere, Ultimate Orb, Dagon 1–5, Spirit Vessel,
Holy Locket, Diadem, Phylactery, Crella's Crozier, Ghost Scepter, Consecrated Wraps,
Crown, Magic Wand, Essence Distiller, Circlet, Urn of Shadows, Iron Branch.

Three of these were already flagged elsewhere. Ultimate Orb and Holy Locket sit near the
top of the model-versus-win-rate disagreement list in
[validation_signal.md](validation_signal.md) — the external check found this defect
without knowing about it.

## Two caveats before applying

**The small items get worse, and that is expected.** Iron Branch goes to 303%, Circlet to
215%. That is the chunk-size artifact from
[01_pricing_nonlinearity.md](../01_pricing_nonlinearity.md), now applied to a corrected
base. Fixing all-stats does not cause it and does not fix it — the two are independent.
After the fix, all-stats items behave exactly like single-attribute items of the same
tier, which is correct: the remaining deviation is the one known, accepted simplification
rather than two errors compounding.

**Suggested form.** Keep the structure, correct the coefficient:

```yaml
formula: "(bonus_strength + bonus_agility + bonus_intellect) * 5 / 9"
```

Anchoring on `reference_item: item_ultimate_orb` would also work but reintroduces the
tautology problem — it would pin Ultimate Orb at 100% forever, the same defect already
fixed for `spell_amp` and still live for Shadow Amulet.

## Not a second bug: `bonus_health`

A regression over 52 ability-free items fits `bonus_health` at 2.58 g/pt against the
configured 4.0 (Vitality Booster, 1000/250). This is **not** an independent defect — it
is the same chunk-size artifact: Vitality Booster is a large single chunk, and items
carrying small amounts of HP get it far cheaper from Valve. Do not "fix" it by moving the
anchor; that just relocates the bias.

The all-stats defect is different in kind: it is wrong *relative to Valve's own pricing
at every tier simultaneously*, which is exactly what the ratio table above demonstrates.

## Reproducing

```python
# ratio at matched tiers
import json
items = {i['id']: i for i in json.load(open('output/items_parsed.json'))}
r = lambda iid, s: items[iid]['cost'] / items[iid]['stats'][s]
r('item_ultimate_orb', 'bonus_all_stats') / r('item_reaver', 'bonus_strength')  # 1.667
```
