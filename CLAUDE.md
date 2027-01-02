# Dota 2 item true cost

Prices every stat and ability of an item by shop prices of basic items and compares the total with the item price.
Site: `docs/`, published by GitHub Pages.

Efficiency far from 100% is a result, not a defect. Never tune the model to bring an item closer to 100%.

## Where to look

| Need | File |
|---|---|
| Rule of an item: `rules/items/` | `rules/README.md` |
| Principles, how to price a stat or an ability, silent traps | `ai_instructions/pricing_guide.md` |
| Measurements behind the numbers | `research/` |
| New patch | skill `/update-patch` |
| Review of items | skill `/review-items` |

## Environment

Python runs through uv. `uv sync` creates `.venv` in the current worktree; versions are fixed in `uv.lock`.
Do not install packages with pip. Add a dependency with `uv add` and commit `uv.lock`.

## Commands

```bash
uv run python analyse_patch.py                    # all steps for the current patch, rebuilds docs/
uv run python analyse_patch.py --version 7.50     # move the window to a new patch, then all steps
uv run python analyse_patch.py --check            # rules against data, no build
uv run python analyse_patch.py --report patch     # previous patch -> current patch, every shift with its cause
uv run python -m pytest tests/ -q                 # needs output/ from a pipeline run
./lint.sh                                         # black, isort, mypy, pytest
```

CI (`.github/workflows/ci.yml`) also fails if `docs/` or `snapshots/` do not match the config. After a config change run the
full pipeline and commit both together with it.

## Layout

- `data/items_<version>.txt` — Valve files; `data/window.yaml` names the previous and the current patch.
- `data/heroes_<version>.json`, `data/attribute_conversions.yaml` — hero base stats and what an attribute point gives.
- `data/xp_per_level.yaml`, `data/purchase_levels_<patch>.json` — XP per level; minute and hero level of item purchases.
- `data/hero_items_<patch>.json` — what the usual items of a hero add to its stats at each level, from matches.
- `data/units_<version>.json` — unit of every item stat: percent, flat or unknown. `data/units_manual.yaml` fills the gaps.
- `data/stat_block_<version>.json` — keys that the tooltip shows as stats; the "stats only" view counts them. `fetch_units` writes both.
- `data/neutral_items_<version>.txt` — tiers of the neutral items, file of Valve; `data/units_neutral_<version>.json` — their units.
  `fetch_units` writes both.
- `assumptions/assumptions.yaml` — our guesses: low, mid, high, range (why these edges), kind, why. Only `mid` sets the middle.
- `assumptions/hero_numbers.yaml` — stats of a hero at the level when the item is bought, computed from `data/`.
- `assumptions/prices.yaml` — price of one unit of each concept: a shop item, the rest of an item, or a formula.
- Candle: every item is priced for each hero (`src/engine/evaluate.py`); body = p10 and p90 of heroes, whiskers = `low` and `high`
  of the assumptions (`src/engine/candle.py`).
- Neutral items: rules in `rules/neutral/`, a window of their own (`src/facts/neutral.py`, `src/pipeline/neutral.py`), values in gold.
  They take the prices of the shop and never set one. An enchantment is a separate item in each tier: `item_enhancement_brawny@2`.
- `rules/` — what an item does. `rules/patch.yaml` — edits of the model in the current window.
- `snapshots/<patch>.txt` — cost of every item and effect in both patches. `git diff snapshots/` shows what an edit moved.
- `snapshots/neutral/<patch>.txt` — gold of every neutral item.
- `data/item_names.yaml` — names for the site.
- `docs/images/items/` — pictures, one folder for all patches. `tools.fetch_images` downloads new ones from the Valve CDN.
- `src/facts` (Valve files, heroes, units, window) → `src/engine`, `src/mechanics` (rule → gold) → `src/loader` (YAML → rule) →
  `src/checks` → `src/report` (site records, snapshots).
- `src/pipeline/` — `model.py` joins everything, `costs.py` → `pages.py` → `publish.py` build the site, `check.py`.
  `src/output/` — page generators, `src/templates/` — their CSS and JS.
- `src/tools/` — `draft_rule` (draft of a rule for a new item), `mechanics` (how the rules price each mechanic), `diff_items`, `make_latest`, `fetch_heroes`, `fetch_units`, `fetch_images`, `fetch_liquipedia`. Run from `src/` as `uv run python -m tools.<name>`.
- `output/` — intermediate files, not in git.
- `docs/comparison.html` reads `changes.js` (the pair of the window, shifts with causes) or `data.js` of two patches (other pairs).
- `docs/patch_<version>/` — published pages. Pages of old patches cannot be rebuilt with the current config.
- `liquipedia_parsed/items_liquipedia.json` — descriptions of mechanics. Not used by the pipeline. `cache/` is not in git.

## Rules

- `todo.txt` is the author's notes. Do not read or change it.
- Code and comments are in English.
- Liquipedia allows one request per 30 seconds.
- An item that drops on death loses its full price in the calculation (`drop_risk`).
