# Weighing Bucket - open punten in Revision 5

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Weighing Bucket · review van Revision 5 (18 november 2026) · grilling ronde 3 staat bovenaan; ronde 1 en 2 staan ingeklapt onderaan

# Wat staat er nog open in Revision 5?

Ik heb de spec nagerekend.
Ik vond één fout die Phase A blokkeert, en zeven open beslissingen.
De nummering gaat verder na Q16.
Elke vraag heeft een aanbeveling.

**Blokkeert Phase A**
Q17 printrichting deur · Q18 asafstand tot bed in de R1-H coupon

**Blokkeert Phase C**
Q19 verpakkingsafstand · Q20 lengte holte · Q21 glijtest · Q23 torsie voordeur · Q24 load cell

**Ontbreekt in de spec**
Q22 regelconcept: wegen terwijl de stroom doorloopt

Niet in deze ronde: de meet- en bestellijst in §9 (servo, load cell, lager, shims).
Dat zijn taken voor jou met de schuifmaat, geen beslissingen.
De feasibility flag van §6 (body-lip tussen wang en oog) blijft een CAD-taak.

## Ronde 3 - samenvatting en bevestiging

### Je vraag bij Q24: moet de bak symmetrisch zijn in massa?

Nee, niet precies.
Een vaste, statische scheefheid van de hardware is een constante fout.
De kalibratie met een bekend gewicht haalt die weg.
Twee dingen tellen wel:

- **Belasting van de cel.** Een groot zwaartepunt naast de as geeft torsie, en dat verbruikt de veiligheidsmarge van de cel. Met ca. 400 g en een paar mm afwijking is dat verwaarloosbaar.
- **Wat per cyclus verandert.** Het product landt niet elke keer op dezelfde plek. Dat geeft een kleine fout die je niet wegkalibreert. Die is het kleinst als de cel weinig gevoelig is voor de plek van de last.

Voorstel voor de spec: zwaartepunt van de lege, gewogen hardware binnen ±10 mm van Y = 0 (Suggested).
Bij de weegtest leg je een bekend gewicht op verschillende plekken in de bak (een "hoektest").
Het verschil tussen de plekken is dan de fout door de plek.
De deuren zijn identiek en de servo ligt op Y = 0, dus het ontwerp is van zichzelf al bijna symmetrisch.

| Ref | Besluit voor Revision 6 | Status |
| --- | --- | --- |
| Q17 | Deur print met het buitenvlak op het bed; productvlak is het bovenvlak. Fout in §6 hersteld. | Agreed |
| Q17b | Holle scharnierbuis Ø 12 (binnen ca. Ø 6) langs de bovenrand; as 3,6 mm voorbij het productvlak; lagers in de buiseinden; holle lip aan de band en ronde uitsparing in de eindwanden, spleet 0,5 | Suggested |
| Q18 | R1-H-stukjes zijn korte buisstukjes: Ø 12, as 6,0 boven het bed, lengte 5,0 met schouder 1,0, afschuining 0,4 | Agreed (testwaarden) |
| Q19 | `package_gap` = 70; geen stort-test | Provisional |
| Q20 | `cavity_length` = 150; marge 7,5 per kant van de tray | Provisional |
| Q21 | Glijtest verplicht, criterium ≤ 60°; eerste meting 45-59° (3 g tuinkers) voldoet; `door_slope` blijft 45° | Agreed; eerste meting |
| Q22 | Aparte software-spec later; deze spec noemt impact, doorval en tarra als input | Agreed |
| Q23 | Voornaad ≤ 1,0 mm totaal met 20 g; de scharnierbuis is de torsiebuis; extra rib alleen als de meting faalt | Agreed |
| Q24 | Load cell langs X op Y = 0 achter de bak, op bandhoogte; servo onder de cel aan dezelfde bracket; zwaartepunt binnen ±10 mm van Y = 0; hoektest bij het wegen | Agreed; ±10 mm Suggested |

