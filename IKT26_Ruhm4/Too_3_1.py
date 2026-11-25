while True:
    print("Vali ülesanne 1-4, 0-väljumiseks:")
    valik= input("Sisesta valik: ")
    if valik=="1":
        print("Ülesanne 1")
        #1
        # Sisestatakse 15 arvu.
        #Määrata, mitu neist on täisarvud.
        #for kasutades
        for i in range(15):
            try:
                arv = float(input(f"Sisesta {i+1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Sisestatud väärtus ei ole arv.")
    elif valik=="2":
        #2
        #Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A.
        summa=0
        try:
            A = int(input("Sisesta arv A: "))
            if A < 1:
                print("A peab olema naturaalarv (1 või suurem).")
            else:
                for i in range(1, A + 1):  #i=1,2,3, ..., A
                    summa += i             #1+2+3+...+A
                print(f"Naturaalarvude summa vahemikus 1 kuni {A} on: {summa}")
        except ValueError:
            print("Sisestatud väärtus ei ole täisarv.")
    elif valik=="3":
        #3
        # Sisestatakse 8 arvu.Leida nende korrutis (ainult positiivsete arvude puhul).
        korrutis=1
        for i in range(8):   #0,1,2,3,4,5,6,7 , samm=0 range(0,8,1)
            try:
                arv = float(input(f"Sisesta {i+1}. arv: "))
                if arv > 0:
                    korrutis *= arv
            except ValueError:
                print("Sisestatud väärtus ei ole arv.")
    elif valik=="4":
          #4
          #Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20
        for i in range(10, 21):  #i=10,11,12,...,20
            print(f"{i} ruut on {i**2}")
    elif valik=="0":
        print("Väljun programmist.")
        break