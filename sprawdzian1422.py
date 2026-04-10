import math
# Czynniki pierwsze
def czynniki(a):
    i = 2
    tab = []
    while a > 1:
        while a % i == 0:
            tab.append(i)
            a = a / i
        i += 1
    return tab


#Euklides
def euklidesNWD(a,b):
    if b!=0:
        return euklidesNWD(b,a%b)
    else:
        return a

# reszta
def reszta(reszta):
    nomialy = [500,200,100,50,20,10,5,2,1]
    print("==Nalezy wydac:\n")
    for banknot in nomialy:
        if reszta - banknot >= 0:
            print (str(banknot) + " x " + str(reszta//banknot) + "\n")
            reszta %= banknot


def minMax(tab, n):
    i = 2
    if n >= 2:
        
        if tab[0]> tab[1]:
            mi = tab[1]
            ma = tab[0]
        else:
            ma = tab[1]
            mi = tab[0]
        while i + 2 <= n:
            if tab[i]> tab[i+1]:
                if tab[i] > ma:
                    ma = tab[i]
                if tab[i+1] < mi:
                    mi = tab[i+1]
            else:
                if tab[i + 1] > ma:
                    ma = tab[i+ 1]
                if tab[i] < mi:
                    mi = tab[i]
            i +=2
        if n %2 == 1:
            if tab[i] > ma:
                ma = tab[i]
            if tab[i] < mi:
                mi = tab[i]
    else:
        mi = ma = tab[0]
    print("Min:" + str(mi) + "\n Max:"+ str(ma))

def silniaRek(a):
    if a == 1:
        return 1
    else:
        return a * silniaRek(a-1)


a = int(input("Podaj liczbe do rozwalenia na czynniki pierwsze: "))

print(czynniki(a))

b = int(input("Podaj 1 liczbe do Euklidesa: "))
c = int(input("Podaj 2 liczbe do Euklidesa: "))
print(euklidesNWD(b,c))

a = int(input("Podaj kwote: "))

reszta(a)

tab = []
n = int(input("Podaj liczbe elementow w tablicy: "))
for c in range(n):
    a = int(input("Podaj "+ str(c+1) +" liczbe rablicy: "))
    tab.append(a)
minMax(tab,n)