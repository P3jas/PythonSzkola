def czy_pierwsza(a):
    if a == 1:
        return False
    elif a <= 0:
        return False
    elif a == 2:
        return True
    elif a % 2 == 0:
        return False
    else:
        for cos in range(3,a // 2 + 1,2):
            if a % cos == 0:
                return False
        return True

def zad1():
    f = open("pary.txt","r")
    tab = f.read().splitlines()
    for cos in tab:
        pier = 0
        drug = 0
        cos = cos.split(" ")
        for c in range(3,int(cos[0]),2):
            if czy_pierwsza(c):
                for g in range(3,int(cos[0]),2):
                    if czy_pierwsza(g):
                        if c + g == int(cos[0]):
                            pier = str(c)
                            drug = str(g)
        if int(pier) != 0 and int(drug) != 0:
            print(cos[0] + " " + pier+ " " + drug)
    f.close()
def zad2():
    f = open("pary.txt","r")
    tab = f.read().splitlines()

    liczbanaj = ''
    for cos in tab:
        najwiecej = 0
        ilosc = 0
        cos = cos.split(" ")
        pop = ""
        for litera in cos[1]:
            if pop == litera:
                ilosc += 1
            else:
                if ilosc > najwiecej:
                    najwiecej = ilosc
                    liczbanaj = pop
                pop = litera
                ilosc = 1
            slowo= ""
        for g in range(najwiecej):
            slowo += liczbanaj
        print(str(najwiecej) + slowo)

    f.close()

def zad3():
    f = open("pary.txt","r")
    tab = f.read().splitlines()
    najmniejsza = 'zzzzzzzzzzzzzzzz'
    slowo = ""
    iloscc = 1000
    for linia in tab:
        linia = linia.split(" ")
        if int(linia[0]) == len(linia[1]):
            posort = linia[1].split()
            posort.sort()
            cos = " ".join(posort)
            if int(linia[0]) <= iloscc and cos < najmniejsza:
                slowo = linia[1]
                iloscc = int(linia[0])
                najmniejsza = cos
    print("Nieposortowana: {} \nPosortowana: {}\nIlosc: {} ".format(slowo,najmniejsza,iloscc))
    f.close()
zad3()