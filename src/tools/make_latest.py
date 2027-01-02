"""
Version management for Dota 2 items data files.

Renames data/items.txt to versioned name and moves data/window.yaml to that patch.

Usage:
    cd src
    uv run python -m tools.make_latest --version "7.40c"
"""

import argparse
import logging
import sys

from facts.window import DATA_DIR, move_window, read_patches

sys.dont_write_bytecode = True

logger = logging.getLogger(__name__)


def make_latest(version: str):
    """Version current items data and update pointers."""
    versioned_name = f"items_{version}.txt"
    versioned_path = DATA_DIR / versioned_name
    items_path = DATA_DIR / "items.txt"

    # Rename items.txt → items_{version}.txt if needed
    if items_path.is_file() and not versioned_path.is_file():
        items_path.rename(versioned_path)
        logger.info("Renamed: data/items.txt → data/%s", versioned_name)
    elif versioned_path.is_file():
        logger.info("Already exists: data/%s", versioned_name)
    else:
        logger.error("ERROR: Neither data/items.txt nor data/%s found", versioned_name)
        sys.exit(1)

    try:
        move_window(version)
    except (ValueError, FileNotFoundError) as e:
        sys.exit(str(e))
    logger.info("Window: %s -> %s", *read_patches())


def main():
    parser = argparse.ArgumentParser(description="Version management for items data")
    parser.add_argument("--version", required=True, help='Patch version (e.g. "7.40c")')
    args = parser.parse_args()
    make_latest(args.version)


if __name__ == "__main__":
    main()
