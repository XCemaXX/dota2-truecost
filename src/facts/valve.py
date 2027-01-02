"""Items of a patch with source lines, and the list of changes between two patches."""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path
from typing import Any

# Fields outside AbilityValues that need a role in the rule, as any other key.
TRACKED_FIELDS = (
    "AbilityCooldown",
    "AbilityManaCost",
    "AbilityHealthCost",
    "AbilityChannelTime",
    "AbilityDuration",
    "AbilityDamage",
    "AbilityCharges",
    "AbilityChargeRestoreTime",
    "ItemInitialCharges",
)
# A formula can read them, they need no role.
READABLE_FIELDS = ("AbilityCastRange", "AbilityCastPoint", "ItemCost")

NOT_IN_SHOP_FLAGS = (
    "ItemRecipe",
    "IsObsolete",
    "ItemIsNeutralActiveDrop",
    "ItemIsNeutralPassiveDrop",
)

_TOKEN = re.compile(r'\s+|//[^\n]*|"((?:[^"\\]|\\.)*)"|([{}])')


@dataclass(frozen=True)
class KeyValue:
    name: str
    value: float | None  # None: the text in the file is not a number
    flags: dict[str, str]
    line: int
    needs_role: bool


@dataclass(frozen=True)
class Item:
    id: str
    cost: int
    keys: dict[str, KeyValue]
    fields: dict[str, Any]  # the whole block of the file
    line: int

    @property
    def drops_on_death(self) -> bool:
        return self.fields.get("ItemKillable") == "0"

    @property
    def in_shop(self) -> bool:
        return self.cost > 0 and not any(self.fields.get(f) == "1" for f in NOT_IN_SHOP_FLAGS)


@dataclass(frozen=True)
class PatchData:
    patch: str
    file: str
    blocks: dict[str, Any]
    lines: dict[tuple[str, ...], int]

    @cached_property
    def items(self) -> dict[str, Item]:
        return {
            name: _build_item(name, block, self.lines)
            for name, block in self.blocks.items()
            if isinstance(block, dict)
        }


def parse_kv(text: str) -> tuple[dict[str, Any], dict[tuple[str, ...], int]]:
    """Nested blocks of a Valve KeyValue file, and the line of every key path."""
    root: dict[str, Any] = {}
    lines: dict[tuple[str, ...], int] = {}
    stack = [root]
    path: list[str] = []
    key: str | None = None
    line, pos = 1, 0
    while pos < len(text):
        token = _TOKEN.match(text, pos)
        if token is None:
            # Valve files have stray characters.
            pos += 1
            continue
        if token.group(1) is not None:
            if key is None:
                key = token.group(1)
                lines[(*path, key)] = line
            else:
                stack[-1][key] = token.group(1)
                key = None
        elif token.group(2) == "{":
            if key is None:
                raise ValueError(f"block without a name at line {line}")
            stack[-1][key] = {}
            stack.append(stack[-1][key])
            path.append(key)
            key = None
        elif token.group(2) == "}":
            if len(stack) == 1:
                break
            stack.pop()
            path.pop()
            key = None
        line += token.group(0).count("\n")
        pos = token.end()
    return root, lines


def _number(text: str, level: int) -> float | None:
    """`text` holds one value, or one value per item level."""
    parts = text.split()
    try:
        return float(parts[min(level, len(parts) - 1)])
    except (ValueError, IndexError):
        return None


def _build_item(item_id: str, block: dict[str, Any], lines: dict[tuple[str, ...], int]) -> Item:
    level = int(block.get("ItemBaseLevel", 1)) - 1
    path = ("DOTAAbilities", item_id)
    keys = {}
    for name in (*TRACKED_FIELDS, *READABLE_FIELDS):
        if name in block:
            line = lines[(*path, name)]
            keys[name] = KeyValue(
                name, _number(block[name], level), {}, line, name in TRACKED_FIELDS
            )
    for name, raw in block.get("AbilityValues", {}).items():
        flags = {k: str(v) for k, v in raw.items() if k != "value"} if isinstance(raw, dict) else {}
        text = raw.get("value", "") if isinstance(raw, dict) else raw
        line = lines[(*path, "AbilityValues", name)]
        keys[name] = KeyValue(name, _number(text, level), flags, line, True)
    return Item(item_id, int(block.get("ItemCost") or 0), keys, block, lines[path])


def load_patch(data_dir: Path, patch: str) -> PatchData:
    path = data_dir / f"items_{patch}.txt"
    root, lines = parse_kv(path.read_text(encoding="utf-8"))
    return PatchData(patch, f"{data_dir.name}/{path.name}", root["DOTAAbilities"], lines)


@dataclass(frozen=True)
class Change:
    """One change made by Valve. `kind` is item / key / value / flag / field."""

    item: str
    kind: str
    name: str
    old: str | None  # None: absent in the old patch
    new: str | None  # None: absent in the new patch


def _show(key: KeyValue | None) -> str | None:
    if key is None:
        return None
    return "not a number" if key.value is None else f"{key.value:g}"


def changes(old: PatchData, new: PatchData, item_id: str) -> list[Change]:
    a, b = old.items.get(item_id), new.items.get(item_id)
    if a is None or b is None:
        costs = [None if x is None else str(x.cost) for x in (a, b)]
        return [Change(item_id, "item", item_id, *costs)] if a or b else []
    out = []
    for name in dict.fromkeys([*b.keys, *a.keys]):
        x, y = a.keys.get(name), b.keys.get(name)
        if _show(x) != _show(y):
            out.append(Change(item_id, "value" if x and y else "key", name, _show(x), _show(y)))
        if x and y:
            for flag in dict.fromkeys([*y.flags, *x.flags]):
                if x.flags.get(flag) != y.flags.get(flag):
                    out.append(
                        Change(
                            item_id, "flag", f"{name}.{flag}", x.flags.get(flag), y.flags.get(flag)
                        )
                    )
    for name in dict.fromkeys([*b.fields, *a.fields]):
        before, after = a.fields.get(name), b.fields.get(name)
        if name not in (*TRACKED_FIELDS, *READABLE_FIELDS, "AbilityValues") and before != after:
            out.append(
                Change(
                    item_id,
                    "field",
                    name,
                    None if before is None else str(before),
                    None if after is None else str(after),
                )
            )
    return out
