import subprocess
import os
import psutil
import time
import json

GRUEN = "\033[92m"
ROT = "\033[91m"
GELB = "\033[93m"
BLAU = "\033[94m"
ENDE = "\033[0m"


entscheidung = input("Willst du VALORANT wirklich beschleunigen? (j/n): ").strip().lower()
if entscheidung != 'j':
    print(f"{GELB}Okay, vielleicht später. Viel Spaß beim Zocken! 🎮{ENDE}")
    exit()
else:
    print(f"{GRUEN}Super! Lass uns dein System auf Vordermann bringen...{ENDE}")
    startzeit = time.time()

def beende_programm(name):
    subprocess.run(["taskkill", "/f", "/im", name], 
                   stdout=subprocess.DEVNULL, 
                   stderr=subprocess.DEVNULL)
    print(f"[OK] Check für: {name}")
def verwalte_programme():
    print(f"\n{BLAU}--- Programm-Verwaltung ---{ENDE}")
    print(f"Aktuelle Liste: {daten['boese_programme']}")
    aktion = input("Willst du ein Programm (a)ddieren oder (r)emoven? (Oder Enter zum Überspringen): ").lower()
    
    if aktion == 'a':
        neu = input("Name des Programms (z.B. spotify.exe): ").strip()
        daten["boese_programme"].append(neu)
        with open('config.json', 'w', encoding='utf-8') as f:
            json.dump(daten, f, indent=4)
        print(f"{GRUEN}{neu} hinzugefügt!{ENDE}")
        
    elif aktion == 'r':
        raus = input("Welches Programm entfernen?: ").strip()
        if raus in daten["boese_programme"]:
            daten["boese_programme"].remove(raus)
            with open('config.json', 'w', encoding='utf-8') as f:
                json.dump(daten, f, indent=4)
            print(f"{ROT}{raus} entfernt!{ENDE}")
try:
    with open('config.json', 'r', encoding='utf-8') as f:
        daten = json.load(f)
except FileNotFoundError:
    print(f"{ROT}Fehler!: config.json nicht gefunden! Erstelle eine neue Datei...{ENDE}")
    standard_daten = {
        "boese_programme": ["msedge.exe", "discord.exe"],
        "valo_pfad": "C:\\Riot Games\\Riot Client\\RiotClientServices.exe",
        "valo_parameter": "--launch-product=valorant --launch-patchline=live"
    }
    with open('config.json', 'w', encoding='utf-8') as f:
        json.dump(standard_daten, f, indent=4)
    daten = standard_daten
except json.JSONDecodeError:
    print(f"{ROT}Fehler!: config.json ist kaputt!{ENDE}")
    exit()
boese_programme = daten["boese_programme"]
valo_pfad = daten["valo_pfad"]
valo_params = daten["valo_parameter"]

befehl = f'start ""  "{valo_pfad}" {valo_params}'

print("=== VALORANT PERFORMANCE BOOSTER ===")
print("Räume RAM auf...")

def ist_programm_aktiv(name):
    for prozess in psutil.process_iter(['name']):
        if prozess.info['name'] == name:
            return True
    return False
for name in boese_programme:
    if ist_programm_aktiv(name):
        print(f"{ROT}Warnung: {name} frisst RAM! Versuche es zu beenden...{ENDE}")
        beende_programm(name)
    else:
        print(f"{GRUEN}[OK] {name} läuft nicht. Alles gut!{ENDE}")

endzeit = time.time()
dauer = endzeit - startzeit
print(f"{BLAU}Optimierung fertig in {dauer:.2f} Sekunden{ENDE}")
print("=====================================")

ingabe = input(f"{GELB}Drücke Enter, um VALORANT zu starten...{ENDE}")
if ingabe.strip() == "":
    print(f"{GELB}Übermittele Startbefehl an Windows...{ENDE}")
    os.system(befehl)
    print(f"{GRUEN}Vanguard akzeptiert den Start. Viel Spaß! 🎮{ENDE}")
else:
    print(f"{ROT}Eingabe nicht erkannt. Abbruch des Startvorgangs.{ENDE}")
