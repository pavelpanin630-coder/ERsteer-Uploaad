import os
import subprocess

print("DNS-Cache leeren...")
subprocess.run("ipconfig /flushdns", shell=True)

print("Öffne den Temp-Ordner für die Bereinigung...")
os.startfile(os.environ['TEMP'])

print("Bereinigung abgeschlossen! Viel Spaß beim Spielen!")