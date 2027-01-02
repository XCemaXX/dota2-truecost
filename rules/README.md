# How to write a rule

A rule says what an item does. It holds no numbers: they come from the Valve file, from `assumptions/` and from shop prices.
One rule serves both patches of `data/window.yaml`. Efficiency far from 100% is a result: never tune a rule.

| File | Holds |
|---|---|
| `items/<name>.yaml` | one item, or a family with the same rule (`also`) |
| `abilities/<id>.yaml` | an ability of two or more items, `use: <id>` |
| `neutral/*.yaml` | neutral items, several in a file; one rule serves all tiers of an enchantment. Guesses only in `assumptions` of the rule |
| `patch.yaml` | edits of the model in this window, items that cannot be compared |
| `excluded.yaml` | shop items without a price, with reasons |
| `known_keys.yaml` | keys that a draft of a new item understands |

New item: `uv run python -m tools.draft_rule item_x` from `src/`, then fill in the keys without a role.
Check: `uv run python analyse_patch.py --check`. Effect of an edit: full run, then `git diff snapshots/`.

## Example

```yaml
item_example:
  checked_by: agent                    # nobody / agent / author
  text: "Two modes that do not stack." # site text, {key} becomes its value
  stats:                               # always on, for the owner
    - {benefit: armor, unit: flat, amount: bonus_armor}
    - {benefit: move_speed, unit: flat, amount: {melee: speed_melee, ranged: speed_ranged}, since: 7.42a}
  abilities:
    Rush:
      to: self                         # default for the effects below
      when: {cast: AbilityCooldown, lasts: rush_duration}
      times: [cast_in_fight]           # assumptions that multiply every effect below
      effects:
        - {benefit: attack_speed, unit: flat, amount: rush_attack_speed}
        - {cost: armor, unit: flat, amount: rush_armor_loss}
        - {benefit: silence, unit: s, amount: rush_silence, to: enemy, when: {cast: AbilityCooldown}}
      unpriced:
        - {keys: [rush_damage_pct], why: "Depends on the damage of the team."}
      skip:
        - {keys: [rush_radius], reason: area}
        - {keys: [AbilityManaCost], reason: resource}
```

## Fields

- `benefit` / `cost`: the sign for the owner. A slow of an enemy is `benefit: move_speed, to: enemy`. The amount is never
  negative: write a negative Valve key as `-key`. The names of concepts are in `assumptions/prices.yaml`.
- `unit`: `flat`, `pct`, `s` (seconds of a disable).
- `amount`: a key, a short formula, or `{melee, ranged}`. `null` in a pair: this type of hero gets nothing.
  `amount: 1` means that the ability exists. Formulas know `+ - * /`, brackets, `sqrt`, 0, 1, 2 and 100. Another number is a guess:
  give it a name in `assumptions`. A stat of the hero has a name in `assumptions/hero_numbers.yaml`, as `expected_intellect`.
  Two keys for a melee and a ranged **target**: `KEY_melee * melee_share + KEY_ranged * ranged_share`.
- `to`: `self`, `ally`, `allies`, `enemy`, `enemies`. A group needs `aura_avg_targets` in `times`.
- `times` of an effect are added to those of the ability. `to` and `when` replace them.
- `since` / `until`: only the current / only the previous patch. If all keys live in both patches, add `variant_why`.

| `when` | Factor |
|---|---|
| `{cast: COOLDOWN, lasts: DURATION}` | duration / cooldown |
| `{cast: COOLDOWN}` | 1 / cooldown |
| `{attack: CHANCE}` | chance / 100, a key or a pair |
| `{toggle: ASSUMPTION}`, `{toggle: 1 - ASSUMPTION}` | share of the time |
| `once` | 1, a one-time effect that time does not divide; `note` says why. Never for `spell_damage` and `heal` |
| `always` | 1 |

## Every non-zero key has one role

| Role | When |
|---|---|
| read by an effect | the model prices it |
| `unpriced` | it matters, the model cannot price it; the site says so |
| `skip` | it does not matter for the price |

Reasons of `skip`: `creeps`, `buildings`, `area`, `timing`, `visual` (tooltip, flag), `resource` (mana, health of a cast).
With a `note`: `cooldown`, `not_counted` (matters, but the model ignores it), `other`. `covered_by: NAME` says which assumption in
`times` of the same ability stands for the key.

## Review of a new item

The checks see units, forgotten keys and typos. They do not see the meaning. The reviewer confirms:

1. The sign of **every** effect on `self`. A health drain is a positive number in the file.
2. The receiver and the time. A passive proc is not a cast.
3. The assumption by its meaning, not by its value: 0.5 is a channel discount, a toggle share and a share of uses.
4. The reason of every `skip`, and that nothing important hides in `not_counted` or `other`.

Sources: `liquipedia_parsed/items_liquipedia.json`, `data/units_<patch>.json`. Set `checked_by: agent` only after this.
