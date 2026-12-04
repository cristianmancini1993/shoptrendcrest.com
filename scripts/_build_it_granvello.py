# -*- coding: utf-8 -*-
"""One-off: shoptrendcrest.com IT granvello from shoptrendcrest template."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT.parent / "shoptrendcrest.com"


def main() -> None:
    src = (HUB / "it/granvello/index.html").read_text(encoding="utf-8")
    granvia = (ROOT / "it/granvia/index.html").read_text(encoding="utf-8")
    ty_src = (HUB / "it/granvello/thank-you.html").read_text(encoding="utf-8")
    granvia_ty = (ROOT / "it/granvia/thank-you.html").read_text(encoding="utf-8")

    footer_m = re.search(r"<footer class=\"site-footer\">.*?</footer>", granvia, re.S)
    ty_footer_m = re.search(r"<footer class=\"site-footer\">.*?</footer>", granvia_ty, re.S)
    if not footer_m or not ty_footer_m:
        raise SystemExit("footer not found in granvia templates")

    html = src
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
        "6a0ae63f0e0db59e91b473bb9cab12e6a8e503bc",
    )
    html = re.sub(
        r"<footer class=\"site-footer\">.*?</footer>",
        footer_m.group(0),
        html,
        count=1,
        flags=re.S,
    )

    out_lp = ROOT / "it/granvello/index.html"
    out_lp.parent.mkdir(parents=True, exist_ok=True)
    out_lp.write_text(html, encoding="utf-8")

    ty = ty_src
    ty = ty.replace("AW-18390197854", "AW-18510622150")
    ty = ty.replace("W3duCOzGg-ocEN7MkMFE", "xfhbCIrl7bUdEMbbxvpE")
    ty = ty.replace("info@shoptrendcrest.com", "info@shoptrendcrest.com")
    ty = ty.replace("https://shoptrendcrest.com", "https://shoptrendcrest.com")
    ty = ty.replace("shoptrendcrest", "shoptrendcrest")
    ty = re.sub(
        r"<footer class=\"site-footer\">.*?</footer>",
        ty_footer_m.group(0),
        ty,
        count=1,
        flags=re.S,
    )
    # match granvia TY conversion value for cookware-tier CPA
    ty = re.sub(r"'value': 15\.0", "'value': 17.0", ty)

    out_ty = ROOT / "it/granvello/thank-you.html"
    out_ty.write_text(ty, encoding="utf-8")
    print("Wrote", out_lp, "and", out_ty)


if __name__ == "__main__":
    main()
