#!/usr/bin/env python3
"""Generate VELLATO landing + thank-you for campaign geos from it/vellato templates."""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from foot_ai_media import patch_ai_media_notice, strip_ai_media_notice

I18N_DIR = Path(__file__).with_name("vellato_i18n")
DOMAIN = "https://shoptrendcrest.com"

OFFERS = {
    "1387": {"geo": "ro", "lang": "ro", "form_lang": "ro", "currency": "RON", "price": 389.0},
    "1476": {"geo": "pt", "lang": "pt", "form_lang": "pt", "currency": "EUR", "price": 99.0},
    "1874": {"geo": "sk", "lang": "sk", "form_lang": "sk", "currency": "EUR", "price": 89.0},
    "1875": {"geo": "si", "lang": "sl", "form_lang": "si", "currency": "EUR", "price": 89.0},
    "1876": {"geo": "hr", "lang": "hr", "form_lang": "hr", "currency": "EUR", "price": 89.0},
    "2409": {"geo": "hu", "lang": "hu", "form_lang": "hu", "currency": "HUF", "price": 31999.0},
    "3176": {"geo": "es", "lang": "es", "form_lang": "es", "currency": "EUR", "price": 89.0},
    "3177": {"geo": "de", "lang": "de", "form_lang": "de", "currency": "EUR", "price": 109.0},
    "3178": {"geo": "lt", "lang": "lt", "form_lang": "lt", "currency": "EUR", "price": 99.0},
    "3179": {"geo": "pl", "lang": "pl", "form_lang": "pl", "currency": "PLN", "price": 399.0},
    "3251": {"geo": "cz", "lang": "cs", "form_lang": "cz", "currency": "CZK", "price": 1999.0},
    "4095": {"geo": "lv", "lang": "lv", "form_lang": "lv", "currency": "EUR", "price": 99.0},
    "1380": {"geo": "gr", "lang": "el", "form_lang": "gr", "currency": "EUR", "price": 94.0},
    "4373": {"geo": "it", "lang": "it", "form_lang": "it", "currency": "EUR", "price": 169.9},
}

LEGACY_FOOT_BLURB = (
    "Prodotti selezionati per casa, giardino e vita quotidiana. "
    "Pagamento alla consegna in 18 paesi europei."
)

GR_FOOTER_IT_EL = (
    ("Gestito da", "Διαχείριση:"),
    ("Stati Uniti", "Ηνωμένες Πολιτείες"),
    ('alt="Chiara B."', 'alt="Μαρία Κ."'),
    ('alt="Paola M."', 'alt="Ελένη Π."'),
    ('alt="Elena R."', 'alt="Άννα Σ."'),
)


