# SteelCheck – Notizen für die Abschlusspräsentation

*Wird nach jedem Arbeitsschritt ergänzt. Grundlage für die 10 Folien (10 Minuten).*

## Folienplan (Entwurf)

| Nr. | Folie | Kernaussage | Bild |
|---|---|---|---|
| 1 | Titel | SteelCheck – Defect Detection | – |
| 2 | Warum dieses Projekt? | Eigene Erfahrung: Oberflächenprüfung im Presswerk, Regress bei Porsche | Foto/Icon Presswerk (eigenes oder neutral) |
| 3 | Ziel | Fehlerart automatisch erkennen, F1-Wert ≥ 0,72 | – |
| 4 | Die Daten | 1.941 Platten, 27 Messwerte, 7 Fehlerarten, ungleich verteilt | Balkendiagramm Fehlerverteilung |
| 5 | Vorgehen | Daten → Baseline → Modellvergleich → Dashboard (hybrides Projektmanagement) | Ablaufgrafik |
| 6 | Baseline | Einfaches Modell: F1-Wert 0,66, Schwäche bei „Sonstige Fehler“ | Konfusionsmatrix |
| 7 | Bestes Modell | Modellvergleich + Ergebnis auf Testdaten | Balkendiagramm Modellvergleich |
| 8 | Was entscheidet? | Wichtigste Messwerte (Feature Importance) | Balkendiagramm |
| 9 | Dashboard | Live-Demo: Messwerte eingeben → Fehlerart | Screenshot Dashboard |
| 10 | Fazit und Ausblick | Ergebnis, Grenzen, nächste Schritte (echte Werksdaten, Bilder) | – |

## Ergebnisse bisher

### Daten (Notebook 1)
- Quelle: OpenML, Datensatz 1504 (ursprünglich UCI „Steel Plates Faults“)
- 1.941 Stahlplatten, 27 Messwerte, 7 Fehlerarten, **keine fehlenden Werte**
- Verteilung: Sonstige Fehler 673 · Beulen 402 · K-Kratzer 391 · Z-Kratzer 190 · Teigfehler 158 · Flecken 72 · Verschmutzung 55
- **Fallstrick entdeckt:** Die OpenML-Datei enthielt nur 2 Klassen, die 7 Fehlerarten steckten versteckt in Spalten → wiederhergestellt, sonst hätte das Modell „geschummelt“
- Alles ins Deutsche übersetzt → `data/stahlplatten.csv`
- Messwerte stammen aus Kamerabildern (Pixelfläche, Helligkeit, Position); die Bilder selbst sind nicht veröffentlicht

### Aufteilung
- 80 % Training (1.552 Platten), 20 % Test (389 Platten), stratifiziert, `random_state=42`
- Testdaten bis zum Abschlusstest in Notebook 2 unberührt

### Baseline: Logistische Regression (Notebook 1)
- **F1-Wert (Durchschnitt über 7 Fehlerarten, 5-fache Kreuzvalidierung): 0,66** (Spanne 0,62–0,68)
- F1-Wert je Fehlerart: K-Kratzer 0,92 · Flecken 0,80 · Z-Kratzer 0,74 · Beulen 0,63 · Teigfehler 0,57 · Sonstige Fehler 0,51 · Verschmutzung 0,42
- Größte Verwechslung: **Sonstige Fehler → als Beulen erkannt (115-mal)**, Beulen → Sonstige Fehler (45-mal)
- Verschmutzung: wird oft gefunden (Trefferquote 0,77), aber oft fälschlich gemeldet (Präzision 0,29)

### Vorab-Analyse (wird in Notebook 2 bestätigt)
- Random Forest: F1-Wert ca. 0,81 (Kreuzvalidierung) → Ziel 0,72 voraussichtlich erreichbar
- Wichtigster Messwert in der Vorab-Analyse: **Förderbandlänge** → Hinweis, dass verschiedene Produktionslinien unterschiedliche Fehler erzeugen

## Grafiken für die Folien
- Notebook 1: Balkendiagramm Fehlerverteilung, Boxplot Fehlerfläche, Konfusionsmatrix Baseline

## Persönliche Geschichte (Folie 2)
- Presswerk Läpple Heilbronn (ca. 1999–2003): Seitenteile des Porsche 911 mit dem Abziehstein auf Oberflächenfehler geprüft
- 2 Jahre Regresskoordinator bei der Porsche AG: Folgekosten zu spät erkannter Fehler

## Grenzen (offen ansprechen)
- Kleiner, öffentlicher Datensatz, über 10 Jahre alt, keine Kosten enthalten
- „Sonstige Fehler“ ist ein Sammeltopf ohne klares Muster
- Seltene Fehlerarten haben wenige Beispiele (Verschmutzung 55, Flecken 72)
