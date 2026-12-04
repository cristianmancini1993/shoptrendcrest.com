#!/usr/bin/env python3
"""CALVOR campaign — detailed local price audit."""

from __future__ import annotations

import re
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
from calvor_campaign_prices import VERIFY_ROWS  # noqa: E402

ROOT = SCRIPTS.parent
WAS = re.compile(r'<span class="was">([^<]+)</span>')
NOW = re.compile(r'<span class="now">([^<]+)</span>')
TY_WAS = re.compile(r'<span class="ty-price-was">([^<]+)</span>')
TY_NOW = re.compile(r'<span class="ty-price-now">([^<]+)</span>')
TY_PAY = re.compile(r'<div class="ty-summary-pay">([^<]+)</div>')
PRICE_JS = re.compile(r"PRICE:\s*([\d.]+)")


def uniq(pattern: re.Pattern[str], html: str) -> str:
    vals = list(dict.fromkeys(pattern.findall(html)))
    return " | ".join(vals) if vals else "—"


def main() -> None:
    print("| GEO | Offer | Now | Was | LP blocks | TY | TY pay | Status |")
    print("|-----|-------|-----|-----|-----------|----|--------|--------|")
    for geo, offer, g, folder, enow, ewas in VERIFY_ROWS:
        lp = (ROOT / g / folder / "index.html").read_text(encoding="utf-8")
        ty = (ROOT / g / folder / "thank-you" / "index.html").read_text(encoding="utf-8")
        blocks = f"{uniq(WAS, lp)} / {uniq(NOW, lp)}"
        ty_p = f"{uniq(TY_WAS, ty)} / {uniq(TY_NOW, ty)}"
        pay_m = TY_PAY.search(ty)
        pay = pay_m.group(1).strip() if pay_m else "—"
        ok = blocks == f"{ewas} / {enow}" and ty_p == f"{ewas} / {enow}" and enow in pay
        print(
            f"| {geo} | {offer} | {enow.replace(chr(160),' ')} | {ewas.replace(chr(160),' ')} | "
            f"{blocks.replace(chr(160),' ')} | {ty_p.replace(chr(160),' ')} | "
            f"{pay.replace(chr(160),' ')} | {'OK' if ok else 'CHECK'} |"
        )


if __name__ == "__main__":
    main()