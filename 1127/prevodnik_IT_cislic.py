def cifra_na_znak(hodnota):
    hodnota = int(hodnota)
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota >= 10 and hodnota <= 15:
        if hodnota == 10:
            return "A"
        elif hodnota == 11:
            return "B"
        elif hodnota == 12:
            return "C"
        elif hodnota == 13:
            return "D"
        elif hodnota == 14:
            return "E"
        elif hodnota == 15:
            return "F"
    else:
        print ("neco se pokazilo. Hodnota je mimo rozsah 0-15")
        return None
def preved_soustavu(cislo, zaklad):
    if cislo == 0:
        return "0"
    prevedene_cislo = ""
    while cislo > 0:
        zbytek = cislo % zaklad
        cislo //= zaklad
        prevedene_cislo = cifra_na_znak(zbytek) + prevedene_cislo
    return prevedene_cislo

od = int(input("Zadejte číslo v desítkové soustavě od kterého chcete převádět: "))
do = int(input("Zadejte číslo v desítkové soustavě do kterého chcete převádět: "))
if od > do:
    print("Chyba: 'od' musí být menší než 'do'")
    exit()
print(f"DEC\t|\tBIN\t|\tOCT\t|\tHEX")
sloupec = od
while sloupec <= do:
    print(f"{sloupec}\t|\t{preved_soustavu(sloupec, 2)}\t|\t{preved_soustavu(sloupec, 8)}\t|\t{preved_soustavu(sloupec, 16)}")
    sloupec += 1