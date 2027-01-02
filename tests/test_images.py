"""Pictures of items: what is downloaded and what is named as missing."""

from types import SimpleNamespace

import pytest

from facts.neutral import Enchantment, load_tiers
from facts.window import DATA_DIR
from output import common
from pipeline.check import check
from tools import fetch_images


def chunk(kind: bytes, data: bytes) -> bytes:
    return len(data).to_bytes(4, "big") + kind + data + b"crc."


PNG = fetch_images.PNG_START + chunk(b"IDAT", b"pixels") + chunk(b"IEND", b"")


def server(monkeypatch, answers):
    asked = []

    def get(_session, url, timeout):
        name = url.rsplit("/", 1)[1]
        asked.append(name)
        status, content = answers.get(name, (404, b""))

        def raise_for_status():
            if status >= 400:
                raise fetch_images.requests.HTTPError(str(status))

        return SimpleNamespace(
            status_code=status, content=content, raise_for_status=raise_for_status
        )

    monkeypatch.setattr(fetch_images.requests.Session, "get", get)
    return asked


def test_names_an_item_without_a_picture(tmp_path, monkeypatch):
    server(monkeypatch, {"blink.png": (200, PNG)})
    assert fetch_images.fetch(["item_blink", "item_new"], tmp_path) == ["item_new"]
    assert [p.name for p in tmp_path.iterdir()] == ["blink.png"]


def test_drops_editor_data(tmp_path, monkeypatch):
    fat = PNG.replace(chunk(b"IEND", b""), chunk(b"iTXt", b"x" * 1000) + chunk(b"IEND", b""))
    server(monkeypatch, {"blink.png": (200, fat)})
    fetch_images.fetch(["item_blink"], tmp_path)
    assert (tmp_path / "blink.png").read_bytes() == PNG


def test_does_not_download_twice(tmp_path, monkeypatch):
    asked = server(monkeypatch, {"blink.png": (200, PNG)})
    fetch_images.fetch(["item_blink"], tmp_path)
    fetch_images.fetch(["item_blink"], tmp_path)
    assert asked == ["blink.png"]


@pytest.mark.parametrize("answer", [(503, b""), (200, b"<html>"), (200, PNG[:-3])])
def test_a_bad_answer_is_not_a_missing_picture(tmp_path, monkeypatch, answer):
    server(monkeypatch, {"blink.png": answer})
    with pytest.raises((ValueError, fetch_images.requests.HTTPError)):
        fetch_images.fetch(["item_blink"], tmp_path)
    assert not list(tmp_path.iterdir())


def test_tiers_of_the_current_patch():
    tiers = load_tiers(DATA_DIR, "7.42a")
    assert [t.start_minute for t in tiers] == [0, 15, 30, 50]
    assert [len(set(t.artifacts)) for t in tiers] == [12] * 4
    assert len({e for t in tiers for e in t.enchantments}) == 19
    assert tiers[2].enchantments["item_enhancement_greedy"] == Enchantment(1, ("global",))
    assert tiers[2].enchantments["item_enhancement_brawny"] == Enchantment(
        3, ("strength", "agility")
    )


def test_an_item_without_a_picture_keeps_its_place():
    assert common.picture("item_blink").startswith("<img")
    assert common.picture("item_that_nobody_has") == '<span class="picture"></span>'


def test_check_names_items_without_a_picture(tmp_path, monkeypatch, caplog):
    caplog.set_level("INFO")
    assert check()
    assert "no picture" not in caplog.text
    monkeypatch.setattr(common, "IMAGES", tmp_path)
    assert check()
    assert "no picture, run tools.fetch_images: " in caplog.text
    assert "item_blink" in caplog.text