**Wat ik daarnaast in Revision 6 aanpas**

- Afgeleide getallen: volume (ca. 1,40 L met buis), deurmassa (ca. 94 g), deurpunten bij gap 70.
- §11 en de restart prompt voor Phase A: printrichting, buisstukjes in R1-H.
- De feasibility flag in §6 blijft, maar nu voor de buiseinden: de body-lip zit tussen wang en buiseinde.
- Het decision record krijgt Q17-Q24; de chat gaat naar `design-decisions/grilling/v5/`.

### Klopt dit beeld?

( ) Ja, schrijf Revision 6
( ) Nog niet (opmerking)

Ronde 2 (uitleg Q17-Q24)

## Ronde 2 - wat al vastligt

| Ref | Besluit | Gevolg voor de spec |
| --- | --- | --- |
| Q19 | `package_gap` = 70, Provisional; geen stort-test | Deurpunten hangen 40 mm boven de tray. Als de berg later een probleem is, pakken we het dan aan. |
| Q20 | `cavity_length` = 150 | Uitleg hieronder. Je kunt het antwoord nog wijzigen. |
| Q21 | Glijtest verplicht, criterium ≤ 60°. **Al gedaan:** 45, 55, 53, 55, 49, 59° (plukje van 3 g) | Gemiddeld 53°, maximaal 59°. Dat **voldoet**. De marge op de 64° van verpakking A is 5°. `door_slope` blijft 45°. De metingen gaan in de spec. |
| Q22 | Aparte software-spec later | De spec krijgt een verwijzing en noemt de drie effecten (impact, doorval, tarra) als input voor die spec. |

Eén kanttekening bij Q21: 6 metingen met één plukje is een kleine steekproef.
Natte of samengeklonterde greens kunnen slechter glijden.
Ik zet het daarom in de spec als "voldoet bij de eerste meting", niet als bewezen.

## Q17 - Wat verandert er precies?

Je koos (a).
Bij het uitwerken bleek (a) eenvoudiger dan ik schreef.
De bovenrand van de deur wordt een **ronde buis** langs de hele lengte, met de scharnieras in het midden.
De lagers zitten in de uiteinden van die buis.
De band krijgt een holle onderrand die om de buis heen valt.
Omdat de buis om zijn eigen as draait, blijft de spleet tussen buis en band altijd 0,5 mm.

| Onderdeel | Revision 5 nu | Nieuw |
| --- | --- | --- |
| Printrichting deur | Productvlak op het bed (kan niet) | Buitenvlak op het bed; wangen en buis wijzen omhoog |
| Productvlak | Onderkant van de print | Bovenkant van de print (gladde toplagen) |
| Bovenrand deur | Scherpe rand op de hoek van de band | Buis Ø 12, hol (ca. Ø 6), as in het midden |
| Scharnieras | Op de hoek, Y = ±80, Z = 80 | 3,6 mm naar de holte toe: Y = ±77,5, Z = 82,5 |
| Oog voor het lager | Apart blok aan het einde van de deur | Het einde van de buis (wand 2,0 rond het lager) |
| Onderrand band | Recht | Holle lip rond de buis, spleet 0,5 |
| Eindwand band | Recht | Ronde uitsparing rond de buis, spleet 0,5 |
| Blijft gelijk | Helling 45°, wangen, lager in de deur, stilstaande M3-schroef, de lagerstapel | |

### Detail van de hoek (aanzicht langs X)

![figure 1](assets/open-punten-rev5/fig-01.png)

Blauw vlak: deur dicht. Gestreept: deur 45° open.
De buis draait op zijn plek; alleen de plaat zwaait naar buiten.
Groene pijl: het product glijdt van de band over de buis naar de plaat.

### De deur op het printbed

![figure 2](assets/open-punten-rev5/fig-02.png)

