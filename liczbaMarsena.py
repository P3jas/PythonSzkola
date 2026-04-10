from ast import Pow
from math import ceil, sqrt


def czyPiersza(a):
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

def czyMersena(a):
    if czyPiersza(a):
        M = (2**a) - 1
        if czyPiersza(M):
            return True
        else:
            return False
    else:
        return False 





g = int(input("Podaj liczbe: "))


if czyMersena(g):
    print("liczba jest liczba Mersenne'a")
else:
    print("liczba NIE jest liczba Mersenne'a")