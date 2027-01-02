"""Rules as records. The loader builds them, the checks and the evaluation read them."""

from __future__ import annotations

from dataclasses import dataclass, field

from engine import formula
from engine.problems import Loc

# Share of melee and ranged heroes in the hero file.
TYPE_SHARES = ("melee_share", "ranged_share")
MELEE_SHARE = TYPE_SHARES[0]


@dataclass(frozen=True)
class Pair:
    """A quantity that depends on the attack type of the hero. None: that type gets nothing."""

    melee: str | None
    ranged: str | None


Amount = str | Pair


@dataclass(frozen=True)
class Cast:
    cooldown: str
    lasts: str | None = None


@dataclass(frozen=True)
class Attack:
    chance: Amount  # percent


@dataclass(frozen=True)
class Toggle:
    share: str  # name of an assumption
    rest: bool = False  # True: the rest of the time, 1 - share


@dataclass(frozen=True)
class Once:
    pass


@dataclass(frozen=True)
class Always:
    pass


When = Cast | Attack | Toggle | Once | Always


def side(amount: Amount, melee: bool) -> str | None:
    if isinstance(amount, Pair):
        return amount.melee if melee else amount.ranged
    return amount


@dataclass(frozen=True)
class Effect:
    concept: str
    unit: str  # flat / pct / s
    sign: str  # benefit / cost, for the owner
    to: str
    amount: Amount
    when: When
    loc: Loc
    patches: tuple[str, ...]  # patches of the window where the record holds
    ability: str = ""  # empty for a stat
    times: tuple[str, ...] = ()
    text: str = ""
    note: str = ""
    variant_why: str = ""

    def amount_names(self, melee: bool) -> list[str]:
        text = side(self.amount, melee)
        return formula.names(text) if text else []

    def when_names(self, melee: bool) -> list[str]:
        """Names in the cooldown, the duration or the chance."""
        when = self.when
        if isinstance(when, Cast):
            return formula.names(when.cooldown) + (formula.names(when.lasts) if when.lasts else [])
        chance = side(when.chance, melee) if isinstance(when, Attack) else None
        return formula.names(chance) if chance else []

    @property
    def formula_names(self) -> list[str]:
        """Item keys, assumptions and ally shares that the formulas read."""
        both = [n for m in (True, False) for n in self.amount_names(m) + self.when_names(m)]
        return list(dict.fromkeys(both))

    @property
    def assumption_names(self) -> list[str]:
        """Names that can only be assumptions."""
        return [*self.times, *([self.when.share] if isinstance(self.when, Toggle) else [])]


@dataclass(frozen=True)
class Skip:
    keys: tuple[str, ...]
    reason: str
    loc: Loc
    patches: tuple[str, ...]
    ability: str = ""
    covered_by: str = ""
    note: str = ""


@dataclass(frozen=True)
class Unpriced:
    keys: tuple[str, ...]
    why: str
    loc: Loc
    patches: tuple[str, ...]
    ability: str = ""


@dataclass(frozen=True)
class Assumption:
    name: str
    low: float
    mid: float
    high: float
    kind: str
    why: str
    loc: Loc
    title: str = ""
    range: str = ""  # why these edges


@dataclass(frozen=True)
class HeroNumber:
    """A stat of a hero when the item is bought."""

    name: str
    stat: str  # a name of `hero_stats`
    of_enemy: bool  # the mean hero without the item
    why: str
    loc: Loc
    title: str


@dataclass(frozen=True)
class ItemRule:
    """The rule of one item in one patch."""

    item: str
    checked_by: str
    loc: Loc
    effects: tuple[Effect, ...] = ()
    skips: tuple[Skip, ...] = ()
    unpriced: tuple[Unpriced, ...] = ()
    assumptions: dict[str, Assumption] = field(default_factory=dict)
    text: str = ""
    note: str = ""


@dataclass(frozen=True)
class ModelChange:
    what: tuple[str, ...]  # assumptions, concepts, items or "heroes"
    why: str
    loc: Loc


@dataclass(frozen=True)
class Incomparable:
    item: str
    why: str
    loc: Loc


@dataclass(frozen=True)
class Excluded:
    item: str
    why: str
    loc: Loc


@dataclass(frozen=True)
class Rules:
    assumptions: dict[str, Assumption]
    items: dict[str, dict[str, ItemRule]]  # patch -> item -> rule
    model_changes: tuple[ModelChange, ...] = ()
    incomparable: tuple[Incomparable, ...] = ()
    excluded: tuple[Excluded, ...] = ()
    hero_numbers: dict[str, HeroNumber] = field(default_factory=dict)
