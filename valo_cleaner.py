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

with open('config.json', 'r', encoding='utf-8') as f:
    daten = json.load(f)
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
