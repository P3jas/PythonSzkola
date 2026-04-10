def zad1():
    f = open("dane.txt","r")
    tab = f.read().splitlines()
    jasny = 0
    ciemny = 255
    for l in tab:
        cos = l.split(" ")
        for g in cos:
            if int(g) > jasny:
                jasny = int(g)
            if int(g) < ciemny:
                ciemny = int(g)
    print(jasny)
    print(ciemny)
    f.close()
def zad2():
    f = open("dane.txt", "r")
    tab = f.read().splitlines()
    ile = 0
    for linia in tab:
        cos = linia.split(" ")
        tyl = -1
        for g in range(len(cos) // 2):
            if cos[g] != cos[tyl]:
                ile +=1
                break
            tyl -=1
    print(ile)
    f.close()
def zad3():
    f = open("dane.txt", "r")
    tab = f.read().splitlines()
    ile = 0
    pop = []
    nast = []
    for c in range(len(tab)):
        if c == 0:
            pop = tab[c].split(" ")
        else:
            pop = tab[c - 1].split(" ")
        if len(tab) - 1 > c + 1:
            nast = tab[c + 1].split(" ")
        else:
            nast = tab[c].split(" ")
        cos = tab[c].split(" ")
        for g in range(len(cos)):
            check = cos[g]
            gora = pop[g]
            dol = nast[g]
            #jezeli z lewej za malo
            if g - 1 < 0:
                if abs(int(cos[g]) - int(cos[g + 1])) > 128 or abs(int(cos[g]) - int(pop[g])) > 128 or abs(int(cos[g]) - int(nast[g]) > 128):
                    ile +=1
                prawo = cos[g + 1]
            elif g + 1 > len(cos) - 1:
                if abs(int(cos[g]) - int(cos[g - 1])) > 128 or abs(int(cos[g]) - int(pop[g])) > 128 or abs(int(cos[g]) - int(nast[g]) > 128):
                    ile += 1
                lewo = cos[g - 1]
            else:
                if abs(int(cos[g]) - int(cos[g - 1])) > 128 or abs(int(cos[g]) - int(cos[g + 1])) > 128 or abs(int(cos[g]) - int(pop[g])) > 128 or abs(int(nast[g]) - int(cos[g])  > 128):
                    ile += 1
                prawo = cos[g + 1]
                lewo = cos[g - 1]
    print(ile)
    f.close()
zad3()