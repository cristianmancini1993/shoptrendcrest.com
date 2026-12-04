#!/usr/bin/env python3
"""Replace legal entity and address site-wide with CAPITALADV S.R.L. (Milano)."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

COMPANY = "CAPITALADV S.R.L."
STREET = "CORSO BUENOS AIRES 64"
CITY_ZIP = "20124 Milano"

ITALY_LOCALE = {
    "bg": "Италия",
    "cz": "Itálie",
    "de": "Italien",
    "ee": "Itaalia",
    "en": "Italy",
    "es": "Italia",
    "fr": "Italie",
    "gr": "Ιταλία",
    "hr": "Italija",
    "hu": "Olaszország",
    "it": "Italia",
    "lt": "Italija",
    "lv": "Itālija",
    "pl": "Włochy",
    "pt": "Itália",
    "ro": "Italia",
    "si": "Italija",
    "sk": "Taliansko",
}

OLD_COMPANIES = (
    "WHATECH MOBILE CO., LIMITED",
    "Netmart LLC",
    "Vicequattrostrade Srl",
    "Christafaro Italia S.r.l.",
    "BlueVision Interactive Limited",
    "Northstar Digital Growth LLC",
)

ADDRESS_LINES_OLD = [
    "Room 505, 5th floor, Beverley Commercial Centre",
    "87-105 Chatham Road South",
    "Tsim Sha Tsui",
    "Kowloon",
]

HK_LINE_VARIANTS = (
    "Hong Kong",
    "Hongkong",
    "Hongkongis",
    "Honkongas",
    "Honkonga",
    "Χονγκ Κονγκ",
    "Хонконг",
)

NETMART_ADDRESS_RE = re.compile(
    r"County of Sussex 16192 Coastal Hwy<br\s*/?>\s*"
    r"Lewes, DE 19958-3608,\s*[^<]+",
    re.IGNORECASE,
)

ENTITY_ADDRESS_RE = re.compile(
    r'(<p class="(?:site-footer__entity-address|gsh-standalone-footer__entity-address)">)'
    r"[^<]*"
    r"(</p>)",
    re.IGNORECASE,
)

COMPANY_BLOCK_RE = re.compile(
    r'<div class="site-footer__company">\s*'
    r'<p class="site-footer__company-name"><strong>[^<]+</strong></p>\s*'
    r'(?:<p class="site-footer__company-line">[^<]+</p>\s*)+'
    r"</div>",
    re.IGNORECASE,
)

CONTACT_BR_RE = re.compile(
    r"Room 505, 5th floor, Beverley Commercial Centre<br>\s*"
    r"87-105 Chatham Road South<br>\s*"
    r"Tsim Sha Tsui<br>\s*"
    r"Kowloon<br>\s*"
    r"(?:Hong Kong|Hongkong)</p>",
    re.IGNORECASE,
)

CONTACT_SINGLE_RE = re.compile(
    r"Room 505, 5th floor, Beverley Commercial Centre, "
    r"87-105 Chatham Road South, Tsim Sha Tsui, Kowloon, Hong Kong",
    re.IGNORECASE,
)

JSON_LD_ADDRESS_RE = re.compile(
    r'"address":\s*\{\s*'
    r'"@type":\s*"PostalAddress",\s*'
    r'"streetAddress":\s*"[^"]*",\s*'
    r'"addressLocality":\s*"[^"]*",\s*'
    r'"addressRegion":\s*"[^"]*",\s*'
    r'"addressCountry":\s*"[^"]*"\s*'
    r"\}",
    re.DOTALL,
)

JSON_COMPANY_INFO_RE = re.compile(
    r'("<strong>CAPITALADV S\.R\.L\.</strong>",\s*)'
    r'"Room 505, 5th floor, Beverley Commercial Centre",\s*'
    r'"87-105 Chatham Road South",\s*'
    r'"Tsim Sha Tsui",\s*'
    r'"Kowloon",\s*'
    r'"Hong Kong"\s*',
    re.MULTILINE,
)

NETMART_LI_RE = re.compile(
    r"<li>County of Sussex 16192 Coastal Hwy, Lewes, DE 19958-3608, [^<]+</li>",
    re.IGNORECASE,
)

GSH_COMPANY_P_RE = re.compile(
    r'(<div class="site-footer__company">\s*<p><strong>CAPITALADV S\.R\.L\.</strong><br>\s*)'
    r"County of Sussex 16192 Coastal Hwy<br>\s*"
    r"Lewes, DE 19958-3608<br>\s*"
    r"[^<]+"
    r"(</p>\s*</div>)",
    re.IGNORECASE | re.DOTALL,
)

JSON_LD_ADDRESS_NEW = '''"address": {
    "@type": "PostalAddress",
    "streetAddress": "CORSO BUENOS AIRES 64",
    "postalCode": "20124",
    "addressLocality": "Milano",
    "addressCountry": "IT"
  }'''

LANG_IN_PATH_RE = re.compile(r"^[a-z]{2}$")


def geo_from_path(path: Path) -> str:
    for part in path.parts:
        if LANG_IN_PATH_RE.match(part) and part in ITALY_LOCALE:
            return part
    return "en"


def entity_address_html(geo: str) -> str:
    country = ITALY_LOCALE[geo]
    return f"{STREET}<br>{CITY_ZIP}, {country}"


def company_block_html(_geo: str) -> str:
    return (
        '<div class="site-footer__company">\n'
        f'      <p class="site-footer__company-name"><strong>{COMPANY}</strong></p>\n'
        f'      <p class="site-footer__company-line">{STREET}</p>\n'
        f'      <p class="site-footer__company-line">{CITY_ZIP}</p>\n'
        '      <p class="site-footer__company-line">Italy</p>\n'
        "    </div>"
    )


def contact_address_html(geo: str) -> str:
    country = ITALY_LOCALE[geo]
    return (
        f"<p>{STREET}<br>\n{CITY_ZIP}<br>\n{country}</p>"
    )


def transform(path: Path, content: str) -> str:
    geo = geo_from_path(path)

    for old in OLD_COMPANIES:
        content = content.replace(old, COMPANY)

    content = COMPANY_BLOCK_RE.sub(company_block_html(geo), content)

    def _entity_addr(m: re.Match[str]) -> str:
        return m.group(1) + entity_address_html(geo) + m.group(2)

    content = ENTITY_ADDRESS_RE.sub(_entity_addr, content)
    content = NETMART_ADDRESS_RE.sub(entity_address_html(geo), content)

    content = CONTACT_BR_RE.sub(contact_address_html(geo), content)
    content = CONTACT_SINGLE_RE.sub(f"{STREET}, {CITY_ZIP}, {ITALY_LOCALE[geo]}", content)

    content = JSON_LD_ADDRESS_RE.sub(JSON_LD_ADDRESS_NEW, content)

    country = ITALY_LOCALE[geo]

    def _json_company(m: re.Match[str]) -> str:
        return (
            f'{m.group(1)}'
            f'"{STREET}",\n      "{CITY_ZIP}",\n      "{country}"\n    '
        )

    content = JSON_COMPANY_INFO_RE.sub(_json_company, content)
    content = NETMART_LI_RE.sub(
        f"<li>{STREET}, {CITY_ZIP}, {country}</li>",
        content,
    )

    def _gsh_company_p(m: re.Match[str]) -> str:
        return (
            f"{m.group(1)}{STREET}<br>\n"
            f"      {CITY_ZIP}<br>\n"
            f"      {country}{m.group(2)}"
        )

    content = GSH_COMPANY_P_RE.sub(_gsh_company_p, content)

    for line in ADDRESS_LINES_OLD:
        content = re.sub(
            rf'\s*<p class="site-footer__company-line">{re.escape(line)}</p>\s*',
            "",
            content,
            flags=re.IGNORECASE,
        )
        content = re.sub(
            rf"\s*<li>{re.escape(line)}</li>\s*",
            "",
            content,
            flags=re.IGNORECASE,
        )

    for hk in HK_LINE_VARIANTS:
        content = re.sub(
            rf'\s*<p class="site-footer__company-line">{re.escape(hk)}</p>\s*',
            "",
            content,
            flags=re.IGNORECASE,
        )
        content = re.sub(
            rf"\s*<li>{re.escape(hk)}</li>\s*",
            "",
            content,
            flags=re.IGNORECASE,
        )

    single_hk_addr = (
        "Room 505, 5th floor, Beverley Commercial Centre, "
        "87-105 Chatham Road South, Tsim Sha Tsui, Kowloon, Hong Kong"
    )
    content = content.replace(single_hk_addr, f"{STREET}, {CITY_ZIP}, {ITALY_LOCALE[geo]}")

    multi_br = (
        "Room 505, 5th floor, Beverley Commercial Centre<br>\n"
        "87-105 Chatham Road South<br>\nTsim Sha Tsui<br>\nKowloon<br>\nHong Kong"
    )
    content = content.replace(
        multi_br,
        f"{STREET}<br>\n{CITY_ZIP}<br>\n{ITALY_LOCALE[geo]}",
    )

    content = re.sub(
        r'WHATECH MOBILE CO\., LIMITED',
        COMPANY,
        content,
        flags=re.IGNORECASE,
    )

    content = content.replace('"addressCountry": "HK"', '"addressCountry": "IT"')

    hk_meta = [
        (r", sede a Hong Kong,", f", sede a {CITY_ZIP}, {ITALY_LOCALE['it']},"),
        (r", sede en Hong Kong,", f", sede en {CITY_ZIP}, {ITALY_LOCALE['es']},"),
        (r", headquarters in Hong Kong,", f", headquarters in {CITY_ZIP}, {ITALY_LOCALE['en']},"),
        (r"ústredie v Hong Kong,", f"sídlo v {CITY_ZIP}, {ITALY_LOCALE['sk']},"),
        (r"centrála v Hong Kong,", f"sídlo v {CITY_ZIP}, {ITALY_LOCALE['cz']},"),
        (r"siedziba w Hong Kong,", f"siedziba w {CITY_ZIP}, {ITALY_LOCALE['pl']},"),
        (r"sede em Hong Kong,", f"sede em {CITY_ZIP}, {ITALY_LOCALE['pt']},"),
        (r"sediu în Hong Kong,", f"sediu în {CITY_ZIP}, {ITALY_LOCALE['ro']},"),
        (r"sedež v Hong Kong,", f"sedež v {CITY_ZIP}, {ITALY_LOCALE['si']},"),
        (r"būstinė Hong Kong,", f"būstinė {CITY_ZIP}, {ITALY_LOCALE['lt']},"),
        (r"galvenā mītne Hong Kong,", f"galvenā mītne {CITY_ZIP}, {ITALY_LOCALE['lv']},"),
        (r"székhely Hong Kong,", f"székhely {CITY_ZIP}, {ITALY_LOCALE['hu']},"),
        (r"sjedište u Hong Kong,", f"sjedište u {CITY_ZIP}, {ITALY_LOCALE['hr']},"),
        (r"peakontor Hongkongis,", f"peakontor {CITY_ZIP}, {ITALY_LOCALE['ee']},"),
        (r"κεντρικά γραφεία στο Hong Kong,", f"κεντρικά γραφεία στο {CITY_ZIP}, {ITALY_LOCALE['gr']},"),
    ]
    for pattern, repl in hk_meta:
        content = re.sub(pattern, repl, content, flags=re.IGNORECASE)

    hk_about = [
        ("based in Hong Kong", "based in Milano, Italy"),
        ("is based in Hong Kong,", "is based in Milano, Italy,"),
        ("sede a Hong Kong ", "sede a Milano, Italia "),
        ("sede en Hong Kong ", "sede en Milano, Italia "),
        ("basée à Hong Kong ", "basée à Milan, Italie "),
        ("Sitz in Hong Kong,", "Sitz in Mailand, Italien,"),
        ("Hauptsitz in Hong Kong,", "Hauptsitz in Mailand, Italien,"),
        ("siège social à Hong Kong,", "siège social à Milan, Italie,"),
        ("sídlem v Hong Kong,", "sídlem v Miláně, Itálie,"),
        ("sídlom v Hong Kong,", "sídlom v Miláne, Taliansko,"),
        ("sedežem v Hong Kong,", "sedežem v Milanu, Italija,"),
        ("sjedištem u Hong Kongu ", "sjedištem u Milanu, Italija "),
        ("siedzibą w Hong Kong,", "siedzibą w Mediolanie, Włochy,"),
        ("sediada em Hong Kong,", "sediada em Milão, Itália,"),
        ("sediul în Hong Kong,", "sediul în Milano, Italia,"),
        ("Hong Kong įsikūrusios įmonės", "Milane, Italijoje įsikūrusios įmonės"),
        ("mītni Hongkongā,", "mītni Milānā, Itālijā,"),
        ("έδρα στο Hong Kong,", "έδρα στο Μιλάνο, Ιταλία,"),
        ('"ship": "Tsim Sha Tsui, Kowloon, Hong Kong"', '"ship": "20124 Milano, Italy"'),
    ]
    for old, new in hk_about:
        content = content.replace(old, new)

    return content


EXTENSIONS = {".html", ".json", ".py", ".xml", ".md"}


def main() -> None:
    changed = 0
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in EXTENSIONS:
            continue
        if ".git" in path.parts or "node_modules" in path.parts:
            continue
        if path.name == "update_capitaladv.py":
            continue
        try:
            original = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        updated = transform(path, original)
        if updated != original:
            path.write_text(updated, encoding="utf-8", newline="\n")
            changed += 1
    print(f"Done. {changed} files updated.")


if __name__ == "__main__":
    main()
