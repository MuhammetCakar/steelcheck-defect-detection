# SteelCheck – Projektmanagement

Stand: 16.12.2026 · Projektleiter: Muhammet Cakar · Vorgehensmodell: hybrid (klassische Planung + Wochen-Sprints)

## 1. Projektstrukturplan (PSP) #kann ich noch anders strukturieren...evtl. visuelle Darstellung wäre auch nicht verkehrt

*Objektorientiert gegliedert. Der PSP zeigt, was zu tun ist; die Termine stehen im Meilensteinplan. Status: ✅ erledigt · 🔄 in Arbeit · ⬜ offen*

**SC SteelCheck – Defect Detection**

- **SC-1 Projektmanagement**
  - SC-1-1 Planung: PSP, Meilensteinplan, Risiken ✅
  - SC-1-2 Steuerung: PM-Meetings mit Coach und TA 🔄
    - SC-1-2-1 PM-Meeting 1 vorbereiten und durchführen (Pitch-Folien fertig) 🔄
    - SC-1-2-2 PM-Meeting 2 vorbereiten und durchführen ⬜
    - SC-1-2-3 PM-Meeting 3 vorbereiten und durchführen ⬜
  - SC-1-3 Abschluss: Lessons Learned ⬜
- **SC-2 Daten**
  - SC-2-1 Beschaffung und Aufbereitung ✅
  - SC-2-2 Datenanalyse und Grafiken ✅
  - SC-2-3 Aufteilung in Trainings- und Testdaten ✅
- **SC-3 Modell**
  - SC-3-1 Baseline: Logistische Regression ✅
  - SC-3-2 Modellvergleich ⬜
  - SC-3-3 Tuning, Abschlusstest, Modell speichern ⬜
  - SC-3-4 Fehleranalyse und Kostenbetrachtung ⬜
- **SC-4 Dashboard**
  - SC-4-1 Umgebung einrichten: Python, Streamlit 🔄
  - SC-4-2 Prototyp: Messwerte eingeben → Fehlerart ⬜
  - SC-4-3 Ausbau und Veröffentlichung ⬜
- **SC-5 Dokumentation und Präsentation**
  - SC-5-1 GitHub-Repository und Ordnerstruktur ✅
  - SC-5-2 README ⬜
  - SC-5-3 Folien und Sprechtext ⬜
  - SC-5-4 Präsentation üben ⬜

## 2. Meilensteinplan

*Meilensteine sind Ereignisse mit der Dauer 0 und markieren den Abschluss einer Phase.*

| Nr. | Meilenstein | Termin | Erreicht, wenn … | Status |
| --- | --- | --- | --- | --- |
| PS | Projektstart | 14.12.2026 | Repository angelegt | ✅ |
| M1 | Daten und Baseline fertig | 17.12.2026 (PM-Meeting 1, vorgezogen) | Notebook 1 bei GitHub | ✅ am 15.12. |
| M2 | Bestes Modell gespeichert | 08.01.2027 (PM-Meeting 2) | Notebook 2 mit Testergebnis bei GitHub | ⬜ |
| M3 | Zwischenpräsentation | 11.01.2027 | Dashboard-Prototyp läuft | ⬜ |
| M4 | Endprodukt fertig | 15.01.2027 (PM-Meeting 3) | Dashboard und Folienentwurf fertig | ⬜ |
| M5 | Generalprobe | 19.01.2027 | Präsentation zu ca. 98 % fertig | ⬜ |
| PE | Projektende | 22.01.2027 | Abschlusspräsentation gehalten | ⬜ |

## 3. Risikotabelle und Risikomatrix

*Bewertung nach Eintrittswahrscheinlichkeit und Auswirkung: gering · eher gering · eher hoch · hoch*

| Nr. | Risiko | Ursache | Eintrittswahrscheinlichkeit | Auswirkung | Maßnahme |
| --- | --- | --- | --- | --- | --- |
| R1 | Dashboard läuft lokal nicht | Installation, Python-Umgebung, Dateipfade | eher hoch | hoch | Streamlit schon in Sprint 1 testen, Prototyp bis 10.01. |
| R2 | Zeitverlust über die Feiertage | Pause, Ablenkung, kein Kursrhythmus | eher hoch | eher hoch | M1 vor der Pause sicher erreichen, Feiertage nur als Puffer einplanen |
| R3 | Fragen in der Präsentation nicht beantworten können | Methoden nicht ausreichend verstanden | eher hoch | hoch | Lerneinheit zu Modellen und F1-Score, Fragen vor der Generalprobe üben |
| R4 | Seltene Fehlerarten werden schlecht erkannt | Nur 55 bzw. 72 Beispiele für Verschmutzung und Flecken | eher hoch | eher gering | `class_weight="balanced"`, offen in der Präsentation ansprechen |
| R5 | Kostenannahmen nicht belegbar | Datensatz enthält keine Kosten | eher gering | eher gering | Annahmen transparent machen, mehrere Szenarien rechnen |
| R6 | Ziel-F1 von 0,72 auf Testdaten verfehlt | Testdaten weichen von Cross-Validation ab | gering | hoch | Gradient Boosting als Alternative, Tuning; Vorab-Test lag bei 0,80 |

**Risikomatrix** (Zeilen: Eintrittswahrscheinlichkeit, Spalten: Auswirkung)

|  | gering | eher gering | eher hoch | hoch |
| --- | --- | --- | --- | --- |
| **hoch** |  |  |  |  |
| **eher hoch** |  | R4 | R2 | R1, R3 |
| **eher gering** |  | R5 |  |  |
| **gering** |  |  |  | R6 |

**Fokus:** R1 und R3 liegen im kritischen Bereich oben rechts und werden zuerst angegangen.
