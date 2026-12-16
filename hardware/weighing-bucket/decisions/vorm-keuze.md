# Weighing Bucket - vorm van de bak, ronde 2

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Weighing Bucket · grilling ronde 2 tot en met 4 (de nieuwste ronde staat onderaan)

# Waar zit de vernauwing: in de body of in de deuren?

Je voorstel verandert de agreed architectuur.
Daarom zet ik het naast de huidige vorm en naast één alternatief.
Alle tekeningen zijn vooraanzichten (Y naar rechts, Z omhoog), op dezelfde schaal.
De verpakking staat op 50 mm onder de uitlaat, zoals nu in de spec.

Q1: (a) lager in de deur - vastgelegd
Q2: stap 1, fallback stap 2 - vastgelegd

## Drie vormen

![figure 1](assets/vorm-keuze/fig-01.png) deur dicht
![figure 2](assets/vorm-keuze/fig-02.png) deur open
![figure 3](assets/vorm-keuze/fig-03.png) vaste body
![figure 4](assets/vorm-keuze/fig-04.png) valbreedte bij openen
![figure 5](assets/vorm-keuze/fig-05.png) verpakking 60 breed

### C0 - Huidige spec

![figure 6](assets/vorm-keuze/fig-06.png)

De taper zit in de vaste body.
Twee kleine vlakke deuren onder een uitlaat van 45 mm.
Je kunt de uitlaat niet wijzigen zonder een nieuwe body.

### C1 - Jouw voorstel: taper in de deuren

![figure 7](assets/vorm-keuze/fig-07.png)

De body is alleen een rechte band.
Elke deur is een schuine wand, met een scharnier bovenaan op de buitenrand ("clamshell").
De holte is dicht gelijk aan C0.

### C2 - Rechte body, vlakke brede deuren

![figure 8](assets/vorm-keuze/fig-08.png)

Er is geen taper in de bak.
Twee vlakke deuren van 80 mm.
Daaronder komt een vaste trechter per verpakking.

## Een extra eigenschap van C1: de openingshoek bepaalt de spleet

Bij C1 draait de onderrand van de deur naar buiten.
Een kleine hoek geeft dus een smalle spleet, en een grote hoek geeft de volle opening.
Met de servohoek kies je dan een spleetbreedte per verpakking.
Dat werkt alleen als de greens niet over de spleet heen bruggen.
Dat is een test, geen belofte.

Openingshoek: **15°**
spleet onderaan: **47 mm**

![figure 9](assets/vorm-keuze/fig-09.png)

## Afwegingen

| Aspect | C0 huidige spec | C1 taper in deuren | C2 rechte body |
| --- | --- | --- | --- |
| **Andere verpakking** | Nieuwe body (grote print) | Andere servohoek of een andere trechter | Een andere trechter |
| **Vastlopen bij veel volume** | De taper loopt uit in 45 mm: risico op bruggen | Opent tot de volle 160 mm: laag risico | Opent tot de volle 160 mm: laag risico |
| **Valt het in de verpakking van 60 mm?** | Waarschijnlijk, zonder trechter | Nee bij volle opening. Een trechter is dan nodig, of een gedeeltelijke opening (zie slider) | Nee. Een trechter is nodig |
| **Draaihoek deur** | 95° of meer | Ongeveer 35 tot 45°: kortere linkage, meer hefboom | 95° of meer |
| **Ruimte onder de bak** | De deur zwaait ongeveer 30 mm omlaag | Klein: de onderrand gaat vooral naar buiten | De deur zwaait 80 mm omlaag en botst met de verpakking op 50 mm |
| **Scharnierplaats** | Onderaan, dicht bij de verpakking | Bovenaan de taper (Z = 80), ver weg van product en verpakking | Onderaan, buiten de body |
| **Eindwanden (X = ±80)** | Vast in de body: eenvoudig | Open vraag: driehoekige wangen aan de deur, of vaste driehoeken aan de body. Beide geven een lange knijplijn voor stelen | Vast in de body: eenvoudig |
| **Deurgrootte en printen** | 160 × 25: klein, plat | 160 × ongeveer 100, plus een wang: past op de MK4. Met een vlakke bodemstrook is de deur niet meer helemaal plat | 160 × 80: plat |
| **Massa op de load cell** | Laag | Ongeveer 2 × 60 g aan deuren: ruim binnen 1 kg | Ongeveer 2 × 40 g |
| **Wijziging in de spec** | Geen | Groot: §2, §3, §4, §6, en het agreed punt "geen trechter" | Groot, en dezelfde trechter-wijziging |

