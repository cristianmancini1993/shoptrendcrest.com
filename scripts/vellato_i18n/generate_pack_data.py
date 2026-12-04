#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build pack_data/*.json from shoptrendcrest granvello packs + VELLATO copy tables."""
from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HUB_PACK = Path(__file__).resolve().parents[3] / "shoptrendcrest.com" / "scripts" / "granvello_i18n" / "pack_data"
OUT = Path(__file__).parent / "pack_data"

sys.path.insert(0, str(Path(__file__).parent))
from it_source import IT  # noqa: E402

GEOS = ("gr", "ro", "pt", "sk", "si", "hr", "hu", "es", "de", "lt", "pl", "cz", "lv")

LANG = {
    "gr": "el", "ro": "ro", "pt": "pt", "sk": "sk", "si": "sl", "hr": "hr", "hu": "hu",
    "es": "es", "de": "de", "lt": "lt", "pl": "pl", "cz": "cs", "lv": "lv",
}

PRICES = {
    "gr": (94.0, "EUR"), "ro": (389.0, "RON"), "pt": (99.0, "EUR"), "sk": (89.0, "EUR"),
    "si": (89.0, "EUR"), "hr": (89.0, "EUR"), "hu": (31999.0, "HUF"), "es": (89.0, "EUR"),
    "de": (109.0, "EUR"), "lt": (99.0, "EUR"), "pl": (399.0, "PLN"), "cz": (1999.0, "CZK"),
    "lv": (99.0, "EUR"),
}

COUNTRY = {
    "gr": "Ελλάδα", "ro": "România", "pt": "Portugal", "sk": "Slovensku", "si": "Sloveniji",
    "hr": "Hrvatskoj", "hu": "Magyarországon", "es": "España", "de": "Deutschland",
    "lt": "Lietuvoje", "pl": "Polsce", "cz": "Česku", "lv": "Latvijā",
}

CITIES = {
    "gr": ("Αθήνα", "Θεσσαλονίκη", "Πάτρα"),
    "ro": ("București", "Cluj-Napoca", "Iași"),
    "pt": ("Lisboa", "Porto", "Coimbra"),
    "sk": ("Bratislava", "Košice", "Prešov"),
    "si": ("Ljubljana", "Maribor", "Celje"),
    "hr": ("Zagreb", "Split", "Rijeka"),
    "hu": ("Budapest", "Debrecen", "Szeged"),
    "es": ("Madrid", "Valencia", "Sevilla"),
    "de": ("Berlin", "Hamburg", "München"),
    "lt": ("Vilnius", "Kaunas", "Klaipėda"),
    "pl": ("Warszawa", "Kraków", "Gdańsk"),
    "cz": ("Praha", "Brno", "Ostrava"),
    "lv": ("Rīga", "Daugavpils", "Liepāja"),
}


def load_git():
    p = HUB_PACK.parent / "it_source.py"
    spec = importlib.util.spec_from_file_location("git", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.IT


def fmt_price(amount: float, currency: str) -> tuple[str, str, str]:
    was = amount * 2
    if currency == "RON":
        return f"{int(was)} lei", f"{int(amount)} lei", f"{int(amount)} lei"
    if currency == "HUF":
        n, w = int(amount), int(was)

        def huf(x: int) -> str:
            return f"{x:,}".replace(",", " ") + " Ft"

        return huf(w), huf(n), huf(n)
    if currency == "CZK":
        n, w = int(amount), int(was)

        def czk(x: int) -> str:
            return f"{x:,}".replace(",", " ") + " Kč"

        return czk(w), czk(n), czk(n)
    if currency == "PLN":
        return f"{int(was)} zł", f"{int(amount)} zł", f"{int(amount)} zł"
    if currency == "EUR":
        def eur(x: float, sp: bool = True) -> str:
            if abs(x - round(x)) < 0.01:
                s = f"{int(round(x))} €"
                return s.replace(" ", "\u00a0") if sp else s
            return f"{x:.2f}".replace(".", ",") + " €"

        return eur(was), eur(amount), eur(amount, False)
    raise ValueError(currency)


def per_unit(price: float, currency: str) -> str:
  if currency == "HUF":
      v = max(1, int(round(price / 9 / 1000)))
      return f"{v} ezer"
  if currency == "PLN":
      return f"{int(round(price / 9))} zł"
  if currency == "CZK":
      return f"{int(round(price / 9))} Kč"
  if currency == "RON":
      return f"{int(round(price / 9))} lei"
  return f"{int(round(price / 9))} €"


def verified_label(geo: str) -> str:
    return {
        "gr": "επαληθευμένη πελάτισσα",
        "ro": "clientă verificată",
        "pt": "cliente verificada",
        "sk": "overená zákazníčka",
        "si": "preverjena stranka",
        "hr": "provjerena kupac",
        "hu": "ellenőrzött vásárló",
        "es": "cliente verificada",
        "de": "verifizierte Kundin",
        "lt": "patvirtinta klientė",
        "pl": "zweryfikowana klientka",
        "cz": "ověřená zákaznice",
        "lv": "verificēts pircējs",
    }[geo]


def vellato_pack(geo: str) -> dict:
    """Return full pack dict for geo (all IT keys + extras)."""
    price, cur = PRICES[geo]
    was_s, now_s, faq_price = fmt_price(price, cur)
    unit = per_unit(price, cur)
    country = COUNTRY[geo]
    c1, c2, c3 = CITIES[geo]
    ver = verified_label(geo)

    # Imported from pack_tables module (per-geo natural copy)
    from pack_tables import table_for  # noqa: WPS433

    data = dict(table_for(geo))
    data["faq_cash_price"] = faq_price
    data["ty_step3"] = data.get("ty_s3", "")
    data["t1_a"] = f"Chiara B. — {c1}, {ver}"
    data["t2_a"] = f"Paola M. — {c2}, {ver}"
    data["t3_a"] = f"Elena R. — {c3}, {ver}"
    data["foot_ty_blurb"] = data.get("foot_ty_blurb", data["foot_blurb"])
    data["form_unavailable"] = data.get(
        "form_unavailable",
        "Invio temporaneamente non disponibile. I dati restano nel modulo.",
    ).replace("shoptrendcrest.com", "shoptrendcrest.com")
    data["ty_img_alt"] = data["ty_img_alt"].replace("shoptrendcrest", "shoptrendcrest")
    return data


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    git = load_git()
    for geo in GEOS:
        pack = vellato_pack(geo)
        missing = set(IT) - set(pack)
        if missing:
            raise SystemExit(f"{geo} missing {sorted(missing)[:5]} ({len(missing)})")
        extra = set(pack) - set(IT) - {
            "faq_cash_price",
            "ty_step3",
            "verified",
            "form_btn",
            "form_unavailable",
            "form_submit_error",
            "form_submit_error",
        }
        if extra:
            raise SystemExit(f"{geo} extra {extra}")
        (OUT / f"{geo}.json").write_text(
            json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
        )
        print("pack", geo, len(pack))


if __name__ == "__main__":
    main()
