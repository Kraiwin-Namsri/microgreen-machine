# Weighing Bucket - testframe: concepten

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Weighing Bucket · testframe · vervolgstappen · 25 november 2026

# Testframe voor één bucket: concepten op schaal

Deze pagina toont de vervolgstappen. Daaronder staan de beantwoorde rondes 3 tot en met 6. De bucket komt uit de Phase C-parameters. De bracket en de servo zijn schematisch. Het frame is een voorstel, geen CAD.

**Q11: ja, "pakket" is de verpakking.** Er zijn twee: **package A** (bakje, mond 175 × 60, 45 diep, taps) en de **tray** (165 × 105 × 30). In de tekeningen zijn ze groen.

**Vastgelegd in ronde 6 (25 november):** Q21 = achterwand 70 hoger, twee M5-gaten voor een latere spout-arm. Alle vragen zijn beantwoord. De spec is nu Revision 2.

## Vervolgstappen

- **Meet de plaat**
  schuifmaat, een paar plekken: `sheet_t_measured`
- **Snijd de kerf-coupon**
  zelfde plaat, zelfde laserinstellingen
- **Test de passing**
  kies `slot_width` en `pin_hole_dia`
- **Fusion-sessie**
  restart prompt, sectie 13

### Stap 2 - kerf-coupon (op schaal)

![figure 1](assets/testframe-concepten/fig-01.png)

Voorbeeld bij `sheet_t_measured` = 6,0. De slotbreedtes schuiven mee met de gemeten dikte (-0,2 tot +0,2). De maat bij elk slot en gat wordt gegraveerd.

**Kies:** het slot waarin de tab stevig klemt en waar nog lijm in past. Kies ook het gat waarin een geprinte pen van 6 mm zonder kracht gaat en toch vast zit.

### Nieuw in Revision 2: achterwand (vooraanzicht)

![figure 2](assets/testframe-concepten/fig-02.png)

Boven Z = 115 staat de wand vrij. Daar komt later de spout-arm.

De frame-DXF blijft geblokkeerd tot stap 3 klaar is. Alleen de coupon-DXF kan nu al worden gemaakt.

Ronde 6 (beantwoord): Q15, Q21

**Vastgelegd in ronde 5:** Q11 = bodemmaten kloppen (tray 160 × 102,5; package A 158,5 × 45,7). Q14 = geen overload stop (uit de tekeningen gehaald). Q20 = eerst een kerf-coupon. Q22 = geprinte verhogers met pennen in de grondplaat.

## Ronde 6 - laatste twee punten

### Q15 - Vrije ruimte: waarom en wat

![figure 3](assets/testframe-concepten/fig-03.png)

![figure 4](assets/testframe-concepten/fig-04.png)

Daarom geldt de regel: het frame blijft overal minstens **5 mm** weg van alles wat meeweegt (body, deuren, bracket, servo). Bij de deuren is het **10 mm**, omdat ze bewegen en buigen, gemeten tot 50° open. De loadcell is de enige verbinding. In de tekening hieronder (op schaal, deuren op 50°) is die zone rood. Geen frame-deel mag in het rood komen.

![figure 5](assets/testframe-concepten/fig-05.png)

![figure 6](assets/testframe-concepten/fig-06.png)

### Q21 - Waar komen de gaten voor de spout?

De spout hangt boven het midden van de bucket (gestippeld: PROVISIONAL, diameter 60, 10 mm boven de band). Hij mag het gewogen deel niet raken. Voorstel: de achterwand wordt 70 mm hoger. Bovenin komen twee M5-gaten. Later schroef je daar een spout-arm aan (gestreept), die over de cel heen naar voren reikt. De hogere wand past nog op het laserbed (ongeveer 230 × 320).

![figure 7](assets/testframe-concepten/fig-07.png)

![figure 8](assets/testframe-concepten/fig-08.png)

### Q15 - Vrije ruimte

aanbevelingHet frame blijft minstens 5 mm weg van alles wat meeweegt, en 10 mm van de deuren tot 50° open. Een script controleert dit in Fusion.

( ) ja( ) anders (opmerking)

### Q21 - Spout-bevestiging

aanbevelingAchterwand 70 mm hoger, twee M5-gaten bovenin, op Y = ±25. De spout-arm zelf ontwerpen we later.

( ) ja, achterwand hoger met 2 gaten( ) nu niets, later beslissen( ) anders (opmerking)

Ronde 5 (beantwoord): Q11, Q14, Q15, Q20-Q22

