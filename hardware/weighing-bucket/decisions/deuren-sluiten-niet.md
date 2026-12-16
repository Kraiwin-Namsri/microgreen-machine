# Waarom de deuren niet goed sluiten

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Phase C print, 20 november 2026. Geometrie uit `linkage_study.py` en de geëxporteerde STL's.

**Kort antwoord.**
Je intuïtie over de linklengte klopt, maar het ontwerp heeft al twee verschillende links: **link A 73,15** en **link B 72,50**.
Dat is nodig, omdat één draaiende crank **puntsymmetrisch** is en de twee deuren **spiegelsymmetrisch** zijn.
Ik heb de STL's nagemeten: de gatafstanden zijn 73,154 en 72,507. De bestanden zijn dus goed.
Het echte probleem is de **gevoeligheid**: 1 mm linkfout geeft ongeveer 5,4° deurhoek, en dat is ongeveer 10 mm spleet bij de naad.
Een kleine montagefout of wat speling is dus direct zichtbaar.

## 1. Waarom twee verschillende linklengtes?

De servo staat wel in het midden (Y = 0). Maar de crank heeft twee pinnen die **samen draaien**.

- Spiegelsymmetrie zou vragen: als pin A omhoog gaat, gaat pin B ook omhoog.
- Een draaiende crank doet het omgekeerde: als pin A omhoog gaat, gaat pin B omlaag.
- De horizontale beweging is wel gespiegeld. De verticale beweging is tegengesteld.

In de dichte stand staan de pinnen daarom op verschillende hoogtes: pin A op Z 59,7 en pin B op Z 71,9. Dat is **12 mm verschil**.
Elke link overbrugt dus een andere afstand naar zijn deurarm. Daarom moeten de lengtes verschillen.
De optimalisatie heeft ook de pinstralen (8,0 en 8,5) en de pinhoek (178,3° in plaats van 180°) aangepast, zodat de deuren over 0-50° binnen 0,16° gelijk lopen.

In de tekening rechts toont de stippelcirkel de **spiegeling van pin A**. Pin B staat daar niet. Dat is het hele verhaal.

![figure 1](assets/deuren-sluiten-niet/fig-01.png)

Pinposities in de dichte stand (uit `linkage_study.py`): pin A (-5,47 ; 59,66), pin B (5,62 ; 71,88), crank-as (0 ; 65,5). De links kruisen: pin A drijft deur A aan de andere kant.

**"Deur A en B zijn toch hetzelfde, en de links ook?"**
De deuren zijn identiek: hetzelfde STL, twee keer geprint. Dat klopt.
De links zijn **niet** identiek, maar het verschil is maar **0,65 mm** over 73 mm (0,9 %). Naast elkaar zie je dat niet met het oog.
Meet met een schuifmaat over de buitenkant van beide ogen: link A **84,15**, link B **83,50**. Of meet binnen de gaten (binnenbekken): A **67,85**, B **67,20**.
Die 0,65 mm lijkt klein, maar door de gevoeligheid (5,4° per mm) geeft hij 3,4° per deur. Verwisseld zijn het er samen 6,8°: ongeveer 13 mm spleet.
Correctie: eerder schreef ik dat link A geknikt is. Dat is fout. Beide links zijn recht; link A lag alleen schuin in de STL.

## 2. Speel zelf met de linkage

Dit is de echte kinematica uit `linkage_study.py`, omgezet naar JavaScript. Kies een scenario of verschuif de linklengtes.

![figure 2](assets/deuren-sluiten-niet/fig-02.png)

deur A + link Adeur B + link Bdichte stand (0°)

Gezien vanaf de servo-kant, Z omhoog, zoals in CAD. Deur A links. De linkage ligt in een vlak vóór de deuren (ander X-vlak). Een negatieve hoek betekent: de deur wil voorbij dicht. In het echt botst hij dan op de andere deur en wringt de servo.

Crank vanaf dicht0.0°

Link A73.15

Link B72.50

Deur A**0,00°**

Deur B**-0,01°**

Verschil**-0,01°**

Spleet bij de naad ongeveer **0,0 mm**.

Spleet bij de naad: ongeveer 1,9 mm per graad hoekverschil (scharnier tot naadpunt ongeveer 108 mm).

## 3. Het echte probleem: de linkage is erg gevoelig

De deurarm is kort (16 mm) en de overbrengingshoek in de dichte stand is 140°. Daarom geeft een kleine lengtefout een grote hoekfout.

