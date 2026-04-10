import random
def tabLosowe():
    n = int(input("Podaj liczbe elementow do posortowania: "))
    tab = []
    for i in range(n):
        tab.append(random.randrange(0,100))
    return tab
def bombel(tab):
    for x in range(len(tab)):
        for k in range(len(tab) - 1):
            if tab[k] > tab[k+1]:
                (tab[k], tab[k+1]) = (tab[k+1], tab[k])
    return tab
def pomQuick(tab,low,high):
    pivot = tab[high]
    i = low - 1
    for j in range(low,high):
        if tab[j] <= pivot:
            i += 1
            (tab[i],tab[j]) = (tab[j],tab[i])
    (tab[i + 1], tab[high]) = (tab[high], tab[i+1])

    return i + 1

def quickSort(tab,low,high):
    if low < high:
        pivot = pomQuick(tab,low,high)

        quickSort(tab,low, pivot-1)
        quickSort(tab, pivot+1,high)
def kornel(tab, x):
    st = len(tab) - 1
    wynik = tab[0]
    for i in range(st):
        wynik = wynik*x + tab[i+1]
    return wynik
def potega(a,n):
    if n == 0:
        return 1
    if n % 2 == 1:
        return a * potega(a, n - 1)
    w = potega(a, n/2)
    return w * w
def pierwiastek(P):
    c = 0.000001
    a = 1
    b = P
    while(abs(a - b)>=c):
        a = (a + b) / 2
        b = P/a
    return (a+b)/2
def Pole(a,b,n):
    x = (b-a)/n
    suma = 0.0
    srodek = a+(b-a)/2*n
    for i in range(n):
        suma+= srodek

    return suma * x
while(1):
    print("====================================")
    print("1 - Bomel\n2 - Szybko sortujjjjj\n3 - Kornel\n4 - Potega\n5 - pierwiastek\n6 - Pola kwadraty i inee takie metody\n7 - Koniec")
    wyb = int(input("=>"))
    if wyb == 1:
        tab = tabLosowe()
        print("przed")
        print(tab)
        print("p0000000")
        print(bombel(tab))
    elif wyb == 2:
        tab = tabLosowe()
        print("przed")
        print(tab)
        print("p0000000")
        quickSort(tab, 0, len(tab)-1)
        print(tab)
    elif wyb == 3:
        tab = [1,2,3,4]
        x = int(input("x wynosi: "))
        print(kornel(tab,x))
    elif wyb == 4:
        a = int(input("podaj liczbe:"))
        n = int(input("podaj wykladnik potegi:"))
        print(potega(a,n))
    elif wyb == 5:
        a = int(input("podaj pierwiastek:"))
        print(pierwiastek(a))
    elif wyb == 6:
        a = int(input("Podaj przedział a: "))
        b = int(input("podaj przedział b: "))
        n = int(input("podaj liczbe trapezow: "))
        print(pierwiastek(a))
    else:
        break