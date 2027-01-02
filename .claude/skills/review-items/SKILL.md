---
name: review-items
description: Review how items are priced - units, signs, receivers, double counting, unpriced abilities, same mechanic priced differently. Use for "проверь предмет", "пройдись по предметам", "review items", or after a change of a price or an assumption.
argument-hint: [items, mechanic family, or "all"]
---

# Review items: $ARGUMENTS

Read `rules/README.md` and `ai_instructions/pricing_guide.md` first. Closeness to 100% is not a criterion.

## Scope

Group by mechanic, not alphabetically: auras, disables, burst damage, heals, procs, invisibility, barriers, boots,
pure stats. Differences in pricing the same mechanic are visible only side by side.

For "all", give each family to a separate agent if agents are available. Agents report, they do not edit: a change of a
shared assumption or a price moves items of other families.

## Sources

| Source | Use for |
|---|---|
| `rules/items/<name>.yaml`, `rules/abilities/` | the rule: effects, reasons, notes |
| `snapshots/<patch>.txt` | the calculation of each effect, melee and ranged |
| `data/items_<patch>.txt` | numbers and all keys |
| `assumptions/` | meaning of each assumption and price |
| `liquipedia_parsed/items_liquipedia.json` | mechanics: stacking, targets, hidden cooldowns. Can be outdated |

`uv run python analyse_patch.py --check` already proves units, forgotten keys and typos. Do not repeat it.

## Questions for each item

1. Is the sign of every effect on `self` right? A health drain is a positive number in the file.
2. Who gets the effect: the owner, an ally, one enemy, a group? Is a `*_melee` key about the owner or about the target?
3. Do the cooldown, the duration, the chance and `once` match the mechanic? Is a passive tied to a cooldown?
4. Does the assumption fit by its meaning, not only by its value?
5. Is the reason of every `skip` true? Does something important hide in `not_counted`, `other` or `timing`?
6. Does `unpriced` name everything that matters, and nothing that does not?
7. Is the same mechanic written the same way on other items? Search the concept in `rules/`.
8. Is a key dead: in the file, but not in the game?
9. Are `text` and `note` true today?

## Report

One line per item: ok / wrong / question. For each problem: `file:line`, what is written, what is true, the source, the proposed
record, and all other items that the fix moves.

## Fixing

Fix what follows from data or from an existing decision. Ask about judgement calls.
One fix, one commit: edit, build, `git diff snapshots/`, a record in `rules/patch.yaml` if the numbers moved.
