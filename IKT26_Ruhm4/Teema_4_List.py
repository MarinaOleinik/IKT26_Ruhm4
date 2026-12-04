


# 1. Ostunimekiri
# Küsi iga toote kohta eraldi, kas kasutaja soovib seda osta: 
# piim, sai, leib ja vähemalt kaks toodet veel. 
# Hinnad loo juhuslikult: round(random.uniform(0.5, 3), 2). 
# Kui kasutaja ostab, küsi kogus ja kontrolli isdigit()-ga. 
# Lõpus kuva tšekk: toode, kogus, hind, summa ja kõige all kogusumma.
# listide kasutades
from random import *
ostud=["piim", "sai", "leib", "juust", "vorst"]
hinnad=[] # tühja listi loomine
for i in range(len(ostud)):
    hind=round(uniform(0.5, 3), 2)
    hinnad.append(hind) # hindade lisamine listi
print("Tere tulemast poodi!")
print("Meil on järgmised tooted:", ostud)
print("Hinnad on järgmised:", hinnad)
#kuvame ekraanile  toode-hind 
for i in range(len(ostud)): # i=0,1,2,3,4
    print(f"{ostud[i]} - {hinnad[i]} €")
arve=[]  #list, kuhu salvestame ostetud toodete andmed
for ost in ostud:
    vastus=input(f"Kas soovite osta {ost}? (jah/ei): ")
    if vastus.lower()=="jah":
        while True:
            kogus=input(f"Kui palju {ost} soovite osta? ")
            if kogus.isdigit():
                kogus=int(kogus)
                hind=hinnad[ostud.index(ost)]
                summa=kogus*hind
                arve.append((ost, kogus, hind, summa))
                break
            else:
                print("Sisestatud kogus ei ole korrektne.")
    elif vastus.lower()=="ei":
        continue
    else:
        print("Palun vastake 'jah' või 'ei'.")#?laske kasutaja uuesti sisestada
print("\nTšekk:")
kokku=0
for toode, kogus, hind, summa in arve:
    print(f"{toode}: {kogus} x {hind} € = {summa} €")
    kokku+=summa
print("-------------------------")
print(f"Kokku: {kokku} €")

# 2. Hinded
# Antud on hinnete list. 
# Väljasta hinnete arv, keskmine (kaks komakohta), parim ja halvim hinne ning mitu viit on.
hinded = [4, 5, 3, 4, 5, 2, 5, 4, 5]

print("Hinnete arv:", len(hinded))
print("Keskmine hinne:", round(sum(hinded) / len(hinded), 2))
print("Parim hinne:", max(hinded))
print("Halvim hinne:", min(hinded))
print("Viite:", hinded.count(5))

#3. Nädalapäev
# Salvesta nädalapäevade nimed listi. 
# Küsi number 1–7 ja väljasta vastav päev ilma if…elif-ahelata, kasutades indeksit. Kontrolli, et number oleks õiges vahemikus.
päevad=["Esmaspäev", 
        "Teisipäev", 
        "Kolmapäev", 
        "Neljapäev", 
        "Reede", 
        "Laupäev", 
        "Pühapäev"]
while True:
    try:
        number=int(input("Sisesta number 1-7: "))
        if 1 <= number <= 7:
            print(f"{number}. päev on {päevad[number-1]}")
            break
        else:
            print("Palun sisesta number vahemikus 1-7.")
    except ValueError:
        print("Palun sisesta korrektne number.")
# 4. Viis arvu
# Küsi kasutajalt 5 arvu ja salvesta need listi. 
# Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.
arvud=[]  # tühi list
for i in range(5):
    while True:
        try:
            arv=int(input(f"Sisesta {i+1}. arv: "))
            arvud.append(arv)
            break
        except ValueError:
            print("Palun sisesta korrektne number.")
print("Sisestamise järjekorras:\n", arvud)
print("Tagurpidi:\n", arvud[::-1])  #arvud.reverse()
print("Kasvavalt sorteerituna:\n", sorted(arvud))
print("Kahanevalt sorteerituna:\n", sorted(arvud, reverse=True))

# 5. Paaris ja paaritu
# Loo 10 juhusliku arvuga list (1–100). 
# Jaga arvud kahte uude listi: paarisarvud ja paaritud arvud. 
# Väljasta mõlemad listid ja nende pikkused.
arvud=[]
paaris_arvud=[]
paaritud_arvud=[]
for i in range(10):
    arv=randint(1, 100) #juhuslik arv 1-100
    arvud.append(arv)
    if arv % 2 == 0:
        paaris_arvud.append(arv)
    else:
        paaritud_arvud.append(arv)
print(f"Paarisarvud: {paaris_arvud}, kogus: {len(paaris_arvud)}")
print("Paaritud arvud:", paaritud_arvud)
print("Paaritud arvude arv:", len(paaritud_arvud))

#6. Pikim sõna
# Küsi lause. Väljasta sõnade arv, pikim sõna ja sõnad tähestiku järjekorras.  
lause = input("Sisesta lause: ")
sõnad = lause.split() # split() jagab lause sõnadeks, eraldades tühikuga
print("Sõnade arv:", len(sõnad))
print("Pikim sõna:", max(sõnad, key=len))
print("Sõnad tähestiku järjekorras:", sorted(sõnad))

# 7. Kordused välja
# Antud on list, kus mõned arvud korduvad. 
# Loo uus list, kus iga arv on ainult üks kord ja järjekord on sama mis algses listis.
kordused = []
for arv in arvud:
    if arv not in kordused:
        kordused.append(arv)
print("Kordused:", kordused)
# 8. Loto
# Arvuti valib 6 erinevat juhuslikku arvu vahemikus 1–49. 
# Kasutaja sisestab 6 arvu. 
# Väljasta, millised arvud langesid kokku ja mitu neid oli.

#numbride genereerimine
numbrid=[]
for i in range(6):
    while True:
        arv=randint(1, 49) #juhuslik arv 1-49
        if arv not in numbrid: #kontrollime, et arv ei korduks
            numbrid.append(arv)
            break
print("Arvuti valis järgmised numbrid:", numbrid)
#kasutaja sisestamine
kasutaja_numbrid=[]
for i in range(6):
    while True:
        try:
            arv=int(input(f"Sisesta {i+1}. number (1-49): "))
            if 1 <= arv <= 49 and arv not in kasutaja_numbrid:
                kasutaja_numbrid.append(arv)
                break
            else:
                print("Palun sisesta korrektne number, mis ei kordu.")
        except ValueError:
            print("Palun sisesta korrektne number.")
print("Kasutaja valis järgmised numbrid:", kasutaja_numbrid)
#kokkuvõte
kokkuvõte=set(numbrid) & set(kasutaja_numbrid) #mõlemas listis olevad arvud
print("Kokku langesid järgmised numbrid kokku:", list(kokkuvõte))
