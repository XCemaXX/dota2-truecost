"""Files of src/templates/, which the pages hold inline."""

from pathlib import Path

_TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"


def template(filename: str) -> str:
    return (_TEMPLATES_DIR / filename).read_text(encoding="utf-8")


SHARED_CSS = template("base.css")
COMPACT_CSS = template("compact.css")
