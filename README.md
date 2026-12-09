# Raum-Export für SeaTable

Das Programm exportiert die Räume aus SeaTable in eine CSV und JSON Datei

## Was es macht
- Liest alle Räume aus einer SeaTable-Tabelle über die SeaTable-API
- Filtert nach Mindestanzahl an Plätzen und optional nach Beamer
- Speichert das Ergebnis als `raeume.csv` (für Excel) und `raeume.json`
- Meldet verständlich, wenn VPN, Token oder Datei Probleme machen

## Filter anpassen
Mindestplätze und Beamer-Filter stehen im Aufruf von `filtere_raeume` in `export_raeume.py`

## Installation
```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Einrichtung
`.env.example` kopieren, in `.env` umbenennen und die eigenen Werte eintragen.
Hinweis: Der HU-Server ist nur mit VPN erreichbar.

## Starten

python export_raeume.py

## Was ich dabei gelernt habe
- Eine REST-API mit zweistufiger Authentifizierung ansprechen (API-Token → Access-Token)
- Zugangsdaten mit `.env` und `.gitignore` aus dem Code heraushalten
- Fehler wie fehlendes VPN, ungültigen Token oder gesperrte Dateien abfangen
- Daten filtern und als CSV und JSON exportieren


