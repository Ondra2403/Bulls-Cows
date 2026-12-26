import random
import time

DELKA_CISLA = 4
DELKA_ODDELOVACE = 46
ERROR_NEPLATNY_TIP = (
    "Chyba: Musíš zadat přesně čtyři číslice, "
    "nesmí začínat nulou a číslice se nesmí opakovat"
)


def generuj_tajne_cislo() -> str:
    """Generuje čtyřmístné číslo se unikátními číslicemi bez počáteční nuly."""
    prvni_cislice = random.choice("123456789")
    ostatni_cislice = random.sample(
        [cislice for cislice in "0123456789" if cislice != prvni_cislice],
        DELKA_CISLA - 1,
    )
    return prvni_cislice + "".join(ostatni_cislice)


def je_platny_tip(tip_hrace: str) -> bool:
    """Ověří, jestli hráč zadal platné čtyřmístné číslo."""
    return not (
        len(tip_hrace) != DELKA_CISLA
        or any(cislice not in "0123456789" for cislice in tip_hrace)
        or tip_hrace[0] == "0"
        or len(set(tip_hrace)) != len(tip_hrace)
    )


def pocet_byku_a_krav(tajne_cislo: str, tip_hrace: str) -> tuple[int, int]:
    """Spočítá počet býků a krav."""
    bulls = sum(
        tajna_cislice == tipovana_cislice
        for tajna_cislice, tipovana_cislice in zip(tajne_cislo, tip_hrace)
    )
    cows = len(set(tip_hrace) & set(tajne_cislo)) - bulls
    return bulls, cows


def vypis_vysledek(bulls: int, cows: int) -> None:
    """Vypíše počet býků a krav."""
    bulls_pripona = "bull" if bulls == 1 else "bulls"
    cows_pripona = "cow" if cows == 1 else "cows"
    print(f"{bulls} {bulls_pripona}")
    print(f"{cows} {cows_pripona}")


def nacti_platny_tip(vyzva: str) -> str:
    """Načte a ověří tip hráče."""
    while True:
        tip_hrace = input(vyzva)
        if je_platny_tip(tip_hrace):
            return tip_hrace
        print(ERROR_NEPLATNY_TIP)


def vypis_oddelovac() -> None:
    """Vypíše oddělovací čáru."""
    print("-" * DELKA_ODDELOVACE)


def koncovka_pokusu(pocet_pokusu: int) -> str:
    """Vybere správnou českou koncovku podle počtu pokusů."""
    posledni_dve_cislice = pocet_pokusu % 100
    posledni_cislice = pocet_pokusu % 10

    if 10 <= posledni_dve_cislice <= 20:
        return "pokusů"
    if posledni_cislice == 1:
        return "pokus"
    if 2 <= posledni_cislice <= 4:
        return "pokusy"
    return "pokusů"


def vypis_uvod() -> None:
    """Vypíše úvodní informace a oddělovací čáry."""
    print("Čauky")
    vypis_oddelovac()
    print("Vygeneroval jsem pro Tebe čtyřmístné číslo")
    print("Pojďme si zahrát hru Bulls and Cows, alá Logik")
    vypis_oddelovac()


def main() -> None:
    """Řídí průběh hry Bulls and Cows."""
    tajne_cislo = generuj_tajne_cislo()
    zacatek_hry = time.time()
    vypis_uvod()
    pocet_pokusu = 0
    tip_hrace = nacti_platny_tip("Zadej číslo: ")
    vypis_oddelovac()

    while True:
        pocet_pokusu += 1
        bulls, cows = pocet_byku_a_krav(tajne_cislo, tip_hrace)
        vypis_vysledek(bulls, cows)

        if tip_hrace == tajne_cislo:
            print("Super, uhádl jsi naše tajné číslo")
            delka_hry = time.time() - zacatek_hry
            print(f"Trvalo Ti to: {delka_hry:.2f} sekund.")
            print(
                f"Uhádl jsi číslo na {pocet_pokusu} "
                f"{koncovka_pokusu(pocet_pokusu)}!"
            )
            break

        tip_hrace = nacti_platny_tip("Další tip: ")


if __name__ == "__main__":
    main()
