import random

def generuj_tajne_cislo() -> str:
    """generuje náhodné číslo od 0 do 9 bez počáteční nuly"""
    cislice = list(range(0, 10))

    nahodne = random.sample(cislice, 4)
    while nahodne[0] == 0:
        nahodne = random.sample(cislice, 4)

    tajne_cislo = "".join(str(cislo) for cislo in nahodne)
    return tajne_cislo
tajne_cislo = generuj_tajne_cislo()
print("Tajné číslo pro test:", tajne_cislo)
print("Čauky", 46 * "-", "Vygeneroval jsem pro Tebe 4 náhodná čísla", "Pojďme si zahrát hru Bulls and Cows, alá Logik", 46 * "-", sep="\n")
tip_hrace = input("Zadej číslo: ")
print(46 * "-")

pocet_pokusu = 0
while (
    len(tip_hrace) != 4 
    or not tip_hrace.isnumeric() 
    or tip_hrace[0] == "0"
    or len(set(tip_hrace)) != len(tip_hrace)
):
    pocet_pokusu += 1
    print("Chyba: Musíš zadat přesně čtyři číslice, nesmí začínat nulou a číslice se nesmí opakovat")
    tip_hrace = input("Zadej číslo: ")

def pocet_krav_byku(tajne_cislo: str, tip_hrace: str) -> tuple[int, int]:
    """spočítá počet krav a býků"""
    bulls = 0
    for i in range(4):
        if tip_hrace[i] == tajne_cislo[i]:
            bulls += 1
    cows = len(set(tip_hrace) & set(tajne_cislo)) - bulls
    return bulls, cows
bulls, cows = pocet_krav_byku(tajne_cislo, tip_hrace)

if bulls == 1:
    print("1 bull")
else:
    print(bulls, "bulls")

if cows == 1:
    print("1 cow")
else:
    print(cows, "cows")

tip_hrace = input("Zadej číslo: ")
while True:
    while (
        len(tip_hrace) != 4 
        or not tip_hrace.isnumeric() 
        or tip_hrace[0] == "0"
        or len(set(tip_hrace)) != len(tip_hrace)
    ):
        print("Chyba: Musíš zadat přesně čtyři číslice, nesmí začínat nulou a číslice se nesmí opakovat")
        tip_hrace = input("Zadej číslo: ")

    bulls, cows = pocet_krav_byku(tajne_cislo, tip_hrace)
    print(bulls, cows)    

    if tip_hrace == tajne_cislo:
        print("Super, uhádl jsi naše tajné číslo")
        break
    
    tip_hrace = input("Další tip: ")
    