| Fout in link A | Deur A in dichte stand | Spleet bij naad |
| --- | --- | --- |
| 0,05 mm | 0,27° | 0,5 mm |
| 0,1 mm | 0,55° | 1,0 mm |
| 0,5 mm | 2,7° | 5 mm |
| 1,0 mm | 5,2° | 10 mm |

Gevolg: met **vaste, geprinte links** haal je nooit een strakke naad. Voor 0,5 mm spleet moet elke link op 0,05 mm kloppen, inclusief speling. Dat haalt FDM niet.

### Mogelijke oorzaken in jouw print

| Oorzaak | Effect dicht | Controle |
| --- | --- | --- |
| Links verwisseld (A op deur B) | 6,8° verschil | Beide links zijn recht en lijken gelijk. Kijk naar de gravure (LINK A / LINK B) of meet: buitenkant tot buitenkant **84,15** (A) en **83,50** (B). Link A hoort op deur A (links vanaf de servo) en op de pin naast de "C". |
| Crankpinnen verwisseld (r 8,0 en 8,5) | 3,8° verschil | Link A moet op de pin naast de gegraveerde "C". |
| Speling in de bussen | tot ±1,6° per deur | Gat 5,3 op bus 5,0: 0,3 mm per gewricht. Beweeg de deuren met de hand bij een stilstaande servo. |
| Krimp of maatfout van de print | 0,2 mm = 1° | Meet de gatafstand van beide links met een schuifmaat. |
| Servo stuurt niet naar crank 0 | beide deuren open, bijna gelijk | Dit geeft een gelijke spleet, geen scheve. Waarschijnlijk niet de oorzaak. |

## 4. Opties om het op te lossen

### A. Eerst controleren: montage gratis, eerst doen

- Controleer welke link waar zit en welke crankpin.
- Verwisselde links geven een fout van dezelfde grootte als op de foto.
- Lost het niet op als de oorzaak speling of tolerantie is.

### B. Verstelbare links aanbevolen

- **B1 - Spanschroef met kogelkopjes** (RC ball links, M3 draadstang). Traploos, 0,5 mm per slag, bijna geen speling. Robuust en standaard.
- **B2 - Excentrische bus** in één linkoog. Draaien geeft ±0,5 mm. Klein en printbaar, maar klemt alleen door de M3.
- Lost de tolerantie op, niet de speling (B2) of beide (B1).

### C. Aanslagen + veerkrachtige link

- Elke deur sluit tegen een eigen harde aanslag.
- De servo stuurt iets voorbij dicht; een veer of sleuf in de link neemt het verschil op.
- Dichte stand is dan onafhankelijk van linklengte. Past bij de spec-eis "stops define position".
- Nadeel: tussenstanden (18,4° en 30,4°) blijven gevoelig.

### D. Minder gevoelige geometrie

- Langere deurarm (bijvoorbeeld 25-30 mm) en overbrengingshoek dichter bij 90° in de dichte stand.
- Halveert ongeveer de gevoeligheid.
- Nieuwe deuren, nieuwe `linkage_study.py` run, ruimte rond de beugel opnieuw checken.

### E. Echt spiegelsymmetrisch mechanisme

- Twee tegengesteld draaiende tandwielen bij de servo, elk met een eigen crank. Dan zijn gelijke links wel correct.
- Of tandsegmenten die de deuren direct koppelen (zoals bij een grijper).
- Let op: dit lost alleen de ongelijke lengte op, **niet** de gevoeligheid. Je hebt nog steeds A, B of C nodig.

### F. Twee servo's

- Elke deur een eigen servo; afstellen in software.
- Lost alles op in software, maar kost extra massa op de weegcel, extra elektronica en synchronisatie.

## 5. Vragen ronde 1

Ik heb deze feiten nodig voordat we een richting kiezen. De keuze tussen de opties komt in ronde 2.

### Q1 - Zitten de links en pinnen op de juiste plek?

Kijk vanaf de servo-kant. Link A heeft de gravure "LINK A" en is 0,65 mm langer (buitenmaat 84,15 tegen 83,50). Die hoort op de linker deur en op de crankpin naast de gegraveerde "C".

Aanbeveling: controleer dit eerst. Verwisselde links geven ongeveer 13 mm spleet, en dat lijkt op de foto.

