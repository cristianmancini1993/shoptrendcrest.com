# -*- coding: utf-8 -*-
"""Adrice Network form credentials per VELLATO/GRANVELLO offer id (shoptrendcrest.com)."""
from __future__ import annotations

UID = "019fd3ba-5142-7ab3-b965-8163a326c7f9"
WEBHOOK = "https://hook.eu2.make.com/srey7bhi9b1qapk46soc1q9jpb6iwexk"
ACTION = "https://offers.adricenetwork.com/forms/html/"
SCRIPT = "https://offers.adricenetwork.com/forms/html/js-v2/"

# offer_id -> lp, _key, submit button (labels/placeholders come from order_form_locale)
FORMS: dict[str, dict[str, str]] = {
    "1476": {"lp": "1496", "key": "31e9407b5c50cced10662c864645101050908a07", "btn": "Enviar o pedido"},
    "2409": {"lp": "2434", "key": "ba45ebc620cdf881f6b555ebf345c213e544ae0b", "btn": "Rendeljen most"},
    "3176": {"lp": "3210", "key": "ef1eecc2ab3ddc7b01bdc1ecee2c9a5c76a0400b", "btn": "Haz tu pedido"},
    "3177": {"lp": "3211", "key": "feaaf365b3bfd853b4fc9b265145b08a57bafe55", "btn": "Jetzt bestellen"},
    "3178": {"lp": "3212", "key": "554b43383d85970a492667f31cd6bdb35030ae11", "btn": "Užsisakykite dabar"},
    "3179": {"lp": "3213", "key": "9284f944be23b667b5f083f1c256ac6773e78073", "btn": "Zamów teraz"},
    "3251": {"lp": "3285", "key": "d31410347f6a0eeeefaef2785028354e02323e51", "btn": "Objednat nyní"},
    "4095": {"lp": "4135", "key": "846167920ffa5186bf49e51c085dd25da88ee156", "btn": "Pasūtiet tagad"},
    "1387": {"lp": "1406", "key": "bfaf8a8d8f3f5285fbf87c3616581b86f6886e9b", "btn": "Cumpără acum:"},
    "1874": {"lp": "1894", "key": "0fb3b777d6284f2618ee6119070651547029e2a3", "btn": "Kúpte teraz"},
    "1875": {"lp": "1895", "key": "d16aa4ee0aa82cb50fccbf992a6cf6447a237290", "btn": "Kupite Zdaj"},
    "1876": {"lp": "1896", "key": "aff24016433518c2a9c8192afe693f24d9c817c8", "btn": "Kupi sada"},
    "1380": {
        "lp": "1399",
        "key": "d1417fc4c20d95464a585a3a85263874ae664335",
        "btn": "Αγορασε τωρα",
    },
    "4373": {
        "lp": "4413",
        "key": "a0dd47dd694477be3a228c4b7c62eee06108e06c",
        "btn": "ORDINA ORA",
    },
}

CPA: dict[str, float] = {
    "1380": 16.0,
    "1387": 16.0,
    "1476": 16.0,
    "1874": 16.0,
    "1875": 14.0,
    "1876": 15.0,
    "2409": 18.0,
    "3176": 17.0,
    "3177": 22.0,
    "3178": 17.0,
    "3179": 19.0,
    "3251": 15.0,
    "4095": 19.0,
    "4373": 25.0,
}
