"""Prüft alle Objekte aus objekte.yaml und baut daraus STL-Dateien und die Website.

Findet die Prüfung einen Fehler, bricht das Skript ab. Auf GitHub wird der
Lauf dann rot und die kaputte Version geht nicht online.
"""
import json
import shutil
import sys
from pathlib import Path

import yaml

from form import netz, stl_schreiben, ueberhang, volumen_cm3

MAX_MASS = 250       # mm, passt auf A1 und H2D
MAX_UEBERHANG = 50   # Grad, darüber wird ohne Stützen unsauber
FELDER = ["hoehe", "radius_unten", "radius_oben", "bauch", "ecken", "wellentiefe", "drehung"]

ziel = Path("_site")
shutil.rmtree(ziel, ignore_errors=True)
shutil.copytree("web", ziel)

fehler, fertig = [], []
for o in yaml.safe_load(Path("objekte.yaml").read_text(encoding="utf-8")):
    name = o.get("name", "ohne Namen")
    fehlt = [f for f in FELDER if not isinstance(o.get(f), (int, float))]
    if fehlt:
        fehler.append(f"{name}: Zahl fehlt bei {', '.join(fehlt)}")
        continue
    mantel, d = netz(o)
    masse = (d.max((0, 1)) - d.min((0, 1))).round(1).tolist()
    grad = round(ueberhang(mantel), 1)
    print(f"{name}: {masse[0]} x {masse[1]} x {masse[2]} mm, Überhang {grad} Grad")
    if max(masse) > MAX_MASS:
        fehler.append(f"{name}: {max(masse)} mm ist zu groß, erlaubt sind {MAX_MASS} mm")
    if grad > MAX_UEBERHANG:
        fehler.append(f"{name}: Überhang {grad} Grad, erlaubt sind {MAX_UEBERHANG} Grad")
    datei = "".join(c if c.isalnum() else "-" for c in name.lower()) + ".stl"
    stl_schreiben(d, ziel / datei)
    fertig.append({**o, "datei": datei, "masse": masse, "ueberhang": grad,
                   "volumen": round(volumen_cm3(d))})

if fehler:
    for f in fehler:
        print(f"::error file=objekte.yaml::{f}")   # erscheint auf GitHub direkt an der Datei
    sys.exit(1)

(ziel / "objekte.json").write_text(json.dumps(fertig, ensure_ascii=False), encoding="utf-8")
print(f"{len(fertig)} Objekte gebaut.")
