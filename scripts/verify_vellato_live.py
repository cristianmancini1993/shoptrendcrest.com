# -*- coding: utf-8 -*-
"""Smoke-check 28 published vellato campaign URLs (no form submit)."""
from __future__ import annotations

import re
import sys
import urllib.request

BASE = "https://shoptrendcrest.com"

PAGES = [
    ("it", "4373", "169,90", "Risolì"),
    ("ro", "1387", "389", "VELLATO"),
    ("pt", "1476", "99", "VELLATO"),
    ("sk", "1874", "89", "VELLATO"),
    ("si", "1875", "89", "VELLATO"),
    ("hr", "1876", "89", "VELLATO"),
    ("hu", "2409", "31", "VELLATO"),
    ("es", "3176", "89", "VELLATO"),
    ("de", "3177", "109", "VELLATO"),
    ("lt", "3178", "99", "VELLATO"),
    ("pl", "3179", "399", "VELLATO"),
    ("cz", "3251", "1", "VELLATO"),
    ("lv", "4095", "99", "VELLATO"),
    ("gr", "1380", "94", "VELLATO"),
]

EXTRA = {
    "pl": "44,33",
    "hu": "3 555",
    "gr": "Ένα καλό",
    "de": "Kochgeschirr-Set",
}


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "vellato-verify/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def check(geo: str, oid: str, price_hint: str, brand: str) -> list[str]:
    errs = []
    lp = f"{BASE}/{geo}/vellato-{oid}/"
    ty = f"{lp}thank-you/"
    for label, url in [("lp", lp), ("ty", ty)]:
        try:
            html = fetch(url)
        except Exception as e:
            return [f"{url} FETCH: {e}"]
        if "GRANVELLO" in html:
            errs.append(f"{url}: still has GRANVELLO")
        if brand not in html and label == "lp":
            errs.append(f"{url}: missing brand token {brand!r}")
        if price_hint not in html.replace("\xa0", " "):
            errs.append(f"{url}: missing price hint {price_hint!r}")
        if f"vellato-{oid}" not in html:
            errs.append(f"{url}: missing offer slug vellato-{oid}")
        if label == "lp":
            ty_needle = f"{BASE}/{geo}/vellato-{oid}/thank-you/"
            if ty_needle not in html:
                errs.append(f"{url}: thank-you URL not in page")
        if geo in EXTRA and label == "lp" and EXTRA[geo] not in html:
            errs.append(f"{url}: missing geo copy {EXTRA[geo]!r}")
    return errs


def main() -> int:
    all_errs: list[str] = []
    for row in PAGES:
        all_errs.extend(check(*row))
    if all_errs:
        for e in all_errs:
            print("FAIL", e)
        return 1
    print(f"OK: {len(PAGES) * 2} URLs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