( ) Alles correct
( ) Links verwisseld
( ) Crankpinnen verwisseld
( ) Weet ik niet zeker

### Q2 - Hoe ziet de fout eruit?

Stuur de servo naar dicht. Raakt één deur eerst de andere, of staan beide deuren open? Hoe groot is de spleet bij de naad (mm)?

Aanbeveling: meet de spleet bovenaan en onderaan de naad. Een scheve fout (één deur raakt, de ander niet) wijst op lengte. Een gelijke spleet wijst op de servohoek.

( ) Eén deur raakt eerst, andere blijft open
( ) Beide deuren staan evenveel open
( ) Deuren overlappen of wringen

### Q3 - Hoeveel speling is er?

Houd de servo onder spanning in de dichte stand. Duw elke deur zacht open en dicht. Hoeveel mm beweegt de naad?

Aanbeveling: meer dan 1-2 mm beweging betekent dat speling een groot deel van de fout is. Dan is optie B1 (kogelkopjes) beter dan B2.

( ) Bijna niets (minder dan 1 mm)
( ) Merkbaar (1-3 mm)
( ) Veel (meer dan 3 mm)

### Q4 - Hoe strak moet de naad sluiten?

Dit bepaalt of afstellen genoeg is, of dat je aanslagen nodig hebt. Welk product gaat erin (korrels, poeder, vloeistof)?

Aanbeveling: maximaal 0,5 mm spleet en geen wringen. Dat vraagt 0,05 mm linknauwkeurigheid, dus afstelbaarheid (B) is nodig, en bij fijn product ook een aanslag (C).

( ) Strak: max 0,5 mm
( ) Redelijk: max 2 mm
( ) Alleen een test, maakt nu weinig uit

## 6. Ronde 1: wat we nu weten

| Vraag | Antwoord | Gevolg |
| --- | --- | --- |
| Q1 montage | Correct: LINK A links, op de pin bij "C" | Verwisselde links zijn uitgesloten. |
| Q2 foutvorm | Eén deur raakt eerst, de andere blijft open. Wit sluit eerst, groen sluit niet. | Scheve fout: de groene deur staat verder open. |
| Q3 speling | Meer dan 3 mm bij de naad, zonder de servo te bewegen. Voor de massa van microgreens waarschijnlijk geen probleem. | Speling verklaart ongeveer 1,6° (3 mm). Dat is maar een deel van het gat. |
| Q4 eis | Alleen een test | Een snelle oplossing is genoeg voor deze print. Het eindontwerp is een aparte vraag (Q6). |
| Gat | Ongeveer 15 mm | 15 mm is ongeveer 8° deurhoek. Na aftrek van de speling blijft een vaste fout van ongeveer 6-8° over. Dat is ongeveer 1,3 mm linklengte, bijvoorbeeld door krimp of maatfout. Speling is dus niet de hele oorzaak. |

De speling maakt het gat groter, maar de grootste fout is vast. De groene deur heeft een verstelling nodig van ongeveer 8°. Sectie 8 toont manieren om dat te doen.

## 7. Vragen ronde 2

### Q5 - Waar zit de speling, en gaat de open deur met de hand dicht?

Zet de servo dicht en onder spanning. Wiebel één deur en kijk bij elk gewricht wat beweegt. Duw daarna de open deur met de hand naar de naad. Gaat hij dicht zonder kracht?

Aanbeveling: als de open deur zonder kracht dicht gaat, is speling de hele oorzaak en is de linklengte goed. Als je moet duwen tegen de servo in, is er ook een lengtefout.

[ ] Link op de bussen (gat 5,3 op bus 5,0)
[ ] Crank op de horn, of horn op de servo-as
[ ] Servo-tandwielen (as draait terwijl de horn vastzit aan de crank)
[ ] Deurscharnier of lagers
[ ] De open deur gaat met de hand dicht, zonder kracht
[ ] De open deur gaat alleen dicht met kracht tegen de servo in

### Q6 - Wat moet deze testprint bewijzen?

Dit bepaalt of de linkage van het eindontwerp nu al anders moet.

Aanbeveling: als de test ook de linkage voor het eindontwerp moet bewijzen, dan is de gevoeligheid (5,4° per mm) een ontwerpfout die je nu moet oplossen (optie D, plus B of C). Een snelle fix voor deze print alleen verbergt dat.

( ) Ook de linkage voor het eindontwerp
( ) Alleen andere dingen (weging, scharnier, vorm); de linkage hoeft alleen te werken