**Mijn eerste inschatting:** C1 is sterker dan C0 voor jouw doel.
Het grootste open punt is niet de bak zelf.
Het is de vraag of een vaste trechter per verpakking nu al acceptabel is.
C2 valt af: de deuren zwaaien in de verpakking.
Ik kies nog niet. Eerst wil ik de twee vragen hieronder beantwoord hebben.

## Ronde 2 - vragen

De keuze C0/C1 hangt af van Q8 en Q9.
Die keuze komt in ronde 3.
Q3 tot en met Q7 zijn onafhankelijk van de vorm. Je kunt ze hier ook beantwoorden.

### Q8 - Welke verpakkingen moet de bak bedienen?

"Generieker" heeft een bereik nodig.
Geef de kleinste en de grootste opening (L × B), de diepte, en het gewicht per verpakking.
Je kunt ook "nog onbekend, ontwerp voor X tot Y" schrijven.
De bovenkant van de bak (160 × 160) en de grootte van de trechter hangen hiervan af.

**Advies:** leg nu een bereik vast, ook als het een schatting is.
Bijvoorbeeld: opening 100 tot 200 lang en 40 tot 100 breed, gewicht 11 tot 50 g.
Zonder bereik kunnen we "generiek" niet testen.

### Q9 - Mag er nu al een vaste trechter onder de bak komen?

De spec zegt nu: "no separate downstream funnel initially" (agreed).
Bij C1 met volle opening valt het product ongeveer 140 mm breed.
Dat past niet in een opening van 60 mm.
De trechter hangt **niet** aan de load cell, net als de verpakking.
Hij is wel een extra onderdeel per verpakkingstype, en een extra plek waar greens kunnen blijven hangen.

( ) Ja, de trechter hoort bij dit prototype
( ) Eerst zonder trechter, met de gedeeltelijke opening als spleet
( ) Nee, geen trechter (dan blijft C0)

**Advies:** ja, de trechter hoort bij dit prototype.
Ontwerp hem wel pas in Phase C.
De gedeeltelijke opening testen we als extra mogelijkheid, maar we bouwen er niet op.

Toelichting (optioneel)

### Q3 tot en met Q7 (uit ronde 1)

**Q3 - Coupon met twee banken R1-H en R1-V?** Advies: ja. Uit Q2 volgt dit al grotendeels: R1-V levert de maat voor de fallback.

ja, beide banken

**Q4 - Welke M3-schroeven en ringen heb je?** Geef de lengtes, of de schroef deels gladde schacht heeft, het koptype en de kopdiameter, en welke ringen of moeren je hebt. Advies als je geen kleine ringen hebt: geprinte binnenringspacers, en M3-shoulder-washers bestellen.

**Q5 - Welk type insert?** Heat-set (geribbeld messing), press-fit of zelftappend? Heb je een insert-tip voor je soldeerbout? Een merk of een link helpt.

bijv. heat-set, Ruthex, met insert-tip

**Q6 - Printer vastleggen?** Advies: Prusa MK4 voor coupons en productieonderdelen. Eén filamentrol, 0,2 mm layer height, 3 perimeters, geen hole compensation.

MK4, advies volgen

**Q7 - Fusion MCP:** eerst de grilling afmaken en Revision 5 schrijven, en daarna de MCP koppelen voor Phase A in een nieuwe sessie?

ja, eerst Revision 5

## Ronde 3 - de V-deur

Wat ik uit ronde 2 heb vastgelegd

- **Q3:** de coupon krijgt twee banken, R1-H en R1-V.
- **Q4:** M3 socket head (kop 3 hoog, 5 diameter), volledig gedraaid, lengtes 6 tot 40, en moeren.
  De ringen van 8,75 mm zijn groter dan het lager (8 mm). Ze raken dus de buitenring en de seals, en zijn **niet bruikbaar** in de stack.
  Goed nieuws: bij Q1 (a) draait er niets op de schroef. De schroefdraad in de lagerboring is dan geen probleem.
