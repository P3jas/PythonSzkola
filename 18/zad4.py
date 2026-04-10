def zad1():
    f = open("sygnaly.txt", "r")
    tab = f.read().splitlines()
    slowo = ''
    c = 39
    for l in range(0, len(tab), 40):
        slowo += tab[c][9]
        c +=40
    print(slowo)
    f.close()
def zad2():
    f = open("sygnaly.txt", "r")
    tab = f.read().splitlines()
    max = 0
    slowo = ''
    for linia in tab:
        dziennik = {}
        for litera in linia:
            if litera in dziennik:
                dziennik[litera] += 1
            else:
                dziennik[litera] = 1
        cos = dziennik.values()
        suma = 0
        for l in cos:
            suma +=1
        if suma > max:
            max = suma
            slowo = linia
    print(max)
    print(slowo)
    f.close()
def zad3():
    f = open("sygnaly.txt","r")
    tab = f.read().splitlines()
    for linia in tab:
        segreg = []
        for cos in linia:
            segreg.append(cos)
        segreg.sort()
        if ord(segreg[-1]) - ord(segreg[0]) <= 10:
            print(linia)
    f.close()
zad3()