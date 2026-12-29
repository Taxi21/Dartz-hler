import tkinter as tk
from tkinter import mainloop

import customtkinter as ctk


def bestaetigen():
    anzahl = anzahl_frage.get()
    print(anzahl)

    try:
        pass
    except ValueError:
        if anzahl=="":
            pass
        else:
            warnung("Please enter numbers only")

    if anzahl == "":
        warnung("Number of players missing")
        return
    if modus.get() == "Mode":
        warnung("No mode selected")
        return
    else:
        fragen1.destroy()

def warnung(warnungsnachricht):

    warnfeld = ctk.CTkLabel(fragen1, text=warnungsnachricht, fg_color="#FF0000", width=200, font=warnschrift, justify="center", corner_radius=20)
    warnfeld.place(relx=0.5, y=20, anchor="center")
    warnfeld.after(3000, warnfeld.destroy)


def warnung_namen(warnungsnachricht):
    warnfeld = ctk.CTkLabel(namen, text=warnungsnachricht, fg_color="#FF0000", width=50, height=5, font=warnschrift, justify="center", corner_radius=40)
    warnfeld.place(relx=0.5, y=20, anchor="center")
    warnfeld.after(3000, warnfeld.destroy)

def namens_bestaetigung(event):
    roh = namen1.get().strip()
    if not roh:
        warnung_namen("No name entered")
        return
    namen.destroy()

def modus_auswahl(modus):
    print(modus)

fragen1 = ctk.CTk()
fragen1.title("Questions")
fragen1.configure(fg_color='#363636')
fragen1.geometry("800x600")


anzahl = tk.IntVar()

warnschrift = ctk.CTkFont(family="Arial", weight="bold", size=16)

options: list[str] = ["Mode", "501", "301"]
modus = ctk.StringVar(value=options[0])
modus_frage = ctk.CTkOptionMenu(fragen1, variable=modus, values=options)
modus_frage.set("Mode")
modus_frage.configure(fg_color="#0D1117",   button_color="#0D1117", dropdown_fg_color="#0D1117")
modus_frage.pack(pady=20, side="left", expand=True)

hintergrund_frage_anzahl = ctk.CTkFrame(fragen1, width=600, height=150, fg_color="#0D1117", border_width=0, corner_radius=15)
hintergrund_frage_anzahl.pack(side="right", expand=True)


anzahl_spieler = ctk.CTkLabel(hintergrund_frage_anzahl, text="Number of players:", border_width=0, fg_color="#0D1117")
anzahl_spieler.place(relx=0.5, y=30, anchor="center")


anzahl_frage = ctk.CTkEntry(hintergrund_frage_anzahl, placeholder_text="Number of players", width=100)
anzahl_frage.place(relx=0.5, y=75, anchor="center")



fragen1.bind("<Return>", lambda e: bestaetigen())

fragen1.mainloop()

print(anzahl)
print(modus.get())

for i in range(1, anzahl.get()+1):
    namen = ctk.CTkToplevel()
    namen.configure(fg_color="#363636")
    namen.geometry("800x600")
    namen1 = ctk.StringVar()

    hintergrund_namen_eingabe = ctk.CTkFrame(namen, width=400, height=200, fg_color="#0D1117", corner_radius=20)
    hintergrund_namen_eingabe.place(relx=0.5, rely=0.5, anchor="center")

    namen_eingabe = ctk.CTkEntry(hintergrund_namen_eingabe, fg_color="#0D1117", textvariable=namen1, width=150, corner_radius=20,
        border_width=2,border_color="#000000")
    namen_eingabe.bind("<Return>", namens_bestaetigung)
    namen_frage = ctk.CTkLabel(namen, text=f"What is the name of person {i}", fg_color="#0D1117")
    namen_eingabe.place(relx=0.5, y=150, anchor="center")
    namen_frage.place(relx=0.5, y = 50, anchor="center")

    namen.mainloop()