**Vastgelegd in ronde 4:** Q10 = tab-and-slot gelijmd. Q12 = vaste verhoger per verpakking. Q16 = boards naast het frame. Q17 = voetjes, geprint in TPU. Q18 = Derive uit Phase C (staat in Fusion). Q19 = `test-frame/`.

## Ronde 5

### Q14 - Wat is een overload stop?

De loadcell is een aluminium balkje. Het meet door een heel klein beetje te buigen. Bij 1 kg is dat typisch een paar tienden van een millimeter (niet gemeten op jouw cel).

Als je hard op de bucket drukt, bijvoorbeeld bij het indraaien van een schroef, buigt de cel te ver. Dan is hij blijvend krom en meet hij fout.

Een **overload stop** is een aanslag op het frame, net onder het gewogen deel. Bij normaal wegen raakt hij niet. Bij te veel kracht leunt het gewogen deel op de stop, niet meer op de cel.

**In het model:** een nieuwe component `OverloadStop`, een geprint blok dat op de achterwand zit, onder de servoplaat van de bracket. Zie de tekening rechts.

**Correctie op mijn voorstel uit ronde 4:** een vaste geprinte stop op 1,0 mm werkt niet. De cel buigt bij volle last maar een paar tienden mm, dus de stop raakt pas als de cel al stuk is. Een geprinte maat haalt ook geen 0,2 mm nauwkeurigheid. Een stelschroef is daarom nodig.

![figure 9](assets/testframe-concepten/fig-09.png)

- **(a) Eén M3-stelschroef met moer** in het geprinte blok, schroefpunt omhoog onder de servoplaat. Afstellen zonder voelermaat: draai omhoog tot de weegwaarde begint te veranderen, en draai dan een halve slag terug (M3: 0,5 mm per slag, dus 0,25 mm speling). Tijdens het monteren draai je hem vast tegen de plaat: dat is meteen het transportslot.
- **(b) Geen stop.** Je ondersteunt de bucket met de hand bij het schroeven. Dit is het simpelst, maar er is geen bescherming.

### Q15 - Vrije ruimte rond het gewogen deel

Alles in het rood beweegt mee met de cel (het gewogen deel). Raakt het frame iets binnen de rode zone, dan loopt een deel van het gewicht via het frame en klopt de meting niet. De lichte rode zone is 5 mm (`frame_clearance`). Rond de deuren is de zone 10 mm (`door_tip_clearance`), getekend bij 50° open. Alleen de stelschroef van de overload stop mag in de zone. De loadcell zelf heeft geen zone: het vaste eind zit op het M5-blok, het vrije eind aan de bracket.

![figure 10](assets/testframe-concepten/fig-10.png)

![figure 11](assets/testframe-concepten/fig-11.png)

In de Fusion-sessie controleert een script dit over de hele deurbeweging (0-50°), net als `motion_study.py`.

### Q11 - Bodemmaten: klopt mijn lezing?

Je gaf twee maten. Ik lees ze zo:

- **Tray-bodem:** 160 × 102,5 (bovenkant 165 × 105, dus de tray loopt ook licht taps)
- **Package A-bodem:** 158,5 × 45,7 (mond 175 × 60)

Beide verhogers krijgen dan zijranden en een achterstop rond de bodem, met 0,5 mm speling per kant.

### Q14 - Overload stop

aanbeveling(a): één M3-stelschroef met moer in een geprint blok onder de servoplaat. Afstellen op het weegsignaal, halve slag terug. Vastdraaien = transportslot.

( ) (a) M3-stelschroef( ) (b) geen stop

### Q15 - Vrije ruimte

aanbeveling5 mm rond het gewogen deel, 10 mm rond de deuren tot 50°. Alleen de stelschroef mag erin. Een script controleert het in Fusion.

( ) ja( ) anders (opmerking)

### Q11 - Bodemmaten

aanbevelingTray-bodem 160 × 102,5; package A-bodem 158,5 × 45,7. Speling 0,5 per kant.

( ) klopt( ) andersom / anders (opmerking)

### Q20 - Kerf-coupon voor de slots

aanbevelingEerst een kleine coupon snijden uit dezelfde 6 mm plaat: één tab en een reeks slots (bijvoorbeeld 5,8 / 5,9 / 6,0 / 6,1 / 6,2 + kerf), met de maat erin gegraveerd. Jij kiest de slot die met lijm goed past. Die waarde wordt de parameter slot\_width. Multiplex is vaak niet precies 6,0.

( ) ja, eerst coupon( ) nee, ik meet de plaat en gok

### Q21 - Bevestigingspunt voor de spout

aanbevelingNu alleen twee M5-gaten bovenin de achterwand reserveren, boven de cel. Het spout-houder-ontwerp komt later. Zo blijft de spout mechanisch los van het gewogen deel.

