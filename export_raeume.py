import os 
import requests
from dotenv import load_dotenv
import csv
import json

def get_json(url, headers=None, params = None):
    try:
        response = requests.get(url, headers=headers, params = params, timeout = 10)
        response.raise_for_status()
        return response.json()
    except requests.Timeout:
        print("Server hat nicht rechtzeitig geantwortet. Ist VPN verbunden ?")
    except requests.ConnectionError:
        print("Server nicht erreichbar, möglicherweise kein VPN aktiviert")
    except requests.HTTPError:
        print(f"Server meldet eine Fehler: {response.status_code}")
    except requests.JSONDecodeError:
        print("Die Antwort des Servers ist keine JSON-Datei")  
    return None  

def get_access_token(server, api_token):
    url = f"{server}/api/v2.1/dtable/app-access-token/"
    headers = {"Authorization": f"Token {api_token}"}
    return get_json(url, headers)

def get_rows(server, access_token, base_uuid, table_name):
    url = f"{server}/api-gateway/api/v2/dtables/{base_uuid}/rows/"
    headers = {"Authorization": f"Bearer {access_token}"}
    params = {"table_name": table_name, "convert_keys": "true"}
    data = get_json(url, headers, params)    

    if data is None:
        return None
    else:
        return data["rows"]

def filtere_raeume(rows, mindestplaetze, nur_mit_beamer):
    liste = []
    for row in rows:
        if row["Kapazität"] >= mindestplaetze and nur_mit_beamer:
            raum = row["Räume"]
            plaetze = row["Kapazität"]
            beamer = row.get("Beamer", False)

            if plaetze < mindestplaetze:
                continue
            if nur_mit_beamer and not beamer:
                continue

            if beamer:
                beamer_text = "ja"
            else:
                beamer_text = "nein"
            
            rooms = {
                "raum": raum,
                "plaetze": plaetze,
                "beamer": beamer_text
            }

            liste.append(rooms)
            
    return liste
 
def speichere_csv(raeume, dateiname):
    try:
        with open(dateiname, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["raum", "plaetze", "beamer"])
            writer.writeheader()
            for raum in raeume:
                writer.writerow(raum)
        return True
    except PermissionError:
        print(f"{dateiname} ist gesperrt. Ist die Datei noch in Excel geöffnet?")
        return False


def speichere_json(raeume, dateiname):
    try:
        with open(dateiname, "w", encoding="utf-8") as file:
            json.dump(raeume, file, indent=2, ensure_ascii=False)
        return True
    except PermissionError:
        print(f"{dateiname} ist gesperrt. Ist die Datei noch in Excel geöffnet?")
        return False

if __name__ == "__main__":

    load_dotenv()
    api_token = os.getenv("SEATABLE_API_TOKEN")
    server = os.getenv("SEATABLE_SERVER")

    if api_token is None:
        print("SEATABLE_API_TOKEN fehlt in .env-Datei")
        exit()
    elif server is None:
        print("SEATABLE_SERVER fehlt in .env-Datei")
        exit()

    result = get_access_token(server, api_token)
    if result is None:
        print("ACCESS_TOKEN nicht gefunden")
        exit()

    base_uuid = result['dtable_uuid']
    table_name = "Table1"
    rows = get_rows(server, result["access_token"], base_uuid, table_name)
    anzahl_raeume = len(rows)
    print(f"{anzahl_raeume} Räume aus SeaTable geladen.")

    print(filtere_raeume(rows, 30, True) )

    passende = filtere_raeume(rows, 18, True)

    csv_ok = speichere_csv(passende, "raeume.csv")
    json_ok = speichere_json(passende, "raeume.json")
    if csv_ok and json_ok:
        print(f"{len(passende)} Räume gespeichert in raeume.csv und raeume.json")