- **Q5:** heat-set, met de hand geplaatst met een soldeerbout.
- **Q6:** MK4, met mijn advies over de instellingen. **Q7:** eerst Revision 5, de MCP komt in een latere sessie.
- **Q8:** de grootste bakvorm is 105 × 165 × 30 mm. De maximale spleet is dus ongeveer 105 mm.
- **Q9:** geen trechter. De software kiest per verpakking hoe ver de deuren opengaan.

**Tegenstrijdigheid in Q9:** je koos de optie "dan blijft C0".
Maar je toelichting (de openingshoek kiezen in software) werkt alleen bij C1.
Bij C0 is de uitlaat vast 45 mm.
Ik lees je antwoord daarom als: **C1, zonder trechter, met de openingshoek als spleet**.
Dat vraag ik hieronder in Q10.

### Jouw idee: vlakke deuren die in een V samenkomen

Je hebt gelijk: de vlakke bodemstrook is niet nodig.
Twee vlakke platen die in een punt samenkomen, printen helemaal plat.
Dat is beter dan de geknikte deur uit ronde 2.
Het gevolg: zonder bodemstrook wordt de V dieper, of de wand wordt minder steil.
Met de knoppen kies je de helling. De slider geeft de openingshoek.

Openingshoek: **0°**
spleet: **dicht**

![figure 10](assets/vorm-keuze/fig-10.png)

| Helling | Hoogte V | Volume (V + band 20) | Losse tuinkers | Hoek voor 60 | Hoek voor 105 | Volledig open |
| --- | --- | --- | --- | --- | --- | --- |
| 45° | 80 | 1,54 L | ≈ 32 g | 19° | 31° | 45° |
| 54° | 111 | 1,94 L | ≈ 41 g | 14° | 24° | 36° |
| 60° | 139 | 2,29 L | ≈ 48 g | 12° | 20° | 30° |

"Losse tuinkers" gebruikt jouw meting: 13 g in ongeveer 620 mL.
Dat is de bak tot de rand vol, dus een bovengrens.
"Volledig open" betekent dat de deuren verticaal hangen.

**Volume (je vraag bij Q8):** de bakvorm van 105 × 165 × 30 heeft een bovengrens van ongeveer 520 mL.
Dat is iets meer dan de huidige verpakking (472 mL).
Of de bak groot genoeg is, hangt af van het **gewicht** dat in die bakvorm gaat.
Dat weet ik nog niet (Q12).
Bij 54° past ongeveer 41 g losse tuinkers.
Daarmee is er ruimte voor ongeveer 25 tot 30 g, met marge voor klonten.

**Lengte:** de bakvorm is 165 lang, en de V is 160 lang.
Dat geeft 2,5 mm marge per kant. Dat is krap, maar het is net als nu.

## Ronde 3 - vragen

### Q10 - Architectuur vastleggen

C1 vervangt de agreed vorm.
De body is een rechte band met vaste eindwanden.
Twee vlakke deuren vormen de V, met de scharnieren bovenaan.
Er komt geen trechter.
De servohoek bepaalt per verpakking de spleet.
Volledig open (de deuren verticaal) is ook een stand, om de bak helemaal leeg te maken.

( ) Ja, C1 met vlakke V-deuren
( ) Nee, C0 blijft

**Advies:** ja, C1.
De vlakke V-deur is je beste idee tot nu toe: hij print plat, heeft een korte slag en past bij verschillende verpakkingen.

Toelichting (optioneel)

### Q11 - Welke helling voor de V-deuren?

Een steilere wand laat de greens beter glijden, en dan gaat de spleet al bij een kleinere hoek open.
Maar de bak wordt hoger en de deuren groter.
Een deur bij 54° is ongeveer 160 × 137 mm. Die past op de MK4 (250 × 210).
Bij 60° is de deur 160 × 160 mm.
Hoe goed greens op PLA glijden, is nog niet gemeten.

( ) 45°
( ) 54° (huidige taperhelling)
( ) 60°

