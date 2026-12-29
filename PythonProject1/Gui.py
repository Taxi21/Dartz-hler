from pydoc_data import module_docs
from struct import pack
from tkinter import Label
from tkinter import ttk
from tkinter import font


import tkinter as tk


fragen1_beantwortet = False



def bestaetigen(event):
    roh = frage_anzahl.get().strip()
    print(roh)
    if roh == "0":
        warnung("Number of players missing")
        return
    anzahl = int(roh.replace(',', ''))
    print(modus.get())
    if modus.get() == "Mode":
        warnung("No mode selected")
        return
    else:
        fragen1.destroy()

def warnung(warnungsnachricht):

    warnfeld = tk.Label(fragen1, text=warnungsnachricht, bg="#FF0000", width=50, height=5, font=warnschrift, justify="center")
    warnfeld.place(relx=0.5, y=20, anchor="center")
    warnfeld.after(3000, warnfeld.destroy)

def warnung_namen(warnungsnachricht):
    warnfeld = tk.Label(namen, text=warnungsnachricht, bg="#FF0000", width=50, height=5, font=warnschrift, justify="center")
    warnfeld.place(relx=0.5, y=20, anchor="center")
    warnfeld.after(3000, warnfeld.destroy)



def namens_bestaetigung(event):
    roh = namen1.get().strip()
    if not roh:
        warnung_namen("No name entered")
        return
    namen.destroy()



fragen1 = tk.Tk()
fragen1.title("Questions")
fragen1.config(bg='#363636')
fragen1.geometry("800x600")

anzahl = tk.IntVar()

warnfeld = tk.Label()
warnschrift = font.Font(family="Arial", weight="bold", size=16)

options = ["Mode", "501", "301"]
modus = tk.StringVar(value=options[0])
modus_frage = tk.OptionMenu(fragen1, modus, *options)
modus_frage.config(bg="#9393A3", highlightbackground="#9393A3")
modus_frage["menu"].config(bg="#9393A3")
modus_frage.pack(pady=20, side="left", expand=True)




hintergrund_frage_anzahl = tk.Canvas(fragen1, width=600, height=150, bg="#9393A3", highlightthickness=0)
hintergrund_frage_anzahl.pack(side="right", expand=True)
hintergrund_frage_anzahl.create_rectangle(0,0,500,100, fill="#9393A3", outline="", width=0)

anzahl_spieler = tk.Label(hintergrund_frage_anzahl, text="Number of players:", highlightthickness=0, bg="#9393A3")

frage_anzahl = tk.Entry(hintergrund_frage_anzahl, textvariable=anzahl, highlightthickness=0)
frage_anzahl.pack(side="right", expand=True)     # Input field
frage_anzahl.config(bg="#9393A3", width=20)
frage_anzahl.bind("<Return>", bestaetigen)



hintergrund_frage_anzahl.create_window(250, 75, window=frage_anzahl)
hintergrund_frage_anzahl.create_window(250, 30, window=anzahl_spieler)

fragen1.mainloop()


int(anzahl.get())
print(anzahl.get())
print(modus.get())

for i in range(1, anzahl.get()+1):
    namen = tk.Tk()
    namen.config(bg="#363636")
    namen1 = tk.StringVar()

    hintergrund_namen_eingabe = tk.Canvas(namen, width=400, height=200, bg="#9393A3")
    hintergrund_namen_eingabe.pack(anchor="center")
    hintergrund_namen_eingabe.create_polygon(0,0,100,75, fill="#9393A3", smooth=True, outline="", width=0)



    namen_eingabe = tk.Entry(namen, bg="#9393A3", textvariable=namen1)
    namen_eingabe.bind("<Return>", namens_bestaetigung)
    namen_frage = tk.Label(namen, text=f"What is the name of person {i}", bg="#9393A3")
    
    hintergrund_namen_eingabe.create_window(200, 50, window=namen_frage)
    hintergrund_namen_eingabe.create_window(200, 150, window=namen_eingabe)
    namen.mainloop()