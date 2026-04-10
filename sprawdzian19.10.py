from ipaddress import summarize_address_range
from math import sqrt
import math
from operator import getitem


def binarne(a):
    binarna = []
    while a != 0:
        binarna.append(a % 2)
        a = int(a/2)

    binarna.reverse()
    liczba = "".join(str(l) for l in binarna)
    print ("Binarna: "+liczba)
    return liczba
def czworkowa(a):
    czworkowa = []
    while a != 0:
        czworkowa.append(a % 4)
        a = int(a/4)

    czworkowa.reverse()
    liczba = "".join(str(l) for l in czworkowa)
    print ("Czworkowa: "+liczba)
def osemkowy(a):
    osemkowy = []
    while a != 0:
        osemkowy.append(a % 8)
        a = int(a/8)

    osemkowy.reverse()
    liczba = "".join(str(l) for l in osemkowy)
    print ("Osemkowy: "+liczba)
def szesnastkowy(a):
    szesnastkowy = []
    liczby = "0123456789ABCDEF"
    while a != 0:
        szesnastkowy.append(liczby[a % 16])
        a = int(a/16)

    szesnastkowy.reverse()
    liczba = "".join(str(l) for l in szesnastkowy)
    print ("szesnastkowy: "+liczba)
def czyPierwsza(a):
    i = 3
    if a < 2:
        return False
    if a == 2:
        return True
    if a % 2 == 0:
        return False
    else:
        c = sqrt(a)
        while i <= c:
            if c % i == 0:
                return False
            else:
                i += 2
    return True
def czySuperPierwsza(a):
        suma = 0
        for liczba in str(a):
            suma += int(liczba)

        return czyPierwsza(a) and czyPierwsza(suma)

def czySuperBPierwsza(a):
    liczba = binarne(a)
    suma = 0
    for cos in liczba:
        suma += int(cos)

    return czySuperPierwsza(a) and czyPierwsza(suma)

def czyMarsona(a):
    liczba = math.pow(2,a) - 1

    return czyPierwsza(liczba) and czyPierwsza(a)

def czyDoskonala(a):
    dzielniki = []
    i = 1
    while i <= a/2:
        if a % i == 0:
            dzielniki.append(i)
        i += 1
    suma = 0
    for cos in dzielniki:
        suma += cos
    return suma == a

a = int(input("Podaj liczbe: "))

binarne(a)
czworkowa(a)
osemkowy(a)
if (czyPierwsza(a)):
    print("Jest pierwsza")
else:
    print("NIE jest pierwsza")

if (czySuperPierwsza(a)):
    print("Jest super pierwsza")
else:
    print("NIE SUPER jest pierwsza")

if (czySuperBPierwsza(a)):
    print("Jest super B pierwsza")
else:
    print("NIE SUPER B jest pierwsza")

if (czyMarsona(a)):
    print("Jest Marsona")
else:
    print("NIE jest Marsonas")
if (czyDoskonala(a)):
    print("Jest doskonala")
else:
    print("NIE jest doskonala")
