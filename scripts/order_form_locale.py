# -*- coding: utf-8 -*-
"""Adrice tm-order-form fields: order, labels, placeholders (shoptrendcrest VELLATO geos)."""
from __future__ import annotations

from typing import TypedDict


class FieldSpec(TypedDict, total=False):
    label: str
    placeholder: str
    required: bool


class FormLocaleSpec(TypedDict):
    order: list[str]
    fields: dict[str, FieldSpec]
    extras: list[str]


# Uniform layout (IT reference): name → phone → delivery address; 3 fields only.
FORM_LOCALE: dict[str, FormLocaleSpec] = {
    "it": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Nome e cognome*",
                "placeholder": "Mario Rossi",
                "required": True,
            },
            "tel": {
                "label": "Numero di telefono*",
                "placeholder": "+39 312 345 6789",
                "required": True,
            },
            "street-address": {
                "label": "Indirizzo di consegna*",
                "placeholder": "Via Roma 45, Interno 12, 00100 Roma",
                "required": True,
            },
        },
        "extras": [],
    },
    "ro": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Nume și prenume*",
                "placeholder": "Ion Popescu",
                "required": True,
            },
            "tel": {
                "label": "Număr de telefon*",
                "placeholder": "+40 721 234 567",
                "required": True,
            },
            "street-address": {
                "label": "Adresa de livrare*",
                "placeholder": "Strada Victoriei 10, Bl. 2, 010091 București",
                "required": True,
            },
        },
        "extras": [],
    },
    "pt": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Nome e apelido*",
                "placeholder": "João Silva",
                "required": True,
            },
            "tel": {
                "label": "Número de telefone*",
                "placeholder": "+351 912 345 678",
                "required": True,
            },
            "street-address": {
                "label": "Morada de entrega*",
                "placeholder": "Rua Augusta 25, 2.º Dto., 1100-053 Lisboa",
                "required": True,
            },
        },
        "extras": [],
    },
    "sk": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Meno a priezvisko*",
                "placeholder": "Ján Novák",
                "required": True,
            },
            "tel": {
                "label": "Telefónne číslo*",
                "placeholder": "+421 912 345 678",
                "required": True,
            },
            "street-address": {
                "label": "Doručovacia adresa*",
                "placeholder": "Hlavná 12, 811 01 Bratislava",
                "required": True,
            },
        },
        "extras": [],
    },
    "si": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Ime in priimek*",
                "placeholder": "Janez Novak",
                "required": True,
            },
            "tel": {
                "label": "Telefonska številka*",
                "placeholder": "+386 40 123 456",
                "required": True,
            },
            "street-address": {
                "label": "Naslov za dostavo*",
                "placeholder": "Slovenska cesta 5, 1000 Ljubljana",
                "required": True,
            },
        },
        "extras": [],
    },
    "hr": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Ime i prezime*",
                "placeholder": "Ivan Horvat",
                "required": True,
            },
            "tel": {
                "label": "Broj telefona*",
                "placeholder": "+385 91 234 5678",
                "required": True,
            },
            "street-address": {
                "label": "Adresa za dostavu*",
                "placeholder": "Ilica 45, 10000 Zagreb",
                "required": True,
            },
        },
        "extras": [],
    },
    "hu": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Teljes név*",
                "placeholder": "Kovács János",
                "required": True,
            },
            "tel": {
                "label": "Telefonszám*",
                "placeholder": "+36 30 123 4567",
                "required": True,
            },
            "street-address": {
                "label": "Szállítási cím*",
                "placeholder": "Andrássy út 12, 1061 Budapest",
                "required": True,
            },
        },
        "extras": [],
    },
    "es": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Nombre y apellidos*",
                "placeholder": "Carlos García",
                "required": True,
            },
            "tel": {
                "label": "Número de teléfono*",
                "placeholder": "+34 612 34 56 78",
                "required": True,
            },
            "street-address": {
                "label": "Dirección de entrega*",
                "placeholder": "Calle Mayor 15, 3.º B, 28013 Madrid",
                "required": True,
            },
        },
        "extras": [],
    },
    "de": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Vor- und Nachname*",
                "placeholder": "Hans Müller",
                "required": True,
            },
            "tel": {
                "label": "Telefonnummer*",
                "placeholder": "+49 151 23456789",
                "required": True,
            },
            "street-address": {
                "label": "Lieferadresse*",
                "placeholder": "Hauptstraße 10, 10115 Berlin",
                "required": True,
            },
        },
        "extras": [],
    },
    "lt": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Vardas ir pavardė*",
                "placeholder": "Jonas Kazlauskas",
                "required": True,
            },
            "tel": {
                "label": "Telefono numeris*",
                "placeholder": "+370 612 34567",
                "required": True,
            },
            "street-address": {
                "label": "Pristatymo adresas*",
                "placeholder": "Gedimino pr. 12, LT-01103 Vilnius",
                "required": True,
            },
        },
        "extras": [],
    },
    "pl": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Imię i nazwisko*",
                "placeholder": "Jan Kowalski",
                "required": True,
            },
            "tel": {
                "label": "Numer telefonu*",
                "placeholder": "+48 512 345 678",
                "required": True,
            },
            "street-address": {
                "label": "Adres dostawy*",
                "placeholder": "ul. Marszałkowska 45/12, 00-001 Warszawa",
                "required": True,
            },
        },
        "extras": [],
    },
    "cz": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Jméno a příjmení*",
                "placeholder": "Jan Novák",
                "required": True,
            },
            "tel": {
                "label": "Telefonní číslo*",
                "placeholder": "+420 601 234 567",
                "required": True,
            },
            "street-address": {
                "label": "Doručovací adresa*",
                "placeholder": "Václavské náměstí 1, 110 00 Praha",
                "required": True,
            },
        },
        "extras": [],
    },
    "lv": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Vārds un uzvārds*",
                "placeholder": "Jānis Bērziņš",
                "required": True,
            },
            "tel": {
                "label": "Tālruņa numurs*",
                "placeholder": "+371 21 234 567",
                "required": True,
            },
            "street-address": {
                "label": "Piegādes adrese*",
                "placeholder": "Brīvības iela 10, Rīga, LV-1050",
                "required": True,
            },
        },
        "extras": [],
    },
    "gr": {
        "order": ["name", "tel", "street-address"],
        "fields": {
            "name": {
                "label": "Ονοματεπώνυμο*",
                "placeholder": "Γιώργος Παπαδόπουλος",
                "required": True,
            },
            "tel": {
                "label": "Αριθμός τηλεφώνου*",
                "placeholder": "+30 691 234 5678",
                "required": True,
            },
            "street-address": {
                "label": "Διεύθυνση παράδοσης*",
                "placeholder": "Λεωφόρος Συγγρού 45, 117 45 Αθήνα",
                "required": True,
            },
        },
        "extras": [],
    },
}

