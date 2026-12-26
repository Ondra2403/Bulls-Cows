import random
import time

DELKA_CISLA = 4


def generuj_tajne_cislo() -> str:
    """generuje náhodné číslo od 0 do 9 bez počáteční nuly"""
    cislice = list(range(0, 10))

    nahodne = random.sample(cislice, DELKA_CISLA)
    while nahodne[0] == 0:
        nahodne = random.sample(cislice, DELKA_CISLA)

    tajne_cislo = "".join(str(cislo) for cislo in nahodne)
    return tajne_cislo


def je_platny_tip(tip_hrace: str) -> bool:
    """Ověřuje, jestli hráč zadal správné číslo"""
    return not (
        len(tip_hrace) != DELKA_CISLA
        or not tip_hrace.isdecimal()
        or tip_hrace[0] == "0"
        or len(set(tip_hrace)) != len(tip_hrace)
    )


def pocet_krav_byku(tajne_cislo: str, tip_hrace: str) -> tuple[int, int]:
    """spočítá počet krav a býků"""
    bulls = 0
    for i in range(DELKA_CISLA):
        if tip_hrace[i] == tajne_cislo[i]:
            bulls += 1
    cows = len(set(tip_hrace) & set(tajne_cislo)) - bulls
    return bulls, cows


def vypis_vysledek(bulls: int, cows: int) -> None:
    """Vypíše počet býků a krav."""
    if bulls == 1:
        print("1 bull")
    else:
        print(bulls, "bulls")
    if cows == 1:
        print("1 cow")
    else:
        print(cows, "cows")


def main() -> None:
    """Řídí průběh hry Bulls and Cows."""
    tajne_cislo = generuj_tajne_cislo()
    zacatek_hry = time.time()
    print(
        "Čauky",
        46 * "-",
        "Vygeneroval jsem pro Tebe čtyřmístné číslo",
        "Pojďme si zahrát hru Bulls and Cows, alá Logik",
        46 * "-",
        sep="\n",
    )

    pocet_pokusu = 0

    tip_hrace = input("Zadej číslo: ")
    print(46 * "-")
    while True:
        while not je_platny_tip(tip_hrace):
            print(
                "Chyba: Musíš zadat přesně čtyři číslice, "
                "nesmí začínat nulou a číslice se nesmí opakovat"
            )
            tip_hrace = input("Zadej číslo: ")
        pocet_pokusu += 1

        bulls, cows = pocet_krav_byku(tajne_cislo, tip_hrace)
        vypis_vysledek(bulls, cows)

        if tip_hrace == tajne_cislo:
            print("Super, uhádl jsi naše tajné číslo")
            konec_hry = time.time()
            delka_hry = konec_hry - zacatek_hry
            print(f"Trvalo Ti to: {delka_hry:.2f} sekund.")
            if pocet_pokusu == 1:
                print("Uhádl jsi číslo na", pocet_pokusu, "pokus!")
            elif pocet_pokusu < 5:
                print("Uhádl jsi číslo na", pocet_pokusu, "pokusy!")
            else:
                print("Uhádl jsi číslo na", pocet_pokusu, "pokusů!")
            break
        tip_hrace = input("Další tip: ")


if __name__ == "__main__":
    main()
