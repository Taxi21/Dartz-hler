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



max_punktzahl = int(input("Which mode would you like to play (501/301): "))



anzahl = int(input("How many players are there: "))

punktzahl_spieler = [max_punktzahl for p in range (1, anzahl+1)]
for anzahl_personen in range (0, anzahl):
    pass


for i in range (1, anzahl+1):
    namen = input(f"What is the name of person {i}: ")
    personen.append(namen)


def Punktzahl (wurfpunktzahl):

    if wurfpunktzahl.startswith("d"):
        wurfpunktzahl = int(wurfpunktzahl[1:]) * 2
    elif wurfpunktzahl.startswith("t"):
        wurfpunktzahl = int(wurfpunktzahl[1:]) * 3
    else:
        wurfpunktzahl = int(wurfpunktzahl)


while gewonnen != True:
    print(f"--Throw by {personen[reihenfolge]}--")
    wurfpunktzahl1= input(f"How many points did {personen[reihenfolge]} score in the first throw: ").lower().strip()
    wurfpunktzahl2= input(f"How many points did {personen[reihenfolge]} score in the second throw: ").lower().strip()
    wurfpunktzahl3= input(f"How many points did {personen[reihenfolge]} score in the third throw: ").lower().strip()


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

        print("\n--- Round Overview ---")
        for name, punkte in zip(personen, punktzahl_spieler):
            print(f"{name}: {punkte} Points")
        print("------------------------\n")


print(f"--Congratulations {personen[reihenfolge]}! You won--")