( ) ja, alleen gaten reserveren( ) nu al een spout-houder ontwerpen( ) niet nodig

### Q22 - Verhogers: materiaal en positie

aanbevelingVerhogers geprint in PLA, hol met een paar wanden (sneller). Twee geprinte pennen onder elke verhoger vallen in twee gaten in de grondplaat: zo staat elke verhoger altijd op dezelfde plek onder de seam.

( ) ja( ) gelasersneden en gestapeld( ) anders (opmerking)

Ronde 4 (beantwoord): vereenvoudigd frame, Q10-Q19

**Vastgelegd in ronde 3:** Q4 = (a) plaatframe. Q9 = alles 6 mm (`sheet_t` = 6). Q13 = verpakking erin duwen, niet overengineeren.

## Ronde 4 - het vereenvoudigde frame

Geen platform, geen rails. De verpakking staat op een **verhoger** op de grondplaat. De verhoger is ook de geleider: twee zijranden en een achterstop, open aan de voorkant. Je duwt de verpakking erin tot de achterstop. Een andere gap is een andere verhoger. Het frame blijft gelijk.

Verpakking
Package A (175 × 60 × 45)
package\_gap: 70 mm
Deurhoek: 45°

Verhoger Package A: **20 mm**. Laagste deurtip Z = -30.6, dus **39 mm vrij** boven de mond.

![figure 12](assets/testframe-concepten/fig-12.png)

![figure 13](assets/testframe-concepten/fig-13.png)

- Grondplaat-bovenkant op Z = -135. Zo kan package A zonder verhoger tot gap 90. Bij gap 70: verhoger A = 20, verhoger tray = 35.
- Zijwanden blijven voor de stijfheid van de U-vorm, maar zonder sleuven. Aan de voorkant zijn ze laag.
- Overload stop (Q14): één vast geprint blok, 1,0 mm onder de servoplaat. Kabelklem (Q16) bij het vaste M5-eind. Rubberen voetjes (Q17).

### Q10 - Hoe tab-and-slot werkt

![figure 14](assets/testframe-concepten/fig-14.png)

![figure 15](assets/testframe-concepten/fig-15.png)

De tabs zetten de platen haaks en op hun plaats. Er blijft één vraag over: wat houdt ze bij elkaar? Daarvoor zijn er drie opties: lijm, een paar T-slot-schroeven, of alleen klemmen.

### Q10 - Verbindingen: wat houdt de platen bij elkaar?

aanbevelingTab-and-slot plus ongeveer 2 T-slot-schroeven (M3 + moer) per naad, geen lijm. Het frame verandert waarschijnlijk nog; dan snij je één plaat opnieuw.

( ) tab-and-slot + T-slot M3 (aanbevolen)( ) tab-and-slot gelijmd( ) tab-and-slot alleen klemmen

### Q11 - Bodem van package A

aanbevelingMeet de bodem (L × B) met een schuifmaat. Dan pakken de zijranden van de verhoger de bodem. Zonder meting maak ik hogere randen tegen de tapse wand en test ik de pasvorm op de print.

( ) ik meet de bodem (maat in opmerking)( ) niet meten, randen tegen de tapse wand

### Q12 - package\_gap: vaste verhoger per verpakking

aanbevelingGeen verstelling in het frame. Eén verhoger per verpakking voor gap 70. Een andere gap is een andere verhoger. Grondplaat laag genoeg voor gap tot 90.

( ) ja, zoals voorgesteld( ) alleen gap 70, grondplaat hoger( ) anders (opmerking)

### Q14 - Overload stop

aanbevelingEén vast geprint blok op de achterwand, 1,0 mm onder de servoplaat. Geen stelbouten, geen stop naar boven. Voor transport een stukje schuim ertussen.

( ) ja( ) geen stop( ) anders (opmerking)

### Q15 - Vrije ruimte rond het gewogen deel

aanbevelingframe\_clearance = 5 mm overal, door\_tip\_clearance = 10 mm bij deuren op 50°. Alleen de stop mag dichterbij. Een script controleert 0-50°.

( ) ja( ) anders (opmerking)

### Q16 - Elektronica

aanbevelingGeen elektronicaplaat. Alleen een kabelklem bij het vaste M5-eind voor een losse lus in de servokabel. De boards liggen naast het frame.

( ) ja, boards naast het frame( ) boards op het frame (noem ze)

### Q17 - Voeten en waterpas

aanbevelingVier rubberen voetjes, geen stelvoeten. Waterpas controleren op de bandrand van de bucket; zo nodig een vulplaatje.

