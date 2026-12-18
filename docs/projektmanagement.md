# SteelCheck – Projektmanagement

Stand: 14.12.2026 · Projektleiter: Muhammet Cakar · Vorgehensmodell: hybrid (klassische Planung + Wochen-Sprints)

## 1. Projektstrukturplan (statt Kanban)



**SC-1 Daten**

- [x] SC-1-1 Daten beschaffen und aufbereiten
- [ ] SC-1-2 Daten analysieren, Grafiken erstellen (Woche 1)
- [ ] SC-1-3 Trainings- und Testdaten trennen (Woche 1)

**SC-2 Modell**

- [ ] SC-2-1 Baseline: Logistische Regression (Woche 1)
- [ ] SC-2-2 Modelle vergleichen und bestes auswählen (Woche 1)
- [ ] SC-2-3 Bestes Modell tunen, Abschlusstest, speichern (Woche 1)
- [ ] SC-2-4 Fehleranalyse und Kostenbetrachtung (Woche 2)

**SC-3 Dashboard**

- [ ] SC-3-1 Streamlit installieren und testen (sofort)
- [ ] SC-3-2 Prototyp: Messwerte eingeben → Fehlerart (Woche 1)
- [ ] SC-3-3 Ausbau und online stellen (Woche 3)

**SC-4 GitHub und Präsentation**

- [ ] SC-4-1 GitHub-Repository und README (Woche 1)
- [ ] SC-4-2 Zwischenpräsentation 11.01.2027
- [ ] SC-4-3 Folien und Fragen üben (Woche 4)
- [ ] SC-4-4 Generalprobe 19.01. und Abschlusspräsentation 22.01.2027

## 2. Risikotabelle und Risikomatrix

Bewertung qualitativ: gering / eher gering / eher hoch / hoch*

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
