# Valve's own data beyond items.txt

**Status:** endpoints and files fetched live 2026-08-01. Live patch 7.41e, client build 6882.

## Headline: Valve ships a unit-resolved item feed, and it is public

```
https://www.dota2.com/datafeed/itemlist?language=english
https://www.dota2.com/datafeed/itemdata?language=english&item_id=<id>
https://www.dota2.com/datafeed/herolist?language=english
https://www.dota2.com/datafeed/herodata?language=english&hero_id=<id>
https://www.dota2.com/datafeed/patchnotes?version=7.41e&language=english
```

No auth, no key, JSON, CORS-open. Verified: `itemlist` returns 544 entries.

Each `special_values` entry carries **`is_percentage`** and **`heading_loc`**:

```json
{"name":"bonus_damage",    "values_float":[35], "is_percentage":false, "heading_loc":"+$damage"},
{"name":"slow_resistance", "values_float":[30], "is_percentage":true,  "heading_loc":"+Slow Resistance"}
```

This is the answer to the problem the project currently solves by hand with 106
`stat_normalization` entries and repeated per-item archaeology: **`items.txt` does not
say whether a number is flat or a percentage, and the key name carries no information.**

Verified on the exact stats that caused trouble in this repo:

| Item | Stat | Value | `is_percentage` | `heading_loc` | Truth |
|---|---|---|---|---|---|
| Boots of Speed | `bonus_movement_speed` | 45 | false | `+$move_speed` | flat |
| Manta Style | `bonus_movement_speed` | 10 | **true** | `+$move_speed` | percent |
| Yasha | `movement_speed_percent_bonus` | 10 | true | `+$move_speed` | percent |
| Kaya | `spell_amp` | 10 | true | `+Spell Amplification` | percent |
| Voodoo Mask | `spell_lifesteal` | 15 | true | `+$spell_lifesteal` | percent |
| Sange and Yasha | `slow_resistance` | 30 | true | `+Slow Resistance` | percent |

**Identical key `bonus_movement_speed`, opposite units on Boots and Manta, correctly
distinguished.**

> **Scripted 2026-12-30:** `src/tools/fetch_units.py` → `data/units_<version>.json`. It reads
> `resource/localization/abilities_english.txt` from the mirror instead of the datafeed: a label that
> starts with `%` is `is_percentage`, and the descriptions are the same texts. On 9 snapshots of the
> datafeed (not kept) it agrees on 47 stats and types 3 more that the feed leaves unknown.

### `is_percentage` alone is not enough — use two signals

`is_percentage` mirrors only the client's *stat block* renderer. Values that never
render there get `heading_loc: ""` and default to `false` regardless of truth:

| Item | Stat | Value | `is_percentage` | From `desc_loc` | Truth |
|---|---|---|---|---|---|
| Phase Boots | `phase_movement_speed` | 20 | false | percent | **20%** |
| Mask of Madness | `berserk_bonus_movement_speed` | 6 | false | percent | **6%** |
| Mask of Madness | `berserk_slow_resist` | 15 | false | percent | **15%** |
| Shadow Blade | `windwalk_movement_speed` | 20 | false | percent | **20%** |

The second signal is the `%%` run-length in `desc_loc`: `%var%%` (closer plus escaped
literal percent) means percent, `%var%` means flat.

```python
def unit(sv, desc_loc):
    if sv["heading_loc"]:                                  # renders in the stat block
        return "PERCENT" if sv["is_percentage"] else "FLAT"
    m = re.search(rf"%{re.escape(sv['name'])}%(%+)?", desc_loc)   # ability parameter
    if m:
        return "PERCENT" if m.group(1) else "FLAT"
    return "UNKNOWN"
```

Coverage measured over all 1828 item `AbilityValues` keys: 33% resolved by label,
42% more by description, 25% unresolvable (mostly radii, projectile speeds, internal
clamps — things nobody prices anyway).

**This independently confirms three decisions already made in this repo by reading
patch notes:** `berserk_bonus_movement_speed`, `berserk_slow_resist` and
`windwalk_movement_speed` are all percentages. They now have a machine-checkable source.

One residual gap seen in the sample: Sange and Yasha's
`movement_speed_percent_bonus_melee` resolves to UNKNOWN while its non-melee twin
resolves to percent. A `_melee`/`_ranged` sibling rule closes it.

**Do not use a `_pct`/`_percent` name-suffix heuristic.** Scored against ground truth
over 1026 item stat keys: precision 100%, **recall 15.9%**. `bonus_evasion`, `spell_amp`,
`bonus_magical_armor`, `slow_resistance`, `hp_regen_amp`, `spell_lifesteal` and
`bonus_cooldown` are all percentages with no suffix.

