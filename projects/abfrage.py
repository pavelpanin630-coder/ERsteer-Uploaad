import random
import json

GRUEN = "\033[92m"
ROT = "\033[91m"
GELB = "\033[93m"
BLAU = "\033[94m"
ENDE = "\033[0m"

try:
    with open('stats.json', 'r', encoding='utf-8') as f:
        stats = json.load(f)
except FileNotFoundError:
    stats = {"highscore": 0, "letztes_datum": "Heute"}
print(f"{GELB}Aktueller Highscore: {stats['highscore']} Punkte (Stand: {stats['letztes_datum']}){ENDE}")

with open('begriffe.json', 'r', encoding='utf-8') as f:
    karten_stapel = json.load(f)

random.shuffle(karten_stapel)

def abfrage(karte):
    punkte = 0
    wort = karte['wort']
    richtiger_artikel = karte['artikel']
    richtige_bedeutung = karte['bedeutung']

    antwort = input(f"Was ist der Artikel von {wort}?: ").strip().lower()
    if antwort == richtiger_artikel:
        print(f"{GRUEN}Richtig!{ENDE}")
        punkte += 1
    elif antwort == "":
        print(f"{BLAU}Übersprungen! Der richtige Artikel ist: {richtiger_artikel}{ENDE}")
    elif antwort == "beenden":
        print("Beende das Spiel...")
        return "abbruch", punkte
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
        return "abbruch", punkte
    elif antwort2 in richtige_bedeutung:      
        print(f"{GRUEN}Sehr gut du hast den Schlüsselwort erkannt.Der ganzer Satz lautet: {richtige_bedeutung}{ENDE}")
        punkte += 0.5

    else:
        print(f"{ROT}Falsch! Die richtige Bedeutung ist: {richtige_bedeutung}{ENDE}")
    print(f"Punkte: {GRUEN}{punkte}{ENDE}")
    return punkte

score = 0
max_punkte = len(karten_stapel) * 2
for aktuelle_karte in karten_stapel:
    ergebnis = abfrage(aktuelle_karte)
    if isinstance(ergebnis, tuple):
        signal, punkte = ergebnis
        score += punkte
        break
    score += ergebnis
print(f"{GELB}Endpunktzahl: {score}{ENDE}")
print(f"{GELB}Maximale Punkte: {max_punkte}{ENDE}")

if score > stats['highscore']:
    alter_highscore = stats['highscore']
    stats['highscore'] = score
    stats['letztes_datum'] = "Heute"
    print(f"{GRUEN}Neuer Highscore! Du hast dein alten Highscore von {alter_highscore} Punkten übertroffen!{ENDE}")
    with open('stats.json', 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=4)
