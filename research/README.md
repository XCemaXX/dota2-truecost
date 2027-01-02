# Research — game-world context for the cost model

Working notes for grounding the item cost model in data outside `items.txt`.
Nothing here is wired into the pipeline. This is a staging area: findings live here
until they are either (a) turned into a config/code change, or (b) discarded.

## Why this exists

The cost model is a closed system. Axiom prices come from Valve's item prices, and
item efficiency is measured against Valve's item prices. There is no external signal,
so no output can be falsified. Two consequences:

1. Assumptions about the game world (`settings:` in `axiom_rules.yaml`) are guesses
   that nothing checks.
2. A published "efficiency %" cannot be compared against whether the item is
   actually good.

This folder collects what would fix both.

## Index

| File | What's in it | Status |
|---|---|---|
| [01_pricing_nonlinearity.md](01_pricing_nonlinearity.md) | Valve prices the same stat non-linearly; the model's functional form can't express it | Measured, reproducible |
| [02_ungrounded_inputs.md](02_ungrounded_inputs.md) | Every hand-set number in the config, ranked by gold × items it controls | Measured via ±25% sweep |
| [03_data_sources.md](03_data_sources.md) | External APIs and mirrors, which are alive, which are off-limits | Endpoints verified live 2026-08-01 |
| [04_game_files.md](04_game_files.md) | What else Valve ships besides `items.txt` | Datafeed verified live |
| [05_prior_art.md](05_prior_art.md) | Who else has done this and how it failed | Mostly second-hand, marked |
| [findings/](findings/) | Derived numbers ready to use, with the derivation attached | growing |
| [queries/](queries/) | Runnable scripts behind those numbers | growing |
| [raw/](raw/) | Dated snapshots of fetched data — evidence, not a dependency | see below |

## Rules for this folder

**Every claim carries its provenance.** Say where a number came from and whether it was
verified. A number with no source is a guess wearing a lab coat — the model already has
enough of those.

**Snapshots in `raw/` are dated and never edited.** They exist so a finding can be
re-checked later against what the source actually said on that day. They are not an
input to the pipeline; if the pipeline ever needs one of these files, it fetches it
itself and `raw/` stops being the copy of record.

**A derived number belongs here only if the script that produced it is in `queries/`.**
A result nobody can re-run is a rumour, and it rots silently when the source changes.

**Distinguish three things and never mix them:**
- *fact* — read out of a file or an API response
- *derivation* — computed from facts, with the computation shown
- *judgement* — someone's opinion about what a mechanic is worth

The current config mixes all three and labels none.

## Refreshing raw/

```bash
# Hero base stats of the active patch -> data/heroes_<version>.json (run from src/).
# npc_heroes.txt itself is only a list of #base includes since 7.42.
uv run python -m tools.fetch_heroes

# datdota item purchase timing + winrate (pro matches, non-commercial use only)
curl -H "User-Agent: dota2-truecost/1.0 (research; <contact>)" \
  -o research/raw/datdota_items_averages_$(date +%F).json \
  "https://api.datdota.com/api/items/averages?patch=7.41"
```

`raw/` holds small snapshots only. If it grows, gitignore it and keep only the derived
`findings/`.
