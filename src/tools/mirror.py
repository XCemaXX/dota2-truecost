"""
Access to github.com/dotabuff/d2vpkr, a mirror of the game files.

The mirror keeps only the newest patch on master; an older patch needs a commit in `ref`.
"""

import argparse
import logging
import sys
from typing import Any

import requests

from facts.valve import parse_kv
from facts.window import DATA_DIR, read_patches

MIRROR_URL = "https://raw.githubusercontent.com/dotabuff/d2vpkr/{ref}/dota/{path}"
TIMEOUT = 60


def download(path: str, ref: str) -> bytes:
    response = requests.get(MIRROR_URL.format(ref=ref, path=path), timeout=TIMEOUT)
    response.raise_for_status()
    return bytes(response.content)


def parse_vdf(text: str) -> dict[str, Any]:
    root, _ = parse_kv(text)
    return root


def require_patch(version: str, ref: str) -> None:
    """The mirror has no patch label, so items.txt proves which patch it holds."""
    local_items = DATA_DIR / f"items_{version}.txt"
    if download("scripts/npc/items.txt", ref) != local_items.read_bytes():
        sys.exit(f"Mirror at {ref!r} is not patch {version}: items.txt differs")


def parse_args(description: str) -> argparse.Namespace:
    _, active = read_patches()
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--version", default=active, help=f"patch version (default: {active})")
    parser.add_argument("--ref", default="master", help="branch or commit of the mirror")
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    return parser.parse_args()