EXTRA_FIELD_LABELS: dict[str, dict[str, tuple[str, str]]] = {}

FIELD_AUTOCOMPLETE = {
    "name": "name",
    "tel": "tel",
    "street-address": "street-address",
    "address-level2": "address-level2",
    "postal-code": "postal-code",
}

FIELD_INPUT_TYPE = {
    "name": "text",
    "tel": "tel",
    "street-address": "text",
    "address-level2": "text",
    "postal-code": "text",
}


def render_three_fields(loc, indent: str = "        ") -> str:
    """Legacy shim — use render_adrice_fields."""
    if isinstance(loc, dict) and "order" in loc:
        return render_adrice_fields_from_spec(loc, indent)
    raise TypeError("use render_adrice_fields(form_lang)")


def render_adrice_fields(form_lang: str, indent: str = "        ") -> str:
    spec = FORM_LOCALE[form_lang]
    return render_adrice_fields_from_spec(spec, indent, form_lang)


def render_adrice_fields_from_spec(
    spec: FormLocaleSpec, indent: str, form_lang: str | None = None
) -> str:
    i = indent
    lines: list[str] = []
    for key in spec["order"]:
        f = spec["fields"][key]
        req = " required" if f.get("required", True) else ""
        ac = FIELD_AUTOCOMPLETE[key]
        itype = FIELD_INPUT_TYPE[key]
        lines.append(f'{i}<label for="{key}">{f["label"]}</label>')
        lines.append(
            f'{i}<input id="{key}" type="{itype}" name="{key}" autocomplete="{ac}" '
            f'placeholder="{f["placeholder"]}"{req}><br>'
        )
    if form_lang and spec.get("extras"):
        for key in spec["extras"]:
            lab, ph = EXTRA_FIELD_LABELS[form_lang][key]
            ac = FIELD_AUTOCOMPLETE[key]
            lines.append(f'{i}<label for="{key}">{lab}</label>')
            lines.append(
                f'{i}<input id="{key}" type="text" name="{key}" autocomplete="{ac}" '
                f'placeholder="{ph}" ><br>'
            )
    return "\n".join(lines) + "\n"


ORDER_FORM_LOCALE = FORM_LOCALE


def locale_for_path(rel_path: str) -> str | None:
    geo = rel_path.split("/", 1)[0]
    return geo if geo in FORM_LOCALE else None