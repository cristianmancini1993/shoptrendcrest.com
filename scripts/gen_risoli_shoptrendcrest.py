# -*- coding: utf-8 -*-
"""Build it/risoli-4373/ for shoptrendcrest.com from devicegrid Risolì template."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_LP = Path(r"e:\WORK\Landings\devicegridbay.com\it\risoli-4373\index.html")
SRC_TY = Path(r"e:\WORK\Landings\devicegridbay.com\it\risoli-4373\thank-you\index.html")
DOMAIN = "https://shoptrendcrest.com"
WEBHOOK = "https://hook.eu2.make.com/jjsjp6cl5zj8fq7pehjniq4edokmpbvx"
GTAG = "AW-18510622150"
CONV = "AW-18510622150/xfhbCIrl7bUdEMbbxvpE"

FOOTER_LP = """<footer class="site-footer">
  <div class="container">
    <div class="site-footer__top">
      <p class="site-footer__top-meta">shoptrendcrest.com — Offerto da CAPITALADV S.R.L.</p>
    </div>
<div class="site-footer__grid">
      <div>
        <a href="/" class="site-logo">
      <span class="site-logo__text" style="display:inline"><span class="site-logo__text-primary">shoptrendcrest</span><span class="site-logo__text-accent">.com</span></span>
        </a>
        <p class="site-footer__blurb">Prodotti selezionati per casa, giardino e vita quotidiana. Pagamento alla consegna in 18 paesi europei.</p>
        <p class="site-footer__ai-notice" data-ai-disclosure="1">Alcune immagini in questa pagina sono state generate o modificate con intelligenza artificiale e hanno solo scopo illustrativo. Potrebbero non corrispondere fedelmente all’aspetto reale del prodotto, alle dimensioni, ai colori, alle caratteristiche o alle prestazioni.</p>
      </div>
      <div>
        <h4 class="site-footer__heading">Informazioni</h4>
        <ul class="site-footer__list">
          <li><a href="/it/about-us.html">Chi siamo</a></li>
          <li><a href="/it/contact-us.html">Contattaci</a></li>
          <li><a href="/it/privacy-policy.html">Privacy Policy</a></li>
          <li><a href="/it/terms-conditions.html">Termini e Condizioni</a></li>
          <li><a href="/it/cookie-policy.html">Cookie Policy</a></li>
          <li><a href="/it/shipping-policy.html">Politica di spedizione</a></li>
          <li><a href="/it/refund-policy.html">Politica di reso</a></li>
        </ul>
      </div>
      <div>
        <h4 class="site-footer__heading">Contatti</h4>
        <ul class="site-footer__list"><li><a href="mailto:info@shoptrendcrest.com">info@shoptrendcrest.com</a></li>
        </ul>
      </div>
    </div>
        <div class="site-footer__company">
      <p class="site-footer__company-name"><strong>CAPITALADV S.R.L.</strong></p>
      <p class="site-footer__company-line">CORSO BUENOS AIRES 64</p>
      <p class="site-footer__company-line">20124 Milano</p>
      <p class="site-footer__company-line">Italy</p>
    </div>
    <div class="site-footer__bottom">© <span data-year>2026</span> shoptrendcrest.com — Offerto da CAPITALADV S.R.L.. Tutti i diritti riservati.</div>
  </div>
</footer>

