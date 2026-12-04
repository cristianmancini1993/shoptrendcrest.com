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
    "CAPITALADV S.R.L.",
    "Netmart LLC",
    "Vicequattrostrade Srl",
    "Christafaro Italia S.r.l.",
    "BlueVision Interactive Limited",
    "Northstar Digital Growth LLC",
)

ADDRESS_LINES_OLD = [
    "Corso Buenos Aires 64",
    "20124 Milan",
    "Italy",
]

HK_LINE_VARIANTS = (
    "OldCity",
    "OldCity",
    "OldCityEE",
    "OldCityLT",
    "OldCityLV",
    "OldCityGR",
    "OldCityBG",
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
    r"Room 505, 5th floor, OldBuilding<br>\s*"
    r"87-105 OldStreet<br>\s*"
    r"OldDistrict<br>\s*"
    r"OldRegion<br>\s*"
    r"(?:OldCity|OldCity)</p>",
    re.IGNORECASE,
)

CONTACT_SINGLE_RE = re.compile(
    r"Room 505, 5th floor, OldBuilding, "
    r"87-105 OldStreet, OldDistrict, OldRegion, OldCity",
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
    r'"Room 505, 5th floor, OldBuilding",\s*'
    r'"87-105 OldStreet",\s*'
    r'"OldDistrict",\s*'
    r'"OldRegion",\s*'
    r'"OldCity"\s*',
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
        "Room 505, 5th floor, OldBuilding, "
        "87-105 OldStreet, OldDistrict, OldRegion, OldCity"
    )
    content = content.replace(single_hk_addr, f"{STREET}, {CITY_ZIP}, {ITALY_LOCALE[geo]}")

    multi_br = (
        "Room 505, 5th floor, OldBuilding<br>\n"
        "87-105 OldStreet<br>\nOldDistrict<br>\nOldRegion<br>\nOldCity"
    )
    content = content.replace(
        multi_br,
        f"{STREET}<br>\n{CITY_ZIP}<br>\n{ITALY_LOCALE[geo]}",
    )

    content = re.sub(
        r'OLDCOMPANY MOBILE CO\., LIMITED',
        COMPANY,
        content,
        flags=re.IGNORECASE,
    )

    content = content.replace('"addressCountry": "IT"', '"addressCountry": "IT"')

    hk_meta = [
        (r", sede a OldCity,", f", sede a {CITY_ZIP}, {ITALY_LOCALE['it']},"),
        (r", sede en OldCity,", f", sede en {CITY_ZIP}, {ITALY_LOCALE['es']},"),
        (r", headquarters in OldCity,", f", headquarters in {CITY_ZIP}, {ITALY_LOCALE['en']},"),
        (r"ústredie v OldCity,", f"sídlo v {CITY_ZIP}, {ITALY_LOCALE['sk']},"),
        (r"centrála v OldCity,", f"sídlo v {CITY_ZIP}, {ITALY_LOCALE['cz']},"),
        (r"siedziba w OldCity,", f"siedziba w {CITY_ZIP}, {ITALY_LOCALE['pl']},"),
        (r"sede em OldCity,", f"sede em {CITY_ZIP}, {ITALY_LOCALE['pt']},"),
        (r"sediu în OldCity,", f"sediu în {CITY_ZIP}, {ITALY_LOCALE['ro']},"),
        (r"sedež v OldCity,", f"sedež v {CITY_ZIP}, {ITALY_LOCALE['si']},"),
        (r"būstinė OldCity,", f"būstinė {CITY_ZIP}, {ITALY_LOCALE['lt']},"),
        (r"galvenā mītne OldCity,", f"galvenā mītne {CITY_ZIP}, {ITALY_LOCALE['lv']},"),
        (r"székhely OldCity,", f"székhely {CITY_ZIP}, {ITALY_LOCALE['hu']},"),
        (r"sjedište u OldCity,", f"sjedište u {CITY_ZIP}, {ITALY_LOCALE['hr']},"),
        (r"peakontor OldCityEE,", f"peakontor {CITY_ZIP}, {ITALY_LOCALE['ee']},"),
        (r"κεντρικά γραφεία στο OldCity,", f"κεντρικά γραφεία στο {CITY_ZIP}, {ITALY_LOCALE['gr']},"),
    ]
    for pattern, repl in hk_meta:
        content = re.sub(pattern, repl, content, flags=re.IGNORECASE)

    hk_about = [
        ("based in OldCity", "based in Milano, Italy"),
        ("is based in OldCity,", "is based in Milano, Italy,"),
        ("sede a OldCity ", "sede a Milano, Italia "),
        ("sede en OldCity ", "sede en Milano, Italia "),
        ("basée à OldCity ", "basée à Milan, Italie "),
        ("Sitz in OldCity,", "Sitz in Mailand, Italien,"),
        ("Hauptsitz in OldCity,", "Hauptsitz in Mailand, Italien,"),
        ("siège social à OldCity,", "siège social à Milan, Italie,"),
        ("sídlem v OldCity,", "sídlem v Miláně, Itálie,"),
        ("sídlom v OldCity,", "sídlom v Miláne, Taliansko,"),
        ("sedežem v OldCity,", "sedežem v Milanu, Italija,"),
        ("sjedištem u OldCityHR ", "sjedištem u Milanu, Italija "),
        ("siedzibą w OldCity,", "siedzibą w Mediolanie, Włochy,"),
        ("sediada em OldCity,", "sediada em Milão, Itália,"),
        ("sediul în OldCity,", "sediul în Milano, Italia,"),
        ("OldCity įsikūrusios įmonės", "Milane, Italijoje įsikūrusios įmonės"),
        ("mītni OldCityLV,", "mītni Milānā, Itālijā,"),
        ("έδρα στο OldCity,", "έδρα στο Μιλάνο, Ιταλία,"),
        ('"ship": "OldDistrict, OldRegion, OldCity"', '"ship": "20124 Milano, Italy"'),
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