`heading_loc` is a second free gift: it is non-empty exactly for values that render in
the item's stat block, i.e. it separates "flat stat you price with an axiom" from
"ability parameter" automatically. Its `$token` refs (`$damage`, `$armor`, `$move_speed`,
`$evasion`, `$attack_pct`, `$spell_resist`, `$restoration_amp`) are Valve's own stat
taxonomy — a machine-generated replacement for the hand-written normalization map.

## Attribute conversion constants — solved empirically

> This section is 7.41e. The current values, with source and patch, are in
> `data/attribute_conversions.yaml`. Changed in 7.42: HP per Strength 22 → 20 (base HP 120 → 200),
> magic resist per Intelligence 0.1 → 0.125%.

Derived by solving `herodata` output (which pre-applies attribute bonuses) against raw
KV base values. Two heroes, pure arithmetic, no wiki:

Anti-Mage: KV `ArmorPhysical 2`, str 21 / agi 25 / int 12; `herodata` reports armor
6.166667, max_health 582, health_regen 3.6, max_mana 219, mana_regen 0.6, damage_min 54.

```
armor  = 2   + 25/6      ✓     HP     = 120 + 21×22    ✓
regen  = 1.5 + 21×0.1    ✓     mana   = 75  + 12×12    ✓
mregen =       12×0.05   ✓     damage = 29  + 25×1.0   ✓
```

Axe reproduces all six identities exactly.

| Constant | Value | Changed |
|---|---|---|
| HP per Strength | **22** | 7.33 (20→22) |
| HP regen per Strength | **0.1** | 7.20 |
| Armor per Agility | **1/6 = 0.16667** | 7.27 (client *displays* 0.16) |
| Attack speed per Agility | **1.0** | 7.21 |
| Move speed per Agility | **0 — removed** | 7.26 |
| Mana per Intelligence | **12** | 7.07 |
| Mana regen per Intelligence | **0.05** | 7.20 |
| Magic resist per Intelligence | **+0.1% per point** | 7.33 (added) |
| Spell amp per Intelligence | **0 — does not exist** | 7.26 (removed) |
| Damage per primary attribute | **1.0** | — |
| Universal: damage per point of each attribute | **0.45** | **7.38 (0.7→0.45)** |
| Base hero magic resistance | **25%** | `npc_dota_hero_base` |

Two things worth flagging: Intelligence grants **magic resistance, not spell amp** — the
two were swapped across 7.26 and 7.33 and the confusion is common. Universal damage is
**0.45**, and widely-cited sources are two patches stale at 0.6/0.7.

### The armor formula

```
reduction = 0.06·R / (1 + 0.06·|R|)
R >= 0:  damage_mult = 1/(1 + 0.06R)      EHP_mult = 1 + 0.06R     # exactly linear
```

**`armor_damage_factor: 0.06` in the config is the right number.** The comment attached
to it is wrong: +1 armor is +6% effective HP with *zero* diminishing returns; only the
*displayed reduction percentage* diminishes. See
[02_ungrounded_inputs.md](02_ungrounded_inputs.md).

### Where the constants live

Shipped files hold per-entity **inputs**; every conversion **function** is compiled into
the binaries. There is no global tuning file — no `dota_gamerules.txt`, no gameplay
`.vdata`, and zero gameplay constants among several thousand convars.

The one parseable in-client source is `resource/localization/dota_english.txt`, tokens
`DOTA_HeroStats_*_Desc`. Use it as a **change detector**, not as truth — values are
display-rounded (0.16 vs 1/6), and the same file still carries a contradictory legacy
token set (`DOTA_StatTooltip_*`) claiming "20 hit points" and "every 7 points → 1 armor"
that Valve never cleaned up.

## `npc_heroes.txt`

Root `"DOTAHeroes"`, ~919 KB, CRLF, tab-indented. Keys worth having:

`AttributeBase{Strength,Agility,Intelligence}`, `Attribute{Strength,Agility,Intelligence}Gain`,
`AttributePrimary` (note: `DOTA_ATTRIBUTE_INTELLECT`, not `_INTELLIGENCE`),
`AttackDamageMin/Max`, `AttackRate` (BAT), `AttackAnimationPoint`, `BaseAttackSpeed`,
**`ArmorPhysical`**, `MagicalResistance`, `MovementSpeed`, `MovementTurnRate`,
`StatusHealth`, `StatusMana`, `StatusHealthRegen`, `StatusManaRegen`, `AttackRange`,
`AttackCapabilities`, `Facets`.

**Parsing traps:**
- Every hero inherits `npc_dota_hero_base` and overrides selectively. Axe has no
  `MovementTurnRate`, `MagicalResistance`, `BaseAttackSpeed` or `StatusManaRegen`.
  **Merge the base block into every hero or silently read zeros.**
- `npc_dota_hero_slark` and `npc_dota_hero_earth_spirit` are written at column 0 instead
  of one tab in. Indentation-based parsers break.

