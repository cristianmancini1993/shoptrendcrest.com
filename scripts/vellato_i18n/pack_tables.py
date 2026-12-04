# -*- coding: utf-8 -*-
"""VELLATO per-geo copy (all it_source keys). Built from granvello packs + overrides."""
from __future__ import annotations

import json
from pathlib import Path

from it_source import IT

HUB_PACK = (
    Path(__file__).resolve().parents[3]
    / "shoptrendcrest.com"
    / "scripts"
    / "granvello_i18n"
    / "pack_data"
)
PATCH_DIR = Path(__file__).parent / "patches"


def _granvello_it():
    import importlib.util

    p = HUB_PACK.parent / "it_source.py"
    spec = importlib.util.spec_from_file_location("g_it", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.IT


def _load_patch(geo: str) -> dict:
    path = PATCH_DIR / f"{geo}.json"
    if not path.is_file():
        raise FileNotFoundError(path)
    return json.loads(path.read_text(encoding="utf-8"))


def build_table(geo: str) -> dict:
    gpack = json.loads((HUB_PACK / f"{geo}.json").read_text(encoding="utf-8"))
    git = _granvello_it()
    patch = _load_patch(geo)
    out: dict[str, str] = {}
    for k in IT:
        if k in patch:
            out[k] = patch[k]
        elif k in git and IT[k] == git[k] and k in gpack:
            out[k] = gpack[k]
        elif k in gpack:
            out[k] = gpack[k]
        else:
            raise KeyError(f"{geo}: missing copy for {k}")
    return out


def table_for(geo: str) -> dict:
    return build_table(geo)
