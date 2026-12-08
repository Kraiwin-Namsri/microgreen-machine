# Handoff - Weighing Bucket Fase C: joints laten bewegen in Fusion

Plak dit als eerste bericht in een nieuwe sessie, met werkmap `Weighing Bucket`.

---

Doel: de linkage van het Fase C-model laat zich bewegen met de Fusion-joints zelf.
Als ik de servo-joint draai, volgen de crank, link A, link B en beide deuren.
Dat werkte in een eerder Fusion-model wel; in dit model nog niet.

Lees eerst:
- `phase-c/C-sessieverslag.md` (status, onderdelen, open punten)
- `phase-c/joints.py` (hoe de joints nu gemaakt worden)
- `phase-c/motion_study.py` (de kinematica en de verwachte hoeken)

Fusion MCP: `http://127.0.0.1:27181/mcp`, tool `fusion_mcp_execute` met featureType "script".
Het open document is het Fase C-model ("Untitled", nog niet in de cloud opgeslagen).
Als het niet open is: open `phase-c/WB-phase-c-assembly.f3d`.

Huidige stand:
- `joints.py` maakt 12 as-built joints: Reference_FixedFrame gegrond; rigid tussen frame, LoadCell, RearBracket, BucketBody, PivotHardware en Servo; revolute voor "hinge door A", "hinge door B", "servo output" en vier pinnen (crank - link A, crank - link B, link A - arm A, link B - arm B).
- Alle 12 zijn valid.
- `jointMotion.rotationValue` zetten op "servo output" of op "hinge door A" via de API verplaatst niets; de waarde blijft 0.
- `motion_study.py` zet de onderdelen daarna wel zelf via `occurrence.transform2`. Dat script heeft de occurrences verplaatst en weer teruggezet; misschien staan er niet-vastgelegde posities.

Verwachte kinematica (door A / door B / crankrotatie vanaf dicht):
0 / 0 / 0°, 18,4 / 18,34 / 34,2°, 30,4 / 30,24 / 56,2°, 45 / 45,13 / 87,7°, 50 / 50,16 / 102,5°.
De crank draait positief om +X (Y naar Z) om te openen.

Hypotheses om te toetsen, in deze volgorde:
1. Probeer de beweging eerst in de Fusion-UI (Drive Joints op "servo output"). Beweegt het daar wel, dan zit het probleem in de API-aanroep of in de transactie van het MCP-script.
2. Niet-vastgelegde posities na `transform2`: leg de positie vast (capture position / revert) en probeer opnieuw.
3. As-built joints tegenover gewone joints: maak dezelfde joints opnieuw als gewone `root.joints` met JointGeometry op beide kanten.
4. Een gesloten lus van vijf revolute joints in een vlak is voor de solver overbepaald. Maak één pin minder streng, bijvoorbeeld "pin link B - arm B" als cylindrical of ball, en kijk of de lus dan oplost.
5. Als de API de lus niet aanstuurt maar de UI wel: maak een Motion Study of Motion Link in de UI en leg vast hoe Kraiwin hem bedient.

Klaar als:
- Drive Joints op "servo output" opent beide deuren van 0 tot 45° en terug, zonder dat onderdelen loslaten.
- Bij crankrotatie 34,2°, 56,2° en 87,7° kloppen de deurhoeken met de tabel hierboven (afwijking hoogstens 0,1°).
- `joints.py` maakt de werkende joints opnieuw aan na een rebuild met `build_phase_c.py`.
- `motion_study.py` geeft daarna nog steeds lussluiting 0 en dezelfde spelingen.
- Het open document is in de cloud opgeslagen als `phase-c` in project Biomimicry, map "Weighing Bucket V3", als Fusion online is. Anders opnieuw exporteren naar `phase-c/WB-phase-c-assembly.f3d`.
- `phase-c/C-sessieverslag.md` is bijgewerkt bij "Joints in Fusion".

Niet doen: de geometrie, de linkage-parameters of de fit-parameters wijzigen. De spec niet aanpassen.