**Advies:** 54°, als parameter.
Dat is de helling die we al hadden, en 45° is te vlak voor plakkerige greens.
Test de glijhoek vroeg: leg greens op een geprinte PLA-plaat en kantel die langzaam.
Zo weet je de helling vóór Phase C.

Toelichting (optioneel)

### Q12 - Bereik en gewicht van de verpakkingen

Is de huidige verpakking (175 × 60 × 45) de kleinste?
Welk gewicht gaat er in de bakvorm van 105 × 165 × 30?
Een bakvorm die langer is dan 165, of een gewicht boven ongeveer 30 g, verandert de afmetingen van de bak.

**Advies:** gebruik 175 × 60 × 45 als kleinste en 105 × 165 × 30 als grootste.
Ontwerp voor het hoogste gewicht van de twee.

bijv. kleinste = 175×60×45; bakvorm 105×165×30 = 25 g

### Q13 - Hoe sluit je de driehoekige uiteinden (X = ±80)?

![figure 11](assets/vorm-keuze/fig-11.png)

Bij (a) draait de deur in zijn eigen vlak langs een vaste wand.
De speling blijft gelijk, dus de rand knijpt niet dicht.
Bij (b) slaan de wangen dicht tegen de band en tegen elkaar.
Dat geeft twee lange lijnen waar stelen kunnen knellen.
Bij (a) dragen de vaste driehoeken ook de scharnierbosses.

( ) (a) vaste driehoeken aan de body
( ) (b) wangen aan de deuren

**Advies:** (a).

Toelichting (optioneel)

### Q14 - Pilotreeks voor de heat-set inserts aanpassen?

De spec test 4,40 / 4,60 / 4,80 mm.
Voor een heat-set M3 met 5 mm OD adviseren fabrikanten vaak ongeveer 4,0 mm.
Ik heb het merk van jouw inserts niet gecontroleerd.
Bij 4,6 tot 4,8 mm grijpen de ribbels weinig plastic, en het insert kan dan meedraaien bij het aandraaien.
Je plaatst met de hand, dus een korte invoerschuinte en een klein geprint hulpstuk helpen om het insert recht te houden.

( ) Nieuwe reeks 3,9 / 4,0 / 4,1 / 4,2 / 4,4
( ) Huidige reeks houden

**Advies:** de nieuwe reeks.
Weet je het merk, zet het in de toelichting. Dan controleer ik de pilotmaat.

Merk / link (optioneel)

### Q15 - Spacers op de binnenring

Je ringen (OD 8,75) zijn te groot.
Een geprinte PLA-spacer werkt voor de coupon.
Maar in de definitieve stack staat de spacer permanent onder klemkracht.
PLA kruipt dan, en de klemming wordt los.
Metalen opties zijn M3-ringen met kleine OD (bijv. DIN 433, OD 6, of 3 × 5 × 0,5 shims).

( ) Geprint voor de coupon, metalen shims bestellen voor de definitieve versie
( ) Alleen geprint

**Advies:** de eerste optie.
De coupon test dan de geprinte spacer, en we noteren de shim als definitieve hardware.

Toelichting (optioneel)

## Ronde 4 - eindwanden en ontwerpgewicht

Q10: C1, vlakke V-deuren, geen trechter
Q11: 45°, als Fusion-parameter, testen
Q14: pilots 3,9 / 4,0 / 4,1 / 4,2 / 4,4
Q15: geprint voor coupon, shims voor definitief

### Q13 opnieuw: vaste driehoeken of wangen?

Je punt is terecht: ik had de wangen te zwak beoordeeld.
Hieronder staat een scherpere vergelijking.
Voor (b) neem ik de beste vorm: de wang loopt boven Z = 80 een stuk door, **buiten** langs de eindwand van de band.
Dan schuift de wang langs de band, en slaat hij er niet tegenaan.

![figure 12](assets/vorm-keuze/fig-12.png)

