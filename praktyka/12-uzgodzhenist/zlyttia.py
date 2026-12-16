"""Як репліка зливає свою версію з чужою. Крок 4 — ваш.

Версія — це dict:
    {"znach": <значення>, "ts": <час запису за годинником репліки>, "vuzol": "R1"}
Для журналу замірів `znach` — список записів {"id": "a1b2c3", "tekst": "...", "vuzol": "R1"}.

Перевірка: `python perevirka_zlyttia.py`.
"""


def obyednaty(mia, chuzha):
    """Злит списки замірів за унікальним id, інші значення — через LWW."""
    if mia is None:
        return chuzha
    if chuzha is None:
        return mia

    # Визначаємо версію-переможця за LWW
    peremoha = max(mia, chuzha, key=lambda v: (v["ts"], v["vuzol"]))

    # Якщо обидва значення — списки замірів, об'єднуємо їх за id
    if isinstance(mia["znach"], list) and isinstance(chuzha["znach"], list):
        zapysy = {}

        for zapis in mia["znach"] + chuzha["znach"]:
            zapysy.setdefault(zapis["id"], zapis)

        rezultat = dict(peremoha)
        rezultat["znach"] = list(zapysy.values())
        return rezultat

    # Для інших типів даних залишаємо LWW
    return peremoha

