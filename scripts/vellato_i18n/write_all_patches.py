#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write patches/{geo}.json with VELLATO-specific copy."""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).parent
PATCH_DIR = ROOT / "patches"
HUB_PACK = ROOT.parents[2] / "shoptrendcrest.com" / "scripts" / "granvello_i18n" / "pack_data"

import importlib.util

def load_git():
    p = HUB_PACK.parent / "it_source.py"
    spec = importlib.util.spec_from_file_location("git", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.IT

from it_source import IT  # noqa: E402

GEOS = ("gr", "ro", "pt", "sk", "si", "hr", "hu", "es", "de", "lt", "pl", "cz", "lv")

PRICES = {
    "gr": (94.0, "EUR"), "ro": (389.0, "RON"), "pt": (99.0, "EUR"), "sk": (89.0, "EUR"),
    "si": (89.0, "EUR"), "hr": (89.0, "EUR"), "hu": (31999.0, "HUF"), "es": (89.0, "EUR"),
    "de": (109.0, "EUR"), "lt": (99.0, "EUR"), "pl": (399.0, "PLN"), "cz": (1999.0, "CZK"),
    "lv": (99.0, "EUR"),
}


def fmt_price(amount: float, currency: str) -> str:
    if currency == "RON":
        return f"{int(amount)} lei"
    if currency == "HUF":
        return f"{int(amount):,}".replace(",", " ") + " Ft"
    if currency == "CZK":
        return f"{int(amount):,}".replace(",", " ") + " Kč"
    if currency == "PLN":
        return f"{int(amount)} zł"
    return f"{int(amount)} €"


def per_unit(price: float, currency: str) -> str:
    if currency == "HUF":
        return f"{max(1, int(round(price / 9 / 1000)))} ezer"
    if currency == "PLN":
        return f"{int(round(price / 9))} zł"
    if currency == "CZK":
        return f"{int(round(price / 9))} Kč"
    if currency == "RON":
        return f"{int(round(price / 9))} lei"
    return f"{int(round(price / 9))} €"


# --- multilingual snippets (geo key = geo folder) ---
T = {
    "meta_title": {
        "de": "VELLATO™ – Langlebige Antihaft-Küche | Zahlung beim Kurier",
        "es": "VELLATO™ – Batería antiadherente duradera | Pago al mensajero",
        "pt": "VELLATO™ – Conjunto antiaderente duradouro | Pagamento na entrega",
        "fr": "VELLATO™ – Batterie antiadhésive durable | Paiement à la livraison",
        "ro": "VELLATO™ – Set antiaderent durabil | Plată la curier",
        "pl": "VELLATO™ – Trwały zestaw z powłoką | Płatność przy odbiorze",
        "cz": "VELLATO™ – Odolná nepřilnavá sada | Platba při doručení",
        "sk": "VELLATO™ – Odolná nepriľnavá sada | Platba pri doručení",
        "hu": "VELLATO™ – Tartós bevonatú edényszett | Utánvét",
        "hr": "VELLATO™ – Izdržljiv neprijanjajući set | Plaćanje pouzećem",
        "si": "VELLATO™ – Trajna nelepilna posoda | Plačilo ob prevzemu",
        "lt": "VELLATO™ – Ilgaamžis indų rinkinys | Mokėjimas pristatymo metu",
        "lv": "VELLATO™ – Izturīgs pannu komplekts | Apmaksa piegādē",
        "gr": "VELLATO™ – Ανθεκτικά αντικολλητικά σκεύη | Πληρωμή στον courier",
    },
    "topbar": {
        "de": "🔥 9 TEILE ZUM PREIS EINER PFANNE · −50 % · ZAHLUNG BEI LIEFERUNG 🔥",
        "es": "🔥 9 PIEZAS AL PRECIO DE UNA SARTÉN · −50 % · PAGO CONTRA REEMBOLSO 🔥",
        "pt": "🔥 9 PEÇAS PELO PREÇO DE UMA FRIGIDEIRA · −50 % · PAGAMENTO NA ENTREGA 🔥",
        "ro": "🔥 9 PIESE CÂT O TIGAIE DIN MAGAZIN · −50 % · PLATĂ RAMBURS 🔥",
        "pl": "🔥 9 CZĘŚCI W CENIE JEDNEJ PATELNI · −50 % · PŁATNOŚĆ PRZY ODBIORZE 🔥",
        "cz": "🔥 9 DÍLŮ ZA CENU JEDNÉ PÁNVE · −50 % · DOBÍRKOU 🔥",
        "sk": "🔥 9 KUSOV ZA CENU JEDNEJ PANVICE · −50 % · PLATBA PRI DORUČENÍ 🔥",
        "hu": "🔥 9 DARAB EGY SERPENYŐ ÁRÁÉRT · −50 % · UTÁNVÉTEL 🔥",
        "hr": "🔥 9 KOMADA PO CIJENI JEDNE TAVE · −50 % · PLAĆANJE POUZEĆEM 🔥",
        "si": "🔥 9 KOSOV ZA CENO ENI PONVE · −50 % · PLAČILO OB PREVZEMU 🔥",
        "lt": "🔥 9 DALIŲ UŽ VIENO KEPTUVO KAINĄ · −50 % · MOKĖJIMAS PRISTATYMO METU 🔥",
        "lv": "🔥 9 GB. PAR VIENAS PANNAS CENU · −50 % · APMAKSA PIEGĀDĒ 🔥",
        "gr": "🔥 9 ΤΕΜΑΧΙΑ ΣΤΗΝ ΤΙΜΗ ΜΙΑΣ ΤΗΓΑΝΙΑΣ · −50 % · ΠΛΗΡΩΜΗ ΜΕΤΑΦΟΡΙΚΩ 🔥",
    },
}


def gtext(geo: str, key: str, fallback: str = "") -> str:
    block = T.get(key, {})
    return block.get(geo, block.get("es", fallback))


def core_patch(geo: str, now: str, unit: str, country: str) -> dict:
    """VELLATO-specific overrides not taken from granvello pack."""
    price9 = f"{now} per 9 pezzi"  # placeholder replaced below
    p = fmt_price(PRICES[geo][0], PRICES[geo][1])
    u = per_unit(PRICES[geo][0], PRICES[geo][1])

    # price phrasing per geo
    price_gran = {
        "de": f"{p} für 9 Teile",
        "es": f"{p} por 9 piezas",
        "pt": f"{p} por 9 peças",
        "ro": f"{p} pentru 9 piese",
        "pl": f"{p} za 9 elementów",
        "cz": f"{p} za 9 dílů",
        "sk": f"{p} za 9 kusov",
        "hu": f"{p} 9 darabért",
        "hr": f"{p} za 9 komada",
        "si": f"{p} za 9 kosov",
        "lt": f"{p} už 9 dalių",
        "lv": f"{p} par 9 gab.",
        "gr": f"{p} για 9 τεμάχια",
    }[geo]

    h1 = {
        "de": f"Eine gute Pfanne im Supermarkt kostet so viel wie dieses komplette Set. 9 GRANVELLO™-Teile für {p}, knapp über {u} pro Stück.",
        "es": f"Una buena sartén en el súper cuesta lo mismo que todo este set. 9 piezas GRANVELLO™ por {p}, poco más de {u} cada una.",
        "pt": f"Uma boa frigideira no supermercado custa o mesmo que este conjunto completo. 9 peças GRANVELLO™ por {p}, pouco mais de {u} cada.",
        "ro": f"O tigaie bună din magazin costă cât tot setul. 9 piese GRANVELLO™ la {p}, puțin peste {u} fiecare.",
        "pl": f"Dobra patelnia w sklepie kosztuje tyle co cały ten zestaw. 9 elementów GRANVELLO™ za {p}, niecałe {u} za sztukę.",
        "cz": f"Dobrá pánev v obchodě stojí jako celá tato sada. 9 dílů GRANVELLO™ za {p}, něco přes {u} za kus.",
        "sk": f"Dobrá panvica v obchode stojí ako celá táto sada. 9 kusov GRANVELLO™ za {p}, niečo cez {u} za kus.",
        "hu": f"Egy jó serpenyő a szuperben annyi, mint az egész szett. 9 db GRANVELLO™ {p}-ért, darabonként alig több mint {u}.",
        "hr": f"Dobra tava u trgovini košta koliko i cijeli set. 9 komada GRANVELLO™ za {p}, nešto više od {u} po komadu.",
        "si": f"Dobra ponva v trgovini stane kot celoten set. 9 kosov GRANVELLO™ za {p}, malo čez {u} na kos.",
        "lt": f"Gera keptuvė parduotuvėje kainuoja kaip visas šis rinkinys. 9 GRANVELLO™ dalys už {p}, šiek tiek daugiau nei {u} už vienetą.",
        "lv": f"Lieliska panna veikalā maksā tikpat kā viss komplekts. 9 GRANVELLO™ gabali par {p}, nedaudz virs {u} par gabalu.",
        "gr": f"Μια καλή τηγάνι στο σούπερ κοστίζει όσο όλο το σετ. 9 τεμάχια GRANVELLO™ στα {p}, λίγο πάνω από {u} το ένα.",
    }[geo]

    cta = {
        "de": f"JA, ICH WILL 9 TEILE FÜR {p} · ZAHLUNG BEI LIEFERUNG →",
        "es": f"SÍ, QUIERO 9 PIEZAS POR {p} · PAGO CONTRA REEMBOLSO →",
        "pt": f"SIM, QUERO 9 PEÇAS POR {p} · PAGAMENTO NA ENTREGA →",
        "ro": f"DA, VREAU 9 PIESE LA {p} · PLĂTESC LA LIVRARE →",
        "pl": f"TAK, CHCĘ 9 CZĘŚCI ZA {p} · PŁACĘ PRZY ODBIORZE →",
        "cz": f"ANO, CHCI 9 DÍLŮ ZA {p} · PLATBA NA DOBÍRKU →",
        "sk": f"ÁNO, CHCEM 9 KUSOV ZA {p} · PLATBA PRI DORUČENÍ →",
        "hu": f"IGEN, KÉREM A 9 DARABOT {p}-ÉRT · UTÁNVÉTTEL →",
        "hr": f"DA, ŽELIM 9 KOMADA ZA {p} · PLAĆAM POUZEĆEM →",
        "si": f"DA, ŽELIM 9 KOSOV ZA {p} · PLAČILO OB PREVZEMU →",
        "lt": f"TAIP, NORIU 9 DALIŲ UŽ {p} · MOKĖJU PRISTATYMO METU →",
        "lv": f"JĀ, GRIBU 9 GB. PAR {p} · MAKSĀJU PIEGĀDĒ →",
        "gr": f"ΝΑΙ, ΘΕΛΩ 9 ΤΕΜΑΧΙΑ ΣΤΑ {p} · ΠΛΗΡΩΜΩ ΜΕΤΑΦΟΡΙΚΩ →",
    }[geo]

    faq_a2 = {
        "de": f"Nein: Sie zahlen {p} beim Kurier bei Erhalt.",
        "es": f"No: entregas {p} al mensajero cuando recibes el paquete.",
        "pt": f"Não: paga {p} ao estafeta quando recebe a encomenda.",
        "ro": f"Nu: {p} îi plătești curierului când primești coletul.",
        "pl": f"Nie: {p} płacisz kurierowi przy odbiorze paczki.",
        "cz": f"Ne: {p} zaplatíte kurýrovi při převzetí balíku.",
        "sk": f"Nie: {p} zaplatíte kuriérovi pri prevzatí balíka.",
        "hu": f"Nem: {p}-ot a futárnak fizet, amikor megkapja a csomagot.",
        "hr": f"Ne: {p} plaćate kuriru kad primite paket.",
        "si": f"Ne: {p} plačate kurirju ob prevzemu paketa.",
        "lt": f"Ne: {p} sumokėsite kurjeriui gavę siuntą.",
        "lv": f"Nē: {p} maksājat kurjeram, kad saņemat sūtījumu.",
        "gr": f"Όχι: {p} τα δίνετε στον courier όταν παραλαμβάνετε το δέμα.",
    }[geo]

    ty_s3 = {
        "de": f"Sie erhalten VELLATO™ zu Hause und <strong>zahlen {p} beim Kurier</strong>",
        "es": f"Recibes VELLATO™ en casa y <strong>pagas {p} al mensajero</strong>",
        "pt": f"Recebe VELLATO™ em casa e <strong>paga {p} ao estafeta</strong>",
        "ro": f"Primești VELLATO™ acasă și <strong>plătești {p} curierului</strong>",
        "pl": f"Dostajesz VELLATO™ do domu i <strong>płacisz {p} kurierowi</strong>",
        "cz": f"Obdržíte VELLATO™ doma a <strong>zaplatíte {p} kurýrovi</strong>",
        "sk": f"Dostanete VELLATO™ domov a <strong>zaplatíte {p} kuriérovi</strong>",
        "hu": f"Otthonra érkezik a VELLATO™ és <strong>{p}-ot a futárnak fizet</strong>",
        "hr": f"VELLATO™ stiže kući i <strong>plaćate {p} kuriru</strong>",
        "si": f"VELLATO™ prejmete domov in <strong>plačate {p} kurirju</strong>",
        "lt": f"Gausite VELLATO™ namuose ir <strong>sumokėsite {p} kurjeriui</strong>",
        "lv": f"Saņemat VELLATO™ mājās un <strong>maksājat {p} kurjeram</strong>",
        "gr": f"Παραλαμβάνετε VELLATO™ στο σπίτι και <strong>πληρώνετε {p} στον courier</strong>",
    }[geo]

    meta_desc = {
        "de": f"Beschichtung abgenutzt? GRANVELLO™: 9 Teile ohne PTFE/PFOA, Aktion {p}. Zahlung bei Lieferung in Deutschland.",
        "es": f"¿Revestimiento gastado? GRANVELLO™: 9 piezas sin PTFE ni PFOA, promo {p}. Solo pagas contra reembolso en España.",
        "pt": f"Revestimento gasto? GRANVELLO™: 9 peças sem PTFE nem PFOA, promoção {p}. Paga só na entrega em Portugal.",
        "ro": f"Strat uzat? GRANVELLO™: 9 piese fără PTFE/PFOA, promo {p}. Plătești doar la livrare în România.",
        "pl": f"Zużyta powłoka? GRANVELLO™: 9 elementów bez PTFE i PFOA, promocja {p}. Płatność przy odbiorze w Polsce.",
        "cz": f"Opotřebený povrch? GRANVELLO™: 9 dílů bez PTFE a PFOA, akce {p}. Platba na dobírku v Česku.",
        "sk": f"Opotrebovaný povrch? GRANVELLO™: 9 kusov bez PTFE a PFOA, akcia {p}. Platba pri doručení na Slovensku.",
        "hu": f"Kopott bevonat? GRANVELLO™: 9 darab PTFE és PFOA nélkül, akció: {p}. Utánvét Magyarországon.",
        "hr": f"Istrošen premaz? GRANVELLO™: 9 komada bez PTFE i PFOA, promo {p}. Pouzeće u Hrvatskoj.",
        "si": f"Obnojen premaz? GRANVELLO™: 9 kosov brez PTFE in PFOA, promocija {p}. Plačilo ob prevzemu v Sloveniji.",
        "lt": f"Nusidėvėjęs sluoksnis? GRANVELLO™: 9 dalys be PTFE ir PFOA, akcija {p}. Mokėjimas pristatymo metu Lietuvoje.",
        "lv": f"Nolietots pārklājums? GRANVELLO™: 9 gab. bez PTFE un PFOA, akcija {p}. Apmaksa piegādē Latvijā.",
        "gr": f"Φθαρμένη επίστρωση; GRANVELLO™: 9 τεμάχια χωρίς PTFE/PFOA, προσφορά {p}. Πληρωμή μεταφορέα στην Ελλάδα.",
    }[geo]

    og_title = {
        "de": "VELLATO™ — Antihaft-Töpfe, die nicht abblättern",
        "es": "VELLATO™ — Ollas antiadherentes que no se desconchan",
        "pt": "VELLATO™ — Panelas antiaderentes que não descascam",
        "ro": "VELLATO™ — Crătițe antiaderente care nu se desprind",
        "pl": "VELLATO™ — Garnki z powłoką, która nie schodzi",
        "cz": "VELLATO™ — Nepřilnavé hrnce, které neolupují",
        "sk": "VELLATO™ — Nepriľnavé hrnce, ktoré neolupujú",
        "hu": "VELLATO™ — Bevonatos edények, amelyek nem kopnak le",
        "hr": "VELLATO™ — Lonci koji se ne ljuskaju",
        "si": "VELLATO™ — Posoda, ki se ne odluskuje",
        "lt": "VELLATO™ — Indai, kurie nenuskyla",
        "lv": "VELLATO™ — Katli, kas nebrāc nost",
        "gr": "VELLATO™ — Αντικολλητικά σκεύη που δεν ξεφλουδίζουν",
    }[geo]

    og_desc = {
        "de": "Komplettes Set, gleichmäßige Hitze, Induktion und Spülmaschine. Nachnahme in ganz Deutschland.",
        "es": "Batería completa, calor uniforme, inducción y lavavajillas. Contra reembolso en toda España.",
        "pt": "Conjunto completo, calor uniforme, indução e máquina de lavar loiça. Pagamento na entrega em Portugal.",
        "ro": "Set complet, căldură uniformă, inducție și mașină de spălat vase. Ramburs în toată România.",
        "pl": "Kompletny zestaw, równomierne grzanie, indukcja i zmywarka. Pobranie w całej Polsce.",
        "cz": "Kompletní sada, rovnoměrné teplo, indukce i myčka. Dobírka po celém Česku.",
        "sk": "Kompletná sada, rovnomerné teplo, indukcia a umývačka. Dobierka po celom Slovensku.",
        "hu": "Teljes szett, egyenletes hő, indukció és mosogatógép. Utánvét az egész országban.",
        "hr": "Kompletan set, ravnomjerna toplina, indukcija i perilica. Pouzeće u cijeloj Hrvatskoj.",
        "si": "Kompletna zbirka, enakomerna toplota, indukcija in pomivalni stroj. Plačilo ob prevzemu po Sloveniji.",
        "lt": "Pilnas rinkinys, tolygus karštis, indukcija ir indaplovė. Mokėjimas pristatymo metu Lietuvoje.",
        "lv": "Pilns komplekts, vienmērīga siltums, indukcija un trauku mašīna. Apmaksa piegādē visā Latvijā.",
        "gr": "Πλήρες σετ, ομοιόμορφη θέρμανση, επαγωγή και πλυντήριο. Αντικαταβολή σε όλη την Ελλάδα.",
    }[geo]

    rating = {
        "de": "Durchschnitt <strong>4,9/5</strong> — über <strong>6.500</strong> Familien haben VELLATO™ bereits gewählt",
        "es": "Valoración media <strong>4,9/5</strong> — más de <strong>6.500</strong> familias ya eligieron VELLATO™",
        "pt": "Classificação média <strong>4,9/5</strong> — mais de <strong>6.500</strong> famílias já escolheram VELLATO™",
        "ro": "Notă medie <strong>4,9/5</strong> — peste <strong>6.500</strong> de familii au ales deja VELLATO™",
        "pl": "Średnia ocena <strong>4,9/5</strong> — ponad <strong>6 500</strong> rodzin wybrało VELLATO™",
        "cz": "Průměrné hodnocení <strong>4,9/5</strong> — více než <strong>6 500</strong> rodin už zvolilo VELLATO™",
        "sk": "Priemerné hodnotenie <strong>4,9/5</strong> — viac ako <strong>6 500</strong> rodín už zvolilo VELLATO™",
        "hu": "Átlagos értékelés <strong>4,9/5</strong> — több mint <strong>6 500</strong> család választotta a VELLATO™-t",
        "hr": "Prosjecna ocjena <strong>4,9/5</strong> — više od <strong>6.500</strong> obitelji već je odabralo VELLATO™",
        "si": "Povprečna ocena <strong>4,9/5</strong> — več kot <strong>6.500</strong> družin je že izbralo VELLATO™",
        "lt": "Vidutinis įvertinimas <strong>4,9/5</strong> — daugiau nei <strong>6 500</strong> šeimų jau rinkosi VELLATO™",
        "lv": "Vidējais vērtējums <strong>4,9/5</strong> — vairāk nekā <strong>6 500</strong> ģimenes jau izvēlējušās VELLATO™",
        "gr": "Μέση βαθμολογία <strong>4,9/5</strong> — πάνω από <strong>6.500</strong> οικογένειες επέλεξαν ήδη VELLATO™",
    }[geo]

    return {
        "meta_title": T["meta_title"][geo],
        "meta_desc": meta_desc,
        "og_title": og_title,
        "og_desc": og_desc,
        "topbar": T["topbar"][geo],
        "rating": rating,
        "h1": h1,
        "cta": cta,
        "cmp_r_price_gran": price_gran,
        "faq_a2": faq_a2,
        "ty_s3": ty_s3,
        "ty_step3": ty_s3,
        "faq_cash_price": p,
    }


def adapt_from_granvello(k: str, v: str, geo: str) -> str:
    v = (
        v.replace("12-teiliges Set", "9-teiliges Set")
        .replace("12-teilig", "9-teilig")
        .replace("12 GRANVELLO™", "9 GRANVELLO™")
        .replace("12-teiliges", "9-teiliges")
        .replace("12 pezzi", "9 pezzi")
        .replace("12 pieces", "9 pieces")
        .replace("Set da 12", "Set da 9")
        .replace("kit da 12", "kit da 9")
        .replace("12-teilig", "9-teilig")
        .replace("12 dielov", "9 dielov")
        .replace("12 kusov", "9 kusov")
        .replace("12 elementów", "9 elementów")
        .replace("12 części", "9 części")
        .replace("shoptrendcrest", "shoptrendcrest")
        .replace("GRANVELLO™-Bestellung", "VELLATO™-Anfrage")
        .replace("GRANVELLO™-Bestellung", "VELLATO™")
    )
    if k == "live_default" or k == "live_data":
        v = v.replace("GRANVELLO™-Angebot", "VELLATO™-Angebot").replace("GRANVELLO™", "VELLATO™")
    if k.startswith("ty_"):
        v = v.replace("GRANVELLO™", "VELLATO™").replace("Bestellung", "Anfrage")
    if k == "t_h2":
        v = v.replace("Nach GRANVELLO™", "Mit VELLATO™").replace("Dopo GRANVELLO™", "Con VELLATO™")
    if k == "form_btn":
        btn = {
            "de": "ANFRAGE SENDEN →",
            "es": "ENVIAR SOLICITUD →",
            "pt": "ENVIAR PEDIDO →",
            "ro": "TRIMIT CEREREA →",
            "pl": "WYŚLIJ ZGŁOSZENIE →",
            "cz": "ODESLAT ŽÁDOST →",
            "sk": "ODOSLAŤ ŽIADOSŤ →",
            "hu": "KÉRELEM KÜLDÉSE →",
            "hr": "POŠALJI ZAHTJEV →",
            "si": "POŠLJI POVPRAŠEVANJE →",
            "lt": "SIŲSTI UŽKLAUSĄ →",
            "lv": "SŪTĪT PIETEIKUMU →",
            "gr": "ΑΠΟΣΤΟΛΗ ΑΙΤΗΜΑΤΟΣ →",
        }
        return btn.get(geo, v)
    return v


def compare_block(geo: str, price_gran: str) -> dict:
    blocks = {
        "de": {
            "cmp_label": "Vergleichstabelle",
            "cmp_h2": "Eine Supermarkt-Pfanne oder 9 GRANVELLO™-Teile?",
            "cmp_aria": "Vergleich Supermarkt-Pfanne und GRANVELLO",
            "cmp_th0": "Punkt",
            "cmp_th1": "Eine Pfanne im Supermarkt",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Preis",
            "cmp_r_price_super": "So viel wie das ganze Set",
            "cmp_r_pieces_l": "Teile",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Deckel",
            "cmp_r_lids_super": "Oft extra",
            "cmp_r_lids_gran": "Glas, inklusive",
            "cmp_r_ind_l": "Induktion",
            "cmp_r_ind_super": "Nicht immer",
            "cmp_r_ind_gran": "Ja",
            "cmp_r_oven_l": "Ofen",
            "cmp_r_oven_super": "Selten",
            "cmp_r_oven_gran": "Bis 230 °C",
            "cmp_r_dw_l": "Spülmaschine",
            "cmp_r_dw_super": "Nicht immer",
            "cmp_r_dw_gran": "Ja",
            "cmp_r_pay_l": "Zahlung",
            "cmp_r_pay_super": "Sofort an der Kasse",
            "cmp_r_pay_gran": "Bei Lieferung",
            "cmp_r_ret_l": "Rückgabe",
            "cmp_r_ret_super": "Mit Kassenzettel im Laden",
            "cmp_r_ret_gran": "30 Tage von zu Hause",
            "cmp_r_war_l": "Garantie",
            "cmp_r_war_super": "Unterschiedlich",
            "cmp_r_war_gran": "2 Jahre",
        },
        "es": {
            "cmp_label": "Tabla comparativa",
            "cmp_h2": "¿Una sartén del súper o 9 piezas GRANVELLO™?",
            "cmp_aria": "Comparación entre sartén de supermercado y GRANVELLO",
            "cmp_th0": "Concepto",
            "cmp_th1": "Una sartén del supermercado",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Precio",
            "cmp_r_price_super": "Lo mismo que todo el set",
            "cmp_r_pieces_l": "Piezas",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Tapas",
            "cmp_r_lids_super": "A menudo aparte",
            "cmp_r_lids_gran": "De cristal, incluidas",
            "cmp_r_ind_l": "Inducción",
            "cmp_r_ind_super": "No siempre",
            "cmp_r_ind_gran": "Sí",
            "cmp_r_oven_l": "Horno",
            "cmp_r_oven_super": "Rara vez",
            "cmp_r_oven_gran": "Hasta 230 °C",
            "cmp_r_dw_l": "Lavavajillas",
            "cmp_r_dw_super": "No siempre",
            "cmp_r_dw_gran": "Sí",
            "cmp_r_pay_l": "Pago",
            "cmp_r_pay_super": "En caja al momento",
            "cmp_r_pay_gran": "Contra reembolso",
            "cmp_r_ret_l": "Devolución",
            "cmp_r_ret_super": "Con ticket, en tienda",
            "cmp_r_ret_gran": "30 días desde casa",
            "cmp_r_war_l": "Garantía",
            "cmp_r_war_super": "Variable",
            "cmp_r_war_gran": "2 años",
        },
    }
    # For langs without dedicated table copy, reuse granvello-pack-derived labels via es/de seed
    templates = {
        "pt": {
            "cmp_label": "Tabela comparativa",
            "cmp_h2": "Uma frigideira no supermercado ou 9 peças GRANVELLO™?",
            "cmp_aria": "Comparação entre frigideira de supermercado e GRANVELLO",
            "cmp_th0": "Item",
            "cmp_th1": "Uma frigideira no supermercado",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Preço",
            "cmp_r_price_super": "O mesmo que o conjunto todo",
            "cmp_r_pieces_l": "Peças",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Tampas",
            "cmp_r_lids_super": "Muitas vezes à parte",
            "cmp_r_lids_gran": "Em vidro, incluídas",
            "cmp_r_ind_l": "Indução",
            "cmp_r_ind_super": "Nem sempre",
            "cmp_r_ind_gran": "Sim",
            "cmp_r_oven_l": "Forno",
            "cmp_r_oven_super": "Raramente",
            "cmp_r_oven_gran": "Até 230 °C",
            "cmp_r_dw_l": "Máquina de loiça",
            "cmp_r_dw_super": "Nem sempre",
            "cmp_r_dw_gran": "Sim",
            "cmp_r_pay_l": "Pagamento",
            "cmp_r_pay_super": "Na caixa, na hora",
            "cmp_r_pay_gran": "Na entrega",
            "cmp_r_ret_l": "Devolução",
            "cmp_r_ret_super": "Com recibo, na loja",
            "cmp_r_ret_gran": "30 dias em casa",
            "cmp_r_war_l": "Garantia",
            "cmp_r_war_super": "Variável",
            "cmp_r_war_gran": "2 anos",
        },
        "ro": {
            "cmp_label": "Tabel comparativ",
            "cmp_h2": "O tigaie din magazin sau 9 piese GRANVELLO™?",
            "cmp_aria": "Comparație între tigaie de magazin și GRANVELLO",
            "cmp_th0": "Element",
            "cmp_th1": "O tigaie din magazin",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Preț",
            "cmp_r_price_super": "Cât tot setul",
            "cmp_r_pieces_l": "Piese",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Capace",
            "cmp_r_lids_super": "Des separate",
            "cmp_r_lids_gran": "Sticlă, incluse",
            "cmp_r_ind_l": "Inducție",
            "cmp_r_ind_super": "Nu mereu",
            "cmp_r_ind_gran": "Da",
            "cmp_r_oven_l": "Cuptor",
            "cmp_r_oven_super": "Rar",
            "cmp_r_oven_gran": "Până la 230 °C",
            "cmp_r_dw_l": "Mașină de spălat",
            "cmp_r_dw_super": "Nu mereu",
            "cmp_r_dw_gran": "Da",
            "cmp_r_pay_l": "Plată",
            "cmp_r_pay_super": "La casă, imediat",
            "cmp_r_pay_gran": "La livrare",
            "cmp_r_ret_l": "Retur",
            "cmp_r_ret_super": "Cu bon, în magazin",
            "cmp_r_ret_gran": "30 zile de acasă",
            "cmp_r_war_l": "Garanție",
            "cmp_r_war_super": "Variabil",
            "cmp_r_war_gran": "2 ani",
        },
        "pl": {
            "cmp_label": "Tabela porównawcza",
            "cmp_h2": "Patelnia ze sklepu czy 9 elementów GRANVELLO™?",
            "cmp_aria": "Porównanie patelni sklepowej i GRANVELLO",
            "cmp_th0": "Pozycja",
            "cmp_th1": "Patelnia ze sklepu",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Cena",
            "cmp_r_price_super": "Tyle co cały zestaw",
            "cmp_r_pieces_l": "Elementy",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Pokrywy",
            "cmp_r_lids_super": "Często osobno",
            "cmp_r_lids_gran": "Szklane, w zestawie",
            "cmp_r_ind_l": "Indukcja",
            "cmp_r_ind_super": "Nie zawsze",
            "cmp_r_ind_gran": "Tak",
            "cmp_r_oven_l": "Piekarnik",
            "cmp_r_oven_super": "Rzadko",
            "cmp_r_oven_gran": "Do 230 °C",
            "cmp_r_dw_l": "Zmywarka",
            "cmp_r_dw_super": "Nie zawsze",
            "cmp_r_dw_gran": "Tak",
            "cmp_r_pay_l": "Płatność",
            "cmp_r_pay_super": "Od razu przy kasie",
            "cmp_r_pay_gran": "Przy odbiorze",
            "cmp_r_ret_l": "Zwrot",
            "cmp_r_ret_super": "Z paragonem w sklepie",
            "cmp_r_ret_gran": "30 dni z domu",
            "cmp_r_war_l": "Garantia",
            "cmp_r_war_super": "Różnie",
            "cmp_r_war_gran": "2 lata",
        },
        "cz": {
            "cmp_label": "Srovnávací tabulka",
            "cmp_h2": "Pánev z obchodu nebo 9 dílů GRANVELLO™?",
            "cmp_aria": "Srovnání supermarketové pánve a GRANVELLO",
            "cmp_th0": "Položka",
            "cmp_th1": "Pánev z obchodu",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Cena",
            "cmp_r_price_super": "Kolik stojí celá sada",
            "cmp_r_pieces_l": "Díly",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Poklice",
            "cmp_r_lids_super": "Často zvlášť",
            "cmp_r_lids_gran": "Skleněné, v ceně",
            "cmp_r_ind_l": "Indukce",
            "cmp_r_ind_super": "Ne vždy",
            "cmp_r_ind_gran": "Ano",
            "cmp_r_oven_l": "Trouba",
            "cmp_r_oven_super": "Zřídka",
            "cmp_r_oven_gran": "Do 230 °C",
            "cmp_r_dw_l": "Myčka",
            "cmp_r_dw_super": "Ne vždy",
            "cmp_r_dw_gran": "Ano",
            "cmp_r_pay_l": "Platba",
            "cmp_r_pay_super": "Hned u pokladny",
            "cmp_r_pay_gran": "Dobírka",
            "cmp_r_ret_l": "Vrácení",
            "cmp_r_ret_super": "S účtenkou v obchodě",
            "cmp_r_ret_gran": "30 dní z domova",
            "cmp_r_war_l": "Záruka",
            "cmp_r_war_super": "Různě",
            "cmp_r_war_gran": "2 roky",
        },
        "sk": {
            "cmp_label": "Porovnávacia tabuľka",
            "cmp_h2": "Panvica z obchodu alebo 9 kusov GRANVELLO™?",
            "cmp_aria": "Porovnanie supermarketovej panvice a GRANVELLO",
            "cmp_th0": "Položka",
            "cmp_th1": "Panvica z obchodu",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Cena",
            "cmp_r_price_super": "Koľko stojí celá sada",
            "cmp_r_pieces_l": "Kusy",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Pokrievky",
            "cmp_r_lids_super": "Často osobitne",
            "cmp_r_lids_gran": "Sklenené, v cene",
            "cmp_r_ind_l": "Indukcia",
            "cmp_r_ind_super": "Nie vždy",
            "cmp_r_ind_gran": "Áno",
            "cmp_r_oven_l": "Rúra",
            "cmp_r_oven_super": "Zriedka",
            "cmp_r_oven_gran": "Do 230 °C",
            "cmp_r_dw_l": "Umývačka",
            "cmp_r_dw_super": "Nie vždy",
            "cmp_r_dw_gran": "Áno",
            "cmp_r_pay_l": "Platba",
            "cmp_r_pay_super": "Hneď u pokladne",
            "cmp_r_pay_gran": "Pri doručení",
            "cmp_r_ret_l": "Vrátenie",
            "cmp_r_ret_super": "S bločkom v obchode",
            "cmp_r_ret_gran": "30 dní z domu",
            "cmp_r_war_l": "Záruka",
            "cmp_r_war_super": "Rôzne",
            "cmp_r_war_gran": "2 roky",
        },
        "hu": {
            "cmp_label": "Összehasonlító táblázat",
            "cmp_h2": "Szupermarket serpenyő vagy 9 darab GRANVELLO™?",
            "cmp_aria": "Összehasonlítás: bolti serpenyő és GRANVELLO",
            "cmp_th0": "Tétel",
            "cmp_th1": "Egy serpenyő a boltban",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Ár",
            "cmp_r_price_super": "Annyi, mint az egész szett",
            "cmp_r_pieces_l": "Darab",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Fedők",
            "cmp_r_lids_super": "Gyakran külön",
            "cmp_r_lids_gran": "Üveg, benne van",
            "cmp_r_ind_l": "Indukció",
            "cmp_r_ind_super": "Nem mindig",
            "cmp_r_ind_gran": "Igen",
            "cmp_r_oven_l": "Sütő",
            "cmp_r_oven_super": "Ritkán",
            "cmp_r_oven_gran": "230 °C-ig",
            "cmp_r_dw_l": "Mosogatógép",
            "cmp_r_dw_super": "Nem mindig",
            "cmp_r_dw_gran": "Igen",
            "cmp_r_pay_l": "Fizetés",
            "cmp_r_pay_super": "Azonnal a kasszánál",
            "cmp_r_pay_gran": "Utánvét",
            "cmp_r_ret_l": "Visszaküldés",
            "cmp_r_ret_super": "Blokkal az üzletben",
            "cmp_r_ret_gran": "30 nap otthonról",
            "cmp_r_war_l": "Garancia",
            "cmp_r_war_super": "Változó",
            "cmp_r_war_gran": "2 év",
        },
        "hr": {
            "cmp_label": "Usporedna tablica",
            "cmp_h2": "Tava iz trgovine ili 9 komada GRANVELLO™?",
            "cmp_aria": "Usporedba:tava iz trgovine i GRANVELLO",
            "cmp_th0": "Stavka",
            "cmp_th1": "Jedna tava u trgovini",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Cijena",
            "cmp_r_price_super": "Koliko i cijeli set",
            "cmp_r_pieces_l": "Komadi",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Poklopci",
            "cmp_r_lids_super": "Često posebno",
            "cmp_r_lids_gran": "Stakleni, uključeni",
            "cmp_r_ind_l": "Indukcija",
            "cmp_r_ind_super": "Ne uvijek",
            "cmp_r_ind_gran": "Da",
            "cmp_r_oven_l": "Pećnica",
            "cmp_r_oven_super": "Rijetko",
            "cmp_r_oven_gran": "Do 230 °C",
            "cmp_r_dw_l": "Perilica",
            "cmp_r_dw_super": "Ne uvijek",
            "cmp_r_dw_gran": "Da",
            "cmp_r_pay_l": "Plaćanje",
            "cmp_r_pay_super": "Odmah na blagajni",
            "cmp_r_pay_gran": "Pouzeće",
            "cmp_r_ret_l": "Povrat",
            "cmp_r_ret_super": "S računom u trgovini",
            "cmp_r_ret_gran": "30 dana od kuće",
            "cmp_r_war_l": "Jamstvo",
            "cmp_r_war_super": "Različito",
            "cmp_r_war_gran": "2 godine",
        },
        "si": {
            "cmp_label": "Primerjalna tabela",
            "cmp_h2": "Ponva iz trgovine ali 9 kosov GRANVELLO™?",
            "cmp_aria": "Primerjava: trgovska ponva in GRANVELLO",
            "cmp_th0": "Postavka",
            "cmp_th1": "Ponva iz trgovine",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Cena",
            "cmp_r_price_super": "Koliko cel set",
            "cmp_r_pieces_l": "Kosi",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Pokrovki",
            "cmp_r_lids_super": "Pogosto posebej",
            "cmp_r_lids_gran": "Stekleni, vključeni",
            "cmp_r_ind_l": "Indukcija",
            "cmp_r_ind_super": "Ne vedno",
            "cmp_r_ind_gran": "Da",
            "cmp_r_oven_l": "Pečica",
            "cmp_r_oven_super": "Redko",
            "cmp_r_oven_gran": "Do 230 °C",
            "cmp_r_dw_l": "Pomivalni stroj",
            "cmp_r_dw_super": "Ne vedno",
            "cmp_r_dw_gran": "Da",
            "cmp_r_pay_l": "Plačilo",
            "cmp_r_pay_super": "Takoj na blagajni",
            "cmp_r_pay_gran": "Ob prevzemu",
            "cmp_r_ret_l": "Vračilo",
            "cmp_r_ret_super": "Z računom v trgovini",
            "cmp_r_ret_gran": "30 dni od doma",
            "cmp_r_war_l": "Garancija",
            "cmp_r_war_super": "Različno",
            "cmp_r_war_gran": "2 leti",
        },
        "lt": {
            "cmp_label": "Palyginimo lentelė",
            "cmp_h2": "Keptuvė iš parduotuvės ar 9 GRANVELLO™ dalys?",
            "cmp_aria": "Palyginimas: parduotuvės keptuvė ir GRANVELLO",
            "cmp_th0": "Eilutė",
            "cmp_th1": "Keptuvė iš parduotuvės",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Kaina",
            "cmp_r_price_super": "Kiek ir visas rinkinys",
            "cmp_r_pieces_l": "Dalys",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Dangčiai",
            "cmp_r_lids_super": "Dažnai atskirai",
            "cmp_r_lids_gran": "Stikliniai, įskaičiuoti",
            "cmp_r_ind_l": "Indukcija",
            "cmp_r_ind_super": "Ne visada",
            "cmp_r_ind_gran": "Taip",
            "cmp_r_oven_l": "Orkaitė",
            "cmp_r_oven_super": "Retai",
            "cmp_r_oven_gran": "Iki 230 °C",
            "cmp_r_dw_l": "Indaplovė",
            "cmp_r_dw_super": "Ne visada",
            "cmp_r_dw_gran": "Taip",
            "cmp_r_pay_l": "Mokėjimas",
            "cmp_r_pay_super": "Iš karto kasoje",
            "cmp_r_pay_gran": "Pristatymo metu",
            "cmp_r_ret_l": "Grąžinimas",
            "cmp_r_ret_super": "Su čekiu parduotuvėje",
            "cmp_r_ret_gran": "30 dienų iš namų",
            "cmp_r_war_l": "Garantija",
            "cmp_r_war_super": "Skirtingai",
            "cmp_r_war_gran": "2 metai",
        },
        "lv": {
            "cmp_label": "Salīdzinājuma tabula",
            "cmp_h2": "Panna no veikala vai 9 GRANVELLO™ gabalu?",
            "cmp_aria": "Salīdzinājums: veikala panna un GRANVELLO",
            "cmp_th0": "Rinda",
            "cmp_th1": "Panna no veikala",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Cena",
            "cmp_r_price_super": "Cik viss komplekts",
            "cmp_r_pieces_l": "Gabali",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Vāki",
            "cmp_r_lids_super": "Bieži atsevišķi",
            "cmp_r_lids_gran": "Stikla, iekļauti",
            "cmp_r_ind_l": "Indukcija",
            "cmp_r_ind_super": "Ne vienmēr",
            "cmp_r_ind_gran": "Jā",
            "cmp_r_oven_l": "Krāsns",
            "cmp_r_oven_super": "Reti",
            "cmp_r_oven_gran": "Līdz 230 °C",
            "cmp_r_dw_l": "Trauku mašīna",
            "cmp_r_dw_super": "Ne vienmēr",
            "cmp_r_dw_gran": "Jā",
            "cmp_r_pay_l": "Apmaksa",
            "cmp_r_pay_super": "Uzreiz kasē",
            "cmp_r_pay_gran": "Piegādē",
            "cmp_r_ret_l": "Atgriešana",
            "cmp_r_ret_super": "Ar čeku veikalā",
            "cmp_r_ret_gran": "30 dienas no mājām",
            "cmp_r_war_l": "Garantija",
            "cmp_r_war_super": "Dažādi",
            "cmp_r_war_gran": "2 gadi",
        },
        "gr": {
            "cmp_label": "Πίνακας σύγκρισης",
            "cmp_h2": "Τηγάνι σουπερμάρκετ ή 9 τεμάχια GRANVELLO™;",
            "cmp_aria": "Σύγκριση τηγανιού σούπερ και GRANVELLO",
            "cmp_th0": "Στοιχείο",
            "cmp_th1": "Ένα τηγάνι στο σούπερ",
            "cmp_th2": "GRANVELLO™",
            "cmp_r_price_l": "Τιμή",
            "cmp_r_price_super": "Όσο όλο το σετ",
            "cmp_r_pieces_l": "Τεμάχια",
            "cmp_r_pieces_super": "1",
            "cmp_r_pieces_gran": "9",
            "cmp_r_lids_l": "Καπάκια",
            "cmp_r_lids_super": "Συχνά χωριστά",
            "cmp_r_lids_gran": "Γυάλινα, μέσα",
            "cmp_r_ind_l": "Επαγωγή",
            "cmp_r_ind_super": "Όχι πάντα",
            "cmp_r_ind_gran": "Ναι",
            "cmp_r_oven_l": "Φούρνος",
            "cmp_r_oven_super": "Σπάνια",
            "cmp_r_oven_gran": "Έως 230 °C",
            "cmp_r_dw_l": "Πλυντήριο",
            "cmp_r_dw_super": "Όχι πάντα",
            "cmp_r_dw_gran": "Ναι",
            "cmp_r_pay_l": "Πληρωμή",
            "cmp_r_pay_super": "Αμέσως στο ταμείο",
            "cmp_r_pay_gran": "Μεταφορικά",
            "cmp_r_ret_l": "Επιστροφή",
            "cmp_r_ret_super": "Με απόδειξη στο κατάστημα",
            "cmp_r_ret_gran": "30 ημέρες από το σπίτι",
            "cmp_r_war_l": "Εγγύηση",
            "cmp_r_war_super": "Διαφέρει",
            "cmp_r_war_gran": "2 χρόνια",
        },
    }
    templates.update(blocks)
    base = templates.get(geo, templates["es"]).copy()
    base["cmp_r_price_gran"] = price_gran
    return base


ITALIC = {
    "w1_i": {
        "de": "Besser kochen, weniger ausgeben.",
        "es": "Cocinas mejor, gastas menos.",
        "pt": "Cozinha melhor, gasta menos.",
        "ro": "Gătești mai bine, cheltuiești mai puțin.",
        "pl": "Gotujesz lepiej, wydajesz mniej.",
        "cz": "Vaříte lépe, utratíte méně.",
        "sk": "Varíte lepšie, míň miniete.",
        "hu": "Jobban főz, kevesebbet költ.",
        "hr": "Kuhaš bolje, trošiš manje.",
        "si": "Kuhaš bolje, porabiš manj.",
        "lt": "Gaminate geriau, išleidžiate mažiau.",
        "lv": "Gatavojat labāk, tērējat mazāk.",
        "gr": "Μαγειρεύετε καλύτερα, ξοδεύετε λιγότερα.",
    },
    "w2_i": {
        "de": "Ein Topf weniger zum Abwaschen.",
        "es": "Una olla menos que lavar.",
        "pt": "Uma panela a menos para lavar.",
        "ro": "O oală în minus de spălat.",
        "pl": "Jeden garnek mniej do mycia.",
        "cz": "O jeden hrnec méně k mytí.",
        "sk": "O jeden hrniec menej na umývanie.",
        "hu": "Egy edénnyel kevesebb mosogatni való.",
        "hr": "Jedan lonac manje za pranje.",
        "si": "Eno posodo manj za pranje.",
        "lt": "Vienas puodas mažiau plauti.",
        "lv": "Viena katls mazāk mazgāt.",
        "gr": "Ένα σκεύος λιγότερο για πλύσιμο.",
    },
    "w3_i": {
        "de": "Mehr Zeit am Tisch, weniger am Spülbecken.",
        "es": "Más tiempo a la mesa, menos en el fregadero.",
        "pt": "Mais tempo à mesa, menos na pia.",
        "ro": "Mai mult timp la masă, mai puțin la chiuvetă.",
        "pl": "Więcej czasu przy stole, mniej przy zlewie.",
        "cz": "Více času u stolu, méně u dřezu.",
        "sk": "Viac času pri stole, menej pri dreze.",
        "hu": "Több idő az asztalnál, kevesebb a mosogatónál.",
        "hr": "Više vremena za stolom, manje kod sudopera.",
        "si": "Več časa za mizo, manj pri pomivalnem koritu.",
        "lt": "Daugiau laiko prie stalo, mažiau prie kriauklės.",
        "lv": "Vairāk laika pie galda, mazāk pie izlietnes.",
        "gr": "Περισσότερος χρόνος στο τραπέζι, λιγότερος στο νεροχύτη.",
    },
}


def build_patch(geo: str) -> dict:
    git = load_git()
    gpack = json.loads((HUB_PACK / f"{geo}.json").read_text(encoding="utf-8"))
    need = [k for k in IT if k not in git or IT[k] != git[k]]
    core = core_patch(geo, fmt_price(PRICES[geo][0], PRICES[geo][1]), per_unit(PRICES[geo][0], PRICES[geo][1]), "")
    patch = {}
    cmp_extra = compare_block(geo, core["cmp_r_price_gran"])
    for k in need:
        if k in core:
            patch[k] = core[k]
        elif k.startswith("cmp_"):
            patch[k] = cmp_extra.get(k, gpack.get(k, ""))
        elif k in ITALIC:
            patch[k] = ITALIC[k][geo]
        elif k == "live_data" and "live_tpl" in gpack:
            patch[k] = adapt_from_granvello(k, gpack["live_tpl"], geo)
        elif k == "foot_ty_blurb" and "foot_blurb" in gpack:
            patch[k] = adapt_from_granvello(k, gpack["foot_blurb"], geo)
        elif k in gpack:
            patch[k] = adapt_from_granvello(k, gpack[k], geo)
        else:
            raise KeyError(f"{geo}: no source for {k}")
    return patch


def main() -> None:
    PATCH_DIR.mkdir(exist_ok=True)
    for geo in GEOS:
        data = build_patch(geo)
        (PATCH_DIR / f"{geo}.json").write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
        )
        print("wrote patch", geo, len(data))


if __name__ == "__main__":
    main()
