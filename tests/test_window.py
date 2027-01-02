"""Tests for data/window.yaml."""

from pathlib import Path

import pytest

from facts.window import move_window, read_patches


@pytest.fixture
def data(tmp_path: Path) -> Path:
    (tmp_path / "window.yaml").write_text("# note\nprevious: 7.40\ncurrent: 7.41e\n")
    for patch in ("7.40", "7.41b", "7.41e", "7.42", "7.42a"):
        (tmp_path / f"items_{patch}.txt").touch()
        (tmp_path / f"units_{patch}.json").touch()
        (tmp_path / f"stat_block_{patch}.json").touch()
        (tmp_path / f"heroes_{patch}.json").touch()
        (tmp_path / f"neutral_items_{patch}.txt").touch()
        (tmp_path / f"units_neutral_{patch}.json").touch()
    return tmp_path


def test_move_window(data: Path):
    assert read_patches(data) == ("7.40", "7.41e")
    move_window("7.42", data)
    move_window("7.42a", data)
    assert read_patches(data) == ("7.42", "7.42a")
    moved = (data / "window.yaml").read_text()
    assert moved == "# note\nprevious: 7.42\ncurrent: 7.42a\n"
    move_window("7.42a", data)
    assert (data / "window.yaml").read_text() == moved


@pytest.mark.parametrize("version", ["7.40", "7.41b", "7.41"])
def test_window_never_moves_back(data: Path, version: str):
    with pytest.raises(ValueError, match="moves only forward"):
        move_window(version, data)
    assert read_patches(data) == ("7.40", "7.41e")


@pytest.mark.parametrize(
    "missing",
    [
        *("items_7.42.txt", "units_7.42.json", "stat_block_7.42.json", "heroes_7.42.json"),
        *("neutral_items_7.42.txt", "units_neutral_7.42.json"),
    ],
)
def test_window_stays_when_a_file_is_missing(data: Path, missing: str):
    (data / missing).unlink()
    with pytest.raises(FileNotFoundError, match=missing):
        move_window("7.42", data)
    assert read_patches(data) == ("7.40", "7.41e")