( ) ja( ) stelvoeten M5( ) anders (opmerking)

### Q18 - Fusion: hoe de bucket erin komt

aanbevelingDerive uit het Phase C-ontwerp, met geometrie en de parameters loadcell\_z, loadcell\_x\_free en package\_gap. Eerst Phase C in de cloud zetten. Lukt Derive niet via de MCP: linked component, parameters met bronvermelding overnemen.

( ) ja( ) anders (opmerking)

### Q19 - Map

aanbevelingtest-frame/ met test-frame-specification.md, laser/ (DXF) en print/.

( ) ja( ) andere naam (opmerking)

Ronde 3 (beantwoord): concepten Q4, Q9-Q13

## Instellingen voor alle tekeningen

Verpakking
Package A (175 × 60 × 45)

package\_gap: 70 mm

Deurhoek: 0°

Deurtip bij 0°: Y = ±0.0, laagste punt Z = 0.0. Mond Package A op Z = -70, dus **70 mm vrij** onder de tips. Platformbovenkant op Z = -118.

multiplex 3,7
multiplex 6
3D-print
aluprofiel 2020
loadcell
bracket (schematisch)
servo (schematisch)
deuren
verpakking
nest
Gestippeld: achter het snijvlak

## Q4 - Constructieprincipe

Links staat het zijaanzicht (X naar rechts, de cel achter de bucket aan de linkerkant). Rechts staat het vooraanzicht vanaf +X. Schaal is gelijk in alle tekeningen.

### (a) Plaatframe van multiplex

aanbevolen

![figure 16](assets/testframe-concepten/fig-16.png)

![figure 17](assets/testframe-concepten/fig-17.png)

- Grondplaat, achterwand en twee zijwanden. De voorkant is open.
- De zijwanden zijn laag aan de voorkant. Je ziet de deuren en de seam vrij.
- Een geprint M5-blok zit op de achterwand, onder het vaste eind van de cel.
- De platformhoogte zit in de zijwanden (Q12).

- **Plus:** stijf door de U-vorm. Alles komt uit één plaat. Opnieuw snijden kost minuten.
- **Min:** veel verbindingen (Q10). De pasvorm hangt af van de echte plaatdikte.
- Grootste deel ongeveer 302 × 280. Het bed van de HEXA is 730 × 410, dus dit past.

### (b) Grondplaat met een geprinte toren

![figure 18](assets/testframe-concepten/fig-18.png)

![figure 19](assets/testframe-concepten/fig-19.png)

- Eén geprinte kolom achter de bucket, met het M5-blok erin.
- Het platform staat op losse verhogers op de grondplaat.

- **Plus:** weinig delen.
- **Min:** de kolom is ongeveer 250 hoog. De MK4 haalt 220 hoog, dus de kolom gaat in twee delen. Eén kolom buigt en torst meer dan een U-vorm. De bucket hangt er 280 mm boven de voet aan. Lange printtijd.

### (c) Aluprofiel 2020 met geprinte hoeken

![figure 20](assets/testframe-concepten/fig-20.png)

![figure 21](assets/testframe-concepten/fig-21.png)

- Vier staanders, een dwarsligger achter met het M5-blok, langsliggers onder.
- Het platform hangt met T-moeren aan de staanders. Traploos.

- **Plus:** heel stijf en traploos verstelbaar.
- **Min:** buiten je keuze (laser + print). Profiel en T-moeren kopen. Traploos maakt hoogtes minder reproduceerbaar.

( ) (a) plaatframe
( ) (b) geprinte toren
( ) (c) aluprofiel

## Q9 - Plaatdikte per deel (3,7 en 6 mm beschikbaar)

Nu je ook 6 mm hebt, hoeft de achterwand geen laminaat te zijn. Voorstel: elk deel krijgt een parameter die naar `sheet_t_thin` (3,7) of `sheet_t_thick` (6) wijst.

| Deel | Voorstel | Reden |
| --- | --- | --- |
| Grondplaat | 6 | Draagt alles. Stelvoeten en achterwand zitten erin. |
| Achterwand | 6 | Hoofdlastpad van de cel. M5-blok klemt hierop. |
| Hoekschotten achter | 6 | Houden de achterwand haaks op de grondplaat. |
| Zijwanden | 3,7 | Dragen alleen het platform (lage last). |
| Platform | 6 | Blijft vlak onder een volle verpakking. |
| Rails, nesten | 3,7 | Lage last, licht. |

( ) Zoals in de tabel
( ) Alles 6 mm
( ) Anders

## Q10 - Verbindingen tussen de platen

