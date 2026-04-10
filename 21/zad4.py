def zad1():
    f = open("instrukcje.txt","r")
    tab = f.read().splitlines()
    ile = 0
    for linia in tab:
        linia = linia.split(" ")
        if linia[0] == "DOPISZ":
            ile += 1
        if linia[0] == "USUN":
            ile -= 1
    print(ile)
    f.close()
def zad2():
    f = open("instrukcje.txt","r")
    tab = f.read().splitlines()
    pop = ''
    dlugoscmax = 0
    instrukcja = ''
    dlugosc = 1
    for linia in tab:
        linia = linia.split()
        if pop == linia[0]:
            dlugosc += 1
        else:
            if dlugosc > dlugoscmax:
                dlugoscmax = dlugosc
                instrukcja = pop
            pop = linia[0]
            dlugosc = 1
    print(instrukcja + " " + str(dlugoscmax))
    f.close()
def zad3():
    f = open("instrukcje.txt","r")
    tab = f.read().splitlines()
    chuj = {}
    for linia in tab:
        linia = linia.split(" ")
        if linia[0] == "DOPISZ":
            if linia[1] in chuj:
                chuj[linia[1]] += 1
            else:
                chuj[linia[1]] = 1
    maxi = max(chuj.values())
    litera = max(chuj, key=chuj.get)
    print("{} {} razy".format(litera,maxi))
    f.close()
def zad4():
    f = open("instrukcje.txt", "r")
    tab = f.read().splitlines()
    wyraz = ""
    for linia in tab:
        linia = linia.split(" ")
        if linia[0] == "DOPISZ":
            wyraz += linia[1]
        elif linia[0] == "USUN":
            wyraz = wyraz[:-1]
        elif linia[0] == "ZMIEN":
            wyraz = wyraz[:-1]
            wyraz += linia[1]
        else:
            zmiana = linia[1]
            if zmiana == "Z":
                zmiana = "A"
            else:
                zmiana = chr(ord(zmiana) + 1)
            wyraz = wyraz.replace(linia[1],zmiana,1)
    print(wyraz)
    f.close()

zad1()
zad2()
zad3()
zad4()
