"""Berechnet die Messwerte eines markierten Fehlers – identisch zu Notebook 2."""
import cv2
import numpy as np


def messwerte_berechnen(bild, x1, y1, x2, y2):
    x1, x2 = sorted((int(x1), int(x2)))
    y1, y2 = sorted((int(y1), int(y2)))
    hoehe_bild, breite_bild = bild.shape
    x2, y2 = max(x2, x1 + 2), max(y2, y1 + 2)
    ausschnitt = bild[y1:y2, x1:x2]
    breite, hoehe = x2 - x1, y2 - y1

    r = 20
    umgebung = bild[max(0, y1 - r):min(hoehe_bild, y2 + r), max(0, x1 - r):min(breite_bild, x2 + r)].astype(float)
    flaeche_umgebung = umgebung.size - ausschnitt.size
    mittel_umgebung = (umgebung.sum() - ausschnitt.sum()) / flaeche_umgebung if flaeche_umgebung > 0 else ausschnitt.mean()

    _, maske = cv2.threshold(ausschnitt, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    an = maske > 0
    if 0 < an.mean() < 1:
        abstand_an = abs(ausschnitt[an].mean() - mittel_umgebung)
        abstand_aus = abs(ausschnitt[~an].mean() - mittel_umgebung)
        if abstand_an < abstand_aus:
            maske = 255 - maske
    fehlerpixel = int((maske > 0).sum())
    konturen, _ = cv2.findContours(maske, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    umfang = float(sum(cv2.arcLength(k, True) for k in konturen))
    kanten = cv2.Canny(ausschnitt, 50, 150)

    return {
        "Breite": breite,
        "Höhe": hoehe,
        "Rechteckfläche": breite * hoehe,
        "Log_Fläche": np.log10(breite * hoehe),
        "Seitenverhältnis": breite / hoehe,
        "Ausrichtung": (hoehe - breite) / max(hoehe, breite),
        "Mitte_X": (x1 + x2) / 2 / breite_bild,
        "Mitte_Y": (y1 + y2) / 2 / hoehe_bild,
        "Randabstand": min(x1, breite_bild - x2) / breite_bild,
        "Helligkeit_Min": int(ausschnitt.min()),
        "Helligkeit_Max": int(ausschnitt.max()),
        "Helligkeit_Mittel": float(ausschnitt.mean()),
        "Helligkeit_Streuung": float(ausschnitt.std()),
        "Helligkeit_Summe": float(ausschnitt.sum()),
        "Kontrast_Umgebung": float(ausschnitt.mean() - mittel_umgebung),
        "Fehlerfläche_Pixel": fehlerpixel,
        "Füllgrad": fehlerpixel / (breite * hoehe),
        "Umfang": umfang,
        "Kompaktheit": 4 * np.pi * fehlerpixel / umfang**2 if umfang > 0 else 0.0,
        "Kantenanteil": float((kanten > 0).mean()),
    }