Doorsnede door één hoek: een staande plaat (B) op een liggende plaat (A). Schaal ongeveer 6:1.

### (a) Tab-and-slot, gelijmd

![figure 22](assets/testframe-concepten/fig-22.png)

- **Plus:** stijfst, niets los.
- **Min:** niet te demonteren. Een fout betekent opnieuw snijden.

### (b) T-slot met M3 en moer

aanbevolen

![figure 23](assets/testframe-concepten/fig-23.png)

- **Plus:** demonteerbaar, nastelbaar. Geen geprinte delen nodig.
- **Min:** veel kleine moeren. Een 3,7 mm plaat heeft weinig vlees rond de moer (3,7 tegen 5,5 moerbreedte). Daarom alleen in 6 mm platen, of de moer in de 6 mm plaat.

### (c) Geprint hoekblok met inserts

![figure 24](assets/testframe-concepten/fig-24.png)

- **Plus:** geprint met bekende fits (I1 D3.90). Haaksheid zit in het blok.
- **Min:** veel printwerk. PLA kruipt onder blijvende klemkracht.

Bij elke optie: de slotbreedte volgt uit `sheet_t` + `slot_fit` - `laser_kerf`. Eerst snijden we een kleine kerf-coupon met een reeks slotbreedtes per plaatdikte, zoals Phase A.

( ) (a) gelijmd
( ) (b) T-slot
( ) (c) hoekblok
( ) Mix

## Q11 - Verpakking vasthouden

Elke verpakking krijgt een eigen **nest** (blauwgroen in de tekeningen). Het nest valt met twee pennen op het platform. Het centreert de verpakking onder de seam.

De nesten hebben verschillende vloerhoogtes. Daardoor komt de mond van beide verpakkingen bij dezelfde platformstand op dezelfde `package_gap`. Tray: 30 diep, dus het tray-nest is 15 hoger dan het nest van package A.

Package A loopt taps toe. De bodem is onbekend. Opties: (i) jij meet de bodem, en het nest pakt de bodem; (ii) het nest pakt de rand net onder de mond (175 × 60).

( ) (i) ik meet de bodem
( ) (ii) nest pakt de rand

## Q12 - package\_gap verstellen

Vooraanzicht in frame (a). Beweeg de schuif **package\_gap** bovenaan. De rode maat is de vrije ruimte tussen de laagste deurtip en de mond van de verpakking.

### (a) Sleufrijen + rails

aanbevolen

![figure 25](assets/testframe-concepten/fig-25.png)

- Rijen sleuven in de zijwanden, elke 10 mm. Twee railstrips steken met tabs in één rij. Het platform ligt op de rails.
- **Plus:** reproduceerbaar ("rij 4"). Ook lade-functie (Q13).
- **Min:** stappen van 10 mm. Tussenstappen alleen met een ander nest.

### (b) Vier M5-draadstangen

![figure 26](assets/testframe-concepten/fig-26.png)

- Platform op moeren aan vier stangen.
- **Plus:** traploos.
- **Min:** vier moeren gelijk zetten is traag. Platform staat makkelijk scheef. Geen lade mogelijk.

### (c) Losse verhogers

![figure 27](assets/testframe-concepten/fig-27.png)

- Gestapelde laser- of printblokken onder het platform.
- **Plus:** geen extra zijwanden nodig.
- **Min:** per hoogte een stapel. Platform ligt los en schuift weg.

( ) (a) sleufrijen
( ) (b) draadstangen
( ) (c) verhogers

Bereik en stap
40-100 mm, stap 10

## Q13 - Verpakking wisselen

Bovenaanzicht van frame (a). De bucket is gestippeld (bovenaan, niet geraakt). Het platform is getekend in de uitgeschoven stand.

### (a) Lade naar voren (+X)

aanbevolen

![figure 28](assets/testframe-concepten/fig-28.png)

- Het platform glijdt over de rails naar voren. Een eindstop achter zet het terug op dezelfde plek.
- **Plus:** beide zijwanden blijven gesloten en stijf. De voorkant is al open.
- **Min:** je trekt onder de deurtips door. Bij een hoge stand (gap 40) is de verpakking 10 mm van de tips.

### (b) Opzij (-Y) door een zijwand

![figure 29](assets/testframe-concepten/fig-29.png)

- Eén zijwand krijgt een opening. Het platform schuift dwars.
- **Plus:** korte schuifweg.
- **Min:** de zijwand met opening is slap. De rails moeten dwars, dus geen sleufrijen (Q12a) in die wand.

( ) (a) lade naar voren
( ) (b) opzij

## Antwoorden
