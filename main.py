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
print(tajne_cislo)