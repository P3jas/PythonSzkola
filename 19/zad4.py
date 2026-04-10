import math
def zad1():
    f = open("przyklad.txt","r")
    tab = f.read().splitlines()
    ile = 0
    for linia in tab:
        linia = int(linia)
        pot = 1
        while pot <= linia:
            if pot == linia:
                ile +=1
            pot *= 3
    print(ile)
    f.close()
def silnia(a):
    if a == 1:
        return 1
    else:
        return silnia(a-1) * a
def silnia2(a):
    i = 1
    razy = 1
    while i <= a:
        razy *=i
        i+=1
    return razy
def zad2():
    f = open("przyklad.txt", "r")
    tab = f.read().splitlines()
    for liczba in tab:
        suma = 0
        for litera in liczba:
            s = silnia2(int(litera))
            suma += s
        if suma == int(liczba):
            print(liczba)
    f.close()
def zad3():
    f = open("przyklad.txt","r")
    tab = f.read().splitlines()
    najdluzszy = []
    zbior = []
    pop = 0
    choi = tab[0]
    for c in tab:
        if len(zbior) == 0:
            zbior.append(c)
        else:
            choi = int(zbior[0])
            for cos in zbior:
                choi = math.gcd(choi,int(cos))
            if math.gcd(choi,int(c)) != 1:
                zbior.append(c)
            else:
                pop = zbior[-1]
                if len(zbior) > len(najdluzszy):
                    najdluzszy = zbior.copy()
                zbior = [c]
                if math.gcd(int(c),int(pop)) != 1:
                    zbior = [pop,c]
    print(najdluzszy)





    f.close()
zad3()