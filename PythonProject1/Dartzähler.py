personen = []
anzahl = 0
max_punktzahl = 0
gewonnen = False
reihenfolge = 0
wurfpunktzahl1 = 0
wurfpunktzahl2 = 0
wurfpunktzahl3 = 0
wurfpunktzahl_total = 0
anzahl_personen = []



max_punktzahl = int(input("Welchen modus möchtet ihr spielen (501/301): "))



anzahl = int(input("Wie viele spieler gibt es: "))

punktzahl_spieler = [max_punktzahl for p in range (1, anzahl+1)]
for anzahl_personen in range (0, anzahl):
    pass


for i in range (1, anzahl+1):
    namen = input(f"wie heisst die Person{i}: ")
    personen.append(namen)


def Punktzahl (wurfpunktzahl):

    if wurfpunktzahl.startswith("d"):
        wurfpunktzahl = int(wurfpunktzahl[1:]) * 2
    elif wurfpunktzahl.startswith("t"):
        wurfpunktzahl = int(wurfpunktzahl[1:]) * 3
    else:
        wurfpunktzahl = int(wurfpunktzahl)


while gewonnen != True:
    print(f"--Wurf von {personen[reihenfolge]}--")
    wurfpunktzahl1= input(f"wie viele punkte hatte {personen[reihenfolge]} im ersten Wurf: ").lower().strip()
    wurfpunktzahl2= input(f"wie viele punkte hatte {personen[reihenfolge]} im zweiten Wurf: ").lower().strip()
    wurfpunktzahl3= input(f"wie viele punkte hatte {personen[reihenfolge]} im dritten Wurf: ").lower().strip()


    Punktzahl(wurfpunktzahl1)
    Punktzahl(wurfpunktzahl2)
    Punktzahl(wurfpunktzahl3)


    wurfpunktzahl_total = wurfpunktzahl2 +wurfpunktzahl1 + wurfpunktzahl3
    wurfpunktzahl_total = int(wurfpunktzahl_total)
    print(type(wurfpunktzahl_total))


    punktzahl_spieler[reihenfolge] -= wurfpunktzahl_total
    print(punktzahl_spieler[reihenfolge])


    if any(punkte <= 0 for punkte in punktzahl_spieler):
        gewonnen = True
        break

    reihenfolge+=1
    if reihenfolge == anzahl:
        reihenfolge = 0

        print("\n--- Runden-Überblick ---")
        for name, punkte in zip(personen, punktzahl_spieler):
            print(f"{name}: {punkte} Punkte")
        print("------------------------\n")


print(f"--Glückwunsch {personen[reihenfolge]}! du hast gewonnen--")
