# Valve prices stats non-linearly; the model assumes it doesn't

**Status:** measured from `data/items_7.41e.txt`, no external data needed.
**Known:** the author accepted this as a deliberate simplification from the start.
This document records how large the effect actually is, so the decision is made against
a number rather than an impression.

## The fact

Items that contain one stat and nothing else, same stat, different sizes:

| Item | Cost | Stat | Gold per point |
|---|---|---|---|
| Gauntlets of Strength | 140 | 3 STR | 46.7 |
| Belt of Strength | 450 | 6 STR | 75.0 |
| Ogre Axe | 1000 | 10 STR | 100.0 |
| Reaver | 2800 | 25 STR | 112.0 |

Same shape everywhere:

| Family | g/pt range | Spread |
|---|---|---|
| STR / AGI / INT | 46.7 → 112.0 | 2.40× |
| all stats | 55.0 → 186.7 | 3.39× |
| armor | 87.5 → 140.0 | 1.60× |
| damage | 50.0 → 67.5 | 1.35× |
| attack speed | 22.5 → 28.6 | 1.27× |

## The law

`cost = k·n + b` fits Valve's own single-stat items almost exactly:

| Family | k (marginal g/pt) | b | R² |
|---|---|---|---|
| STR / AGI / INT | 121.8 | −242 | 0.9994 |
| all stats | 201.2 | −235 | 0.9954 |
| armor | 152.6 | −121 | 0.9997 |
| damage | 76.6 | −202 | 0.9920 |
| attack speed | 29.2 | −82 | 0.9991 |

`b` is negative and roughly constant per family. Reading: the stats are worth `k·n`
on an unlimited-inventory basis, and Valve refunds `|b|` because the item eats one of
six slots. A bigger item spreads that fixed refund over more points, so its price per
point climbs toward `k`.

This matches the game reason: you cannot hold eight Gauntlets, and over a game you sell
cheap items to free slots for expensive ones. **Slot compression is a real good, and
Valve charges for it.**

The model uses `cost = gpp · n` — a line through the origin, with `gpp` taken from one
hand-picked anchor item per stat. That form cannot represent a non-zero intercept, so
the error is systematic, not noise.

## The size of the effect

Take the 30 items that consist *only* of stats the model prices. By construction these
must come out near 100%.

```
                   median   mean     σ      range
linear (current)    100.0   120.5   51.1    68 .. 248
affine  (k·n + b)   100.1   102.6   10.8    84 .. 130
```

σ falls from 51 pp to 11 pp. Roughly 79% of the spread on these items is the anchor
artifact.

| Item | current | with affine |
|---|---|---|
| Gauntlets of Strength | 214.3% | 88.1% |
| Circlet | 230.1% | 108.0% |
| Wraith Band | 248.3% | 120.6% |
| Broadsword | 75.0% | 94.7% |
| Claymore | 74.1% | 98.5% |
| Mithril Hammer | 75.0% | 102.3% |
| Reaver / Eaglesong / Mystic Staff | 89.3% | 100.1% |

Wraith Band's 248% is not a property of Wraith Band. It is built from Slippers
(46.7 g/pt) and Circlet (77.5 g/pt), and the model prices those components at 100 and
178. Same for Bracer and Null Talisman — the entire top of the efficiency ranking is
tier-1 components valued at tier-3 rates.

The error does not stay on basic items. Every composite is assembled from these, so it
propagates up every build tree.

Whole-shop distribution today: median 110.6%, mean 117.0%, 72 of 173 items above 120%.
A closed system comparing Valve prices to Valve prices should centre on 100%. It does not.

## Options

**(a) Keep the simplification, stop publishing the artifact as a finding.**
Add a column or a note showing how much of an item's deviation is explained by chunk
size versus by the anchor. Costs nothing, changes no number, stops readers from
concluding that Gauntlets is the most efficient item in Dota.

**(b) Change the functional form to `value(stat, n) = k·n + b`.**
Fit `k` and `b` per stat family by least squares over Valve's own single-stat items.
No external data, no new assumptions — strictly fewer, since the anchor choice
disappears. Every published number moves, so it needs its own patch-diff review.

**(c) Report against a slot budget.**
If the premium is genuinely for slot compression, gold efficiency alone is the wrong
metric: Reaver at 2800 beats eight Gauntlets at 1120 because eight slots do not exist.
The honest quantity is value per *(gold, slot)* pair. This is a redesign, not a fix.

## Reproducing

```python
# per-family affine fit
import numpy as np
pts = [(3,140),(6,450),(10,1000),(25,2800)]          # STR items, 7.41e
x = np.array([p for p,_ in pts], float)
y = np.array([c for _,c in pts], float)
k, b = np.linalg.lstsq(np.vstack([x, np.ones(len(x))]).T, y, rcond=None)[0]
```

Item costs and stats come from `output/items_parsed.json` (a flat list of dicts).
