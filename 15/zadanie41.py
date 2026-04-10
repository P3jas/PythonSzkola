def zad1():
    file = open("liczby.txt","r")
    ile = 0
    for linia in file:
        zero = 0
        jeden = 0
        for cos in linia:
            if cos == "0":
                zero += 1
            else:
                jeden += 1
        if zero >= jeden:
            ile +=1
    print(ile)
    file.close()
def zad2():
    file = open("liczby.txt","r")
    dwa = 0
    osiem = 0
    for linia in file:
        liczba =int(linia,2)
        if liczba % 2 == 0:
            dwa +=1
        if liczba % 8 == 0:
            osiem +=1
    print("przez 2: " + str(dwa) + "\nprzez 8: "+ str(osiem))
    file.close()
def zad3():
    file = open("liczby.txt", "r")
    wiersznajw = 0
    najwieksza = 0
    najwbin = ""
    najmniejsza = 1000000000
    najmbin = ''
    wiersznajm = 0
    wiersz = 0
    for cos in file:
        wiersz += 1
        liczba = int(cos,2)
        if liczba >najwieksza:
            najwieksza = liczba
            najwbin = cos
            wiersznajw = wiersz
        if liczba < najmniejsza:
            najmniejsza = liczba
            najmbin = cos
            wiersznajm = wiersz
    print("najmniejsza: " + najmbin + "\nnajwieksza: " + najwbin + "\nwiersze:" + str(wiersznajm) + str(wiersznajw))


    file.close()
zad1()
zad2()
zad3()
