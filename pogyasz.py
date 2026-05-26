import osztaly

def beolvasas():
    with open ("csomag.txt","r",encoding="utf-8") as forras:
        sorok = forras.readlines()
    return sorok

def obj_lista(szamok:list) -> list[osztaly.Mertekek]:
    adatok = []
    for i in range(1,len(szamok)):
        sor = szamok[i].strip().split("#")
        sorok = osztaly
        sorok = osztaly.mertekek(
            sor[0],
            sor[1],
            sor[2],
            sor[3]
        )
        adatok.append(sorok)
    return adatok

def megszamlalas(szam:list[osztaly.Mertekek]):
    db = 0
    for i in range (len(szam)):
        db += 1
    return db

def teljes():
    fajl = beolvasas()
    obj = obj_lista(fajl)
    megsz = megszamlalas(obj)
    print(megsz)