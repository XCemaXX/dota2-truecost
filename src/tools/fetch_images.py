"""
Download item pictures of the current patch from the Valve CDN to docs/images/items/.
Skips pictures that are already there: to get a new drawing, delete the old file first. Names the items without a picture.

Usage:
    cd src
    uv run python -m tools.fetch_images
"""

import logging
import sys
from pathlib import Path

import requests

sys.dont_write_bytecode = True

from facts.neutral import load_tiers
from facts.window import DATA_DIR, read_patches
from tools.fetch_units import shop_item_stats

logger = logging.getLogger(__name__)

IMAGE_URL = "https://cdn.cloudflare.steamstatic.com/apps/dota2/images/dota_react/items/{name}.png"
IMAGES_DIR = DATA_DIR.parent / "docs" / "images" / "items"
PNG_START = b"\x89PNG\r\n\x1a\n"
PICTURE_CHUNKS = (b"IHDR", b"PLTE", b"tRNS", b"gAMA", b"sRGB", b"IDAT", b"IEND")
CHUNK_FRAME = 12  # length, type and checksum around the data
TIMEOUT = 30


def item_ids(patch: str) -> list[str]:
    """Priced shop items and neutral items."""
    ids = set(shop_item_stats(patch))
    for tier in load_tiers(DATA_DIR, patch):
        ids |= {*tier.artifacts, *tier.enchantments}
    return sorted(ids)


def without_metadata(png: bytes) -> bytes:
    """The same pixels. Some pictures of Valve carry megabytes of editor data."""
    out, pos = PNG_START, len(PNG_START)
    while pos < len(png):
        size = int.from_bytes(png[pos : pos + 4], "big")
        chunk = png[pos : pos + size + CHUNK_FRAME]
        if len(chunk) != size + CHUNK_FRAME:
            raise ValueError("the PNG is cut")
        if chunk[4:8] in PICTURE_CHUNKS:
            out += chunk
        pos += len(chunk)
    return out


def fetch(ids: list[str], folder: Path) -> list[str]:
    """Items without a picture on the server. Any other failure stops the run; a new run goes on."""
    folder.mkdir(parents=True, exist_ok=True)
    missing = []
    with requests.Session() as session:
        for item in ids:
            name = item.removeprefix("item_")
            path = folder / f"{name}.png"
            if path.exists():
                continue
            response = session.get(IMAGE_URL.format(name=name), timeout=TIMEOUT)
            if response.status_code == 404:
                missing.append(item)
                continue
            response.raise_for_status()
            if not response.content.startswith(PNG_START):
                raise ValueError(f"{item}: the server sent something that is not a PNG")
            path.write_bytes(without_metadata(response.content))
            logger.info("%s", path.name)
    return missing


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    _, patch = read_patches()
    ids = item_ids(patch)
    missing = fetch(ids, IMAGES_DIR)
    size = sum(path.stat().st_size for path in IMAGES_DIR.glob("*.png"))
    logger.info("%d items, %d kB in %s", len(ids), size // 1000, IMAGES_DIR)
    if missing:
        logger.info("no picture: %s", ", ".join(missing))


if __name__ == "__main__":
    main()