## 8. Brainstorm: mechanismen om een deur te verstellen

**Wat moet de verstelling kunnen?** Een gat van 15 mm bij de naad is ongeveer **8°** deurhoek. Speling verklaart maar ongeveer 1,6° (3 mm). Er is dus ook een vaste fout van ongeveer 6-8°. In de linkage is dat ongeveer **1,3 mm** linklengte. Een goede verstelling heeft daarom minimaal **±2 mm** bereik (±10°) en een stap van 0,1 mm of fijner (0,5°, 1 mm bij de naad). Verstel maar één deur. De andere deur is de referentie.

Gevoeligheid per plek, uit de kinematica van `linkage_study.py` (positief = deur verder open):

| Wat je verstelt | Effect op de deur | Nodig voor 8° |
| --- | --- | --- |
| Linklengte | +5,2° per mm (A), +4,5° per mm (B) | ongeveer 1,3 mm korter |
| Hoek van één crankpin | +0,5° per graad | ongeveer 16° |
| Straal van één crankpin | -3,2° per mm | ongeveer 2,5 mm |
| Hoek van de deurarm (gat in de arm over een boog) | 1° per graad (2,2 mm boog voor 8°) | 8° |
| Servo-hoek (beide deuren samen) | +0,5° per graad, voor beide deuren gelijk | lost het verschil niet op |

De servo-trim of een andere hornstand helpt niet. Die verdraait beide deuren evenveel. Je hebt een verstelling nodig die maar op één deur werkt.

### Groep 1 - Verstelling in de link

### 1a. Spanschroef met kogelkopjes

![figure 3](assets/deuren-sluiten-niet/fig-03.png)

- M3-draadstang met twee RC-kogelkopjes (of één kogelkopje en een geprint oog met borgmoer).
- Traploos. Een halve slag is 0,25 mm, dus ongeveer 1,3°.
- Kogelkopjes hebben bijna geen speling. Dit pakt ook een deel van de speling aan.
- Nadeel: koopdelen, en een kogelkop bouwt hoger dan de 4 mm platte link. Ruimte naast de beugel controleren.

### 1b. Schuiflink met klemschroef

![figure 4](assets/deuren-sluiten-niet/fig-04.png)

- Twee geprinte helften. De ene heeft een sleuf, de andere een M3-gat. Een M3-bout met moer klemt ze samen.
- Traploos, ±3 mm bereik, geen koopdelen behalve een bout.
- Voeg een schaalverdeling (streepjes per 0,5 mm) toe aan de sleuf. Dan zie je hoeveel je verstelt.
- Nadeel: kan slippen onder belasting. Een getande klemvlak (zaagtand 0,5 mm) houdt hem vast.

### 1c. Stelschroef in de link

![figure 5](assets/deuren-sluiten-niet/fig-05.png)

- Een link in twee delen die over elkaar schuiven. Een M3-stelschroef in de lengterichting duwt het ene deel weg. Een tweede bout klemt daarna.
- Fijn en herhaalbaar: 0,5 mm per slag.
- Nadeel: meer onderdelen, lastiger te printen in 4 x 8 mm.

### 1d. Excentrische bus in een linkoog

![figure 6](assets/deuren-sluiten-niet/fig-06.png)

- De bus heeft een gat dat uit het midden staat. Draaien verplaatst het draaipunt.
- Met 2 mm excentriciteit heb je ±2 mm. Een zeskant of tandkrans op de bus geeft vaste standen.
- Klein en volledig printbaar.
- Nadeel: niet lineair. Rond het midden is de stap grof. Het oog moet groter dan nu.

### 1e. Set vaste links in stappen snelst voor deze test

![figure 7](assets/deuren-sluiten-niet/fig-07.png)

- Print één link in vijf tot negen lengtes: nominaal, -0,5, -1,0, -1,5, -2,0 mm (en eventueel plus). Graveer de waarde erop.
- Printtijd een paar minuten per link. Geen nieuw mechanisme.
- Meteen een meting: de link die past, vertelt hoe groot de fout echt is. Dat is ook data voor het eindontwerp.
- Nadeel: geen fijne afstelling na montage, en het lost de speling niet op.

### 1f. Vernier-gaten

![figure 8](assets/deuren-sluiten-niet/fig-08.png)

