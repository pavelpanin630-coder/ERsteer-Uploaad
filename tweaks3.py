import subprocess

ziel = "msedge.exe"
ziel2 = "discord.exe"
print("Log: Beende alle Instanzen von Microsoft Edge...")
subprocess.run(["taskkill", "/f", "/im", ziel], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("Log: Alle Instanzen von Microsoft Edge wurden beendet!")
print("Log: Beende alle Instanzen von Discord...")
subprocess.run(["taskkill", "/f", "/im", ziel2], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("Log: Alle Instanzen von Discord wurden beendet!")