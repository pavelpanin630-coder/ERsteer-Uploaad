import subprocess

def schliese_prozesse(name):
    subprocess.run(["taskkill", "/f", "/im", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Alle Instanzen von {name} wurden erfolgreich beendet!")

programme = ["msedge.exe", "discord.exe", "riotclient.exe"]
for p in programme:
    schliese_prozesse(p)