| Criterium (gewicht) | (a) vaste driehoeken | (b) wangen aan de deuren | Beter |
| --- | --- | --- | --- |
| **Knellen van stelen** (hoog: fragiel product) | Aan de uiteinden is er geen sluitlijn. De deurrand schuift over een doorlopend vlak. | De wangen slaan in het midden tegen elkaar, op 2 × 80 mm extra sluitlijn. Ze schuiven ook langs de band. | a |
| **Product langs vaste delen** (hoog: vastlopen) | Het product glijdt langs vaste verticale driehoeken naar beneden. Er is weinig wrijving, maar wel contact. | Onder de band beweegt alles weg. Het product heeft geen vast vlak om tegen te blijven hangen. | b |
| **Stijfheid van de deur** (hoog: de servo drijft alleen aan de achterkant) | Een vlakke plaat van 2,4 mm torseert. De voorkant blijft dan achter, en de naad gaat voor open. Een buis of rib langs de scharnierrand is nodig. | De plaat met twee wangen is een bakvorm, en die is van nature stijf in torsie. | b |
| **Speling aan de uiteinden** (midden) | De speling hangt af van de deurlengte en de axiale speling in de lagerstack. | De overlap hangt af van dezelfde stack. Er is ook een sluitlijn tussen de wangen. | gelijk |
| **Printen** (midden) | De deur is een vlakke plaat: ideaal. De body met driehoeken print ondersteboven, zonder support. | De deur is plat met verticale wangen: dat print ook zonder support. De body is alleen een band, en is daardoor eenvoudiger. | gelijk |
| **Scharnier en bosses** (midden) | De bosses zitten op de vaste driehoeken. | Het lager zit in de wang. Dat is de klassieke clamshell-opbouw, en de wang is een natuurlijke drager. | b licht |
| **Massa** (laag) | Lichter | Ongeveer 20 g extra per deur | a licht |
| **Gebruik in bestaande machines** (laag) | Bij weegschalen komen vaste zijwanden met kleppen veel voor. | Bij clamshell-grijpers zijn wangen de standaard. | beide bestaan |

"Bestaande machines" is algemene kennis. Ik heb geen specifieke weger nagezocht.

**Mijn advies nu: (b), wangen met overlap.**
Dat is een wijziging ten opzichte van ronde 3.
Het argument over knellen is zwakker dan ik dacht.
Door de continue toevoer valt er altijd product in de V-naad als de deuren sluiten.
De naad onderaan is dus toch de grootste knijplijn, bij (a) en (b) gelijk.
Twee punten wegen dan zwaarder: de stijfheid bij aandrijving aan één kant, en dat er geen vaste delen onder de band zijn.

**Wat het advies kan omdraaien:** als stelen in de praktijk vast komen te zitten tussen de wangen.
Dat zien we pas bij de producttest.
Een middenweg is een kleine overlap tussen de twee wangen, met de ene wang net binnen de andere.
Dan zijn de deuren wel geen identieke onderdelen meer.

### Q13 - Keuze eindwanden

( ) (b) wangen met overlap langs de band, identieke deuren
( ) (b) wangen, ook overlap tussen de wangen (de deuren zijn niet identiek)
( ) (a) vaste driehoeken, met een torsiebuis op de deur
Toelichting (optioneel)

### Q16 - Ontwerpgewicht (mijn gok voor de grote bakvorm)

Je vroeg om een gok.
De bakvorm (520 mL) is ongeveer 10% groter dan de huidige verpakking (472 mL), en daar gaat 11 tot 15 g in.
Naar volume geschaald is dat ongeveer 16,5 g.
Ik stel **20 g als ontwerpgewicht** voor, met marge.
Losse tuinkers van 20 g nemen ongeveer 950 mL in.
De bak bij 45° heeft 1,54 L, dus 20 g vult ongeveer 62%.
Dat geeft ruimte voor klonten.
In de spec staat dit als **Suggested**: een gok, geen meting.

( ) 20 g, status Suggested
( ) Ander gewicht (zet het in de toelichting)
Toelichting (optioneel)

## Ronde 5 - wat is "overlap tussen de wangen"?

Kijk van boven op één uiteinde van de bak, in een horizontale snede halverwege de V.
Elke deur heeft daar een wang, een dunne plaat in de Y-richting.
Bij het sluiten bewegen de twee wangen naar elkaar toe (de pijlen).
De vraag is: wat gebeurt er in het midden, waar ze elkaar ontmoeten?

![figure 13](assets/vorm-keuze/fig-13.png)