De buis ligt op het bed en raakt het buitenvlak.
De as ligt 6,0 boven het bed, zoals in Q18.
Geen support nodig.

**Bonus voor Q23:** een holle buis is een gesloten profiel.
Die is veel stijver in torsie dan de vlakke plaat.
De torsiebuis uit Q23 is dus dezelfde buis.

**Nadelen:** de buis steekt ca. 9 mm de holte in, langs de bovenrand van elke deur.
Het product glijdt over een bolle rand; dat is gunstig, maar het kost wat volume (ca. 2 %).
De deur wordt ca. 14 g zwaarder.

### Q17b - Uitwerking van (a)

( ) **Holle scharnierbuis** Ø 12 langs de bovenrand, lagers in de buiseinden, holle lip aan de band, spleet 0,5. Status Suggested; de CAD-sessie mag de maten tunen.
( ) Alleen het principe vastleggen (een naad die rond de as draait); de vorm is vrij in CAD

Aanbeveling: **holle scharnierbuis**.
Het lost Q17 en Q23 met één vorm op, en de CAD-agent hoeft niets uit te vinden.

## Q18 - Wat is R1-H?

R1-H is een naam uit §11 van de spec.
Het is een rij testgaten voor het lager, op één geprint proefstuk (de "coupon").
**R1** = eerste ronde van de coupon. **H** = horizontaal: de as van het gat ligt evenwijdig aan het bed, net als in de deur.
**R1-V** is dezelfde rij met verticale gaten; die is voor de losse lagerdrager (fallback) en als referentie.
Je drukt in elk gat een lager en kiest het gat dat het beste past.

Met de buis uit Q17b wordt elk testgat een kort stukje van die buis.
Dan test de coupon precies de vorm die later in de deur zit.
Q18 vraagt alleen: welke maten krijgt dat stukje?

![figure 3](assets/open-punten-rev5/fig-03.png)

Vooraanzicht van de rij R1-H, flat-top variant (je kijkt in de gaten).
Elk stukje heeft zijn label naast het gat, niet in het gat.
De crush-rib variant ziet er hetzelfde uit, met 6 ribbels in het gat.

| Maat | Voorstel | Reden |
| --- | --- | --- |
| Ashoogte boven het bed | 6,0 mm | Lagerstraal 4,0 + 2,0 materiaal eronder |
| Buitendiameter van het stukje | 12,0 mm | Gelijk aan de buis; 2,0 wand rond het lager |
| Lengte van het stukje | 5,0 mm | Lager 4,0 + schouder 1,0 aan één kant |
| Afschuining aan de ingang | 0,4 × 45° | Het lager gaat recht in |

( ) Voorstel overnemen
( ) Andere waarden (opmerking)

Aanbeveling: **voorstel overnemen**.

## Q20 - Wat verandert er met 150?

Alleen de lengte van de bak in X wordt 10 mm korter.
De breedte, de helling, de deurhoeken en de spleetbreedtes blijven gelijk.
Het product valt langs de wangen recht naar beneden.
De wangen bepalen dus waar het product in X landt.
Bij 160 landt het 2,5 mm van de rand van de tray; bij 150 is dat 7,5 mm.

### 160 (Revision 5)

![figure 4](assets/open-punten-rev5/fig-04.png)

### 150 (jouw keuze)

![figure 5](assets/open-punten-rev5/fig-05.png)

Bovenaanzicht. Gestreept: rand van de tray (165 × 105). Oranje: waar het product valt bij spleet 105.
Prijs: 6 % minder volume (los tot de rand 30 g in plaats van 32 g); 20 g vult dan 67 %.
Je antwoord 150 staat. Wil je het wijzigen, plaats dan een opmerking.

## Q23 - Torsie, eenvoudiger uitgelegd

