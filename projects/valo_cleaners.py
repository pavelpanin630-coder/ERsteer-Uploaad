import subprocess
import os
import psutil
import time
import json

# --- FARBEN ---
GRUEN = "\033[92m"
ROT = "\033[91m"
GELB = "\033[93m"
BLAU = "\033[94m"
ENDE = "\033[0m"

# --- FUNKTIONEN ---

def einstellungen_speichern(daten):
    """Schreibt die aktuellen Daten zurück in die config.json"""
    with open('config.json', 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=4)

def verwalte_programme(daten):
    """Menü zum Hinzufügen oder Löschen von Programmen"""
    while True:
        print(f"\n{BLAU}--- PROGRAMM-VERWALTUNG ---{ENDE}")
        print(f"Aktuelle Liste: {GELB}{', '.join(daten['boese_programme'])}{ENDE}")
        aktion = input("Aktion: (a)ddieren, (r)emoven oder (e)xit: ").lower().strip()
        
        if aktion == 'a':
            neu = input("Name des Programms (z.B. spotify.exe): ").strip()
            if neu not in daten["boese_programme"]:
                daten["boese_programme"].append(neu)
                einstellungen_speichern(daten)
                print(f"{GRUEN}✓ {neu} hinzugefügt!{ENDE}")
        elif aktion == 'r':
            raus = input("Welches Programm entfernen?: ").strip()
            if raus in daten["boese_programme"]:
                daten["boese_programme"].remove(raus)
                einstellungen_speichern(daten)
                print(f"{ROT}✗ {raus} entfernt!{ENDE}")
        elif aktion == 'e' or aktion == '':
            break

def beende_programm(name):
    subprocess.run(["taskkill", "/f", "/im", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def ist_programm_aktiv(name):
    for prozess in psutil.process_iter(['name']):
        if prozess.info['name'] == name:
            return True
    return False

# --- HAUPTPROGRAMM ---

# 1. Datei laden mit Sicherheitsnetz
try:
    with open('config.json', 'r', encoding='utf-8') as f:
        daten = json.load(f)
except FileNotFoundError:
    print(f"{GELB}Warnung: config.json nicht gefunden. Erstelle Standard...{ENDE}")
    daten = {
        "boese_programme": ["msedge.exe", "discord.exe"],
        "valo_pfad": "C:\\Riot Games\\Riot Client\\RiotClientServices.exe",
        "valo_parameter": "--launch-product=valorant --launch-patchline=live"
    }
    einstellungen_speichern(daten)

# 2. Start-Abfrage
print(f"{BLAU}=== VALORANT ULTIMATE BOOSTER ==={ENDE}")
entscheidung = input("Willst du (s)tarten oder (v)erwalten? (s/v): ").lower().strip()

if entscheidung == 'v':
    verwalte_programme(daten)
    # Nach der Verwaltung wollen wir trotzdem starten?
    entscheidung = input("\nJetzt (s)tarten oder (b)eenden? ").lower().strip()

if entscheidung == 's':
    startzeit = time.time()
    print(f"\n{GRUEN}Reinigung läuft...{ENDE}")
    
    for name in daten["boese_programme"]:
        if ist_programm_aktiv(name):
            print(f"{ROT}Kill: {name}{ENDE}")
            beende_programm(name)
        else:
            print(f"{GRUEN}Clean: {name}{ENDE}")

    dauer = time.time() - startzeit
    print(f"\n{BLAU}Optimierung fertig in {dauer:.2f}s{ENDE}")
    
    # Valorant Start
    input(f"\n{GELB}Drücke Enter zum Zocken...{ENDE}")
    befehl = f'start "" "{daten["valo_pfad"]}" {daten["valo_parameter"]}'
    os.system(befehl)
else:
    print("Bis zum nächsten Mal!")