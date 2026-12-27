# Druckfabrik

Du änderst eine Zahl in `objekte.yaml`. GitHub prüft die Form, baut die STL und aktualisiert die Website. Dein PC macht dabei nichts.

**Website:** https://simi196.github.io/druckfabrik/

| Datei | Aufgabe |
|---|---|
| `objekte.yaml` | Maße der Vasen, hier arbeitest du |
| `form.py` | Formel, die aus den Maßen ein 3D-Netz macht |
| `bauen.py` | Prüft Größe und Überhang, schreibt STL und Website |
| `.github/workflows/fabrik.yml` | Sagt GitHub, wann was laufen soll |
| `web/index.html` | Die Website mit 3D-Ansicht |

## Fünf Missionen

**1. Commit.** Öffne `objekte.yaml`, klick auf den Stift, ändere bei Helix `drehung` auf 240 und klick auf *Commit changes*. Öffne den Reiter *Actions* und sieh zu. Danach die Website neu laden.

**2. Branch und Pull Request.** Setz bei Turbine `hoehe` auf 400. Wähl beim Committen *Create a new branch* und öffne den Pull Request. Die Prüfung wird rot und nennt den Grund. Die Website bleibt heil. Korrigiere den Wert im selben Branch auf 200, warte auf Grün und klick auf *Merge*.

**3. Zurückspulen.** Öffne *History* bei `objekte.yaml`. Jede Version ist noch da, mit Datum und Unterschied.

**4. Copilot arbeiten lassen.** Leg ein Issue an: „Neues Feld `farbe` je Objekt in objekte.yaml, die Website nutzt sie.“ Weise es Copilot zu. Er schreibt den Code und öffnet einen Pull Request. Du prüfst und entscheidest.

**5. Codespace.** *Code* > *Codespaces* > *Create*. Ein komplettes VS Code im Browser. Dort im Terminal: `pip install -r requirements.txt && python bauen.py`.

## Drucken

Die STL ist ein Vollkörper. Im Slicer den Vasenmodus (Spiralvase) einschalten, dann wird daraus eine dünnwandige Vase ohne Naht. Ohne Beschichtung nicht wasserdicht, also für Trockenblumen.
