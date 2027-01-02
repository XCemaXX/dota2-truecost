"""snapshots/<patch>.txt: every item and every effect of a rule, for `git diff`."""

from pathlib import Path

from engine.candle import Candle
from engine.evaluate import ItemResult, PricedEffect
from pipeline.model import Model


def snapshot(model: Model, patch: str) -> str:
    lines = [f"# {patch}: cost, effective cost, efficiency"]
    for item in sorted(model.items(patch)):
        result = model.result(item, patch)
        cost, total = result.cost, result.total
        lines.append(f"{item} {cost} {total:.2f} {total / cost:.1%}")
        lines.append(_candle(model.candle(item, patch), cost))
        lines += _effects(result)
    return "\n".join(lines) + "\n"


def write_snapshots(model: Model, folder: Path) -> None:
    folder.mkdir(exist_ok=True)
    names = {f"{patch}.txt" for patch in model.window.patches}
    for stale in folder.glob("*.txt"):
        if stale.name not in names:
            stale.unlink()
    for patch in model.window.patches:
        (folder / f"{patch}.txt").write_text(snapshot(model, patch), "utf-8")


def _effects(result: ItemResult) -> list[str]:
    lines = [_effect(e) for e in result.effects]
    if result.drop_risk:
        lines.append(f"  drops on death = {result.drop_risk:.2f}")
    lines += [
        f"  {u.ability}: not priced: {', '.join(u.keys) or u.why}" for u in result.rule.unpriced
    ]
    return lines


def _candle(candle: Candle, cost: int) -> str:
    """Whisker, body, middle, body, whisker; how far each assumption moves the middle."""
    values = " | ".join(f"{gold / cost:.1%}" for gold in candle.values)
    causes = [f"{c.assumption.name} -{c.down / cost:.1%} +{c.up / cost:.1%}" for c in candle.causes]
    return "  candle: " + "; ".join([values, *causes])


def _effect(priced: PricedEffect) -> str:
    effect, gold = priced.effect, priced.price.gold
    melee = f"{priced.melee.text} @ {gold:.2f} = {priced.melee_gold:.2f}"
    ranged = f"{priced.ranged.text} @ {gold:.2f} = {priced.ranged_gold:.2f}"
    both = melee if melee == ranged else f"melee {melee} | ranged {ranged}"
    what = f"{effect.sign} {effect.concept} {effect.unit} {effect.to}"
    return f"  {effect.ability or 'Stats'}: {what}: {both}"
