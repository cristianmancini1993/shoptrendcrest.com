#!/usr/bin/env python3
"""Replace company name and address across the site."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

OLD_COMPANY = "BlueVision Interactive Limited"
NEW_COMPANY = "CAPITALADV S.R.L."

OLD_ADDRESS_FULL = (
    "Flat/RM07, 19F, Kodak House II, 39 Healthy street East, "
    "North Point, OldIsland, OldCity"
)
NEW_ADDRESS_FULL = "32 N OldStreet., Milano, WY 00000, Statele Unite"

OLD_ADDRESS_SHORT = "39 Healthy street East, North Point, OldIsland, OldCity"

REPLACEMENTS = [
    (OLD_COMPANY, NEW_COMPANY),
    (OLD_ADDRESS_FULL, NEW_ADDRESS_FULL),
    (OLD_ADDRESS_SHORT, NEW_ADDRESS_FULL),
    (
        "Flat/RM07, 19F, Kodak House II<br>\n39 Healthy street East, North Point<br>\nOldIsland, OldCity",
        "32 N OldStreet.<br>\nMilano, WY 00000<br>\nStatele Unite",
    ),
    (
        "Flat/RM07, 19F, Kodak House II<br>\r\n39 Healthy street East, North Point<br>\r\nOldIsland, OldCity",
        "32 N OldStreet.<br>\r\nMilano, WY 00000<br>\r\nStatele Unite",
    ),
    (
        "Flat/RM07, 19F, Kodak House II<br>\n39 Healthy street East, North Point<br>\nOldIsland, OldCity<br>",
        "32 N OldStreet.<br>\nMilano, WY 00000<br>\nStatele Unite<br>",
    ),
    (
        '      "Flat/RM07, 19F, Kodak House II",\n      "39 Healthy street East, North Point, OldIsland, OldCity"',
        '      "32 N OldStreet.",\n      "Milano, WY 00000, Statele Unite"',
    ),
    ("North Point, OldCity", "Milano, WY, Statele Unite"),
    ("North Point, OldIsland, OldCity", "Milano, WY 00000, Statele Unite"),
    (
        "headquarters in 39 Healthy street East, North Point, OldIsland, OldCity",
        "headquarters at 32 N OldStreet., Milano, WY 00000, Statele Unite",
    ),
    ("Flat/RM07, 19F, Kodak House II", "32 N OldStreet."),
    ("39 Healthy street East, North Point", "Milano, WY 00000"),
    ("OldIsland, OldCity", "Statele Unite"),
]

EXTENSIONS = {".html", ".json", ".py", ".xml", ".sh"}


def update_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    original = text
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    if text != original:
        path.write_text(text, encoding="utf-8")
        return True
    return False


def update_sitemap(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    updated = re.sub(
        r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>",
        "<lastmod>2026-09-16</lastmod>",
        text,
    )
    if updated != text:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def main() -> None:
    changed = 0
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix not in EXTENSIONS:
            continue
        if ".git" in path.parts:
            continue
        if update_file(path):
            changed += 1
            print(f"updated: {path.relative_to(ROOT)}")
    if update_sitemap(ROOT / "sitemap.xml"):
        changed += 1
        print("updated: sitemap.xml (lastmod)")
    print(f"Done. {changed} files changed.")


if __name__ == "__main__":
    main()
