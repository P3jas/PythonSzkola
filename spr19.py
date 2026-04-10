def sortBombelkowe(tab):
    n = len(tab)
    for i in range(n):
        for x in range(n-i-1):
            if (tab[x] > tab[x + 1]):
                pom = tab[x+1]
                tab[x+1] = tab[x]
                tab[x] = pom
    print (tab)
# def quickSort(tab):
#     pivot = tab[len(tab) - 1]
#     i = 0
#     j = len(tab) - 1
#     for x in tab:
#         if tab[i] > pivot:
#             tab.append(tab[i])
#             tab.pop(i)
#         else:
#             i+= 1
#         return tab 


def pierwiastek(a):
    prec = 0.0000001
    b = 1
    c = a
    while(abs(b - c) >= prec):
        b = (b + c)/ 2
        c = a/b
    return (b+c) / 2
def potegowanie(a,n):
    if n == 0:
        return 1
    if n % 2 == 1:
        return a * potegowanie(a, n-1)
    w = potegowanie(a, n/2)
    return w * w
def horner(wsp, st, x):
    if st == 0:
        return wsp[0]
    return x * horner(wsp, st-1, x)+ wsp[st]
def horer2(wsp,st,x):
    wynik = wsp[0]
    for i in range(st):
        wynik = wynik * x + wsp[i+1]
    return wynik

# tab = [4,2,1,420,2115,69]
# tab1 = [32,12,997,21,55]

# sortBombelkowe(tab)

# a = int(input("Podaj liczbe: "))
# print(pierwiastek(a))
# a = int(input("Podaj podstawe: "))
# n = int(input("Podaj wykladnik: "))

# print(potegowanie(a,n))

# print(horer2([1,4,0,21],3,2))

# print (quickSort([5,2,3,21,4]))


def partition(array, low, high):

  pivot = array[high]

  i = low - 1

  for j in range(low, high):
    if array[j] <= pivot:

      i = i + 1

      (array[i], array[j]) = (array[j], array[i])

  (array[i + 1], array[high]) = (array[high], array[i + 1])

  return i + 1

def quickSort(array, low, high):
  if low < high:

    pi = partition(array, low, high)

    quickSort(array, low, pi - 1)

    quickSort(array, pi + 1, high)


data = [8, 7, 2, 1, 0, 9, 6]

size = len(data)

quickSort(data, 0, size - 1)
print(data)