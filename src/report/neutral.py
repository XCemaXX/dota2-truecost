"""Neutral items -> the record of neutral_items.json for the page, and a snapshot. Gold only: they have no price."""

from pathlib import Path
from typing import Any

from engine.candle import NOTHING
from pipeline.neutral import Neutrals
from report.site import MAIN_CAUSES, best_heroes, by_hero_type, effect_groups, filled

VALUES = ("whisker_low", "body_low", "middle", "body_high", "whisker_high")


def neutral_records(model: Neutrals) -> list[dict[str, Any]]:
    """The highest value first."""
    records = [_record(model, item) for item in model.items]
    return sorted(records, key=lambda r: -r["value"])


def _record(model: Neutrals, item_id: str) -> dict[str, Any]:
    neutral, item = model.items[item_id], model.window.current.items[item_id]
    result, candle = model.result(item_id), model.candle(item_id)
    rule = result.rule
    enchantment = neutral.enchantment
    pools = enchantment.pools if enchantment and enchantment.primaries else ()
    groups = effect_groups(result, item, [not e.effect.ability for e in result.effects])
    missing = {k for u in model.without_price(item_id) for k in u.keys}
    for group in groups:
        # A bonus that comes only with a higher tier.
        group["stats"] = [
            row
            for row in group["stats"]
            if row["amount"] != 0 and (row["amount"] is not None or row["stat"] in missing)
        ]
    return {
        "id": item_id,
        "source": neutral.source,
        "name": model.name(item_id),
        "kind": "enchantment" if neutral.enchantment else "artifact",
        "tier": neutral.tier.number,
        "start_minute": neutral.tier.start_minute,
        "pools": list(pools),
        "value": round(result.total, 2),
        "has_price": any(abs(e.gold) > NOTHING for e in result.effects),
        "part_without_price": bool(model.without_price(item_id)),
        "not_checked": rule.checked_by == "nobody",
        "comment": filled(rule.text, item),
        "candle": {name: round(gold, 2) for name, gold in zip(VALUES, candle.values)},
        "causes": [
            {
                "name": c.assumption.title,
                "low": c.assumption.low,
                "middle": c.assumption.mid,
                "high": c.assumption.high,
                "down": round(c.down, 2),
                "up": round(c.up, 2),
            }
            for c in candle.causes[:MAIN_CAUSES]
        ],
        "by_hero_type": {k: round(v, 2) for k, v in by_hero_type(result).items()},
        "best_heroes": best_heroes(result, candle),
        "hero_level": model.window.heroes.level(item_id),
        "stat_groups": [g for g in groups if g["stats"]],
    }


def write_neutral_snapshot(model: Neutrals, folder: Path) -> None:
    """Gold of every neutral item and effect, for `git diff`."""
    folder.mkdir(parents=True, exist_ok=True)
    for stale in folder.glob("*.txt"):
        stale.unlink()
    lines = [f"# {model.patch}: value of neutral items, gold"]
    for item in sorted(model.items):
        result, candle = model.result(item), model.candle(item)
        lines.append(f"{item} {result.total:.2f}")
        causes = [f"{c.assumption.name} -{c.down:.0f} +{c.up:.0f}" for c in candle.causes]
        lines.append(
            "  candle: " + "; ".join([" | ".join(f"{v:.0f}" for v in candle.values), *causes])
        )
        for e in result.effects:
            what = f"{e.effect.sign} {e.effect.concept} {e.effect.unit} {e.effect.to}"
            amount = (
                e.melee.text if e.melee == e.ranged else f"{e.melee.text} | ranged {e.ranged.text}"
            )
            lines.append(f"  {e.effect.ability or 'Stats'}: {what}: {amount} = {e.gold:.2f}")
        for u in model.without_price(item):
            lines.append(f"  {u.ability}: not priced: {', '.join(u.keys) or u.why}")
    (folder / f"{model.patch}.txt").write_text("\n".join(lines) + "\n", "utf-8")
