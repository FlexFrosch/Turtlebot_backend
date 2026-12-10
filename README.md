
# Turtlebot Backend – Teil C

## Beschreibung

In diesem Teil des Projekts wurde ein Backend mit FastAPI erstellt.
Die Karten vom TurtleBot werden an das Backend geschickt und in
einer SQLite-Datenbank gespeichert. Die Karten können danach
abgerufen oder gelöscht werden.

## Installation

Virtuelle Umgebung erstellen und aktivieren:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Benötigte Pakete installieren:

```bash
pip install -r requirements.txt
```

## API-Key

Für POST und DELETE wird ein API-Key benötigt.
Für ein eigenes lokales Backend kann dieser mit folgendem
Befehl erstellt werden:

```bash
python -c "import secrets; print('API_KEY=' + secrets.token_hex(32))" > .env
```

Der Key wird in der .env-Datei gespeichert.
Diese Datei wird nicht auf GitHub hochgeladen.


## Backend starten

```bash
python -m uvicorn main:app --reload
```

Swagger öffnen:

http://127.0.0.1:8000/docs

Damit andere Rechner im gleichen Netzwerk auf das Backend
zugreifen können, wird es so gestartet:

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

## Endpunkte

| Methode | Pfad | Funktion |
|---|---|---|
| GET | /health | Serverstatus abfragen |
| POST | /maps | Karte speichern |
| GET | /maps | Alle Karten ohne Rasterdaten abrufen |
| GET | /maps/{id} | Eine Karte mit Rasterdaten abrufen |
| DELETE | /maps/{id} | Karte löschen |

## Datenbank

Die Daten werden in der Datei maps.db gespeichert.
Diese wird beim Starten des Backends automatisch erstellt.
Die gespeicherten Karten bleiben auch nach einem Neustart
erhalten.

## Beispiel einer POST-Anfrage

Bei POST muss der API-Key im Header x-api-key angegeben werden.

```json
{
  "name": "Testkarte",
  "created_at": "2026-12-10T12:00:00Z",
  "source": "slam_toolbox",
  "frame": "map",
  "resolution": 0.05,
  "width": 2,
  "height": 2,
  "origin_x": 0.0,
  "origin_y": 0.0,
  "origin_yaw": 0.0,
  "data": [100, 0, -1, 100]
}
```

## Beispiel einer Antwort

Statuscode: 201

```json
{
  "id": 1,
  "name": "Testkarte",
  "created_at": "2026-12-10T12:00:00+00:00",
  "source": "slam_toolbox",
  "frame": "map",
  "resolution": 0.05,
  "width": 2,
  "height": 2,
  "origin_x": 0.0,
  "origin_y": 0.0,
  "origin_yaw": 0.0,
  "data": [100, 0, -1, 100]
}
```

## Rasterdaten

- -1 = unbekannt
- 0 = frei
- 100 = belegt

Die Anzahl der Rasterdaten muss der Breite mal der Höhe
der Karte entsprechen. Die Daten werden mit Pydantic
überprüft.

## Tests

Für die Tests wurden Testdaten in der Datei
testdata.json erstellt.

Die automatisierten Tests befinden sich in test_main.py
und können mit folgendem Befehl ausgeführt werden:

```bash
python -m pytest -v
```


## Verwendete Technologien

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- pytest

 

