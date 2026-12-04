#!/usr/bin/env python3
"""Emit patches/{geo}.json — full VELLATO overrides (keys where copy differs from granvello IT)."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

from it_source import IT

ROOT = Path(__file__).parent
HUB = ROOT.parents[1] / "shoptrendcrest.com" / "scripts" / "granvello_i18n"
PATCH_DIR = ROOT / "patches"


def load_git() -> dict:
    spec = importlib.util.spec_from_file_location("git", HUB / "it_source.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.IT


def keys_needing_patch() -> list[str]:
    git = load_git()
    return [k for k in IT if k not in git or IT[k] != git[k]]


def main() -> None:
    PATCH_DIR.mkdir(exist_ok=True)
    need = keys_needing_patch()
    print("keys needing patch", len(need))
    for path in sorted(PATCH_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        missing = [k for k in need if k not in data]
        if missing:
            print("INCOMPLETE", path.name, len(missing), "missing e.g.", missing[:3])


if __name__ == "__main__":
    main()
