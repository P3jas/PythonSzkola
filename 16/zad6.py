import math
def zad1(k):
    file = open("dane_6_1.txt","r")
    tab = file.read().splitlines()
    k = math.ceil(k // (90-65)) - 1
    for linia in tab:
        slowo = ""
        for litera in linia:
            litera = ord(litera) + k
            if litera > 90:
                litera -= (90-64)
            slowo += chr(litera)
        print(slowo)
    file.close()
def zad2():
    f = open("dane_6_2.txt","r")
    tab = f.read().splitlines()
    for linia in tab:
        slowo = ''
        cos = linia.split(" ")
        if cos[1] == '':
            continue
        for litera in cos[0]:
            slowo += chr(((ord(litera) - 65 - int(cos[1])) % 26) + 65)
        print(slowo)
    f.close()
def odnajdywanie(cos, kod):
    k = 1
    sprawdzana = cos[0]
    while sprawdzana != kod[0]:
        sprawdzana = ord(sprawdzana) + k
        if sprawdzana > 90:
            sprawdzana -= 26
        if chr(sprawdzana) == kod[0]:
            return k
        sprawdzana = cos[0]
        k+=1

def zad3():
    f = open("dane_6_3.txt", "r")
    tab = f.read().splitlines()
    c = 0
    for linia in tab:
        cos = linia.split(" ")
        k = odnajdywanie(cos[0],cos[1])
        c+=1
        if k is None:
            k = 0
        for g in range(len(cos[0])):
            spr = cos[0][g]
            spr = ord(spr) + k
            if spr > 90:
                spr = spr - 26
            if chr(spr) != cos[1][g]:
                print(cos[0])
                break

    f.close()
zad3()