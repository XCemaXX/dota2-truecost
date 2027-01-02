"""
Print how the rules price each mechanic: concept -> way to count it -> items with their formulas.
Two ways for one concept are an exception that needs a reason.

Usage:
    cd src
    python -m tools.mechanics            # only concepts with two ways or more, effects of abilities
    python -m tools.mechanics --all      # every concept
    python -m tools.mechanics stun heal  # these concepts
"""

import argparse
import sys
from collections import defaultdict
from typing import Iterator

from engine.records import Attack, Cast, Effect, Pair, Toggle, When
from pipeline.model import Model, load_model

sys.dont_write_bytecode = True

Way = str
Table = dict[str, dict[Way, list[str]]]


def when_text(when: When) -> str:
    if isinstance(when, Cast):
        return "cast, lasts" if when.lasts else "cast"
    if isinstance(when, Attack):
        return "attack"
    if isinstance(when, Toggle):
        return f"toggle {when.share}"
    return type(when).__name__.lower()


def way(effect: Effect) -> Way:
    """What must be equal for the same mechanic: the receiver, the time and the assumptions."""
    return " x ".join([f"{effect.to}, {when_text(effect.when)}", *sorted(effect.times)])


def formula_text(effect: Effect) -> str:
    amount = effect.amount
    text = f"{amount.melee} | {amount.ranged}" if isinstance(amount, Pair) else amount
    if isinstance(effect.when, Cast):
        lasts = f" * {effect.when.lasts}" if effect.when.lasts else ""
        text = f"({text})" if isinstance(amount, Pair) or " " in text else text
        text += f"{lasts} / {effect.when.cooldown}"
    return text


def mechanics(model: Model) -> Table:
    """Effects of abilities in the current patch."""
    patch = model.window.current.patch
    table: Table = defaultdict(lambda: defaultdict(list))
    for item in model.items(patch):
        for effect in model.rules.items[patch][item].effects:
            if effect.ability:
                concept = f"{effect.sign} {effect.concept} {effect.unit}"
                line = f"{item.removeprefix('item_')}, {effect.ability}: {formula_text(effect)}"
                table[concept][way(effect)].append(line)
    return table


def lines(table: Table, concepts: list[str], every: bool) -> Iterator[str]:
    for concept, ways in sorted(table.items()):
        if concepts and concept.split()[1] not in concepts:
            continue
        if not concepts and not every and len(ways) == 1:
            continue
        yield f"\n## {concept}"
        for name, items in sorted(ways.items()):
            yield f"  {name}"
            yield from (f"    {item}" for item in items)


def main() -> None:
    parser = argparse.ArgumentParser(description="How the rules price each mechanic")
    parser.add_argument("concepts", nargs="*")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    print("\n".join(lines(mechanics(load_model()), args.concepts, args.all)))


if __name__ == "__main__":
    main()
