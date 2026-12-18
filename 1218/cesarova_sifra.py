abeceda = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
ABECEDA = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
def cesarovsifra(text, posun):
    vsledek = ""
    i = 0
    while i < len(text):
        pismeno = text[i]
        if pismeno in abeceda:
            index = abeceda.index(pismeno)
            novy_index = (index + posun) % len(abeceda)
            vsledek += abeceda[novy_index]
        elif pismeno in ABECEDA:
            index = ABECEDA.index(pismeno)
            novy_index = (index + posun) % len(ABECEDA)
            vsledek += ABECEDA[novy_index]
        else:
            vsledek += pismeno
        i += 1
    return vsledek


veta = input("Zadejte text: ")
posunuti = int(input("Zadejte posun: "))
zasifrovany_text = cesarovsifra(veta, posunuti)
print("Zasifrovany text: ",zasifrovany_text)