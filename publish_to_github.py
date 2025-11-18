import subprocess
import os

def publish_page(filepath):
    # Datei ins Hauptverzeichnis kopieren
    filename = os.path.basename(filepath)
    
    # Prüfen ob Datei existiert
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Datei nicht gefunden: {filepath}")
    
    os.replace(filepath, filename)

    # Git-Befehle mit Fehlerprüfung ausführen
    result = subprocess.run(["git", "add", filename], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Git add fehlgeschlagen: {result.stderr}")
    
    result = subprocess.run(["git", "commit", "-m", f"Add page: {filename}"], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Git commit fehlgeschlagen: {result.stderr}")
    
    # Aktuellen Branch dynamisch ermitteln
    result = subprocess.run(["git", "branch", "--show-current"], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Git branch-Bestimmung fehlgeschlagen: {result.stderr}")
    
    current_branch = result.stdout.strip()
    if not current_branch:
        raise RuntimeError("Konnte aktuellen Git-Branch nicht ermitteln")
    
    result = subprocess.run(["git", "push", "origin", current_branch], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Git push fehlgeschlagen: {result.stderr}")
