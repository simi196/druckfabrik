"""Rechnet aus ein paar Zahlen eine 3D-Form (geschlossenes Dreiecksnetz)."""
import numpy as np

RINGE, SEGMENTE = 160, 240


def netz(o):
    """Gibt Dreiecke als Array (n, 3 Ecken, xyz) in mm zurück."""
    t = np.linspace(0, 1, RINGE + 1)[:, None]                      # Höhe 0..1
    w = np.linspace(0, 2 * np.pi, SEGMENTE, endpoint=False)[None]  # Winkel
    grund = (o["radius_unten"] + (o["radius_oben"] - o["radius_unten"]) * t
             + o["bauch"] * np.sin(np.pi * t))
    welle = 1 + o["wellentiefe"] * np.cos(o["ecken"] * (w - np.radians(o["drehung"]) * t))
    r = grund * welle
    p = np.stack([r * np.cos(w), r * np.sin(w), np.broadcast_to(t * o["hoehe"], r.shape)], -1)

    a, b = p[:-1], p[1:]
    a2, b2 = np.roll(a, -1, 1), np.roll(b, -1, 1)
    mantel = np.concatenate([np.stack([a, a2, b2], 2).reshape(-1, 3, 3),
                             np.stack([a, b2, b], 2).reshape(-1, 3, 3)])
    mu, mo = np.zeros((SEGMENTE, 3)), np.tile([0, 0, float(o["hoehe"])], (SEGMENTE, 1))
    boden = np.stack([mu, np.roll(p[0], -1, 0), p[0]], 1)
    deckel = np.stack([mo, p[-1], np.roll(p[-1], -1, 0)], 1)
    return mantel, np.concatenate([mantel, boden, deckel])


def normalen(d):
    n = np.cross(d[:, 1] - d[:, 0], d[:, 2] - d[:, 0])
    return n / np.linalg.norm(n, axis=1, keepdims=True)


def ueberhang(mantel):
    """Steilster Überhang in Grad gegen die Senkrechte (0 = senkrechte Wand)."""
    return float(np.degrees(np.arcsin(np.clip(-normalen(mantel)[:, 2], 0, 1))).max())


def volumen_cm3(d):
    return float(np.einsum("ij,ij->i", d[:, 0], np.cross(d[:, 1], d[:, 2])).sum() / 6000)


def stl_schreiben(d, pfad):
    satz = np.zeros(len(d), dtype=[("n", "<f4", 3), ("p", "<f4", (3, 3)), ("x", "<u2")])
    satz["n"], satz["p"] = normalen(d), d
    with open(pfad, "wb") as f:
        f.write(b"druckfabrik".ljust(80, b" "))
        f.write(np.uint32(len(d)).tobytes())
        f.write(satz.tobytes())