Already used — see [findings/hero_constants.md](findings/hero_constants.md).

## Other files in `scripts/npc/`

| File | Size | Why it matters here |
|---|---|---|
| `neutral_items.txt` | 5.9 KB | Tiers of artifacts and enchantments. `craft_cost` is madstone (6, 10, 10, 14), not gold: it calibrates nothing |
| `npc_popular_items.txt` | 46 KB | Valve's per-hero item relevance list; the natural weight for melee-only stats |
| `npc_units.txt` | 942 KB | creep `BountyGold`/`BountyXP`, tower armor 12 / HP 1800 — needed to price cleave and push against real targets instead of a guess |
| `heroes/npc_dota_hero_*.txt` | ~2.2 MB | hero abilities, one file per hero since ~Nov 2023 |
| `npc_abilities.txt` | 548 KB | **non-hero** abilities only now — couriers, Roshan, creeps, buildings |

### Three corrections for any parser touching these

- **`AbilitySpecial` is dead.** Zero occurrences corpus-wide; `AbilityValues` replaced it.
  Any `AbilitySpecial` branch is unreachable code.
- **It is `AbilityUnitDamageType`**, not `AbilityDamageType` — 565 occurrences vs 0.
- **`AbilityCooldown` / `AbilityCastRange` can appear *inside* `AbilityValues`** (58 / 12
  uses), shadowing the ability-level value. Reading them only at ability level misses
  talent- and facet-modified values.

Format has not moved: `scripts/npc/` is 148 entries, all `.txt`, zero compiled `_c`.
Compiled formats are spreading in event/UI territory only.

## Mirrors — VPK extraction is optional

| Repo | Status 2026-08-01 | Mirrors `scripts/npc`? |
|---|---|---|
| **`dotabuff/d2vpkr`** | live, HEAD "Client 6882" 00:40Z, ~hourly | **yes**, plus `heroes/` and `resource/localization/` |
| `SteamTracking/GameTracking-Dota2` | live, 00:35Z | no payload, but ships `pak01_dir.txt` — a 383,571-entry path+CRC+size manifest |
| `spirit-bear-productions/dota_vpk_updates` | live | yes, identical file set |
| `dotabuff/d2vpk` (old) | **archived 2019** | — |

`items.txt` on d2vpkr is byte-identical in size to `data/items_7.41e.txt`.
**Patch ingestion could be automated instead of manual file drops.**

Cheap change detector without downloading anything: poll
`GameTracking-Dota2/master/game/dota/pak01_dir.txt` and diff the line for
`scripts/npc/items.txt` — currently `CRC:006e8be8e1 size:666505`. Gives both a trigger
and a checksum to validate an extraction against.

**Derived-JSON libraries do not solve the unit problem.** `odota/dotaconstants`
`attrib[]` has only `key`/`value`/`display`, no `is_percentage` — the percent is a
literal character glued into a template string, and only 34% of item attribs have a
`display` field at all. It is also stale on hero stats (reports Anti-Mage `base_agi 24`
against a live 25). Fine for id lookups, not for balance numbers.

## Extraction tooling, if ever needed

`pip install vpk` (ValvePython) is the right answer for a Linux Python project —
verified importing on 3.12, no subprocess, no attribution clause:

```python
import vpk
pak = vpk.open(".../dota 2 beta/game/dota/pak01_dir.vpk")   # the game/ segment is mandatory
open("data/items_7.41e.txt","wb").write(pak["scripts/npc/items.txt"].read())
```

Source 2 Viewer (formerly ValveResourceFormat, moved to
`ValveResourceFormat/ValveResourceFormat`, release 19.2, CLI binary named
`Source2Viewer-CLI`) also works, but its README carries an attribution requirement that
would apply to this project's public site. Localization files are **UTF-8 with BOM**,
not UTF-16LE — read with `encoding='utf-8-sig'`.

## Ingestion order

1. **`datafeed/itemdata` + `itemlist`.** Auto-generate `stat_normalization` and unit
   flags; diff against the 106 hand entries. Every disagreement is either a Valve change
   that was missed or a bug in the config. ~544 items, one GET each.
2. **`datafeed/herodata` over all heroes.** Replaces the `expected_*` guesses with a real
   distribution. Two caveats verified: it does *not* apply Universal all-attribute damage
   and does *not* apply Int→magic-resist — add both yourself.
3. **`abilities_english.txt`** as validator for the ~25% of keys the datafeed cannot type,
   and as a per-patch change detector for conversion rates.
4. **`npc_heroes.txt`** for level-scaled modelling (gains, `AttackAnimationPoint`, BAT).
5. **`neutral_items.txt`** — tiers of the neutral items, used by the page of neutral items. `craft_cost` is not gold.
6. `npc_units.txt` only if farm/push valuation is ever added.
