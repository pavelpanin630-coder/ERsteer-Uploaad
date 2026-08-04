import os

import shutil


#Zeigt in welchem Verzeichnis ich mich gerade befinde, damit ich weiß, wo ich nach Dateien suchen muss

print("Ich suche gerade hier nach Dateien:", os.getcwd())

from datetime import datetime
jetzt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def erstelle_ordner_sicher(name):
    #Wenn der Ordner fehlt, erstelle ich ihn

    if not os.path.exists(name):
        os.makedirs(name)

        print(f"Ordner '{name}' wurde erstellt.")



# Listen mit vorhandenen Dateitypen und 

bild_formate = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']
text_formate = ['.txt', '.docx', '.pdf']

skript_name = os.path.basename(__file__)


# Alle Dateien im Verzeichnis

for datei in os.listdir('.'):
    if datei == skript_name:
        continue

    # Überprüft, ob es sich um eine Datei handelt
    if os.path.isfile(datei):
        name, datei_endung = os.path.splitext(datei)
        # Bestimmung des Zielordners

        if datei_endung.lower() in bild_formate:
            ziel_ordner = 'Bilder'
        elif datei_endung.lower() in text_formate:
            ziel_ordner = 'Text'
        elif datei_endung.lower() == '.py':
            ziel_ordner = 'Python'
        else:
            ziel_ordner = 'Sonstiges'
        with open("aktivitaeten_log.txt", 'a', encoding='utf-8') as log_datei:
            log_datei.write(f"{jetzt} - '{datei}' wurde nach '{os.path.join(ziel_ordner, datei)}' verschoben.\n")

        # Zuletzt wird die Datei in den Zielordner verschoben
        erstelle_ordner_sicher(ziel_ordner)
        shutil.move(datei, os.path.join(ziel_ordner, datei))
        print(f"'{datei}' wurde nach '{os.path.join(ziel_ordner, datei)}' verschoben.")