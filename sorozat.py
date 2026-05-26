import random  # Beemeli a véletlenszám-generáláshoz szükséges modult

def generalas():  # Létrehoz egy függvényt a számok generálására
    szam = random.randint(-10, 1000)  # Generál egy véletlen egész számot -10 és 1000 között
    return szam  # Visszaadja a legenerált számot a hívónak

def lista():  # Létrehoz egy függvényt a lista feltöltésére
    fasz = []  # Létrehoz egy üres listát 'fasz' néven
    for i in range(12):  # Elindít egy ciklust, ami pontosan 12-szer fog lefutni
        fasz.append(generalas())  # Meghívja a generálás függvényt, és a számot hozzáadja a listához
    return fasz  # Visszaadja a kész, 12 elemű listát
   
def paratlanok(x):  # Létrehoz egy függvényt a páratlan indexek/számok kezelésére
    db = 0  # Létrehoz egy számláló változót 0-s kezdőértékkel
    for i in range(len(x)):  # Végigmegy a kapott lista indexein (0-tól a lista hosszáig)
        if i % 2 == 1:  # Megnézi, hogy az aktuális INDEX páratlan-e
            db += 1  # Ha az index páratlan, eggyel növeli a számlálót
    return db  # Visszaadja, hogy hány páratlan indexet talált

def ossz(x):  # Létrehoz egy függvényt az összegzéshez és átlagszámításhoz
    listaa = []  # Létrehoz egy belső, üres listát
    osszeg = 0  # Létrehoz egy változót az elemek összegének, nullázva
    for i in x:  # Végigmegy a kapott lista (x) minden egyes elemén
        osszeg += i  # Hozzáadja az aktuális elem értékét az eddigi összeghez
        lista.append(osszeg)  # (Javítva: append) Hozzáadja az aktuális részösszeget a belső listához
    return (osszeg / len(lista))  # Kiszámolja és visszaadja az átlagot (összeg osztva a lista hosszával)

def teljes():  # Létrehoz egy főfüggvényt, ami összefogja a programot
    fasz = lista()  # Meghívja a 'lista' függvényt, és elmenti az eredményt a 'fasz' változóba
    paratl = paratlanok(fasz)  # Meghívja a 'paratlanok' függvényt a listával, és elmenti az eredményt
    print(fasz)  # (Módosítva): Kiírja magát a generált listát a képernyőre
    print(paratl)  # Kiírja a páratlan indexek számát a képernyőre

teljes()  # Ténylegesen elindítja a 'teljes' függvény futását (enélkül nem csinálna semmit a kód)


import random
,
def generalas():
    szam = random.randint(-10,1000)
    return szam

def lista():
    faszlista = []
    for i in range(12):
        faszlista.apppend(generalas())
    return faszlista

 def paratlanok(x):
    db = 0
    for i in range (len(x)):
        if i %2 == 1:
            db +=1
    return db

def ossz(x):
    listaa = []
    osszeg = 0
    for i in (x):
        osszeg +=1
        listaa.apppend(osszeg)
    return (osszeg / len(listaa) )

def teljes():
    faszlista = lista()
    paratl = paratlanok()
    print(faszlista)
    print(paratl)




            