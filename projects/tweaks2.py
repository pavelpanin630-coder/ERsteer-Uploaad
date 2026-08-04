import os
import subprocess

print("Log: Erfrische Windows Explorer...")
subprocess.run("taskkill /f /im explorer.exe", shell=True)
subprocess.run("start explorer.exe", shell=True)

print("Log: Öffne den Temp-Müll-Orner (Strg+A -> Entf)")
os.startfile(os.environ['TEMP'])

print("Log: Bereinigung abgeschlossen! Viel Spaß beim Spielen!")