- Een rij gaten in de link en een rij in een plaatje, met een klein verschil in steek (bijvoorbeeld 3,0 en 2,75 mm).
- Elke combinatie van gaten geeft een andere lengte, in stappen van 0,25 mm.
- Nadeel: veel gaten in een smalle link maakt hem zwak. Meer iets voor een bredere link.

### Groep 2 - Verstelling op de crank

### 2a. Booggleuf voor één crankpin

![figure 9](assets/deuren-sluiten-niet/fig-09.png)

- Pin B zit niet vast maar in een gleuf over een boog rond de servo-as. Een M3-bout klemt hem.
- 0,5° deur per graad pin. Een gleuf van ±20° geeft ±10° deur. Dat is een fijne, mild gevoelige verstelling.
- Werkt maar op één deur. De link blijft een vast, simpel onderdeel.
- Nadeel: de crank wordt groter en zwaarder, en een klem op een draaiend deel kan slippen. Een getande ring helpt.

### 2b. Tweedelige crank met tandkrans

![figure 10](assets/deuren-sluiten-niet/fig-10.png)

- Pin A zit op de crank. Pin B zit op een losse schijf met een tandkrans (bijvoorbeeld 36 tanden). De schijf klemt op de crank.
- Een tand verder is 10° pin, dus 5° deur. Met een vernier (36 tegen 40 tanden) krijg je stappen van 1° pin (0,5° deur).
- Kan niet slippen. Goed herhaalbaar.
- Nadeel: meer ontwerpwerk. De stapel op de servo-as wordt hoger.

### 2c. Radiale gleuf voor één crankpin

![figure 11](assets/deuren-sluiten-niet/fig-11.png)

- De straal van pin B is te verstellen.
- -3,2° per mm. Gevoeliger dan 2a, en het verandert ook de openhoek bij 45°.
- Minder goed dan 2a.

### Groep 3 - Verstelling op de deur

### 3a. Boogsleuf in de deurarm

![figure 12](assets/deuren-sluiten-niet/fig-12.png)

- Het gat in de arm voor de link wordt een korte boog rond het scharnier. Een M3 met moer klemt de linkpin.
- 1° deur per graad: het meest directe effect. 2,2 mm boog geeft 8°.
- Nadeel: de arm is maar 16 mm. Een sleuf maakt hem zwak, en de klem moet de volle belasting houden. Ook: nieuwe deurprint (98 g, lang printen).

### 3b. Losse klemarm op de scharnieras

![figure 13](assets/deuren-sluiten-niet/fig-13.png)

- De arm is een los deel dat met een klem of vertanding op de deur zit.
- Elke hoek mogelijk. Arm en deur los te vervangen.
- Nadeel: grote ombouw van het scharnier.

### Groep 4 - Niet afstellen, maar zelf laten sluiten

### 4a. Aanslagen + veerkrachtige link sterkst voor het eindontwerp

![figure 14](assets/deuren-sluiten-niet/fig-14.png)

- Elke deur sluit tegen een eigen harde aanslag op de body.
- De servo draait iets voorbij dicht (bijvoorbeeld 5°). Een veer of een sleuf met veer in de link neemt het verschil op.
- Beide deuren staan dan altijd tegen hun aanslag, onafhankelijk van linklengte, krimp en speling.
- De veer drukt de speling ook uit de gewrichten. Dat past bij de spec-eis dat de deuren dicht moeten blijven.
- Nadeel: tussenstanden (18,4° en 30,4°) blijven gevoelig. De veer moet sterker zijn dan de last op de deur.

### 4b. TPU-link of buigzaam deel in de link

![figure 15](assets/deuren-sluiten-niet/fig-15.png)

- Een link (of een stuk ervan) uit TPU, of een geprinte S-veer in PLA.
- Zelfde idee als 4a, maar in één printbaar onderdeel.
- Nadeel: de stijfheid is moeilijk te voorspellen. Kruip in PLA.

### 4c. Magneten of veer bij de naad

![figure 16](assets/deuren-sluiten-niet/fig-16.png)

- Magneten in beide deuren bij de naad trekken ze de laatste millimeters naar elkaar.
- Helpt tegen speling, niet tegen 15 mm vaste fout.
- Let op: magneten naast de weegcel en de servo. Controleer of de meting stabiel blijft.

### 4d. Twee servo's

![figure 17](assets/deuren-sluiten-niet/fig-17.png)