De servo houdt elke deur alleen vast aan de **achterkant**.
De voorkant hangt alleen in het lager; dat lager houdt de deur niet tegen het draaien.
Het gewicht van de deur en de greens trekt de deur open, over de hele lengte.
Aan de achterkant houdt de servo dat tegen.
Aan de voorkant moet de deur zelf weerstand bieden, door niet te verdraaien.
Een plaat van 2,4 mm verdraait makkelijk, zoals een liniaal die je aan één kant vasthoudt en aan de andere kant draait.
Gevolg: de naad onderin is achter 0,5 mm, maar voor wijder.

![figure 6](assets/open-punten-rev5/fig-06.png)

Onderaanzicht van de V-naad (je kijkt omhoog). Spleet sterk vergroot getekend.
Schatting met massief PLA; werkelijke waarden hangen af van infill en kruip.

( ) **Eis: voornaad ≤ 1,0 mm** met 20 g product. De scharnierbuis uit Q17b is de torsiebuis. Een extra rib komt er alleen als de meting faalt.
( ) Beide uiteinden aandrijven (meer onderdelen)
( ) Andere grens (opmerking)

Aanbeveling: **≤ 1,0 mm, met de scharnierbuis**.

## Q24 - De load cell, in beeld

**Correctie op ronde 1:** optie (b) had ik "geen torsie" gegeven.
Dat is fout.
Als de cel langs Y ligt, ligt de bak ca. 100 mm naast de lengteas van de cel.
Dat geeft juist torsie.

Een load cell is een balk met twee gaten in het midden.
Het ene einde zit vast aan het frame (grijs), het andere einde draagt de bak (bracket).
De cel meet goed als de last **in het verlengde** van de balk hangt, ook als dat ver weg is.
De cel meet slecht, en kan beschadigen, als de last **naast** de balk hangt: dan verdraait hij (torsie).

### (a) Langs X, achter de bak

![figure 7](assets/open-punten-rev5/fig-07.png)

Zwaartepunt in het verlengde. **Geen torsie.**

### (b) Langs Y, achter de bak

![figure 8](assets/open-punten-rev5/fig-08.png)

Zwaartepunt ca. 100 mm naast de balk. **Torsie.**

### (c) Langs X, naast de bak

![figure 9](assets/open-punten-rev5/fig-09.png)

Zwaartepunt ca. 100 mm naast de balk. **Torsie.**

### (a) van opzij gezien

![figure 10](assets/open-punten-rev5/fig-10.png)

De cel ligt op bandhoogte achter de bak.
De servo hangt onder de cel aan dezelfde bracket; zo blijft alles aan de gewogen kant.
Niets van het frame raakt de bak, de servo of de kabel.

( ) **(a)** Langs X, op Y = 0, achter de bak, servo onder de cel
( ) (b) Langs Y, achter de bak
( ) (c) Langs X, naast de bak

Aanbeveling: **(a)**.

Ronde 1 (de vragen en tekeningen van de eerste ronde)

## foutQ17 - De deur kan niet met het productvlak op het bed

§6 zegt: print de deur plat, productvlak omlaag; de wangen printen dan als verticale wanden.
Dat klopt niet.
De wangen staan aan de **productzijde** van de plaat: ze sluiten de driehoek boven de deur af.
Met het productvlak op het bed steken de wangen dus het bed in.
Die regel kwam uit Q2, toen de deur nog geen wangen had (Revision 4).
Q13 voegde de wangen toe, en de printregel is niet meegegaan.

### Spec nu: productvlak op het bed

![figure 11](assets/open-punten-rev5/fig-11.png)

Aanzicht langs X (de as van het scharnier wijst naar je toe).

### Voorstel: buitenvlak op het bed

![figure 12](assets/open-punten-rev5/fig-12.png)

De wangen printen nu wel als verticale wanden zonder support.
Het productvlak wordt het bovenvlak van de print.

### Gevolg: de as kan niet op de lijn van het productvlak liggen

