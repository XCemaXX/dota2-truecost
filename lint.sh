#!/usr/bin/env bash
set -e

echo "=== black --check ==="
uv run black --check src/ tests/ analyse_patch.py

echo "=== isort --check ==="
uv run isort --check src/ tests/ analyse_patch.py

echo "=== mypy ==="
uv run mypy src/ --ignore-missing-imports

echo "=== pytest ==="
uv run python -m pytest tests/ -v

echo "=== All checks passed ==="

# uv run black src/ tests/ analyse_patch.py
# uv run isort src/ tests/ analyse_patch.py
