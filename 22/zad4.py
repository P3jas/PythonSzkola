def zad1():
    f = open("liczby.txt","r")
    tab = f.read().splitlines()
    pierwsza = ''
    licznik = 0
    for liczba in tab:
        if liczba[:1] == liczba[-1:]:
            licznik += 1
            if pierwsza == '':
                pierwsza = liczba
    print(str(licznik) + " " + pierwsza)
    f.close()
def rozklad(a):
    tab = []
    i = 2
    while a != 1:
        while a % i == 0:
            tab.append(i)
            a //= i
        i+= 1
    return tab
def duplikaty(x):
    return list(dict.fromkeys(x))
def zad2():
    f = open("liczby.txt","r")
    tab = f.read().splitlines()
    rozne = 0
    roznel = ''
    najwiecej = 0
    najwiecej2 = ''
    for liczba in tab:
        cos = rozklad(int(liczba))
        if len(cos) > najwiecej:
            najwiecej = len(cos)
            najwiecej2 = liczba
        cos = duplikaty(cos)
        if len(cos) > rozne:
            rozne = len(cos)
            roznel = liczba
    print(najwiecej2 + " " + str(najwiecej) + " " + roznel + " " + str(rozne) )
    f.close()
def sprawdzenie(tab):
    # if len(tab) == 3:
    #     if tab[1] // tab[0] == tab[1] //
    spr = False
    for g in range(len(tab)):
        if g + 1 > len(tab) - 1:
            break
        elif tab[g + 1] // tab[g] == tab[g + 1] / tab[g]:
            spr = True
        else:
            spr = False
            break
    return spr

def zad3():
    f = open("przyklad.txt","r")
    tab = f.read().splitlines()
    iletrzy = 0
    ilepiec = 0
    for liczba in tab:
        liczba = int(liczba)
        for liczba2 in tab:
            liczba2 = int(liczba2)
            if liczba == liczba2:
                continue
            for liczba3 in tab:
                liczba3 = int(liczba3)
                if liczba3 == liczba2 or liczba3 == liczba:
                    continue
                if sprawdzenie([liczba, liczba2, liczba3]):
                    iletrzy += 1
    print(iletrzy)
    for liczba in tab:
        liczba = int(liczba)
        for liczba2 in tab:
            liczba2 =int(liczba2)
            if liczba2 == liczba:
                continue
            if liczba2 % liczba != 0:
                continue
            for liczba3 in tab:
                liczba3 = int(liczba3)
                if liczba2 == liczba3 or liczba3 == liczba:
                    continue
                if liczba2 % liczba != 0:
                    continue
    f.close()
zad3()
