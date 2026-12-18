def cesar_encode(vstup, posun):
    vstup = ""
    index = 0
    while index<len(vystup):
        znak = vystup[index]
        kod = ord(znak)
        if kod>=65 and kod<=90:
            kod += posun
            if kod>90:
                kod -= 26
            vystup += chr(kod)
        index += 1
    return vystup


sifrovany_text = input("zadej text: " )
posun = input("zadej posun: " )
sifra = cesar_encode(sifrovany_text, posun)
print(sifra)