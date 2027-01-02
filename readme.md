# Dota 2 Item Efficiency Analysis

Calculates the **effective cost** of every Dota 2 item by pricing each stat through basic reference items and comparing the total to the shop price.

**Live demo:** [xcemaxx.github.io/dota2-truecost](https://xcemaxx.github.io/dota2-truecost/)

## Quick Start

Needs [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run python analyse_patch.py
```

Results are in `docs/`. View locally:

```bash
cd docs && python -m http.server 8080
```

## How It Works

Each stat has a price per unit derived from a basic item (e.g. Broadsword: 1000g / 15 damage = 66.7 g/point). A rule says what the item gives: a list of effects, each with a stat, an amount, a receiver and a time. The build sums the effects to get the effective cost and compares it to the real price.

A rule holds no numbers. They come from the Valve file, from named assumptions and from shop prices.

## Configuration

- `rules/items/` — what each item does. How to write a rule: `rules/README.md`
- `assumptions/prices.yaml` — price of one unit of each stat
- `assumptions/assumptions.yaml` — guesses of the model (targets of an aura, use of a cooldown, ...), each with a reason
- `rules/excluded.yaml` — consumables and other items without a price

## Adding a New Patch

```bash
cp /path/to/new/items.txt data/items_7.50.txt
(cd src && uv run python -m tools.fetch_units --version 7.50)   # units and the stat block
(cd src && uv run python -m tools.fetch_heroes --version 7.50)  # hero stats
uv run python analyse_patch.py --version 7.50 --check   # what the new file breaks in the rules
uv run python analyse_patch.py                          # build
uv run python analyse_patch.py --report patch           # what moved, and why
```

## Data Sources

### Valve Game Files

Extract `scripts/npc/items.txt` from:

```
Steam\steamapps\common\dota 2 beta\game\dota\pak01_dir.vpk
```

Tool: [ValveResourceFormat](https://github.com/ValveResourceFormat/ValveResourceFormat)

### Liquipedia

Item mechanics and ability descriptions from [Liquipedia Dota 2](https://liquipedia.net/dota2/) — used as context for analysis, since `items.txt` contains only raw stat values without explaining how abilities work. Not used at runtime.

Data licensed under [CC-BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) per [API Terms of Use](https://liquipedia.net/api-terms-of-use).