§6 wil de as precies waar het productvlak de band raakt (Y = ±80, Z = 80).
Bij een geïntegreerd oog moet de as minstens lagerstraal plus vloer boven het bed liggen: 4,0 + 2,0 = 6,0 mm.
Het productvlak ligt op 2,4 mm.
De as ligt dus 3,6 mm voorbij het productvlak, aan de kant van de holte.
Bij 45° opening gaat de bovenrand van de deur dan 2,5 mm omhoog en 1,0 mm naar buiten.
Zonder aanpassing botst hij met de onderrand van de band, of je hebt een spleet van minstens 3 mm nodig waar stelen in kunnen.

![figure 13](assets/open-punten-rev5/fig-13.png)

- Zwart: band (zijwand, 2,4 dik).
- Blauw vlak: deur dicht. Blauw gestreept: deur 45° open.
- Rood: baan van de bovenrand van de deur.
- Stip: as, 3,6 mm van het productvlak.

### Q17 - Hoe lossen we dit op?

( ) **(a)** Buitenvlak op het bed, oog blijft geïntegreerd (Q2 blijft geldig).
De bovenrand van de deur en de onderrand van de band worden concentrische vlakken rond de as, met een constante spleet van 0,5 mm.
Dan is er geen knijplijn, net als bij de wangen.
( ) **(b)** Losse lagerdrager (de fallback uit Q2), verticaal geprint en vastgeschroefd op de deur.
De as kan dan op de ideale lijn liggen.
Nadeel: twee extra onderdelen per deur, inserts in een dunne deur, en een extra naad.
( ) **(c)** Losse wangen, deur weer met het productvlak op het bed.
Lost de as niet op: die ligt dan 6 mm aan de buitenkant, en de bovenrand knijpt bij het *sluiten*.
Ik raad dit af.

Aanbeveling: **(a)**.
Het houdt het aantal onderdelen laag en de knijplijn verdwijnt.
De CAD-sessie werkt het profiel uit; de coupon test alleen de lagerstapel.

## Q18 - Maten van het oog in coupon R1-H

§11 zegt: R1-H heeft "dezelfde wanddikte en dezelfde afstand tot het bed" als het echte oog.
Die waarden staan nergens in de spec.
De Phase A-sessie moet ze kennen, anders kiest de CAD-agent zelf.
Deze vraag is onafhankelijk van Q17: in (a) en (b) gelden dezelfde getallen.

| Parameter | Voorstel | Reden |
| --- | --- | --- |
| `knuckle_axis_height` | 6,0 mm | Lagerstraal 4,0 + vloer 2,0. De vloer heeft dan meer dan 3 perimeters (3 × 0,45). |
| `knuckle_wall` | 2,0 mm rondom, bovenkant gemeten vanaf de flat-top | Gelijk aan de vloer; genoeg voor crush ribs. |
| `knuckle_length` | 4,0 lager + 1,0 schouder = 5,0 mm | Schouder aan één kant voor axiale borging (§11). |
| Afschuining aan de ingang | 0,4 × 45° | Lager gaat recht in; geen elephant's foot in de zitting. |

( ) Voorstel overnemen
( ) Twee ashoogtes in de coupon (5,6 en 6,4), om de vloer ook te testen
( ) Andere waarden (opmerking)

Aanbeveling: **voorstel overnemen**.
Een tweede ashoogte verdubbelt de H-bank, en de vloer is geen kritieke maat.

## Q19 - De berg in de verpakking raakt de deurpunten

Losse greens zijn groter dan de verpakking.
20 g tuinkers is los ca. 950 mL; de tray is 520 mL.
Wat niet in de tray past, vormt een berg boven de rand.
Bij `package_gap` = 50 hangen de open deurpunten 20 mm boven de tray.
De gemiddelde berg is ca. 25 mm.
Bij het sluiten gaan de punten door de berg naar binnen en omhoog.
Ze trekken stelen dan mee naar de V-naad.

