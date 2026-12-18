"""SteelCheck – Dashboard
Start im Repo-Ordner:  streamlit run app/app.py
"""
import json
from pathlib import Path

import cv2
import joblib
import numpy as np
import pandas as pd
import streamlit as st

from messwerte import messwerte_berechnen

REPO = Path(__file__).resolve().parent.parent
MODELL_DATEI = REPO / "models" / "steelcheck_modell.joblib"
GC10 = REPO / "data" / "gc10" / "gc10-det" / "ds"

FEHLER_DEUTSCH = {
    "silk_spot": "Seidenfleck", "oil_spot": "Ölfleck", "welding_line": "Schweißnaht",
    "water_spot": "Wasserfleck", "inclusion": "Einschluss", "punching_hole": "Stanzloch",
    "crescent_gap": "Sichelspalt", "rolled_pit": "Walzgrube", "waist folding": "Taillenfalte",
    "crease": "Falte",
}

st.set_page_config(page_title="SteelCheck", layout="wide")


@st.cache_resource
def modell_laden():
    return joblib.load(MODELL_DATEI)


@st.cache_data
def beispiele_laden():
    """Alle markierten Fehler aus GC10-DET (nur lokal vorhanden)."""
    if not GC10.exists():
        return pd.DataFrame()
    zeilen = []
    for datei in sorted((GC10 / "ann").glob("*.json")):
        with open(datei, encoding="utf-8") as f:
            beschriftung = json.load(f)
        for nr, objekt in enumerate(beschriftung["objects"]):
            (x1, y1), (x2, y2) = objekt["points"]["exterior"]
            art = FEHLER_DEUTSCH.get(objekt["classTitle"], objekt["classTitle"])
            zeilen.append({"Bild": datei.name[:-5], "Nr": nr, "Fehlerart": art,
                           "x1": x1, "y1": y1, "x2": x2, "y2": y2})
    return pd.DataFrame(zeilen)


paket = modell_laden()
modell, spalten = paket["modell"], paket["messwerte"]

st.title("SteelCheck – Fehlerart automatisch erkennen")
st.caption(f"Modell: {paket['name']} · F1-Wert auf Testbildern: {paket['f1_test']:.2f}".replace(".", ","))

# ---------- Bild wählen ----------
st.sidebar.header("1. Bild wählen")
beispiele = beispiele_laden()
quellen = ["Eigenes Bild hochladen"] + (["Beispiel aus GC10-DET"] if not beispiele.empty else [])
quelle = st.sidebar.radio("Quelle", quellen)

bild, echte_art, start = None, None, None
if quelle == "Eigenes Bild hochladen":
    datei = st.sidebar.file_uploader("Bild (JPG oder PNG)", type=["jpg", "jpeg", "png"])
    if datei is not None:
        bild = cv2.imdecode(np.frombuffer(datei.read(), np.uint8), cv2.IMREAD_GRAYSCALE)
else:
    art = st.sidebar.selectbox("Fehlerart", sorted(beispiele["Fehlerart"].unique()))
    auswahl = beispiele[beispiele["Fehlerart"] == art].reset_index(drop=True)
    nr = st.sidebar.number_input(f"Beispiel (1 bis {len(auswahl)})", 1, len(auswahl), 1) - 1
    z = auswahl.iloc[nr]
    bild = cv2.imread(str(GC10 / "img" / z["Bild"]), cv2.IMREAD_GRAYSCALE)
    echte_art = z["Fehlerart"]
    start = (z["x1"], z["y1"], z["x2"], z["y2"])

if bild is None:
    st.info("Bitte links ein Bild hochladen oder ein Beispiel wählen.")
    st.stop()

# ---------- Fehler markieren ----------
h, w = bild.shape
if start is None:
    start = (w // 3, h // 3, 2 * w // 3, 2 * h // 3)
st.sidebar.header("2. Fehler markieren")
x1, x2 = st.sidebar.slider("Links ↔ rechts (Pixel)", 0, w, (int(min(start[0], start[2])), int(max(start[0], start[2]))))
y1, y2 = st.sidebar.slider("Oben ↕ unten (Pixel)", 0, h, (int(min(start[1], start[3])), int(max(start[1], start[3]))))

anzeige = cv2.cvtColor(bild, cv2.COLOR_GRAY2RGB)
cv2.rectangle(anzeige, (x1, y1), (x2, y2), (220, 40, 40), max(3, w // 300))

links, rechts = st.columns([3, 2])
links.image(anzeige, caption=f"Bild {w} × {h} Pixel, markierter Bereich in Rot", width="stretch")

# ---------- Vorhersage ----------
werte = pd.DataFrame([messwerte_berechnen(bild, x1, y1, x2, y2)])[spalten]
wahrscheinlichkeit = pd.Series(modell.predict_proba(werte)[0], index=modell.classes_).sort_values(ascending=False)
vorhersage = wahrscheinlichkeit.index[0]

with rechts:
    st.subheader("Ergebnis")
    st.metric("Erkannte Fehlerart", vorhersage, f"Sicherheit {wahrscheinlichkeit.iloc[0]:.0%}", delta_color="off")
    if echte_art is not None:
        if echte_art == vorhersage:
            st.success(f"Richtig! Laut Datensatz: {echte_art}.")
        else:
            st.error(f"Daneben. Laut Datensatz: {echte_art}.")
    st.write("**Die drei wahrscheinlichsten Fehlerarten**")
    top3 = wahrscheinlichkeit.head(3).rename("Wahrscheinlichkeit").to_frame()
    st.bar_chart(top3, horizontal=True)

with st.expander("Berechnete Messwerte anzeigen"):
    st.dataframe(werte.T.rename(columns={0: "Wert"}).round(3), width="stretch")
