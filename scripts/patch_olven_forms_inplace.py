#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-embed Adrice forms on all existing olven-{offer} landings (no full regen)."""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from olven_campaign_prices import GEOS, offer_folder  # noqa: E402
from olven_network_forms import FORMS  # noqa: E402


def load_it_strings():
    spec = importlib.util.spec_from_file_location(
        "_olven_it_strings",
        Path(__file__).with_name("_olven_it_strings.py"),
    )
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod.IT_STRINGS


def load_i18n():
    path = Path(__file__).with_name("_olven_i18n.py")
    if not path.is_file():
        return {}
    spec = importlib.util.spec_from_file_location("_olven_i18n", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return getattr(mod, "TRANSLATIONS", {})


def patch_file(path: Path, offer: str, note: str) -> bool:
    html = path.read_text(encoding="utf-8")
    if offer not in FORMS:
        return False
    new_form = FORMS[offer].replace("__OLVEN_FORM_NOTE__", note)
    patched, n = re.subn(
        r'<form class="tm-order-form.*?</form>',
        new_form,
        html,
        count=1,
        flags=re.DOTALL,
    )
    if not n:
        return False
    path.write_text(patched, encoding="utf-8")
    return True


def main() -> None:
    it = load_it_strings()
    tr_all = load_i18n()
    count = 0
    for offer, cfg in GEOS.items():
        folder = offer_folder(offer)
        geo = cfg["geo"]
        lp = ROOT / geo / folder / "index.html"
        if not lp.is_file():
            print(f"SKIP missing {lp}")
            continue
        tr = tr_all.get(cfg.get("tr", geo), it) if offer != "3990" else it
        if isinstance(tr, dict):
            note = tr.get("form_note_form", it.get("form_note_form", ""))
        else:
            note = it.get("form_note_form", "")
        if patch_file(lp, offer, str(note)):
            count += 1
            print(f"OK {geo}/{folder}/")
    print(f"Patched {count} forms.")


if __name__ == "__main__":
    main()