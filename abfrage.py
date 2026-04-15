import random
import json

GRUEN = "\033[92m"
ROT = "\033[91m"
GELB = "\033[93m"
BLAU = "\033[94m"
ENDE = "\033[0m"

with open('begriffe.json', 'r', encoding='utf-8') as f:
    karten_stapel = json.load(f)
def abfrage(karte):
    punkte = 0
    wort = karte['wort']
    richtiger_artikel = karte['artikel']
    richtige_bedeutung = karte['bedeutung']

    random.shuffle(karten_stapel)

    antwort = input(f"Was ist der Artikel von {wort}?").strip().lower()
    if antwort == richtiger_artikel:
        print(f"{GRUEN}Richtig!{ENDE}")
        punkte += 1
    elif antwort == "":
        print(f"{BLAU}Übersprungen! Der richtige Artikel ist: {richtiger_artikel}{ENDE}")
    elif antwort == "beenden":
        print("Beende das Spiel...")
        exit()
    else:
        print(f"{ROT}Falsch! Der richtige Artikel ist: {richtiger_artikel}{ENDE}")
    antwort2 = input(f"Was ist die Bedeutung von {wort}? ").strip().lower()
    if antwort2 == richtige_bedeutung:
        print(f"{GRUEN}Richtig!{ENDE}")
        punkte += 1
    elif antwort2 == "":
        print(f"{BLAU}Übersprungen! Die richtige Bedeutung ist: {richtige_bedeutung}{ENDE}")
    elif antwort2 == "beenden":
        print("Beende das Spiel...")
        exit()

    else:
        print(f"{ROT}Falsch! Die richtige Bedeutung ist: {richtige_bedeutung}{ENDE}")
    print(f"Punkte: {GRUEN}{punkte}{ENDE}")
    return punkte

score = 0
max_punkte = len(karten_stapel) * 2
for aktuelle_karte in karten_stapel:
    ergebnis = abfrage(aktuelle_karte)
    score += ergebnis
print(f"{GELB}Endpunktzahl: {score}{ENDE}")
print(f"{GELB}Maximale Punkte: {max_punkte}{ENDE}")