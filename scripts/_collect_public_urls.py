#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "shoptrendcrest.com"

CANONICAL_RE = re.compile(
    r'<link[^>]+(?:rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']|href=["\']([^"\']+)["\'][^>]+rel=["\']canonical["\'])',
    re.IGNORECASE,
)
REDIRECT_RE = re.compile(r'<meta[^>]+http-equiv=["\']refresh["\']', re.IGNORECASE)


def path_to_url(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel == "index.html":
        return f"https://{DOMAIN}/"
    if rel.endswith("/index.html"):
        rel = rel[: -len("index.html")]
    return f"https://{DOMAIN}/{rel}"


def classify(url: str) -> str:
    p = url.replace(f"https://{DOMAIN}/", "").lower()
    if "thank" in p:
        return "thank_you"
    if any(
        x in p
        for x in (
            "about-us",
            "contact-us",
            "privacy-policy",
            "terms-conditions",
            "cookie-policy",
            "shipping-policy",
            "refund-policy",
        )
    ):
        return "other"
    if p in ("", "index.html"):
        return "other"
    return "landing"


def main() -> None:
    urls: set[str] = set()

    sitemap = ROOT / "sitemap.xml"
    if sitemap.is_file():
        root = ET.parse(sitemap).getroot()
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        for el in root.findall("sm:url", ns):
            loc = el.findtext("sm:loc", default="", namespaces=ns)
            if loc and DOMAIN in loc:
                urls.add(loc.strip())

    for path in ROOT.rglob("*.html"):
        if "archive" in path.parts or "sync-conflict" in path.name:
            continue
        if path.parts[0] in {"preview", "scripts", "archive"}:
            continue
        try:
            html = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if DOMAIN not in html and "shoptrendcrest" not in html:
            continue
        m = CANONICAL_RE.search(html)
        if m:
            url = (m.group(1) or m.group(2) or "").strip()
            if DOMAIN in url:
                if not REDIRECT_RE.search(html) or "site-footer" in html:
                    urls.add(url)
                continue
        if REDIRECT_RE.search(html):
            continue
        urls.add(path_to_url(path))

    urls = {u for u in urls if "/scripts/" not in u and "/archive/" not in u}
    landings = sorted(u for u in urls if classify(u) == "landing")
    thank = sorted(u for u in urls if classify(u) == "thank_you")
    other = sorted(u for u in urls if classify(u) == "other")

    out = ROOT / "scripts" / "_PUBLIC_URLS_REPORT.txt"
    out.write_text(
        "\n".join(
            [
                f"total={len(urls)}",
                f"landings={len(landings)}",
                f"thank_you={len(thank)}",
                f"other={len(other)}",
                "",
                "=== LANDINGS ===",
                *landings,
                "",
                "=== THANK YOU ===",
                *thank,
                "",
                "=== OTHER ===",
                *other,
            ]
        ),
        encoding="utf-8",
    )
    print(f"Wrote {len(urls)} URLs to {out}")


if __name__ == "__main__":
    main()