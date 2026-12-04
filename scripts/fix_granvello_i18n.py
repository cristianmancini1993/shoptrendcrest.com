# -*- coding: utf-8 -*-
import json
from pathlib import Path

GEOS = "ro pt sk si hr hu es de lt pl cz lv gr".split()
root = Path(__file__).resolve().parent / "vellato_i18n"
for g in GEOS:
    p = root / f"{g}.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    for pair in data.get("replacements", []):
        if len(pair) >= 2 and "GRANVELLO" in pair[1]:
            pair[1] = (
                pair[1]
                .replace("GRANVELLO™", "VELLATO™")
                .replace("GRANVELLO", "VELLATO")
            )
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(g)