<script src="/assets/js/noreva-landing.js" defer></script>
<script>document.querySelectorAll('[data-year]').forEach(function(el){el.textContent=String(new Date().getFullYear());});</script>"""


def patch_lp(html: str) -> str:
    html = html.replace('lang="it"', 'lang="it-IT"', 1)
    html = re.sub(r"AW-18390079985[^'\"]*", GTAG, html)
    html = html.replace("devicegridbay.com", "shoptrendcrest.com")
    html = html.replace("info@devicegridbay.com", "info@shoptrendcrest.com")
    html = html.replace(
        "https://hook.eu2.make.com/g9ciwm64dccc1i2ikjd5rmw8caqkqi55",
        WEBHOOK,
    )
    html = html.replace(
        'href="https://devicegridbay.com/it/risoli-4373/"',
        f'href="{DOMAIN}/it/risoli-4373/"',
    )
    html = re.sub(
        r"<title>[^<]+</title>",
        "<title>Set di pentole Risolì da 9 pezzi — Pagamento alla consegna</title>",
        html,
        count=1,
    )
    html = re.sub(
        r'<meta content="[^"]+" name="description"/>',
        '<meta name="description" content="Risolì™: set da 9 pezzi in alluminio con rivestimento effetto pietra, senza PTFE né PFOA. Gas, induzione, forno e lavastoviglie. 169,90 €, paghi alla consegna in Italia."/>',
        html,
        count=1,
    )
    html = re.sub(
        r'<link href="[^"]+" rel="canonical"/>',
        f'<link rel="canonical" href="{DOMAIN}/it/risoli-4373/">',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta content="[^"]+" property="og:url"/>',
        f'<meta property="og:url" content="{DOMAIN}/it/risoli-4373/">',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta content="https://devicegridbay[^"]+" property="og:image"/>',
        f'<meta property="og:image" content="{DOMAIN}/assets/img/products/aldora/hero.webp?v=20261112"/>',
        html,
        count=1,
    )
    html = html.replace(
        'FORM_WEBHOOK: \'https://hook.eu2.make.com/g9ciwm64dccc1i2ikjd5rmw8caqkqi55\'',
        f"FORM_WEBHOOK: '{WEBHOOK}'",
    )
    html = html.replace(
        f"THANKYOU_URL: 'https://devicegridbay.com/it/risoli-4373/thank-you/'",
        f"THANKYOU_URL: '{DOMAIN}/it/risoli-4373/thank-you/'",
    )
    html = html.replace(
        'value="https://devicegridbay.com/it/risoli-4373/thank-you/"',
        f'value="{DOMAIN}/it/risoli-4373/thank-you/"',
    )

    html = html.replace(
        "🔥 −50% SUI SET DA CUCINA — SOLO OGGI — PAGHI ALLA CONSEGNA · SPEDIZIONE GRATUITA 🔥",
        "🔥 SET RISOLÌ DA 9 PEZZI · 169,90 € · PAGAMENTO ALLA CONSEGNA · SPEDIZIONE IN ITALIA 🔥",
    )
    html = re.sub(
        r'<div class="price-block"><span class="was">[^<]+</span><span class="now">169,90 €</span><span class="pct">[^<]+</span></div>',
        '<div class="price-block"><span class="now">169,90 €</span></div>',
        html,
        count=0,
    )
    html = html.replace("⏰ MUOVITI: il −50% termina tra", "⏰ L'offerta termina tra")
    html = html.replace(
        '<a class="cta-btn" href="#order-form">PAGA ALLA CONSEGNA AL −50% →</a>',
        '<a class="cta-btn" href="#order-form">ORDINA RISOLÌ — 169,90 € ALLA CONSEGNA →</a>',
    )

    html = re.sub(
        r"<h1 class=\"h1-mobile-only\">[\s\S]*?</h1>\s*<h1 class=\"h1-desktop-only\">[\s\S]*?</h1>",
        '<h1 class="h1-mobile-only">Set di pentole Risolì da 9 pezzi</h1>\n<h1 class="h1-desktop-only">Set di pentole Risolì da 9 pezzi</h1>',
        html,
        count=1,
    )

    html = html.replace(
        '<label for="tel">Telefono*</label>',
        '<label for="tel">Telefono*</label>',
    )
    html = html.replace(
        '<label for="street-address">Indirizzo completo per la consegna*</label>',
        '<label for="street-address">Indirizzo di consegna*</label>',
    )
    html = html.replace('placeholder="Giulia Verdi"', 'placeholder="Mario Rossi"')
    html = html.replace('placeholder="+39 347 890 1234"', 'placeholder="+39 333 123 4567"')
    html = html.replace(
        'placeholder="Corso Italia 22, 00198 Roma"',
        'placeholder="Via Roma 15, 20121 Milano"',
    )

    html = re.sub(r"<footer class=\"site-footer\">[\s\S]*?</body>", FOOTER_LP + "\n</body>", html, count=1)

    # normalize meta tags to shoptrendcrest style (optional cleanup)
    html = html.replace('content="info@shoptrendcrest.com" name="contact"', 'name="contact" content="info@shoptrendcrest.com"')
    html = html.replace('defer=""', "defer")
    html = html.replace("required=\"\"", "required")
    html = re.sub(r"<br/>", "<br>", html)

    return html


def patch_ty(html: str) -> str:
    html = html.replace('lang="it"', 'lang="it-IT"', 1)
    html = re.sub(r"AW-18390079985[^'\"]*", GTAG, html)
    html = html.replace("devicegridbay.com", "shoptrendcrest.com")
    html = html.replace("info@devicegridbay.com", "info@shoptrendcrest.com")
    html = re.sub(
        r'<link href="[^"]+" rel="canonical"/>',
        f'<link rel="canonical" href="{DOMAIN}/it/risoli-4373/thank-you/">',
        html,
        count=1,
    )
    html = html.replace(
        "GOOGLE_ADS_CONVERSION_SEND_TO: 'AW-18390079985/cVgJCIDvguocEPGzicFE'",
        f"GOOGLE_ADS_CONVERSION_SEND_TO: '{CONV}'",
    )
    html = re.sub(
        r"window\.trackPurchase[\s\S]*?</script>",
        f"""gtag('event', 'conversion', {{
      'send_to': '{CONV}',
      'value': 25.0,
      'currency': 'EUR',
      'transaction_id': ''
    }});
}});
</script>""",
        html,
        count=1,
    )
    html = html.replace(
        'alt="Il team devicegridbay al lavoro: call center e logistica COD"',
        'alt="Team shoptrendcrest: assistenza clienti e logistica in contrassegno"',
    )
    # Footer links .html
    html = html.replace('href="/it/about-us"', 'href="/it/about-us.html"')
    html = html.replace('href="/it/contact-us"', 'href="/it/contact-us.html"')
    html = html.replace('href="/it/privacy-policy"', 'href="/it/privacy-policy.html"')
    html = html.replace('href="/it/terms-conditions"', 'href="/it/terms-conditions.html"')
    html = html.replace('href="/it/cookie-policy"', 'href="/it/cookie-policy.html"')
    html = html.replace('href="/it/shipping-policy"', 'href="/it/shipping-policy.html"')
    html = html.replace('href="/it/refund-policy"', 'href="/it/refund-policy.html"')
    html = html.replace("site-footer__top-line", "site-footer__top-meta")
    html = html.replace("site-footer__entity", "site-footer__company")
    html = html.replace(
        "<p><strong>CAPITALADV S.R.L.</strong></p>",
        '<p class="site-footer__company-name"><strong>CAPITALADV S.R.L.</strong></p>',
    )
    for line in ("CORSO BUENOS AIRES 64", "20124 Milano", "Italia"):
        html = html.replace(f"<p>{line}</p>", f'<p class="site-footer__company-line">{line}</p>', 1)
    return html


def main() -> None:
    out_lp = ROOT / "it/risoli-4373/index.html"
    out_ty = ROOT / "it/risoli-4373/thank-you/index.html"
    out_lp.parent.mkdir(parents=True, exist_ok=True)
    out_ty.parent.mkdir(parents=True, exist_ok=True)
    lp = patch_lp(SRC_LP.read_text(encoding="utf-8"))
    ty = patch_ty(SRC_TY.read_text(encoding="utf-8"))
    out_lp.write_text(lp, encoding="utf-8")
    out_ty.write_text(ty, encoding="utf-8")
    print("Wrote", out_lp, out_ty)


if __name__ == "__main__":
    main()
