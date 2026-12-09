import os 
import requests
from dotenv import load_dotenv
import csv

def get_json(url, headers=None, params = None):
    try:
        response = requests.get(url, headers=headers, params = params, timeout = 10)
        response.raise_for_status()
        return response.json()
    except requests.Timeout:
        print("Server hat nicht rechtzeitig geantwortet")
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