- Elke deur een eigen servo. Afstellen in software.
- Lost lengte en tolerantie op. Speling blijft.
- Nadeel: extra massa op de weegcel, extra elektronica, extra kosten.

### Overzicht

| Idee | Bereik | Fijnheid | Ook tegen speling? | Printbaar | Werk |
| --- | --- | --- | --- | --- | --- |
| 1a Spanschroef | ±3 mm | traploos | deels | nee, koopdelen | laag |
| 1b Schuiflink | ±3 mm | traploos | nee | ja + M3 | laag |
| 1d Excentrische bus | ±2 mm | standen | nee | ja | laag |
| 1e Linkset | -2 tot +2 mm | 0,25-0,5 mm | nee | ja | zeer laag |
| 2a Booggleuf crankpin | ±10° | traploos, mild | nee | ja + M3 | midden |
| 2b Crank met tandkrans | ±180° | 0,5° (vernier) | nee | ja + M3 | midden |
| 3a Boogsleuf in deurarm | ±8° | traploos | nee | ja, nieuwe deur | hoog |
| 4a Aanslag + veer | niet nodig | niet nodig | ja | ja + veer | midden-hoog |
| 4d Twee servo's | alles | software | nee | nee | hoog |

**Mijn voorstel.** Voor deze test: print eerst een linkset (1e) voor de groene deur. Dat kost bijna niets en meet de echte fout. Voor het eindontwerp: aanslagen met een veerkrachtige link (4a), eventueel samen met 2a of 1b voor de tussenstanden. Kies jij welke ideeën we verder uitwerken.

### Q7 - Is de groene deur deur A of deur B?

Deur A zit op LINK A (de langere link, op de pin bij de "C"). Ik moet weten welke link ik moet verstellen.

Aanbeveling: kijk naar de gravure op de link die aan de groene deur vastzit.

( ) Groen is deur A (LINK A)
( ) Groen is deur B (LINK B)

### Q8 - Welke ideeën werken we verder uit?

Kies er één of meer. Je mag ook een eigen idee toevoegen.

Aanbeveling: 1e nu voor de test, 4a voor het eindontwerp.

[ ] 1a Spanschroef met kogelkopjes
[ ] 1b Schuiflink met klemschroef
[ ] 1c Stelschroef in de link
[ ] 1d Excentrische bus
[ ] 1e Set vaste links in stappen
[ ] 1f Vernier-gaten
[ ] 2a Booggleuf voor één crankpin
[ ] 2b Tweedelige crank met tandkrans
[ ] 3a Boogsleuf in de deurarm
[ ] 4a Aanslagen + veerkrachtige link
[ ] 4b TPU-link
[ ] 4c Magneten bij de naad
[ ] 4d Twee servo's

## 9. Linkset voor deur A

**Q7:** groen is deur A. **Q8:** we werken de linkset (1e) uit. De TPU-link (4b) blijft een idee voor later.
Deur A staat te ver open. Een langere link zet de deur verder open. Link A moet dus **korter**. De kinematica geeft ongeveer **1,25 mm** korter voor 15 mm gat. De speling maakt die schatting onzeker. Daarom zijn er zes links: van 0,5 tot 2,0 mm korter.

| Label | Gat tot gat | Buitenmaat | Deur A dicht | Verwacht gat bij de naad |
| --- | --- | --- | --- | --- |
| A (nu) | 73,15 | 84,15 | 0° | 15 mm (gemeten) |
| A-0.5 | 72,65 | 83,65 | -2,89° | ongeveer 9,6 mm |
| A-1 | 72,15 | 83,15 | -6,02° | ongeveer 3,7 mm |
| A-1.25 | 71,90 | 82,90 | -7,72° | ongeveer 0,5 mm |
| A-1.5 | 71,65 | 82,65 | -9,51° | wil 2,9 mm voorbij dicht |
| A-1.75 | 71,40 | 82,40 | -11,44° | wil 6,5 mm voorbij dicht |
| A-2 | 71,15 | 82,15 | -13,55° | wil 10,5 mm voorbij dicht |

Verwacht gat = 15 mm min het effect uit de kinematica (1,88 mm per graad). Speling is niet meegerekend.

![figure 18](assets/deuren-sluiten-niet/fig-18.png)

Bovenaanzicht van de zes links, op schaal. Oranje: de verwachte beste link. Het label is 0,4 mm diep gegraveerd op de bovenkant.

### Testprocedure

