# -*- coding: utf-8 -*-
"""Post-process it/vellato-4373 pages: Risolì product on VELLATO layout."""
from __future__ import annotations

import re

IMG = "/assets/img/products/aldora"
VER = "v=20261115"
DOMAIN = "https://shoptrendcrest.com"

KIT_ITEMS = """        <li>Pentola da 7 L</li>
        <li>Coperchio per pentola da 7 L</li>
        <li>Pentola da 3 L</li>
        <li>Coperchio per pentola da 3 L</li>
        <li>Casseruola da 1,5 L</li>
        <li>Brasiera da 3,5 L con doppia maniglia — stufati e arrosti</li>
        <li>Padella 20 cm</li>
        <li>Padella 28 cm</li>
        <li>Cestello per cottura a vapore</li>"""


def _swap_images(html: str) -> str:
    html = html.replace("/assets/img/products/granvello/", f"{IMG}/")
    html = re.sub(r"\?v=2026\d+", f"?{VER}", html)
    return html


def patch_landing(html: str) -> str:
    html = _swap_images(html)
    html = re.sub(
        r"<title>[^<]+</title>",
        "<title>Set di pentole Risolì da 9 pezzi — Pagamento alla consegna</title>",
        html,
        count=1,
    )
    html = re.sub(
        r'<meta name="description" content="[^"]*">',
        '<meta name="description" content="Risolì™: set da 9 pezzi in alluminio, rivestimento effetto pietra, senza PTFE né PFOA. 169,90 €, pagamento alla consegna in Italia.">',
        html,
        count=1,
    )
    html = html.replace(
        '<meta property="og:title" content="VELLATO™ — Pentole antiaderenti che non si scrostano">',
        '<meta property="og:title" content="Set di pentole Risolì da 9 pezzi">',
    )
    html = html.replace(
        '<meta property="og:description" content="Batteria completa, calore omogeneo, induzione e lavastoviglie. Contrassegno su tutto il territorio nazionale.">',
        '<meta property="og:description" content="Nove pezzi Risolì, calore uniforme, induzione e lavastoviglie. Pagamento alla consegna in Italia.">',
    )
    html = html.replace(
        f'content="{DOMAIN}/assets/img/products/granvello/hero.webp',
        f'content="{DOMAIN}{IMG}/hero.webp',
    )

    h1 = "Set di pentole Risolì da 9 pezzi"
    html = re.sub(
        r'<h1 class="granvello-h1">[\s\S]*?</h1>',
        f'<h1 class="granvello-h1">{h1}</h1>',
        html,
        count=1,
    )

    html = re.sub(
        r'<p class="lead">[\s\S]*?</p>',
        "<p class=\"lead\">Risolì™: rivestimento antiaderente effetto pietra su alluminio, senza PTFE né PFOA. "
        "Gas, vetroceramica, induzione, forno fino a 230 °C e lavastoviglie. "
        "Nove pezzi per tutta la cucina di ogni giorno.</p>",
        html,
        count=1,
    )

    html = html.replace("Batteria GRANVELLO™", "Set Risolì™")
    html = html.replace("GRANVELLO™", "Risolì™")
    html = re.sub(r"\bGRANVELLO\b", "Risolì", html)

    html = re.sub(
        r"<h2>Una padella al supermercato o 9 pezzi [^<]+</h2>",
        "<h2>Una padella al supermercato o il set Risolì da 9 pezzi?</h2>",
        html,
        count=1,
    )
    html = re.sub(
        r'<th class="highlight">[^<]+</th>',
        '<th class="highlight">Risolì™</th>',
        html,
        count=1,
    )
    html = html.replace(
        'aria-label="Confronto tra una padella al supermercato e GRANVELLO"',
        'aria-label="Confronto tra una padella al supermercato e Risolì"',
    )

    html = re.sub(
        r"<div class=\"section-heading\"><span class=\"eyebrow\">Cosa ricevi</span><h2>9 pezzi [^<]+</h2></div>",
        '<div class="section-heading"><span class="eyebrow">Cosa ricevi</span><h2>9 pezzi Risolì™ nel set</h2></div>',
        html,
        count=1,
    )

    html = re.sub(
        r"<ul>\s*<li>Pentola 7 L con coperchio[\s\S]*?</ul>",
        f"<ul>\n{KIT_ITEMS}\n      </ul>",
        html,
        count=1,
    )

    html = html.replace(
        "OFFER_NAME: 'VELLATO IT #4373'",
        "OFFER_NAME: 'Risolì IT #4373'",
    )

    testimonials = """    <div class="t-grid">
      <div class="testimonial">
        <img class="t-photo" src="/assets/img/products/aldora/review-1.webp?v=20261115" alt="Risolì in uso su piano cottura a gas" loading="lazy" decoding="async">
        <div class="t-body"><div class="stars">★★★★★</div><h4>Finalmente il risotto non diventa cemento.</h4><p>«Cucino per quattro tutte le sere. Con Risolì il calore arriva anche ai bordi e ho la misura giusta per ogni ricetta.»</p>
          <div class="author-row"><img class="avatar" src="/assets/img/products/aldora/reviewer-1.webp?v=20261115" alt="Sara L." loading="lazy" decoding="async"><div class="author">Sara L. — Firenze, ordine verificato</div></div>
        </div>
      </div>
      <div class="testimonial">
        <img class="t-photo" src="/assets/img/products/aldora/review-2.webp?v=20261115" alt="Set Risolì appena aperto in cucina" loading="lazy" decoding="async">
        <div class="t-body"><div class="stars">★★★★★</div><h4>Una settimana ed era già il nostro unico set.</h4><p>«Carne, legumi, pasta: cuoce tutto con più regolarità. L'induzione risponde subito e la lavastoviglie fa il resto.»</p>
          <div class="author-row"><img class="avatar" src="/assets/img/products/aldora/reviewer-2.webp?v=20261115" alt="Marco T." loading="lazy" decoding="async"><div class="author">Marco T. — Napoli, ordine verificato</div></div>
        </div>
      </div>
      <div class="testimonial">
        <img class="t-photo" src="/assets/img/products/aldora/review-3.webp?v=20261115" alt="Padelle Risolì dopo la pulizia" loading="lazy" decoding="async">
        <div class="t-body"><div class="stars">★★★★☆</div><h4>Le uso ogni giorno e restano brillanti.</h4><p>«Finiscono spesso in lavastoviglie. Un colpo di panno, niente odori della sera prima e sono pronte per ricominciare.»</p>
          <div class="author-row"><img class="avatar" src="/assets/img/products/aldora/reviewer-3.webp?v=20261115" alt="Valentina P." loading="lazy" decoding="async"><div class="author">Valentina P. — Palermo, ordine verificato</div></div>
        </div>
      </div>
    </div>"""
    html = re.sub(r'<div class="t-grid">[\s\S]*?</div>\s*<a href="#order-form" class="cta-btn cta-inline">', testimonials + '\n    <a href="#order-form" class="cta-btn cta-inline">', html, count=1)

    html = html.replace(
        "<h2>Con VELLATO™, le pentole di prima finiscono dimenticate in fondo all’anta</h2>",
        "<h2>Con Risolì™, le pentole di prima finiscono dimenticate in fondo all’anta</h2>",
    )

    html = html.replace(
        'alt="Risolì™: rosolatura in padella sul fornello"',
        'alt="Risolì: cottura uniforme sul fornello"',
    )
    html = html.replace(
        'alt="Risolì™: pentole su gas, induzione e forno"',
        'alt="Risolì su gas, induzione e forno"',
    )
    html = html.replace(
        'alt="Risolì™: padella sotto il rubinetto, lavaggio rapido"',
        'alt="Risolì: lavaggio rapido sotto il rubinetto"',
    )

    html = html.replace("hanno già scelto VELLATO™", "hanno già scelto Risolì™")
    html = html.replace("l’offerta VELLATO™", "l’offerta Risolì™")

    return html


def patch_thankyou(html: str) -> str:
    html = html.replace(
        "<title>Richiesta registrata — Attendi la conferma telefonica | VELLATO™</title>",
        "<title>Richiesta Risolì registrata — Attendi la conferma telefonica</title>",
    )
    html = html.replace(
        'content="La tua richiesta VELLATO™ è in elaborazione.',
        'content="La tua richiesta Risolì è in elaborazione.',
    )
    html = html.replace(
        "<h1 class=\"ty-headline\">Richiesta VELLATO™ registrata!</h1>",
        "<h1 class=\"ty-headline\">Richiesta Risolì registrata!</h1>",
    )
    html = html.replace(
        "<li>Ricevi VELLATO™ a casa e <strong>paghi 169,90 € al corriere</strong></li>",
        "<li>Ricevi il set Risolì a casa e <strong>paghi 169,90 € al corriere</strong></li>",
    )
    html = html.replace(
        "OFFER_NAME: 'VELLATO IT #4373'",
        "OFFER_NAME: 'Risolì IT #4373'",
    )
    return html
