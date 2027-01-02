# Prior art

**Provenance warning.** Most of this section comes from a research agent and is marked
accordingly. Claims I re-derived from this repo's own data or re-ran myself are marked
**[mine]**. Everything else is second-hand and should be spot-checked before being
relied on. The agent itself flagged that a sibling agent emitted numbers it could not
reproduce — treat unverified rows as leads, not facts.

## The method is not new, and neither are the objections

| Work | Year | Anchor / method | Status |
|---|---|---|---|
| LoL wiki *Gold efficiency* | 2012 | per-stat gold values, systematic | live, mature |
| DotaFire guide | 2013 | documents the anchor ladder explicitly | dead |
| Dunebug6, r/DotA2 | 2014 | full item table, **uptime splits and aura columns** | sheet deleted, Wayback only |
| Dotabuff forum, win-rate ratio | 2014, 2017 | `1000/(loserate × cost)` | published, demolished in thread |
| f4hy spreadsheet | ≤6.85 | anchors at **75** g/stat (Belt tier) | stale |
| Dota 2 wiki *Gold efficiency* | 2023 | anchors at **46.67** (Gauntlets tier) | live, contains errors |
| dotacoach.gg *itempedia* | live 7.41e | 266 items, 31 dimensions, no aggregation | live competitor |
| **this project** | — | anchors at **100** (Ogre Axe tier) | — |

The Dota wiki page was created 2023-11-28 with the edit comment *"Created page using
[the LoL gold efficiency page] as a template"* — an eleven-year-late import, and its
author said so.

**Dunebug6 (2014) already had the two features that looked distinguishing about this
project**: uptime splits (Tranquil Boots 317.6% out of combat / 80.6% in combat) and
aura pricing. Two of its design choices are better than this repo's and worth stealing:

- **Auras priced in separate per-ally columns, kept out of the headline percentage.**
  Honest about what the number does and does not include. Compare `aura_avg_targets = 1.5`
  here, which folds an unmeasurable guess straight into the main figure.
- Its comment thread contains the slot argument in its cleanest form, and the author
  conceding *"You can't assign a value to an itemslot"* — the same wall documented in
  [01_pricing_nonlinearity.md](01_pricing_nonlinearity.md).

## Three anchors exist in the wild, and this project picked the most expensive

46.67 (wiki, Gauntlets tier) / 75 (f4hy, Belt tier) / **100 (here, Ogre Axe tier)**.

A 2015 DotaFire guide wrote the ladder down — *"Iron Branch 16.66 per stat, Gauntlets 50,
Belt of Strength 75, Ogre Club 100"* — meaning the community documented a decade ago that
the Ogre Axe tier is the **worst-value** tier, and that is the tier this project adopted
as its 100% baseline.

Three independent implementations, three anchors, no argument that settles it, and none
of them noticed the schedule is convex. That is the finding in
[01_pricing_nonlinearity.md](01_pricing_nonlinearity.md) restated by three parties who
each picked differently.

## Win-rate validation was tried twice and correctly destroyed

Two Dotabuff forum attempts (2014-06-22, 2017-01-27) produced full rankings from win rate
and were dismantled in the comments. The two sharpest objections:

> *"Some items are very good but have low win rates because they complete other items and
> if you don't actually complete the item it's usually because you were losing already."*

> *"The value of an item is a function of the game it is in and the moment of that game.
> The 'situational' value of an item far exceeds the intrinsic balance between items."*

The 2014 author also conceded the structural flaw: *"it does assume infinite item slots."*

**[mine]** This repo's own measurement reproduces the confound exactly:
`corr(purchase_time, winrate) = +0.691`, and after residualising, the efficiency-versus-
win-rate correlation is **−0.026** — see
[findings/validation_signal.md](findings/validation_signal.md).

Useful calibration for how to read that null: in Heroes of the Storm, pick rate versus
win rate — two *empirical* measures on the same population — correlate at r = 0.109.
A near-zero coefficient here is the expected result, not a broken join.

**Revised status of the null result:** not "nobody tried", but "nobody published a
coefficient with an n". Across Dota, LoL, Hearthstone, MTG, CS:GO and PoE, no published
analysis reports r / R² / n for computed-value-versus-win-rate.

