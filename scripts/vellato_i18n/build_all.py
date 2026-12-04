#!/usr/bin/env python3
"""Emit scripts/vellato_i18n/{geo}.json from it_source + locale packs."""
from __future__ import annotations

import json
from pathlib import Path

from it_source import IT, LANDING_KEYS, TY_KEYS
from locale_packs import PACKS

OUT = Path(__file__).parent

SKIP_GLOBAL_REPLACE = frozenset({"cd_h", "cd_m", "cd_s"})


def doc_for(geo: str) -> dict:
    loc = PACKS[geo]
    replacements = sorted(
        [
            [IT[k], loc[k]]
            for k in LANDING_KEYS
            if k in loc and k not in SKIP_GLOBAL_REPLACE and IT[k] != loc[k]
        ],
        key=lambda p: -len(p[0]),
    )
    ty_replacements = sorted(
        [[IT[k], loc[k]] for k in TY_KEYS if k in loc and IT[k] != loc[k]],
        key=lambda p: -len(p[0]),
    )
    out = {
        "replacements": replacements,
        "ty_replacements": ty_replacements,
        "submitting": loc["submitting"],
        "form_note_order": loc["form_note_order"],
        "faq_cash_price": loc["faq_cash_price"],
        "ty_step3": loc["ty_step3"],
    }
    if loc.get("form_btn"):
        out["form_btn"] = loc["form_btn"]
    for key in (
        "form_unavailable",
        "form_submit_error",
        "cookie_text",
        "cookie_accept",
        "cookie_learn",
    ):
        if loc.get(key):
            out[key] = loc[key]
    for key in ("cd_h", "cd_m", "cd_s", "foot_blurb"):
        if loc.get(key):
            out[key] = loc[key]
    return out


def main() -> None:
    for geo in PACKS:
        path = OUT / f"{geo}.json"
        path.write_text(
            json.dumps(doc_for(geo), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print("wrote", path.name)


if __name__ == "__main__":
    main()
