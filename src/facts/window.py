"""The two patches that the rules describe."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from facts.heroes import Heroes, load_heroes
from facts.patches import DATA_DIR, order
from facts.valve import PatchData, load_patch

WINDOW_FILE = "window.yaml"


@dataclass(frozen=True)
class Window:
    previous: PatchData
    current: PatchData
    heroes: Heroes

    @property
    def patches(self) -> tuple[str, str]:
        return self.previous.patch, self.current.patch

    def data(self, patch: str) -> PatchData:
        return {self.previous.patch: self.previous, self.current.patch: self.current}[patch]


def read_patches(data_dir: Path = DATA_DIR) -> tuple[str, str]:
    """Names of the previous and the current patch."""
    path = data_dir / WINDOW_FILE
    # BaseLoader keeps text: as a number, patch 7.50 would become 7.5.
    names = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    if not isinstance(names, dict) or set(names) != {"previous", "current"}:
        raise ValueError(f"{path}: write two fields, 'previous' and 'current'")
    if names["previous"] == names["current"]:
        raise ValueError(f"{path}: 'previous' and 'current' are the same patch")
    return names["previous"], names["current"]


def move_window(version: str, data_dir: Path = DATA_DIR) -> None:
    """Make `version` current and the old current patch previous. A repeated call changes nothing."""
    _, current = read_patches(data_dir)
    if version == current:
        return
    if order(version) < order(current):
        # The rules describe the new patches only, and the old pages are published for good.
        raise ValueError(f"{version} is older than {current}, the window moves only forward")
    for name in (
        f"items_{version}.txt",
        f"units_{version}.json",
        f"stat_block_{version}.json",
        f"heroes_{version}.json",
        f"neutral_items_{version}.txt",
        f"units_neutral_{version}.json",
    ):
        if not (data_dir / name).exists():
            fix = f"`uv run python -m tools.fetch_units --version {version}` from src/ writes the units, the stat block and the neutral items"
            fix += ", tools.fetch_heroes writes the heroes"
            raise FileNotFoundError(f"no {data_dir / name}; {fix}")
    path = data_dir / WINDOW_FILE
    text = path.read_text(encoding="utf-8")
    for name, patch in (("previous", current), ("current", version)):
        text = re.sub(rf"(?m)^{name}:.*$", f"{name}: {patch}", text)
    path.write_text(text, encoding="utf-8")


def load_window(data_dir: Path = DATA_DIR) -> Window:
    previous, current = read_patches(data_dir)
    return Window(
        load_patch(data_dir, previous),
        load_patch(data_dir, current),
        load_heroes(data_dir, (previous, current)),
    )