## Academic precedent

**Castronova (2003), CESifo WP 957** — hedonic regression of EverQuest avatar auction
prices on attribute vectors, n=611, log-log R² = 0.645, clustered standard errors. The
operation this project performs has a name and a 23-year-old precedent on game assets.

**Bursztein (2014), Hearthstone card appraisal, DEF CON 22** — solves
`mana_cost = Σ(quantity × coefficient) + intrinsic_value` by OLS over n=134 and publishes
the full coefficient table. Validation: the largest residual flagged Soulfire as
undervalued; **Blizzard nerfed it two months later.** That is what a working validation
loop looks like — a residual that predicts a designer's future change.

His identification rule is the binding constraint here:

> *"If an attribute is used by only one card, the algorithm can find how much mana it
> costs… however, this attribute can't be used to find undervalued cards."*

**[mine]** This bites immediately. Dota has ~168 items and roughly as many unique
actives; one-hot the abilities and the design matrix goes singular. In my leave-one-out
run over 52 ability-free items, **Voodoo Mask predicts 0** — it is the only item carrying
`spell_lifesteal`, so holding it out removes the column's only observation. Any usable
regression must restrict to ability-free items, and even then the singleton stats are
unidentifiable.

A replication of Bursztein's work suggests one test worth running: *"the quantization in
the residuals-vs-fitted plot suggests the mechanics have clear, distinguishable values;
this is Blizzard's own statisticians at work."* **If Valve's residuals quantize, that is
a genuinely new finding about Dota's shop.** Cheap to check against the 52-item fit.

## How good is this class of model, numerically

**[mine]** Leave-one-out ridge over the 52 ability-free items in 7.41e:

```
LOO MAE  = 356 gold
LOO MAPE = 42.9%
```

Worst held-out predictions, in order: Wraith Band 164%, Bracer 133%, Circlet 132%,
Gauntlets 120%, Slippers 118%, Wizard Hat 114%, Mantle 108%.

**Every one is a cheap item.** A linear stat-pricing model trained on the item pool
cannot predict a small item's price to better than a factor of two, because small items
sit on a different part of the convex schedule. This is the
[01](01_pricing_nonlinearity.md) finding arriving from a third direction, and it is the
number to quote when someone asks how accurate the approach is: **~43% mean error on
held-out prices, concentrated entirely on the items the metric ranks highest.**

## Correction to a common claim

Do not write "armor has diminishing returns" in any limitations section. Armor is
**linear in effective HP** — +1 armor is +6% EHP whether you have 0 or 50 — and only the
*displayed reduction percentage* diminishes. See
[04_game_files.md](04_game_files.md).

The real failure mode is **complementarity**: `dEHP/darmor = 0.06 × HP`, so armor and HP
multiply. Pricing them independently at fixed gold rates cannot be simultaneously correct
for a 600-HP support and a 4000-HP Heart carry.

## What is actually unclaimed

1. **Automated, versioned, patch-current regeneration.** Everything else in this space
   rots: the wiki carries stale values, Dunebug6's sheet was deleted, f4hy stopped at
   6.85, DotaFire died in 2013. dotacoach.gg is live and patch-current but never
   aggregates across dimensions. This is the defensible claim.
2. **Publishing coefficients with standard errors, R², and a held-out error.** The list of
   people who publish real numbers in this space is Castronova, Bursztein, and one
   replication. Reporting the anchor-sensitivity band and a LOO MAPE would make this repo
   better evidence than any practitioner artifact found.

## Unverified — check before citing

- Specific wrong values on the Dota wiki page (Cloak, Blood Grenade, Wind Lace). **[mine]**
  confirms our own data says Wind Lace is 225g / 15 MS = 15.0 g/pt, so any source printing
  250g / 20 MS is stale — but I did not fetch the wiki page itself.
- Live Dotabuff item win rates quoted in the agent's report.
- Liquipedia's per-attribute `Cost/Value Point` tables, reported to divide full item cost
  by selected traits with no residual subtraction. Liquipedia rate-limited every attempt.
- The claim that this repo ranks highly on search for the target query. The agent flagged
  this itself as unconfirmed.
