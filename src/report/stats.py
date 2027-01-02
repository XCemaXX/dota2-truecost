"""The part of an item that its tooltip shows as stats, apart from its abilities."""

from engine.evaluate import ItemResult, part_of
from engine.records import Always, Effect
from pipeline.model import Model


def stat_flags(model: Model, item: str) -> list[bool]:
    """One flag for each effect of the current rule."""
    rule = model.rules.items[model.window.current.patch][item]
    return [_is_stat(effect, model.stat_block.get(item, frozenset())) for effect in rule.effects]


def stats_result(model: Model, item: str) -> ItemResult:
    return part_of(model.result(item, model.window.current.patch), stat_flags(model, item))


def stats_without_price(model: Model, item: str) -> list[str]:
    """Keys of the stat block that have no price: the stats of the item are not complete."""
    block = model.stat_block.get(item, frozenset())
    rule = model.rules.items[model.window.current.patch][item]
    return [key for record in rule.unpriced for key in record.keys if key in block]


def _is_stat(effect: Effect, block: frozenset[str]) -> bool:
    """A rule may keep a stat under an ability to give it a text: Power Treads, Octarine Core.
    A stat that works only for a share of the time is a guess, so it stays an ability."""
    if not effect.ability:
        return True
    permanent = effect.to == "self" and isinstance(effect.when, Always)
    return permanent and not block.isdisjoint(effect.formula_names)