|  | 1. Stuik | 2. Overlap |
| --- | --- | --- |
| **Wat gebeurt er met een steel in de naad?** | Hij wordt geknepen, maar niet geknipt. De naad blijft open. | Hij wordt geknipt, als een schaar |
| **Lekken van kleine delen** | Door de naad van 0,5 mm kan iets lekken | Er lekt niets |
| **Onderdelen** | Twee identieke deuren: één ontwerp, en elke deur is een reserve voor de andere | Twee gespiegelde deuren: twee ontwerpen |
| **Uitlijnen** | De randen moeten recht tegenover elkaar staan | Dat is minder kritisch, want de overlap vangt een fout op |
| **Past bij de agreed V-naad** | Ja: "simple meeting line, no overlapping lip" | Nee: aan de uiteinden wel een overlap, in het midden niet |

**Advies: 1, stuik.** Dat is ook jouw keuze.
Een fragiele steel kan beter geknepen worden dan geknipt.
De wangen volgen dan hetzelfde principe als de V-naad, en beide deuren zijn identiek.
Lekken door de naad is een test in de producttest, net als bij de V-naad.

## Samenvatting: wat er in Revision 5 komt

| Onderwerp | Beslissing | Status |
| --- | --- | --- |
| Architectuur | C1 "clamshell": rechte band als body. Twee vlakke V-deuren met de scharnieren bovenaan (Z = 80). Geen trechter. Vervangt de taper in de body en de vaste uitlaat van 45 mm | Agreed (gewijzigd) |
| Helling V | 45°, Fusion-parameter `door_slope`. De V is 80 hoog en de band 20 | Provisional, glijtest nodig |
| Spleet | De servohoek kiest de spleet per verpakking: ongeveer 19° voor 60 mm en 31° voor 105 mm. Volledig open is 45° | Agreed concept, de brugvorming is niet getest |
| Eindwanden | Wangen aan de deuren. Ze lopen boven Z = 80 buiten langs de band. In het midden een stuik met een naad. Identieke deuren | Agreed |
| Verpakkingen | 175 × 60 × 45 en de bakvorm 105 × 165 × 30. Maximale spleet ongeveer 105 | Agreed (gebruiker) |
| Ontwerpgewicht | 20 g voor de bakvorm. Het gewicht is onbekend, dit is een gok | Suggested |
| Lagers | (a) in de deur, buitenring draait mee. De stilstaande M3-schroef klemt de binnenring in een insert in de body | Agreed |
| Lagerzitting | Flat-top en flat-top + crush ribs in de H-bank. Fallback: een aparte, verticaal geprinte lagerdrager | Agreed |
| Coupon | Banken R1-H en R1-V. Inserts 3,9 / 4,0 / 4,1 / 4,2 / 4,4. Spacers geprint, metalen shims 3 × 5 × 0,5 voor definitief | Agreed |
| Hardware | M3 socket head 6 tot 40, volledig gedraaid, moeren. Ringen OD 8,75: niet in de lagerstack. Heat-set inserts met de hand plaatsen | Gebruiker |
| Servo | Datasheet van een reseller: gaten 48,6 × 9,8, over de oren 54,44, as op 9,9 van de rand. Oordikte en spline-hoogte nog meten | Gedeeltelijk geverifieerd |
| Load cell | Typisch 5 / 15 / 40, doorgetapte gaten. Nog meten op het eigen exemplaar | Onbevestigd |
| Printer | MK4, 0,4 mm nozzle, 0,2 mm layers, 3 perimeters, geen hole compensation, één rol | Agreed |
| Werkwijze | Eerst Revision 5 schrijven. Phase A (de coupon) komt in een nieuwe sessie met de Fusion MCP | Agreed |

**Nieuwe risico's, voor Phase C:**
de punt van de deur zakt bij het openen ongeveer 30 mm. Bij een tussenruimte van 50 mm blijft er ongeveer 20 mm over boven de verpakking.
Een deur aangedreven aan één kant moet je controleren op torsie.
De linkage moet tussenstanden vasthouden, niet alleen dicht en open.

### Hebben we een gedeeld beeld?

( ) Ja, schrijf Revision 5
( ) Nee, ik wil eerst iets aanpassen (zie toelichting)
Toelichting (optioneel)
