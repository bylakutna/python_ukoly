def preved_na_morseovku(text):
    abeceda = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M","N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    morseovka = [".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--","-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."]
    s_diakritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ] 
    bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]

    def odstran_diakritiku(text):
        i = 0
        while i < len(s_diakritikou):
            text = text.replace(s_diakritikou[i], bez_diakritiky[i])
            i += 1
        return text

    def na_morseovku(text):
        y = 0
        while y < len(abeceda):
            text = text.replace(abeceda[y], morseovka[y])
            y += 1
        return text

    def upper(text):
        text = text.upper()
        text = text.replace("", "/")
        text = text.replace(" ", "")
        return text
    text = upper(text)
    text = odstran_diakritiku(text)
    text = na_morseovku(text)
    return text

text = input("Zadejte text: ")
text = preved_na_morseovku(text)
print(text)