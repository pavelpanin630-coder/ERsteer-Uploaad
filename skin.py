import os
import shutil

print("Ich suche gerade hier nach Dateien:", os.getcwd())

def erstelle_ordner_sicher(name):
    # 
    if not os.path.exists(name):
        os.makedirs(name)
        print(f"Ordner '{name}' wurde erstellt.")

# 
bild_formate = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']
text_formate = ['.txt', '.docx', '.pdf']
skript_name = os.path.basename(__file__)

# 
for datei in os.listdir('.'):
    if datei == skript_name:
        continue
    #

    # 
    if os.path.isfile(datei):
        name, datei_endung = os.path.splitext(datei)
        
        # 
        if datei_endung.lower() in bild_formate:
            ziel_ordner = 'Bilder'
        elif datei_endung.lower() in text_formate:
            ziel_ordner = 'Text'
        elif datei_endung.lower() == ".py":
            ziel_ordner = 'Python'
        else:
            ziel_ordner = 'Sonstiges'
        #
        ziel = os.path.join(ziel_ordner, datei)
        erstelle_ordner_sicher(ziel_ordner)
        shutil.move(datei, ziel)
        print(f"'{datei}' wurde nach '{ziel_ordner}' verschoben.")