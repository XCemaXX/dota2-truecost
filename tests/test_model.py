"""
Checks that the axiom config matches the current patch data.
"""

import pytest

from axioms.loader import AxiomRules

PAIR_SUFFIXES = ("_melee", "_ranged", "_range")


def _known_names(item: dict, override) -> set[str]:
    return set(item["stats"]) | set(item["raw_data"]) | set(override.custom_stats)


def _find_double_counted_pairs(item: dict) -> list[str]:
    """A hero is melee or ranged, so such twin stats must not both count in full."""
    priced = {s["stat"]: s for s in item["stat_breakdown"] if s["total_value"]}
    bad = []
    for name in priced:
        if not name.endswith("_melee"):
            continue
        base = name.removesuffix("_melee")
        twins = [n for n in (base, *(base + s for s in PAIR_SUFFIXES)) if n in priced]
        if len(twins) > 1 and any("multiplier" not in priced[n] for n in twins):
            bad.append(f"{item['id']}: {twins}")
    return bad


def test_every_stat_is_priced_or_ignored(effective_costs: list):
    unknown = {
        i["id"]: [s["stat"] for s in i["unpriceable_stats"]]
        for i in effective_costs
        if i["unpriceable_stats"]
    }
    assert not unknown


def test_melee_ranged_pairs_are_averaged(effective_costs: list):
    assert not [pair for item in effective_costs for pair in _find_double_counted_pairs(item)]


@pytest.mark.parametrize("twin", ["bonus_ms", "bonus_ms_ranged", "bonus_ms_range"])
def test_double_count_is_detected(twin: str):
    full = {"total_value": 100.0}
    half = {"total_value": 50.0, "multiplier": 0.5}
    pair = ("bonus_ms_melee", twin)
    assert _find_double_counted_pairs(
        {"id": "item_x", "stat_breakdown": [{"stat": n, **full} for n in pair]}
    )
    assert not _find_double_counted_pairs(
        {"id": "item_x", "stat_breakdown": [{"stat": n, **half} for n in pair]}
    )


def test_overrides_target_existing_items(rules: AxiomRules, items_parsed: dict):
    missing = sorted(set(rules.item_overrides) - set(items_parsed))
    assert not missing


def test_overrides_reference_existing_stats(rules: AxiomRules, items_parsed: dict):
    """A stale name is silently skipped or read as zero by the pipeline."""
    dead = []
    for item_id, override in rules.item_overrides.items():
        if item_id not in items_parsed:
            continue
        used = {*override.ignored_stats, *override.switchable_stats, *override.uptime_stats}
        for cfg in override.uptime_stats.values():
            used |= {cfg.cooldown_stat, cfg.duration_stat} - {""}
        for ability in override.abilities:
            used |= set(ability.stats)
        missing = used - _known_names(items_parsed[item_id], override)
        dead += [f"{item_id}: {name}" for name in sorted(missing)]
    assert not dead
