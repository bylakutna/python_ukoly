# zpracování řady týdenních teplot

# funkce programu
def prumerna_hodnota(s):
    pocet_teplot = len(s)
    soucet = 0
    i = 0
    while i < pocet_teplot:
        soucet += s[i]
        i += 1
    return soucet / pocet_teplot

# hlavní program
teploty_1 = [2.1, 3.8, 5.4, 6.634, 5.2, 3.9, -5]
teploty_1.append(-15)
teploty_1.sort()
teploty_1.reverse()
teploty_2 = [1.2, 3.5, 4.7, 6.1, 5.0, 3.8, -2, -2.5, 0.0, 1.5, 2.3, 3.1, 4.0, 5.2]
print(f"Průměrná teplota {teploty_1}: {prumerna_hodnota(teploty_1)}")
print(f"Průměrná teplota {teploty_2}: {prumerna_hodnota(teploty_2)}")
