# First external check of the model

**Source:** `research/raw/datdota_items_averages_7.41_2026-08-01.json` joined against
`output/effective_costs.json` (7.41e). 154 items with ≥300 pro purchases.

## Result

```
raw    corr(efficiency, winrate)                   = -0.295
       corr(purchase_time, winrate)                = +0.691   <- the confound
resid  corr(efficiency, winrate | purchase_time)   = -0.030
resid  corr(efficiency, winrate | time, log cost)  = -0.026
```

The raw correlation is negative and meaningless. Win rate is driven overwhelmingly by
*when* an item is bought (+0.691): a 5000-gold luxury item is purchased in games you are
already winning. Any comparison that skips this step will "discover" that expensive
items win more, which is a fact about purchase conditions, not about pricing.

After removing purchase time and item cost, **the correlation is −0.03 — nothing.**

## What this does and does not mean

**It does not mean the model is wrong.** Gold efficiency does not claim to predict win
rate, and pro win rate is a bad ground truth: 154 items, one narrow skill bracket, heavy
draft selection, and meta effects that have nothing to do with whether a stat is priced
correctly. A perfectly calibrated pricing model could still score zero here.

**It does mean nothing currently connects the published number to anything outside the
model.** Until some external quantity moves with efficiency, "efficiency = 214%" is an
assertion about the config, not about Dota.

## The useful part: a disagreement worklist

Ranking items by how far the model and the game disagree after de-confounding produces
a prioritised list — and it is dominated by known gaps, which is a good sign that the
method works.

**Model says weak, pro play says strong:**

| Item | Model | Win rate | Bought at | Why |
|---|---|---|---|---|
| Boots of Travel | 40.0% | 0.624 | 34.9 min | `ability_not_evaluated` — global teleport unpriced |
| Ultimate Orb | 53.6% | 0.624 | 32.4 min | pure stats; the chunk-size artifact (see [01](../01_pricing_nonlinearity.md)) |
| Overwhelming Blink | 84.1% | 0.754 | 48.5 min | `ability_not_evaluated` |
| Gem of True Sight | −100.0% | 0.568 | 32.7 min | negative effective cost — should be excluded, not published |
| Heart of Tarrasque | 116.0% | 0.691 | 32.5 min | model already calls it good; win rate is extreme |
| Holy Locket | 86.2% | 0.609 | 19.7 min | `custom_stats` ×0.3 coefficient, unjustified |

Four of six are items the model already flags as incomplete. That is the check
behaving correctly: it finds the holes we know about.

**Model says efficient, pro play says weak:**

| Item | Model | Win rate | Bought at |
|---|---|---|---|
| Diffusal Blade | 211.0% | 0.516 | 19.7 min |
| Fluffy Hat | 200.0% | 0.524 | 19.9 min |
| Crystalys | 170.0% | 0.515 | 33.1 min |
| Crimson Guard | 126.9% | 0.474 | 30.0 min |
| Ghost Scepter | 119.7% | 0.487 | 32.6 min |
| Divine Rapier | 110.6% | 0.442 | 59.6 min |

Ghost Scepter is on this list while being pinned to a tautological `ability_value`
referencing its own price (see [02](../02_ungrounded_inputs.md)). Crimson Guard is
heavily `aura_avg_targets`-driven. Divine Rapier is 110% fiat by gold share.

## Independent confirmation of the anchor artifact

```
corr(efficiency, log real_cost) = -0.195
```

Model efficiency falls as item price rises, across the whole shop. That is the same
monotone bias measured directly on single-stat items in
[01_pricing_nonlinearity.md](../01_pricing_nonlinearity.md), now visible in an external
dataset that knows nothing about our anchors.

## How to use this properly

1. Always residualise win rate on purchase time before comparing. Never use raw.
2. Prefer Spectral's `winrate − wo_wr` over any raw win rate when it is available — it
   is an actual counterfactual rather than a conditional mean.
3. Treat the disagreement list as a **worklist**, not a scoreboard. The question to ask
   about each row is "which assumption produced this?", not "is the model good?".
4. Re-run after every axiom change. A change that moves items *off* the disagreement
   list without being motivated by it is weak evidence; a change that was motivated by
   a mechanic and *then* moves the item is strong evidence.

## Reproducing

```python
import numpy as np
def resid(y, *xs):
    X = np.vstack([np.ones(len(y))] + [np.asarray(x, float) for x in xs]).T
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
# corr(resid(winrate, purchase_time), efficiency)
```
