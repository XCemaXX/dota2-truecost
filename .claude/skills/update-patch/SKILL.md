---
name: update-patch
description: Move the project to a new Dota 2 patch - read patch notes and the items.txt diff, move the window, fix and write item rules, rebuild docs/. Use when the user brings a new items.txt or patch notes, or says "обновим патч", "новый патч", "update to 7.xx".
argument-hint: [version]
---

# Update to patch $ARGUMENTS

Read `rules/README.md` and `ai_instructions/pricing_guide.md` first. Goal: correct numbers, not numbers near 100%.
Commands of `tools.*` run from `src/`.

## 1. Collect

- New file: `data/items_<version>.txt`. Source: the user, or the mirror `dotabuff/d2vpkr`, `dota/scripts/npc/items.txt`.
- Patch notes for **every** version between the old and the new one. They explain units and mechanics; the file does not.
- `uv run python -m tools.diff_items <old file> <new file>` prints added, removed and changed items.
- `uv run python -m tools.fetch_heroes --version <version>` and `uv run python -m tools.fetch_units --version <version>`
  write `heroes_<version>.json`, `units_<version>.json` and `stat_block_<version>.json` to `data/`. The last one says which keys the
  tooltip shows as stats, for the "stats only" view. Both tools stop if the mirror holds another patch. The window does not move
  without all three files.
- `data/attribute_conversions.yaml`: read the notes for a change of what an attribute point gives, and solve `herodata` again
  (`tests/test_heroes.py`). A changed value gets a new row with `since`; an unchanged one gets a new `checked`.
  **No check catches an old conversion:** the model takes the last row silently, and every attribute gets a wrong price.
- `data/purchase_levels_<patch>.json` is optional. Without a new file the model takes the newest older one.
- `data/hero_items_<patch>.json` is optional. Without a new file the model takes the newest older one. Script: `research/queries/hero_items.py`.

Write a short summary for the user: new and removed items, price changes, stat changes, new global mechanics.
Check item costs from the notes against the file. If a value differs, the file wins; tell the user.

## 2. Close the old window

The old edits of the model must be published before the window moves: the new report starts from the page of the previous patch.

1. Full build on the old patch, `git status` is clean.
2. `uv run python analyse_patch.py --version <version> --check`. It moves `data/window.yaml` and lists every problem.
3. In `rules/patch.yaml` delete `model_changes` and `incomparable` with their names, `[]` is an error, and write the new
   version in `patch`. The reasons belong to the old window. Keep the comment on top.

## 3. Fix the rules, one kind of message at a time

Messages come in waves: units and new items are checked only after every rule loads. Run `--check` until it is clean.

| Message | Do |
|---|---|
| `does not split the window`, `delete the mark` | an old `since`: delete the mark, keep the record |
| `does not split the window`, `delete the whole record` | an old `until`: delete the record, and its header (`unpriced:`, `skip:`) if it was the last one |
| `has no such key; mark the record 'until: ...'` | Valve removed or renamed the key: mark the old record, write the new one with `since` |
| `no role` | a new key, or a zero that became a number. Read the notes, then add an effect, `unpriced` or `skip`. A new key needs `since`; a key that was zero does not |
| `it is zero in every patch` | delete the key from the record |
| `a shop item without a rule` | `uv run python -m tools.draft_rule item_x`, then give a role to each key in its comment |
| an item of `prices.yaml` is gone, or sells something else | take another anchor; this moves many items, ask the user |

- An edit of Valve gets `since` / `until`. An edit of our model has **no** mark, moves both patches, and needs a record in
  `rules/patch.yaml`. Never mix them in one commit.
- A key with the same name and a new meaning gives no message. Compare the patch notes with every changed item by hand.
- A changed number needs no edit. Read `text` of the changed items: it can hold an old number.
- A key that became zero gives no message. Find it in the output of `diff_items`: the effect is worth nothing now, its text can lie.
- `unit is unknown` for a priced key: find the unit in the tooltip or the wiki, write it to `data/units_manual.yaml` and run
  `fetch_units` again.
- Recompute the assumptions with `kind: measured` in `assumptions/assumptions.yaml` from the new `data/heroes_<version>.json`.
  The formula is in the comment above each one. A new value is an edit of the model. The numbers of
  `assumptions/hero_numbers.yaml` are computed from the new files by the model itself: edit nothing.
- Delete rules of items that left both patches. Add names of new items to `data/item_names.yaml`: `--check` lists the missing ones.

For each new ability propose the closest priced item and the same record. Ask the user only where no analogue exists.

## 4. Review

Another agent reviews each new rule by the list in `rules/README.md`. Then `checked_by: agent`. `--check` lists the rest.

## 5. Build and explain

```bash
uv run python analyse_patch.py
uv run python analyse_patch.py --report patch
git diff --no-index snapshots/<old version>.txt snapshots/<version>.txt
```

The snapshot of the patch that left the window is deleted, the new one is not in git yet: `git diff snapshots/` helps only later.

- Find each large shift in the patch notes. A shift that the notes do not explain is an error of a rule: units, sign, double
  counting.
- `NO REASON` means that we changed the model: write why in `rules/patch.yaml`.
- Read the lines about new flags and fields at the end of the report. No check reacts to a flag: decide if it changes a mechanic.
- Compare columns `melee` and `ranged`: the mean can stand still while the sides move apart.
- An item that sets a price moves many others. Name it in the report to the user.

Run all checks from `.github/workflows/ci.yml`.

## 6. Neutral items and pictures (optional)

Ask the user if they want this now. The shop does not need it.

- `fetch_units` has already written `data/neutral_items_<version>.txt` and `data/units_neutral_<version>.json`.
- A new neutral item without a rule stays off the page, `--check` names it. Its rule goes to `rules/neutral/tier_<n>.yaml` or
  `enchantments.yaml`: no `since` or `until`, only the current patch counts. Then section 4.
- A neutral rule that reads a removed key, or whose item left the game, **is** an error: fix it, or delete the rule.
- New pictures: `uv run python -m tools.fetch_images`. The sandbox closes the address, so the user runs it. `--check` names the items
  without a picture; the page leaves an empty place for them.

## 7. Liquipedia (background, optional)

Update item names in `src/tools/fetch_liquipedia.py`, then
`uv run python -m tools.fetch_liquipedia --all --force -o items_liquipedia.json`: one request per 30 seconds, about 1.5 hours.
The User-Agent holds the user's contact; ask before the first run.
Use it for mechanics only. The wiki can lag behind the patch, so numbers come from `items.txt`.

## Report

Table of new items with efficiency and analogue; the largest shifts with causes; what is `unpriced`; new flags; model edits,
separately; open questions; commit message.
