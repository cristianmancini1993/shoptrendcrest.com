# -*- coding: utf-8 -*-
"""shoptrendcrest.com IT calvor (hub orven source) — keep STC footer + form backend."""
from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT.parent / "shoptrendcrest.com"


def footer_from(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    m = re.search(r"<footer class=\"site-footer\">.*?</footer>", text, re.S)
    if not m:
        raise SystemExit(f"footer not found in {path}")
    return m.group(0)


def form_hidden_from(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    m = re.search(
        r"(<input name=\"uid\" type=\"hidden\".*?</form>)",
        text,
        re.S,
    )
    if not m:
        raise SystemExit(f"form block not found in {path}")
    block = m.group(1)
    # strip outer form closing — we only want hidden inputs through submit area
    m2 = re.search(
        r"<input name=\"uid\".*?<script src=\"https://offers.adricenetwork.com/forms/html/js-v2/\"",
        block,
        re.S,
    )
    if not m2:
        raise SystemExit("form hidden inputs not found")
    return m2.group(0)


def main() -> None:
    ref_lp = ROOT / "it/zelaro/index.html"
    ref_ty = ROOT / "it/zelaro/thank-you/index.html"
    src_lp = HUB / "it/orven/index.html"
    src_ty = HUB / "it/orven/thank-you.html"

    footer_lp = footer_from(ref_lp)
    footer_ty = footer_from(ref_ty)
    form_tail = form_hidden_from(ref_lp)

    src_img = HUB / "assets/img/products/orven"
    dst_img = ROOT / "assets/img/products/calvor"
    dst_img.mkdir(parents=True, exist_ok=True)
    for f in src_img.iterdir():
        if f.is_file():
            shutil.copy2(f, dst_img / f.name)

    html = src_lp.read_text(encoding="utf-8")
    html = html.replace("AW-18390197854", "AW-18510622150")
    html = html.replace("info@shoptrendcrest.com", "info@shoptrendcrest.com")
    html = html.replace("https://shoptrendcrest.com", "https://shoptrendcrest.com")
    html = html.replace("shoptrendcrest", "shoptrendcrest")
    html = html.replace(
        "https://hook.eu2.make.com/3xoea6yetqcjsx8q7tsh8imvbxeuerjv",
        "https://hook.eu2.make.com/jjsjp6cl5zj8fq7pehjniq4edokmpbvx",
    )
    html = html.replace(
        "a8f3f892387f175bf6e35938d46afdb47069fd18",
        "97f91d7c053dbb89a3cb465f27744b211c66a557",
    )
    html = re.sub(
        r"THANKYOU_URL: '[^']*',\n",
        "",
        html,
    )
    html = html.replace("LP_ID: 'it-orven-v1'", "LP_ID: 'it-calvor'")

    html = re.sub(
        r"<input name=\"uid\".*?<script src=\"https://offers.adricenetwork.com/forms/html/js-v2/\"",
        form_tail.replace(
            "https://shoptrendcrest.com/it/zelaro/thank-you/",
            "https://shoptrendcrest.com/it/calvor/thank-you/",
        ),
        html,
        count=1,
        flags=re.S,
    )

    html = re.sub(
        r"<footer class=\"site-footer\">.*?</footer>",
        footer_lp,
        html,
        count=1,
        flags=re.S,
    )

    if 'src="/assets/js/main.js"' not in html:
        html = html.replace(
            '<script src="/assets/js/noreva-landing.js" defer></script>\n',
            '<script src="/assets/js/noreva-landing.js" defer></script>\n'
            '<script src="/assets/js/main.js" defer></script>\n',
        )

    html = html.replace("ORVEN™", "Calvor™")
    html = html.replace("ORVEN", "Calvor")
    html = html.replace("orven", "calvor")
    html = html.replace("KALVOR™", "Calvor™")
    html = html.replace("KALVOR", "Calvor")
    html = html.replace("kalvor", "calvor")

    out_lp = ROOT / "it/calvor/index.html"
    out_lp.parent.mkdir(parents=True, exist_ok=True)
    out_lp.write_text(html, encoding="utf-8")

    ty = src_ty.read_text(encoding="utf-8")
    ty = ty.replace("AW-18390197854", "AW-18510622150")
    ty = ty.replace("W3duCOzGg-ocEN7MkMFE", "xfhbCIrl7bUdEMbbxvpE")
    ty = ty.replace("info@shoptrendcrest.com", "info@shoptrendcrest.com")
    ty = ty.replace("https://shoptrendcrest.com", "https://shoptrendcrest.com")
    ty = ty.replace("shoptrendcrest", "shoptrendcrest")
    ty = re.sub(r"'value': 15\.0", "'value': 17.0", ty)
    ty = ty.replace(
        'href="https://shoptrendcrest.com/it/calvor/thank-you.html"',
        'href="https://shoptrendcrest.com/it/calvor/thank-you/"',
    )
    ty = ty.replace(
        'canonical" href="https://shoptrendcrest.com/it/calvor/thank-you.html"',
        'canonical" href="https://shoptrendcrest.com/it/calvor/thank-you/"',
    )

    ty = re.sub(
        r"<footer class=\"site-footer\">.*?</footer>",
        footer_ty,
        ty,
        count=1,
        flags=re.S,
    )

    # align thank-you body with zelaro (order summary block)
    ref_ty_text = ref_ty.read_text(encoding="utf-8")
    summary_m = re.search(
        r"<section class=\"ty-box\" aria-label=\"Il tuo ordine\">.*?</section>",
        ref_ty_text,
        re.S,
    )
    if summary_m:
        summary = summary_m.group(0)
        summary = summary.replace("ZELARO™", "Calvor™").replace(
            "Climatizzatore portatile 4 in 1",
            "Apparecchio a muro 4 in 1",
        )
        if 'aria-label="Il tuo ordine"' not in ty:
            ty = ty.replace(
                '<figure class="ty-hero">',
                summary + "\n\n  <figure class=\"ty-hero\">",
                1,
            )

    ty_headline = ref_ty.read_text(encoding="utf-8")
    if "ty-summary-product" in ty_headline and "ty-summary-product" not in ty:
        pass

    ty = ty.replace("ORVEN™", "Calvor™").replace("ORVEN", "Calvor").replace("orven", "calvor")
    ty = ty.replace("KALVOR™", "Calvor™").replace("KALVOR", "Calvor").replace("kalvor", "calvor")
    ty = ty.replace(
        "<h1 class=\"ty-headline\">Ordine Calvor™ registrato correttamente!</h1>",
        "<h1 class=\"ty-headline\">Ordine registrato correttamente!</h1>",
    )
    ty = ty.replace(
        "stiamo preparando la spedizione. Per completare l’acquisto serve ancora",
        "la spedizione è in preparazione. Resta da completare",
    )
    ty = ty.replace(
        "<strong>la conferma telefonica</strong>.",
        "<strong>un ultimo step</strong>: la conferma al telefono.",
    )

    out_ty = ROOT / "it/calvor/thank-you/index.html"
    out_ty.parent.mkdir(parents=True, exist_ok=True)
    out_ty.write_text(ty, encoding="utf-8")
    print("Wrote", out_lp, "and", out_ty)


if __name__ == "__main__":
    main()