def load_network():
    path = Path(__file__).with_name("vellato_network_forms.py")
    spec = importlib.util.spec_from_file_location("vellato_network_forms", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def load_order_form_locale():
    path = Path(__file__).with_name("order_form_locale.py")
    spec = importlib.util.spec_from_file_location("order_form_locale", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def fmt_was(now: float) -> float:
    return round(now * 2, 2)


def fmt_price(amount: float, currency: str) -> tuple[str, str]:
    was = fmt_was(amount)
    if currency == "RON":
        return f"{int(was)} lei", f"{int(amount)} lei"
    if currency == "HUF":
        w, n = int(was), int(amount)

        def huf(x: int) -> str:
            return f"{x:,}".replace(",", "\u00a0") + " Ft"

        return huf(w), huf(n)
    if currency == "CZK":
        w, n = int(was), int(amount)
        return f"{w:,}".replace(",", "\u00a0") + " Kč", f"{n:,}".replace(",", "\u00a0") + " Kč"
    if currency == "PLN":
        return f"{int(was)} zł", f"{int(amount)} zł"
    if currency == "EUR":

        def eur(x: float) -> str:
            if abs(x - round(x)) < 0.01:
                return f"{int(round(x))}\u00a0€"
            return f"{x:.2f}".replace(".", ",") + "\u00a0€"

        return eur(was), eur(amount)
    raise ValueError(currency)


def render_form(offer_id: str, ty_url: str, form_lang: str, btn: str, form_note: str, net_mod, ofl_mod) -> str:
    fields = ofl_mod.render_adrice_fields(form_lang, indent="        ")
    meta = net_mod.FORMS[offer_id]
    has_network = bool(meta.get("lp") and meta.get("key"))
    action = net_mod.ACTION if has_network else "#"
    submit_type = "submit" if has_network else "button"
    script_line = (
        f'        <script src="{net_mod.SCRIPT}" async></script>\n'
        if has_network
        else ""
    )
    return f"""        <form class="tm-order-form" action="{action}" method="post">
{fields}
        <input name="uid" type="hidden" value="{net_mod.UID}" />
        <input name="offer" type="hidden" value="{offer_id}" />
        <input name="lp" type="hidden" value="{meta['lp']}" />
        <input name="subid" id="subid" type="hidden" value="" />
        <input name="thankyoupage" type="hidden" value="{ty_url}"/>
        <input name="webhook" type="hidden" value="{net_mod.WEBHOOK}"/>
        <input name="_key" type="hidden" value="{meta['key']}" />

        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="{submit_type}">{btn}</button>
        </div>
{script_line}      </form>
        <p class="form-note">{form_note}</p>"""


def apply_replacements(html: str, pairs: list[list[str]]) -> str:
    for old, new in sorted(pairs, key=lambda p: -len(p[0])):
        if old and old in html:
            html = html.replace(old, new)
    return html


def patch_gr_footer_strings(html: str) -> str:
    for old, new in GR_FOOTER_IT_EL:
        html = html.replace(old, new)
    return html


def patch_countdown_labels(html: str, loc: dict) -> str:
    for elem_id, key in (("cd-h", "cd_h"), ("cd-m", "cd_m"), ("cd-s", "cd_s")):
        label = loc.get(key)
        if not label:
            continue
        html = re.sub(
            rf'(<div class="num" id="{elem_id}">[^<]*</div><div class="lbl">)[^<]*(</div>)',
            rf"\1{label}\2",
            html,
            count=1,
        )
    return html


def patch_foot_blurb(html: str, loc: dict) -> str:
    blurb = loc.get("foot_blurb")
    if not blurb:
        return html
    if LEGACY_FOOT_BLURB in html:
        html = html.replace(LEGACY_FOOT_BLURB, blurb)
    ty_blurb = loc.get("foot_ty_blurb", blurb)
    html = html.replace(
        '<p style="margin-top:1rem;max-width:340px">Prodotti selezionati per casa, giardino e vita quotidiana. Pagamento alla consegna in 18 paesi europei.</p>',
        f'<p style="margin-top:1rem;max-width:340px">{ty_blurb}</p>',
    )
    return html


def patch_site_config_landing(html: str, cfg: dict, offer_id: str, ty_url: str, net_mod, loc: dict) -> str:
    geo = cfg["geo"]
    slug = f"vellato-{offer_id}"
    meta = net_mod.FORMS[offer_id]
    has_network = bool(meta.get("lp") and meta.get("key"))

    def js_str(s: str) -> str:
        return s.replace("\\", "\\\\").replace("'", "\\'")

    form_endpoint = net_mod.ACTION if has_network else ""
    cookie_text = js_str(loc.get("cookie_text", IT_COOKIE_DEFAULT))
    cookie_accept = js_str(loc.get("cookie_accept", "Accetta"))
    cookie_learn = js_str(loc.get("cookie_learn", "Maggiori informazioni"))
    submitting = js_str(loc.get("submitting", "Invio in corso..."))
    block = f"""window.SITE_CONFIG = {{
  GEO: '{geo}',
  PRODUCT_SLUG: '{slug}',
  CURRENCY: '{cfg["currency"]}',
  PRICE: {cfg["price"]},
  OFFER_NAME: 'VELLATO {geo.upper()} #{offer_id}',
  LP_ID: '{geo}-{slug}-v1',
  THANKYOU_URL: '{ty_url}',
  FORM_OFFER: '{offer_id}',
  FORM_LP: '{meta["lp"]}',
  FORM_UID: '{net_mod.UID}',
  FORM_WEBHOOK: '{net_mod.WEBHOOK}',
  FORM_KEY: '{meta["key"]}',
  FORM_ENDPOINT: '{form_endpoint}',
  SUBMITTING_LABEL: '{submitting}',
  FORM_UNAVAILABLE_MSG: '{js_str(loc.get("form_unavailable", "Invio temporaneamente non disponibile."))}',
  FORM_SUBMIT_ERROR_MSG: '{js_str(loc.get("form_submit_error", "Invio non riuscito. Riprova più tardi."))}',
  COOKIE_TEXT: '{cookie_text}',
  COOKIE_ACCEPT: '{cookie_accept}',
  COOKIE_LEARN: '{cookie_learn}'"""
    html = re.sub(r"window\.SITE_CONFIG = \{[\s\S]*?\};", block.rstrip() + "\n};", html, count=1)
    return html


IT_COOKIE_DEFAULT = (
    "Utilizziamo cookie tecnici e di terze parti per migliorare la navigazione e per analisi statistiche."
)


def patch_landing(html: str, offer_id: str, cfg: dict, loc: dict, net_mod, ofl_mod) -> str:
    geo = cfg["geo"]
    slug = f"vellato-{offer_id}"
    base = f"{DOMAIN}/{geo}/{slug}/"
    ty_url = base + "thank-you/"
    was_s, now_s = fmt_price(cfg["price"], cfg["currency"])

    html = html.replace('lang="it"', f'lang="{cfg["lang"]}"', 1)
    html = apply_replacements(html, loc.get("replacements", []))
    html = patch_countdown_labels(html, loc)
    html = patch_foot_blurb(html, loc)
    html = patch_ai_media_notice(html, cfg["lang"], loc)

    html = re.sub(
        r'<link rel="canonical" href="[^"]+">',
        f'<link rel="canonical" href="{base}">',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta property="og:url" content="[^"]+">',
        f'<meta property="og:url" content="{base}">',
        html,
        count=1,
    )

    html = re.sub(
        r'<span class="was">[^<]+</span>\s*<span class="now">[^<]+</span>',
        f'<span class="was">{was_s}</span><span class="now">{now_s}</span>',
        html,
        count=0,
    )

    form_note_order = loc.get("form_note_order", loc.get("form_note_hero", ""))
    btn = net_mod.FORMS[offer_id]["btn"]
    if loc.get("form_btn"):
        btn = loc["form_btn"]
    form_html = render_form(offer_id, ty_url, cfg["form_lang"], btn, form_note_order, net_mod, ofl_mod)
    html = re.sub(
        r'<form class="tm-order-form order-form"[\s\S]*?</form>',
        form_html,
        html,
        count=1,
    )

    html = patch_site_config_landing(html, cfg, offer_id, ty_url, net_mod, loc)

    html = html.replace("https://shoptrendcrest.com/it/vellato/thank-you.html", ty_url)
    html = html.replace('href="/it/', f'href="/{geo}/')

    faq_price = loc.get("faq_cash_price", now_s.replace("\u00a0", " "))
    html = html.replace("74 €", faq_price)
    html = html.replace("74€", faq_price.replace(" ", ""))

    html = re.sub(
        r'<h1 class="h1-desktop-only">[\s\S]*?</h1>\s*',
        "",
        html,
        count=1,
    )
    html = html.replace('<h1 class="h1-mobile-only">', '<h1 class="granvello-h1">', 1)

    if geo == "gr":
        html = patch_gr_footer_strings(html)

    if geo != "it":
        html = html.replace("GRANVELLO™", "VELLATO™")
        html = re.sub(r"(?<![/\w-])GRANVELLO(?![/\w-])", "VELLATO", html)

    return html


def patch_thank_you(html: str, offer_id: str, cfg: dict, loc: dict, net_mod, cpa: float) -> str:
    geo = cfg["geo"]
    slug = f"vellato-{offer_id}"
    ty_url = f"{DOMAIN}/{geo}/{slug}/thank-you/"
    _, now_s = fmt_price(cfg["price"], cfg["currency"])
    price_paren = now_s.replace("\u00a0", " ")

    html = html.replace('lang="it"', f'lang="{cfg["lang"]}"', 1)
    html = apply_replacements(html, loc.get("ty_replacements", []))
    html = apply_replacements(html, loc.get("replacements", []))
    html = patch_countdown_labels(html, loc)
    html = patch_foot_blurb(html, loc)

    html = re.sub(
        r'<link rel="canonical" href="[^"]+">',
        f'<link rel="canonical" href="{ty_url}">',
        html,
        count=1,
    )

    html = re.sub(
        r"GEO: 'it'",
        f"GEO: '{geo}'",
        html,
    )
    html = re.sub(
        r"CURRENCY: 'EUR'",
        f"CURRENCY: '{cfg['currency']}'",
        html,
        count=1,
    )
    html = re.sub(
        r"PRICE: 74\.00",
        f"PRICE: {cfg['price']}",
        html,
        count=1,
    )
    html = re.sub(
        r"'value': 17\.0",
        f"'value': {cpa}",
        html,
        count=1,
    )

    html = html.replace("PRODUCT_SLUG: 'vellato'", f"PRODUCT_SLUG: '{slug}'")
    html = html.replace(
        "OFFER_NAME: 'VELLATO IT'",
        f"OFFER_NAME: 'VELLATO {geo.upper()} #{offer_id}'",
    )

    if loc.get("ty_step3"):
        html = re.sub(
            r"<li>Ricevi VELLATO™ a casa e <strong>paghi 74 € al corriere</strong></li>",
            f"<li>{loc['ty_step3']}</li>",
            html,
            count=1,
        )
    else:
        html = html.replace("74 €", price_paren)

    html = html.replace('href="/it/', f'href="/{geo}/')

    if loc.get("cookie_text"):
        html = html.replace(
            "COOKIE_TEXT: 'Utilizziamo cookie tecnici e di terze parti per migliorare la navigazione e per analisi statistiche.',\n  COOKIE_ACCEPT: 'Accetta',\n  COOKIE_LEARN: 'Maggiori informazioni'",
            f"COOKIE_TEXT: '{loc['cookie_text']}',\n  COOKIE_ACCEPT: '{loc.get('cookie_accept', 'Accetta')}',\n  COOKIE_LEARN: '{loc.get('cookie_learn', 'Maggiori informazioni')}'",
        )
    if geo == "gr":
        html = patch_gr_footer_strings(html)
    return strip_ai_media_notice(html)


def load_locale(offer_id: str) -> dict:
    cfg = OFFERS[offer_id]
    path = I18N_DIR / f"{cfg['geo']}.json"
    if not path.is_file():
        raise FileNotFoundError(path)
    return json.loads(path.read_text(encoding="utf-8"))


def main(only: set[str] | None = None) -> None:
    net_mod = load_network()
    ofl_mod = load_order_form_locale()
    it_lp = (ROOT / "it/vellato/index.html").read_text(encoding="utf-8")
    it_ty = (ROOT / "it/vellato/thank-you.html").read_text(encoding="utf-8")

    for offer_id, cfg in OFFERS.items():
        if only and offer_id not in only:
            continue
        loc = load_locale(offer_id)
        geo = cfg["geo"]
        slug = f"vellato-{offer_id}"
        out_lp = ROOT / geo / slug / "index.html"
        out_ty = ROOT / geo / slug / "thank-you" / "index.html"
        out_lp.parent.mkdir(parents=True, exist_ok=True)
        out_ty.parent.mkdir(parents=True, exist_ok=True)

        lp = patch_landing(it_lp, offer_id, cfg, loc, net_mod, ofl_mod)
        ty = patch_thank_you(it_ty, offer_id, cfg, loc, net_mod, net_mod.CPA.get(offer_id, 16.0))

        out_lp.write_text(lp, encoding="utf-8")
        out_ty.write_text(ty, encoding="utf-8")
        was_s, now_s = fmt_price(cfg["price"], cfg["currency"])
        print(f"OK {geo}/{slug}/  {now_s} (was {was_s})  ty={out_ty.relative_to(ROOT)}")


if __name__ == "__main__":
    only = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    main(only)
