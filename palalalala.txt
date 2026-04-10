def czyPalindrom(a):
    a = list(a)
    odw = a.copy()
    odw.reverse()
    if a == odw:
        return True
    else:
        return False

def czyAnagram(a,b,c):
    a = list(a)
    b = list(b)
    c = list(c)
    
    if len(a) == len(b) == len(c):
        a.sort()
        b.sort()
        c.sort()
        if a == b == c:
            return True
        else:
            return False
    else:
        return False

while True:
    print("--------------------------------------------------")
    print("1 - Czy podany wyraz jest palindromem\n2 - Czy podane 3 slowa sa anagramami\n3 - zakończ")
    wybor = int(input("=> "))
    if wybor == 1:
        a = str(input("Wprowadź wyraz który chcesz sprawdzić: "))
        if czyPalindrom(a):
            print("Wyraz jest palindromem")
        else:
            print("Wyraz NIE jest palindromem")
    elif wybor == 2:
        a = str(input("Wprowadź 1 wyraz: "))
        b = str(input("Wprowadź 2 wyraz: "))
        c = str(input("Wprowadź 3 wyraz: "))
        if czyAnagram(a,b,c):
            print("Wyrazy są anagramem")
        else:
            print("Wyrazy NIE są anagramami")
    else:
        break