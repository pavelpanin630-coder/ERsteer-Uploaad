import time
import random
from datetime import datetime

# Dateieinträge prüfen und bisherigen Rekord anzeigen
try:
    with open("reaktionszeiten.txt", "r") as datei:
        zeilen = datei.readlines()

    alle_zeiten = []
    for zeile in zeilen:
        teile = zeile.strip().split()
        for token in teile:
            try:
                zeit_wert = float(token)
                alle_zeiten.append(zeit_wert)
                break
            except ValueError:
                continue

    if alle_zeiten:
        print(f"Rekord: {min(alle_zeiten)}s")

    print(f"Willkommen zurück! Du hast bisher {len(zeilen)} Versuche geloggt.")
except FileNotFoundError:
    print("Willkommen zum ersten Test! Noch keine Daten vorhanden.")

while True:
    print("\n--- NEUE RUNDE ---")

    eingabe = input("Wie viele Minuten warten? (oder 'q' zum Beenden): ")
    if eingabe.lower() == "q":
        print("Programm wird beendet. Bis bald!")
        break

    try:
        sekunden = float(eingabe) * 60
    except ValueError:
        print("Ungültige Eingabe. Bitte eine Zahl eingeben.")
        continue

    print(f"Wartezeit läuft: {sekunden} Sekunden...")
    time.sleep(sekunden)

    print("Mach dich bereit!")
    time.sleep(random.uniform(1, 5))

    start = time.time()
    input("JETZT ENTER DRÜCKEN!")
    reaktionszeit = time.time() - start

    if reaktionszeit < 0.1:
        status = "Ungültig"
    elif reaktionszeit < 0.5:
        status = "Beast-Modus"
    else:
        status = "Normal"

    print(f"Zeit: {round(reaktionszeit, 3)}s | Status: {status}")

    zeitpunkt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("reaktionszeiten.txt", "a") as datei:
        datei.write(f"{zeitpunkt} {round(reaktionszeit, 3)} - {status}\n")

    print("Gespeichert!")
