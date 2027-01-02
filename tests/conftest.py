"""Pytest fixtures. `effective_costs` needs a build before the tests."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


@pytest.fixture(scope="session")
def project_root() -> Path:
    return Path(__file__).parent.parent


@pytest.fixture(scope="session")
def effective_costs(project_root: Path) -> list:
    path = project_root / "output" / "effective_costs.json"
    return list(json.loads(path.read_text("utf-8")))
