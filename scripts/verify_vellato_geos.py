#!/usr/bin/env python3
"""Quick QA for generated VELLATO geo pages."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

OFFERS = {
    "1380": "gr", "1387": "ro", "1476": "pt", "1874": "sk", "1875": "si", "1876": "hr",
    "2409": "hu", "3176": "es", "3177": "de", "3178": "lt", "3179": "pl", "3251": "cz", "4095": "lv",
}

ITALIAN_MARKERS = re.compile(
    r"(Pagamento al corriere|Richiedi il kit|Domande frequenti|INVIO RICHIESTA|"
    r"Una padella buona|SÌ, VOGLIO|Pezzi in promozione|Contrassegno · Reso|"
    r"Richiesta VELLATO™ registrata|Perfetto — stiamo)",
    re.I,
)


def check_offer(offer: str, geo: str) -> dict:
    slug = f"vellato-{offer}"
    lp = ROOT / geo / slug / "index.html"
    ty = ROOT / geo / slug / "thank-you" / "index.html"
    lp_html = lp.read_text(encoding="utf-8")
    ty_html = ty.read_text(encoding="utf-8")
    issues = []
    if ITALIAN_MARKERS.search(lp_html):
        issues.append("Italian snippets on LP")
    if ITALIAN_MARKERS.search(ty_html):
        issues.append("Italian snippets on TY")
    canon_lp = f'https://shoptrendcrest.com/{geo}/{slug}/'
    canon_ty = f'https://shoptrendcrest.com/{geo}/{slug}/thank-you/'
    if canon_lp not in lp_html:
        issues.append("canonical LP mismatch")
    if canon_ty not in ty_html:
        issues.append("canonical TY mismatch")
    for field in ('name="offer"', 'name="lp"', 'name="_key"'):
        if field not in lp_html:
            issues.append(f"missing {field}")
    if 'value=""' not in lp_html and 'offer" type="hidden" value="' in lp_html:
        pass
    if re.search(r'<input[^>]+value="[^"]+"[^>]*(name="name"|id="name")', lp_html):
        issues.append("name field prefilled")
    if f'thankyoupage" type="hidden" value="{canon_ty}"' not in lp_html:
        issues.append("thankyoupage URL")
    if "jjsjp6cl5zj8fq7pehjniq4edokmpbvx" not in lp_html:
        issues.append("webhook")
    was_now = len(re.findall(r'<span class="was">', lp_html))
    if was_now < 2:
        issues.append("price blocks")
    return {"offer": offer, "geo": geo, "issues": issues, "lp": lp, "ty": ty}


def main() -> None:
    for offer, geo in OFFERS.items():
        r = check_offer(offer, geo)
        status = "OK" if not r["issues"] else "FAIL " + "; ".join(r["issues"])
        print(f"{offer} {geo}: {status}")


if __name__ == "__main__":
    main()
