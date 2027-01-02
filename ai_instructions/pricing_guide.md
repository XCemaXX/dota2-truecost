# Pricing guide

How to choose a price and a record, and what no check catches. How to write the fields: `rules/README.md`.

## Principles

1. **Efficiency far from 100% is a result, not a defect.** Never tune a value to move an item closer to 100%.
2. **Never price an ability as `item cost - stats`.** The item then always shows 100% and hides every buff and nerf.
3. **The same mechanic costs the same on every item.** Find the closest item first and write the same record.
   `uv run python -m tools.mechanics CONCEPT` from `src/` shows how every item writes it.
4. **A number is a fact, a measurement or a judgement.** Say which one: `kind` of the assumption.
5. **An ability without a price is fine if the rule says so:** `unpriced` with a reason.
6. **Every hero has the same weight.** No lists of heroes that an item suits: they are opinions. One exception is a fact of Valve: an
   enchantment of a neutral item counts only the heroes that can get it.
7. **Body and whiskers of a candle never mix.** The body is different heroes, p10 to p90. The whiskers are our guesses and the attack type of
   the target, one guess at a time, joined as the root of the sum of squares. Do not compare items by the middle alone.

A big shift or an odd efficiency is a reason to check units, sign and double counting. It is not a reason to edit the value.

## Where a number lives

| Number | Place |
|---|---|
| Of Valve | `data/items_<patch>.txt`. A rule names the key, never the value |
| A guess for two or more items | `assumptions/assumptions.yaml` |
| A guess for one item | `assumptions` in its rule. It never moves a price of another item |
| A stat of a hero: damage, health, all intellect | `assumptions/hero_numbers.yaml`, computed from `data/` at the level when the item is bought |
| What an attribute point gives | `data/attribute_conversions.yaml`, one row for each patch that changed it |
| Price of one unit of a stat | `assumptions/prices.yaml` |

The price of an effect on `self` is for the owner with the stats of the item. The price of an effect on an ally or an enemy is
for the mean hero without the item. So one percent of damage costs differently on two items, one point of damage never does.

A guess has `low`, `mid`, `high` and `range`, the reason of the edges. They make the whisker on the site. The spread over the
128 heroes makes the body and needs no guess.

## Price of a new concept

Take the first that fits:

1. The same thing exists under another name: use that concept. A slow of an enemy is `move_speed`, a lost stat is `cost`.
2. A basic item sells only this: `shop`. Take the clean item with the price nearest to 1000 gold, for every stat. No exceptions.
3. It follows from other prices: `link`. One percent of a stat = price of the stat x expected value / 100. An attribute = the
   sum of what one point gives.
4. An item sells it together with priced stats: `rest`. Avoid it: an edit of any other stat of that item moves this price, and the
   item always shows 100%. No price uses it now.
5. Nothing fits: `unpriced` in the rule, or `judgement` with low, mid and high.

An anchor of `shop` or `rest` always shows 100%. Its own buffs and nerfs are visible only in `--report patch`, column C.

## Record of an ability

| Mechanic | Record |
|---|---|
| Buff for a time after a cast | `{cast: COOLDOWN, lasts: DURATION}`, `times: [HABIT]` |
| Damage or heal of a cast | `spell_damage` or `heal`, all points of one cast, `{cast: COOLDOWN}`. The price is for a point every second |
| Damage that never stops in a fight | `spell_damage`, points per second, `always`. The price already counts the time out of a fight |
| Jump, invisibility | `once`: the cooldown is inside the price of the anchor |
| Disable | `unit: s`, `{cast: COOLDOWN}`, `times: [HABIT]`. No `lasts`: the amount is the duration |
| Disable on a hit | `use: bash`: the share of the time from attacks per second, the chance and its own cooldown, x `attack_uptime` |
| State of an enemy that hits hold: slow, less healing, a debuff | `always` or its own cooldown, `times: [attack_uptime]`. Not on damage and not on armor reduction: they work only on hits, as attack damage does |
| Proc on attack | `attack_damage`, `{attack: CHANCE}`. It hits a group: `to: enemies`, `aura_avg_targets` |
| Attack that also hits enemies near the target | `attack_damage`, `KEY * (aura_avg_targets - 1)`, `to: self`: the damage is of the owner, the main target is already counted |
| Crit | `attack_damage`, `pct`, `crit_multiplier - 100`, `{attack: crit_chance}` |
| Aura | `always`, `to: allies` or `enemies`, `aura_avg_targets` |
| Toggle, two modes | `{toggle: SHARE}` and `{toggle: 1 - SHARE}` |
| Uses that kills charge | `{cast: COOLDOWN}`, `times: [charge_availability]`. Two uses of one charge: `heal_use_share` and `1 - heal_use_share` |
| Charges of enemy spells, Magic Stick | `use: energy_charge`: a full store by `full_charge_time` |
| Charges that come with time | `{cast: CHARGE_TIME}`, points of one charge |
| Effect that fades in steps | the mean of the first and the last step: `(full + full / steps) / 2` |
| Damage from an attribute | `KEY * expected_intellect`: all the attribute of the hero |

HABIT is how much of its cooldowns players use an item. Exactly one stands on every cast of a player, none on what starts by itself or on
charges. `cast_often`: speed, jumps, mana. `cast_in_fight`: buffs, heals and area effects for a team fight. `cast_on_target`: one target,
or a save. Choose by what the item does, not by its own number. The last two are shares of the team fights: a farming hero has no use
for them. Black King Bar has its own `cast_when_ready`.

A disable costs what the enemy does not do: `full_disable` = its damage + its movement + its own disables, at the price of the same
thing for us. `silence`, `root` and `disarm` are parts of it, `cyclone` is a silence and a disarm. The weight of `spell_immunity` is a
judgement.

## What no check catches

| Trap | Example |
|---|---|
| A cost with a harmless name | a health drain is a positive number; the check knows only words such as `drain`, `cost`, `loss` |
| Type of the target read as the type of the owner | `cold_slow_melee` of Eye of Skadi is for melee **targets** |
| One key, another meaning | `heal_amount`: heal of the team on Mekansm, an inner parameter on Tranquil Boots |
| A passive tied to a cooldown | `spell_amp_debuff` of Bloodthorn comes with attacks, not with Soul Rend |
| A dead key | `purge_root_duration` of Diffusal Blade: the root left the game, the key stayed |
| An assumption with the right value and the wrong meaning | 0.5 is a channel discount, a toggle share and a share of uses |
| Unknown unit | `--check` lists such keys. Read the description, the wiki or the patch notes |

Source of the meaning: tooltips of the game first, then `liquipedia_parsed/items_liquipedia.json`. The wiki can lag behind.

## After a change

```bash
uv run python analyse_patch.py --check     # rules against data
uv run python analyse_patch.py             # build
git diff snapshots/                        # every item and effect that moved, in both patches
uv run python -m pytest tests/ -q
```

Explain each item that moved. An assumption or a price moves many items. An edit of the model needs a record in
`rules/patch.yaml`, or the test of the patch report fails.
