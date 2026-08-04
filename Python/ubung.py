# 1. Wir erstellen eine Liste mit den Programmen die wir auf die Aktivität prüfen wollen bzw. beenden wollen
boese_programme = ["msedge.exe", "discord.exe"] 

# 2. Wir verknüpfen diesen Prozess und geben ihn ein Namen, sodass wir ihn später viel schneller aufschreiben können
def ist_programm_aktiv(name):
    # 3. Prüft jeden Prozess nacheinander ob seine Dienste noch offen sind
    for prozess in psutil.process_iter(['name']):
        if prozess.info['name'] == name:
            return True # 4. Bestätigt dass die Dienste noch funktionieren 
    return False

# 5. Guckt nach der "Prüfung" ob der Befehl funktioniert
for name in boese_programme:
    if ist_programm_aktiv(name):
        beende_programm(name) # 6. Wir haben vorher ein Beendungsprozess verknüpft, sodass wir ihn jetzt anwenden können