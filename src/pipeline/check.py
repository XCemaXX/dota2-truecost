"""Rules and prices against data, without a build."""

import logging

from checks.run import keys_without_unit
from engine.problems import RulesError
from output.common import has_picture
from pipeline.model import load_model
from pipeline.neutral import load_neutrals

logger = logging.getLogger(__name__)


def check() -> bool:
    try:
        model = load_model()
        neutrals = load_neutrals(model)
    except RulesError as e:
        logger.error("%s\n%d problems", e, len(e.problems))
        return False
    concepts = model.prices.table.concepts
    unknown = keys_without_unit(model.rules, model.window, model.units, concepts)
    for item, keys in sorted({**unknown, **neutrals.unknown_units}.items()):
        logger.info("unit is unknown: %s %s", item, ", ".join(keys))
    rules = {
        **model.rules.items[model.window.current.patch],
        **neutrals.rules.items[neutrals.patch],
    }
    for title, items in (
        ("nobody checked", [i for i, rule in rules.items() if rule.checked_by == "nobody"]),
        (
            "no picture, run tools.fetch_images",
            [i for i in rules if not has_picture(i.split("@")[0])],
        ),
        (
            "no name in data/item_names.yaml",
            [i for i in rules if i.split("@")[0] not in model.names],
        ),
    ):
        if items:
            logger.info("%s: %s", title, ", ".join(items))
    shop = len(model.items(model.window.current.patch))
    logger.info("%d shop and %d neutral items without errors", shop, len(neutrals.items))
    return True
