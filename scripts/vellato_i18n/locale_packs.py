# -*- coding: utf-8 -*-
"""Per-geo translated strings (all keys from it_source.IT)."""
from __future__ import annotations

import json
from pathlib import Path

_PACK_DIR = Path(__file__).parent / "pack_data"


def _load(geo: str) -> dict:
    return json.loads((_PACK_DIR / f"{geo}.json").read_text(encoding="utf-8"))


PACKS = {p.stem: _load(p.stem) for p in _PACK_DIR.glob("*.json")}
