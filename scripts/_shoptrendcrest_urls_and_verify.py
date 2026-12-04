#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Collect shoptrendcrest.com public URLs and verify footer company block."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://shoptrendcrest.com"
CANONICAL_RE = re.compile(
    r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']',
    re.IGNORECASE,
)
CANONICAL_RE2 = re.compile(
    r'<link[^>]+href=["\']([^"\']+)["\'][^>]+rel=["\']canonical["\']',
    re.IGNORECASE,
)
FOOTER_OK_RE = re.compile(
    r'<div class="site-footer__company">.*?'
    r"CORSO BUENOS AIRES 64.*?20124 Milano.*?<p class=\"site-footer__company-line\">Italy</p>",
    re.DOTALL,
)
REDIRECT_RE = re.compile(r'<meta[^>]+http-equiv=["\']refresh["\']', re.IGNORECASE)


def canonical_from_html(html: str, path: Path) -> str | None:
    for rx in (CANONICAL_RE, CANONICAL_RE2):
        m = rx.search(html)
        if m:
            return m.group(1).strip()
    if "shoptrendcrest.com" in html and path.name in {
        "index.html",
        "landing.html",
        "thank-you.html",
    }:
        rel = path.relative_to(ROOT).as_posix()
        if rel == "index.html":
            return f"{DOMAIN}/"
        return f"{DOMAIN}/{rel}"
    return None


def is_shoptrendcrest_url(url: str) -> bool:
    return url.startswith(DOMAIN + "/") or url.startswith(DOMAIN)


def classify_url(url: str) -> str:
    path = url.replace(DOMAIN, "").strip("/")
    low = path.lower()
    if not path:
        return "other"
    if "thank" in low:
        return "thank_you"
    if path.endswith(".html") and any(
        x in low for x in ("about-us", "contact-us", "privacy", "terms", "cookie", "shipping", "refund")
    ):
        return "other"
    if path == "" or path.endswith("index.html") or "landing" in low or re.search(r"/[a-z]{2}/[^/]+/?$", "/" + path):
        if "thank" not in low:
            return "landing"
    return "other"


def main() -> None:
    landings: list[str] = []
    thank_you: list[str] = []
    other: list[str] = []
    bad_footer: list[str] = []
    no_footer: list[str] = []
    redirects: list[str] = []
    seen: set[str] = set()

    for path in sorted(ROOT.rglob("*.html")):
        if "archive" in path.parts or "sync-conflict" in path.name:
            continue
        if path.parts[0] in {"preview", "scripts"} and path.name not in {
            "index.html",
        }:
            continue
        try:
            html = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        url = canonical_from_html(html, path)
        if not url or not is_shoptrendcrest_url(url):
            if "shoptrendcrest.com" in html and path.suffix == ".html":
                rel = path.relative_to(ROOT).as_posix()
                if rel == "index.html":
                    url = f"{DOMAIN}/"
                else:
                    url = f"{DOMAIN}/{rel}"
            else:
                continue

        if url in seen:
            continue
        seen.add(url)

        if REDIRECT_RE.search(html) and "site-footer" not in html:
            redirects.append(url)
            continue

        bucket = classify_url(url)
        if bucket == "thank_you":
            thank_you.append(url)
        elif bucket == "landing":
            landings.append(url)
        else:
            other.append(url)

        if "site-footer" in html or "site-footer__company" in html:
            if not FOOTER_OK_RE.search(html):
                if "site-footer__company" in html:
                    bad_footer.append(url)
                elif "shoptrendcrest" in html:
                    no_footer.append(url)
        elif "shoptrendcrest" in html and bucket != "other":
            no_footer.append(url)

    for lst in (landings, thank_you, other):
        lst.sort()

    out = ROOT / "scripts" / "_shoptrendcrest_verify_report.txt"
    lines = [
        f"DOMAIN={DOMAIN}",
        f"total_urls={len(seen)}",
        f"landings={len(landings)}",
        f"thank_you={len(thank_you)}",
        f"other={len(other)}",
        f"redirects_no_list={len(redirects)}",
        f"bad_footer={len(bad_footer)}",
        f"no_standard_footer={len(no_footer)}",
        "",
        "BAD_FOOTER:",
        *bad_footer,
        "",
        "NO_STANDARD_FOOTER:",
        *no_footer,
        "",
        "LANDINGS:",
        *landings,
        "",
        "THANK_YOU:",
        *thank_you,
        "",
        "OTHER:",
        *other,
    ]
    out.write_text("\n".join(lines), encoding="utf-8")
    print(out.read_text(encoding="utf-8")[:2500])


if __name__ == "__main__":
    main()