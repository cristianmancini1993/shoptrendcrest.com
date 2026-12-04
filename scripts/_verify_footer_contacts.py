#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify and normalize site-footer__company blocks."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

COMPANY = "CAPITALADV S.R.L."
STREET = "CORSO BUENOS AIRES 64"
CITY = "20124 Milano"
COUNTRY = "Italy"

CANONICAL_BLOCK = (
    '<div class="site-footer__company">\n'
    f'      <p class="site-footer__company-name"><strong>{COMPANY}</strong></p>\n'
    f'      <p class="site-footer__company-line">{STREET}</p>\n'
    f'      <p class="site-footer__company-line">{CITY}</p>\n'
    f'      <p class="site-footer__company-line">{COUNTRY}</p>\n'
    "    </div>"
)

COMPANY_BLOCK_RE = re.compile(
    r'<div class="site-footer__company">\s*'
    r'<p class="site-footer__company-name"><strong>[^<]+</strong></p>\s*'
    r'(?:<p class="site-footer__company-line">[^<]+</p>\s*)+'
    r"</div>",
    re.IGNORECASE,
)


def should_skip(path: Path) -> bool:
    parts = set(path.parts)
    if "archive" in parts:
        return True
    if "sync-conflict" in path.name:
        return True
    return False


def main() -> None:
    changed = 0
    missing: list[str] = []
    already_ok = 0

    for path in ROOT.rglob("*.html"):
        if should_skip(path):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if "site-footer" not in content:
            continue
        if not COMPANY_BLOCK_RE.search(content):
            missing.append(str(path.relative_to(ROOT)).replace("\\", "/"))
            continue
        canonical_in = CANONICAL_BLOCK in content
        updated = COMPANY_BLOCK_RE.sub(CANONICAL_BLOCK, content)
        if updated != content:
            path.write_text(updated, encoding="utf-8", newline="\n")
            changed += 1
        elif canonical_in:
            already_ok += 1

    print(f"Normalized {changed} files")
    print(f"Already correct: {already_ok}")
    print(f"Missing company block: {len(missing)}")
    for m in missing[:30]:
        print(f"  {m}")


def verify_shoptrendcrest() -> int:
    bad: list[str] = []
    for path in ROOT.rglob("*.html"):
        if should_skip(path):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if "shoptrendcrest" not in content:
            continue
        if "site-footer__company" not in content:
            continue
        if CANONICAL_BLOCK.replace("\n", "") not in content.replace("\n", " "):
            if '<p class="site-footer__company-line">Italy</p>' not in content:
                bad.append(str(path.relative_to(ROOT)))
        if "CORSO BUENOS AIRES 64" not in content or "20124 Milano" not in content:
            bad.append(f"{path.relative_to(ROOT)} (missing street)")
    print(f"Shoptrendcrest footer issues: {len(bad)}")
    for line in bad[:30]:
        print(f"  {line}")
    return len(bad)


if __name__ == "__main__":
    main()
    verify_shoptrendcrest()