1. Print de zes links plat, label boven. Zelfde materiaal en instellingen als de eerste print.
2. Begin met **A-1.25**. Vervang alleen link A. Link B en deur B blijven zoals ze zijn.
3. Stuur de servo naar dicht. Meet het gat bij de naad, bovenaan en onderaan.
4. Blijft er een gat: neem de volgende kortere link. Raakt deur A eerst en blijft deur B nu open, of bromt de servo in de dichte stand: neem de volgende langere link.
5. Kies de **langste** link waarbij beide deuren dicht zijn en de servo stil is. Een te korte link wringt de deuren tegen elkaar en belast de servo.
6. Noteer welke link past. Het verschil met 73,15 is de echte fout. Dat gebruiken we voor het eindontwerp.

### Bestanden

- `phase-c/print/linkset-A/WB-C-LINK-A-0.5.stl` tot `WB-C-LINK-A-2.stl`: één link per bestand.
- `phase-c/print/linkset-A/WB-C-LINKSET-A-plate.stl`: alle zes op één plaat.
- `phase-c/linkset_a.py`: maakt de bestanden opnieuw. Zelfde vorm als WB-C-LINK-A (uiteinden 11, breedte 8, dikte 4, gaten 5,3), alleen korter. Gecontroleerd tegen de originele STL.

## 10. A-2 sluit, maar de deuren lopen niet gelijk op

**Kort antwoord.** Een kortere link A zet alleen de **dichte stand** goed. Als de echte fout ergens anders zit, blijft deur A tijdens het openen voor of achter lopen. Je zag precies dat. Dat A-2 nodig was en niet A-1.25, wijst ook op een fout buiten de link, of op speling.

![figure 19](assets/deuren-sluiten-niet/fig-19.png)

Verschil deurhoek A min B tijdens het openen. Elke lijn: deur A heeft een fout van ongeveer 8° in de dichte stand en die is met de linklengte weggewerkt. Alleen een fout in de link zelf of in de scharnierpositie geeft weer gelijke deuren. Een fout in de armhoek of de crankpin laat 2-3° verschil over.

### Mogelijke oorzaken van het verschil

| Oorzaak | Wat je ziet |
| --- | --- |
| Fout zit niet in de link (armhoek, crankpin, horn) | Deur A loopt steeds 2-3° voor of achter. |
| Speling (meer dan 3 mm) | Eén deur begint later te bewegen. Daarna loopt hij min of meer gelijk. |
| A-2 is te kort; speling vangt het op | Deur A staat onder spanning in de dichte stand. Bij openen komt hij eerst vrij en begint dan pas te bewegen. |

### Ruwe oplossingsrichtingen

### 1. Niets doen, alleen de standen meten voor nu

- De bak gebruikt alleen vaste standen: dicht, 18,4°, 30,4° en 45°. De snelheid ertussen maakt niet uit.
- Meet de twee deurhoeken in die standen. Minder dan ongeveer 2° verschil: laat het zo.

### 2. De echte fout zoeken

- Meet de armhoek van deur A, de crankpinposities en de stand van de horn op de servo.
- Herstel de fout waar hij zit. Dan past de nominale link weer, en de deuren lopen vanzelf gelijk.

### 3. Twee instellingen

- Linklengte plus crankpinhoek (idee 2a). Twee instellingen kunnen twee standen goed zetten, bijvoorbeeld dicht en 45°.
- Ertussen blijft een klein verschil.

### 4. Speling verminderen

- Gaten 5,3 naar 5,1, kogelkopjes, of een lichte veer die de linkage voorspant.
- Haalt de vertraging bij de start weg. Een vast hoekverschil blijft.

### 5. Deuren direct koppelen met tandsegmenten sterkst voor het eindontwerp

- Een tandsegment op elk scharnier. De segmenten grijpen in elkaar, zoals bij een grijper. De servo drijft één deur aan of het tandwiel.
- De deuren lopen dan per definitie gespiegeld gelijk. Twee verschillende linklengtes zijn niet meer nodig.
- Nadeel: nieuw scharnierontwerp. Tandspeling geeft nog een kleine dode zone.

### 6. Twee servo's

- Elke deur een eigen servo. Gelijkloop in software.
- Extra massa op de weegcel, extra elektronica.

**Mijn voorstel.** Laat het voor deze test zo (richting 1). Neem richting 5 mee als kandidaat voor het eindontwerp. Dan verdwijnt het probleem van gelijkloop helemaal.
