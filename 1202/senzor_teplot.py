
def nacti_teploty(s):
    y = 0
    while y < 7:
        teploty.append(float(input("Zadejte teplotu: ")))
        y += 1
    return teploty

def prumerna_hodnota(s):
    pocet_teplot = len(s)
    soucet = 0
    i = 0
    while i < pocet_teplot:
        soucet += s[i]
        i += 1
    return soucet / pocet_teplot
def pocet_podprumeru(s):
    prumer = prumerna_hodnota(s)
    pocet = 0
    i = 0
    while i < len(s):
        if s[i] < prumer:
            pocet += 1
        i += 1
    return pocet
def pocet_nadprumeru(s):
    prumer = prumerna_hodnota(s)
    pocet = 0
    i = 0
    while i < len(s):
        if s[i] > prumer:
            pocet += 1
        i += 1
    return pocet

teploty = []
print(f"Průměrná teplota {teploty}: {prumerna_hodnota(nacti_teploty(teploty))}")
teploty.sort()
print(f"nejnižší teplota: {teploty[0]}")
print(f"počet dní kdy byla teplota podprůměrná: {pocet_podprumeru(teploty)}")
print(f"počet dní kdy byla teplota nadprůměrná: {pocet_nadprumeru(teploty)}")