Lading:
Tray, 20 g
package\_gap:
50 (spec nu)
tray, 20 g, gap 50: marge -5 mm (gemiddelde berg), top -17 mm

![figure 14](assets/open-punten-rev5/fig-14.png)

Aannames: losse dichtheid 13 g per 620 mL (jouw meting); werkelijk volume van verpakking A ca. 400 mL (taper, geschat); de berg is een parabool, top = 1,5 × gemiddelde.
Een val geeft wat verdichting, dus dit is een bovengrens.

( ) **70 provisional**, plus een stort-test vóór Phase C: stort 13, 15 en 20 g los in de echte verpakking en meet de berghoogte.
( ) 50 houden en eerst de stort-test doen
( ) Anders (opmerking)

Aanbeveling: **70 provisional + stort-test**.
De test kost je tien minuten met een liniaal.
Nadeel van 70: 20 mm meer valhoogte, dus iets meer spreiding en een hogere machine.

## Q20 - De tray heeft maar 2,5 mm marge per kant

De holte is 160 lang, de tray 165.
Product dat langs de wangen valt, landt op X = ±80; de rand van de tray zit op ±82,5.
Bij handmatig neerzetten is 2,5 mm weinig.
In Y is er geen probleem: het product verlaat de deurpunten naar binnen.

| cavity\_length | Marge per kant | Volume | Los tot de rand | 20 g vult |
| --- | --- | --- | --- | --- |
| 160 (spec nu) | 2,5 | 1,52 L | 32 g | 63 % |
| 155 | 5,0 | 1,47 L | 31 g | 65 % |
| **150** | **7,5** | 1,42 L | 30 g | 67 % |

( ) 150
( ) 155
( ) 160 houden; de tray komt in een vaste mal

Aanbeveling: **150**.
Je verliest 6 % volume, maar je wint drie keer zoveel marge.
Het blijft een parameter.

## Q21 - De glijtest meet de verkeerde hoek

§8 noemt de glijtest optioneel, en koppelt hem aan `door_slope` = 45°.
Maar het product glijdt pas als de deur open is.
Dan staat de deur op 45° + de openingshoek.

| Situatie | Openingshoek | Hoek van het deurvlak |
| --- | --- | --- |
| Dicht (product ligt stil) | 0° | 45° |
| **Verpakking A, spleet 60** | 19° | **64°** |
| Tray, spleet 105 | 31° | 76° |
| Volledig open | 45° | 90° |

De kritieke hoek is dus 64° bij verpakking A, niet 45°.
`door_slope` heeft weinig invloed: 35° geeft 59°, 55° geeft 69° bij spleet 60.
Als greens bij 64° niet glijden, heeft verpakking A een probleem, wat de helling ook is.

( ) **Verplicht vóór Phase C.** Criterium: greens glijden schoon bij ≤ 60° op een geprint PLA-bovenvlak (4° marge op 64°).
( ) Optioneel houden, maar het criterium wordt 64°

Aanbeveling: **verplicht**.
Het is een plaatje PLA en een gradenboog.
Test op het bovenvlak, want dat wordt het productvlak als je (a) kiest bij Q17.

## Q22 - Wegen terwijl de stroom doorloopt

De spec zegt "test na settling".
Maar de toevoer stopt nooit, dus de weegcel komt in bedrijf nooit tot rust.
Drie effecten zijn niet beschreven:

- **Impact:** vallend product geeft een extra kracht. Bij een constante stroom is dat een constante fout; die kun je kalibreren.
- **Doorval:** zolang de deuren open zijn, valt product ongewogen door. Overschot ≈ stroom (g/s) × tijd open en dicht.
- **Tarra:** je kunt na elke cyclus niet op nul zetten, want er ligt al nieuw product in de bak.

Voorstel voor een eenvoudige regel:
`open wanneer gewicht ≥ doel − stroom × t_cyclus`.
De software meet de stroom uit de helling van het signaal.
De tarra is één keer bij de start, met een lege bak.
Daaruit volgt een mechanische eis die nu ontbreekt: een vaste, korte `t_cyclus` (openen, wachten, sluiten).

