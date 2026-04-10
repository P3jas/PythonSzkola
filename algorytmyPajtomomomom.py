def silniaRek(n):
    if n == 1:
        return 1
    else:
        return n * silniaRek(n-1)
def czynnikiPierwsze(n):
    
    czynniki=[]
    i = 2
    while n > 1:
        while n % i == 0:
            czynniki.append(i)
            n = n / i
        i+= 1
    print(czynniki)
    mnozenie = 1
    for cos in czynniki:
        mnozenie *= cos
    print(mnozenie)

def euklides(a,b):
    if b !=0:
        return euklides(b,a%b)
    return a 
def euklides2(a,b):
    while a != b:
        if a > b:
            a -= b
        else:
            b -= a
    return a

def reszta2(reszta):
    listaPieniedzy = [500,200,100,50,20,10,5,2,1]

    ile = 0
    for x in listaPieniedzy:
        if reszta - x >= 0:
            print (str(x) +" cos " + str(reszta // x))
            reszta = reszta % x



def reszta1(reszta):
    listaPieniedzy = [500,200,100,50,20,10,5,2,1]
    
    for cos in listaPieniedzy:
        liczbap = 0
        while reszta - cos >= 0:
            liczbap += 1
            reszta -= cos
        if liczbap > 0:
            print (str(cos) + " x " + str(liczbap))                 

def minMax(tab , n):
    i = 2
    if n >=2:
        if tab[0]> tab[1]:
            Mi = tab[1]
            Ma = tab[0]
        else:
            Mi = tab[0]
            Ma = tab[1]
        while i+2<=n:
            if tab[i]> tab[i+1]:
                if tab[i] > Ma:
                    Ma = tab[i]
                if tab[i+1] < Mi:
                    Mi = tab[i+1]
            else:
                if tab[i + 1] > Ma:
                    Ma = tab[i + 1]
                if tab[i] < Mi:
                    Mi = tab[i]

            i +=2
        if n %2==1:
            if tab[i] > Ma:
                Ma = tab[i]
            if tab[i] < Mi:
                Mi = tab[i]
    else:
        Mi = Ma = tab[0]
    print("min " + str(Mi) + "\n Max "+ str(Ma))



a = int(input("podaj liczbe elementow w zbiorze: "))
i = 0
Tab = []
while i < a:
    Tab.append(i)
    i+=1
minMax(Tab, a)