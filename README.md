# Lern-Schaubild: Protonenzerfall bei Super-Kamiokande

Infografik im Querformat 16:9 (1920×1080) zur Suche nach dem Protonenzerfall im
Wassertank von Super-Kamiokande. Die Lernreihenfolge führt in fünf Etappen:

1. **Teilchen & Theorie** — Proton, Standardmodell, Große Vereinheitlichte Theorien
2. **Zerfall & Bausteine** — Zerfallsmodi, Quarks, neutrales Pion, Positron/Antimyon
3. **Licht & Falschsignale** — Cherenkov-Ring, atmosphärischer Neutrino-Untergrund
4. **Messmenge** — fiducial volume, Exposition in Kilotonnenjahren
5. **Grenzwert** — partielle Lebensdauer als 90-%-Untergrenze

## Quellen

- scinexx.de: „Riesentank untersucht, ob Protonen von selbst zerfallen können“ (1.1.2027)
- Super-Kamiokande-Kollaboration: *Physical Review D* 102, 112011 (2020),
  doi:10.1103/PhysRevD.102.112011

Etiketten, Leitfragen und Denkfehler-Anker in der Infografik sind didaktische
Ergänzungen, keine Zitate.

## Dateien

- `lern_schaubild_protonenzerfall_16x9.png` — fertige Infografik (1920×1080)
- `lern_schaubild.py` — Generator-Skript (Python 3 + Pillow + DejaVu Sans)

## Infografik neu erzeugen

```
python3 lern_schaubild.py
```

Wird DejaVu Sans nicht automatisch gefunden:

```
DEJAVU_FONT_DIR=/pfad/zu/fonts python3 lern_schaubild.py
```
