# -*- coding: utf-8 -*-
"""Clone it/vellato/ → it/risoli-4373/ (identical VELLATO™ / GRANVELLO™; offer #4373 + price)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://shoptrendcrest.com"
LP_PATH = f"{DOMAIN}/it/vellato/"
TY = f"{DOMAIN}/it/vellato/thank-you.html"
PRICE_SHOW = "169,90 €"
PRICE_NUM = "169.9"


def clone_landing() -> str:
    html = (ROOT / "it/vellato/index.html").read_text(encoding="utf-8")

    html = html.replace('lang="it"', 'lang="it-IT"', 1)
    html = html.replace(
        "https://shoptrendcrest.com/it/vellato/",
        LP_PATH,
    )
    html = re.sub(
        r'<meta name="description" content="[^"]*">',
        '<meta name="description" content="Rivestimento consumato? Il cibo ne risente. GRANVELLO™: 9 pezzi senza PTFE né PFOA, 169,90 €. Paghi solo alla consegna in Italia.">',
        html,
        count=1,
    )

    site_cfg = f"""window.SITE_CONFIG = {{
  GEO: 'it',
  PRODUCT_SLUG: 'risoli-4373',
  CURRENCY: 'EUR',
  PRICE: {PRICE_NUM},
  OFFER_NAME: 'Risolì IT #4373',
  LP_ID: 'it-risoli-4373',
  FORM_UID: '019fd3ba-5142-7ab3-b965-8163a326c7f9',
  FORM_OFFER: '4373',
  FORM_LP: '4413',
  FORM_KEY: 'a0dd47dd694477be3a228c4b7c62eee06108e06c',
  FORM_WEBHOOK: 'https://hook.eu2.make.com/jjsjp6cl5zj8fq7pehjniq4edokmpbvx',
  FORM_ENDPOINT: 'https://offers.adricenetwork.com/forms/html/',
  THANKYOU_URL: '{TY}',
  SUBMITTING_LABEL: 'Invio in corso...',
  FORM_BLOCKED_MSG: 'Le richieste online per questa offerta sono temporaneamente non disponibili. Scrivi a info@shoptrendcrest.com.',
  COOKIE_TEXT: 'Utilizziamo cookie tecnici e di terze parti per migliorare la navigazione e per analisi statistiche.',
  COOKIE_ACCEPT: 'Accetta',
  COOKIE_LEARN: 'Maggiori informazioni'
}};"""
    html = re.sub(r"window\.SITE_CONFIG = \{[\s\S]*?\};", site_cfg, html, count=1)

    html = html.replace(
        '<body class="noreva-lp granvello-lp">',
        '<body class="noreva-lp granvello-lp cendora-lp">',
    )

    html = html.replace(
        '<div class="topbar">🔥 9 PEZZI AL PREZZO DI UNA PADELLA · −50% · PAGAMENTO ALLA CONSEGNA 🔥</div>',
        f'<div class="topbar">🔥 9 PEZZI AL PREZZO DI UNA PADELLA · {PRICE_SHOW} · PAGAMENTO ALLA CONSEGNA 🔥</div>',
    )

    html = html.replace("74 €", PRICE_SHOW)
    html = html.replace("74€", PRICE_SHOW.replace(" ", ""))
    html = html.replace("poco più di 8 € l'uno", "circa 19 € l'uno")

    price_single = f'<div class="price-block"><span class="now">{PRICE_SHOW}</span></div>'
    html = re.sub(
        r'<div class="price-block"[^>]*><span class="was">[^<]+</span><span class="now">[^<]+</span><span class="pct">[^<]+</span></div>',
        price_single,
        html,
    )

    html = html.replace(
        "⏰ La promo −50% termina tra",
        "⏰ L'offerta termina tra",
    )

    form = """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post" lang="it" data-cendora-fields="3" data-cendora-blocked-msg="Le richieste online per questa offerta sono temporaneamente non disponibili. Scrivi a info@shoptrendcrest.com.">
        <label for="name">Nome e cognome*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Mario Rossi" required><br>
        <label for="tel">Telefono*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="+39 333 123 4567" required><br>
        <label for="street-address">Indirizzo di consegna*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Via Roma 15, 20121 Milano" required><br>
        <input name="uid" type="hidden" value="019fd3ba-5142-7ab3-b965-8163a326c7f9">
        <input name="offer" type="hidden" value="4373">
        <input name="lp" type="hidden" value="4413">
        <input name="subid" id="subid" type="hidden" value="">
        <input name="thankyoupage" type="hidden" value="https://shoptrendcrest.com/it/risoli-4373/thank-you/">
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/jjsjp6cl5zj8fq7pehjniq4edokmpbvx">
        <input name="_key" type="hidden" value="a0dd47dd694477be3a228c4b7c62eee06108e06c">
        <p class="form-blocked-msg" role="alert" hidden style="color:#b91c1c;text-align:center;margin-top:12px;font-weight:600;line-height:1.45;">Le richieste online per questa offerta sono temporaneamente non disponibili. Scrivi a info@shoptrendcrest.com.</p>
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit" class="cta-btn">INVIO RICHIESTA →</button>
        </div>
        <p class="form-note">🔒 Contrassegno · Reso entro 30 giorni</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>"""
    html = re.sub(
        r"<form class=\"tm-order-form order-form\"[\s\S]*?</form>",
        form,
        html,
        count=1,
    )

    html = html.replace(
        '<script src="/assets/js/noreva-landing.js" defer></script>',
        '<script src="/assets/js/cendora-order-form.js" defer></script>\n<script src="/assets/js/noreva-landing.js" defer></script>',
    )

    return html


def clone_thankyou() -> str:
    html = (ROOT / "it/vellato/thank-you.html").read_text(encoding="utf-8")
    html = html.replace('lang="it"', 'lang="it-IT"', 1)
    html = html.replace(
        "https://shoptrendcrest.com/it/vellato/thank-you.html",
        TY,
    )
    html = re.sub(
        r"window\.SITE_CONFIG = \{[\s\S]*?\};",
        f"""window.SITE_CONFIG = {{
  GEO: 'it',
  PRODUCT_SLUG: 'risoli-4373',
  CURRENCY: 'EUR',
  PRICE: {PRICE_NUM},
  OFFER_NAME: 'Risolì IT #4373',
  META_PIXEL_ID: '',
  GOOGLE_TAG_ID: '',
  GOOGLE_ADS_CONVERSION_ID: '',
  TY_CONVERSION_LABEL: '',
  COOKIE_TEXT: 'Utilizziamo cookie tecnici e di terze parti per migliorare la navigazione e per analisi statistiche.',
  COOKIE_ACCEPT: 'Accetta',
  COOKIE_LEARN: 'Maggiori informazioni'
}};""",
        html,
        count=1,
    )
    html = html.replace("'value': 17.0", "'value': 25.0")
    html = html.replace("74 €", PRICE_SHOW)
    return html


def main() -> None:
    lp = ROOT / "it/risoli-4373/index.html"
    ty = ROOT / "it/risoli-4373/thank-you/index.html"
    ty.parent.mkdir(parents=True, exist_ok=True)
    lp.write_text(clone_landing(), encoding="utf-8")
    ty.write_text(clone_thankyou(), encoding="utf-8")
    print("Wrote", lp, ty)


if __name__ == "__main__":
    main()
