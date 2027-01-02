"""How time and chance turn an amount into gold. The only place with these formulas."""

from __future__ import annotations

from typing import Callable

from engine.formula import FormulaError
from engine.records import Amount, Attack, Cast, Toggle, When


def time_factor(when: When, read: Callable[[Amount], float]) -> tuple[float, str]:
    """Factor and its text. `read` gives the value of a formula for the current hero."""
    if isinstance(when, Cast):
        cooldown = read(when.cooldown)
        if cooldown <= 0:
            raise FormulaError(f"the cooldown '{when.cooldown}' is {cooldown:g}")
        if when.lasts is not None:
            lasts = read(when.lasts)
            return lasts / cooldown, f" x {lasts:g} s / {cooldown:g} s"
        return 1 / cooldown, f" / {cooldown:g} s"
    if isinstance(when, Attack):
        chance = read(when.chance)
        return chance / 100, f" x {chance:g}%"
    if isinstance(when, Toggle):
        share = read(when.share)
        if when.rest:
            return 1 - share, f" x (1 - {share:g} {when.share})"
        return share, f" x {share:g} {when.share}"
    return 1.0, ""