( ) **Korte sectie "Control concept" in deze spec:** toestandsmachine, triggerregel, tarra, en wat de mechaniek moet leveren. Elektronica (versterker, controller) blijft buiten scope.
( ) Zelfde sectie, inclusief elektronica
( ) Aparte software-spec later; hier alleen een verwijzing
Weet je ongeveer hoe snel de toevoer is (g/s)? Dan reken ik het overschot uit.
bijv. 0,5 g/s, of: onbekend

Aanbeveling: **korte sectie, zonder elektronica**.
De sluitsnelheid en de cyclustijd zijn eisen aan de linkage; die horen bij Phase C.

## Q23 - De voorkant van de deur zakt door torsie

De servo houdt elke deur alleen aan de achterkant vast.
Het gewicht van de deur wil hem openen, verdeeld over de hele lengte.
Een vlakke plaat van 2,4 mm is slap in torsie.
Grove schatting (massief PLA, G ≈ 1,2 GPa, deur 80 g): de voorkant van elke deur zakt ca. 0,45 mm.
De voornaad wordt dan ca. 0,5 + 0,9 = **1,4 mm**, en meer met infill en kruip.
De wangen helpen hier weinig: ze zitten alleen aan de uiteinden.
§8 zegt "door\_centre\_gap plus een tolerantie", maar noemt geen getal.

( ) **Eis: voornaad ≤ 1,0 mm totaal** met 20 g product.
Oplossing: een gesloten holle rib (torsiebuis) op het buitenvlak, langs de scharnierzijde.
Een gesloten profiel is tientallen keren stijver dan een open rib.
( ) Beide uiteinden aandrijven. Meer onderdelen, en de linkage moet om de bak heen.
( ) Andere grens (opmerking)

Aanbeveling: **≤ 1,0 mm met een torsiebuis**.
De buis zit buiten de holte en print zonder support op het bed.

## Q24 - Richting van de load cell

De spec zegt "één bracket aan de achterkant", maar niet hoe de cel ligt.
Het gewogen deel is ca. 400 g (body, twee deuren van 80 g, servo 56 g, linkage, bracket).
Het zwaartepunt ligt ca. 130 mm voor het vrije einde van de cel.
Dat geeft hetzelfde moment als 1 kg op 55 mm.
Een bar cell verdraagt buiging in zijn eigen vlak goed, maar torsie slecht.

| Optie | Torsie op de cel | Opmerking |
| --- | --- | --- |
| **(a) Langs X, op Y = 0, achter de bak** | Geen (zwaartepunt op de as) | Servo en crank boven of onder de cel; korte bracket |
| (b) Langs Y, achter de bak | **Ja, ca. 100 mm arm** (gecorrigeerd in ronde 2) | Zwaartepunt ligt naast de lengteas van de cel; langere bracket |
| (c) Langs X, naast de bak | Ja, ca. 90 mm arm | Zwaartepunt dichter bij het midden van de cel, maar torsie |

( ) **(a)** Langs X, op Y = 0, achter de bak
( ) (b) Langs Y, achter de bak
( ) (c) Langs X, naast de bak

Aanbeveling: **(a)**.
Houd het zwaartepunt op Y = 0 en controleer het moment tegen de overload-waarde van de cel.
Een mechanische overload-stop is een goedkope verzekering bij het monteren.

**Volgende ronde (hangt af van deze antwoorden)**

- Na Q17: het profiel van de concentrische naad, en of de body-lip uit de feasibility flag dan nog past.
- Na Q22: `t_cyclus` en de sluitsnelheid als eis, en of de software de deuren mag laten trillen tegen bruggen bij spleet 60.
- Na alles: de restart prompt voor Phase A aanpassen (printrichting en oogmaten).
