# Handleiding testen fase 1

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Weighing Bucket - testcoupons ronde R1 (Phase A/B in de specificatie) - 18 november 2026

**Doel.** Op de vier geprinte platen staan gaten in verschillende maten.
Per plaat zoek je de maat die het beste werkt.
Die maten gebruiken we daarna in het ontwerp van de bucket.

Elke variant heeft een geprint label, bijvoorbeeld `H-FT D8.10`.
Schrijf altijd dat label op, niet de positie op de plaat.

![De vier R1-coupons](assets/fase1-test-handleiding/embedded-01.png)

De vier platen: R1-H (liggende lagerzittingen), R1-V (staande lagerzittingen), R1-I (inserts) en R1-C (schroefgaten).

### Wat je nodig hebt

| Item | Aantal / details |
| --- | --- |
| Lagers 3 × 8 × 4 mm | Er zijn er maar **4**. Je gebruikt ze opnieuw. Behandel ze voorzichtig |
| M3-inserts (heat-set) | 5 stuks, 5 mm buiten × 6 mm lang |
| M3-inbusbouten | 1 × M3 × 10 (voor R1-C en de insert-test) |
| Soldeerbout | Liefst met een insert-punt. Anders een gewone punt |
| Schuifmaat | Voor de maten van het lager |
| Inbussleutel 2,5 mm | Voor de M3-bout |
| Vlak metalen voorwerp | Bijvoorbeeld een stalen liniaal, om inserts vlak te drukken |
| Iets stomps van ca. 4-5 mm dik | Bijvoorbeeld de achterkant van een boortje of een inbussleutel, om lagers eruit te duwen |

**Drie regels voor alle tests**

1. Bewerk de gaten niet. Niet boren, niet vijlen, niet schuren. Een bewerkt gat geeft geen bruikbaar resultaat.

2. Gebruik geen geweld. Als iets alleen met veel kracht gaat, is dat al het resultaat: schrijf het op en ga door.

3. Laat de platen helemaal afkoelen na de print voordat je begint.

## Volgorde

**1. Lager meten**Schuifmaat, 2 maten

**2. R1-C schroefgaten**4 gaten, M3-bout

**3. R1-I inserts**5 inserts + vast/los-test met R1-C

**4. R1-V lagers**5 staande zittingen

**5. R1-H lagers**8 liggende zittingen

**6. Kiezen en versturen**Formulier onderaan

Je meet het lager eerst, omdat het dan nog schoon en onbeschadigd is.
Je doet R1-C voor R1-I, omdat je bij de insert-test het gekozen gat van R1-C gebruikt.

## Stap 1 - Lager meten

![figure 1](assets/fase1-test-handleiding/fig-01.png)

Vooraanzicht van het lager. Zwart = afdichting (seal). A = buitenmaat van de binnenring. B = binnenmaat van de afdichting.

1. Neem één lager. Kijk of het vrij draait: houd de buitenring vast en draai de binnenring met een M3-bout of tandenstoker.
2. **Maat A:** meet met de bekken van de schuifmaat de buitenmaat van de binnenring (het lichte ringetje rond het gat). Noteer in 0,1 mm.
3. **Maat B:** meet met de binnenbekken (de kleine bovenste bekken) de binnenmaat van de afdichting (de zwarte of metalen ring). Noteer in 0,1 mm.
4. Als je twijfelt: meet drie keer en noteer het gemiddelde.

Waarom: de afstandsringen in het scharnier moeten op de binnenring drukken en mogen de afdichting niet raken.

## Stap 2 - R1-C: schroefgaten

1. Neem de M3 × 10. Steek hem met de hand van boven in gat `C1`, zonder te draaien.
2. Beoordeel: gaat de bout **vrij door**, of moet je hem **draaien** (dan tapt hij draad in het PLA), of gaat hij **niet** door?
3. Herhaal voor `C2`, `C3` en `C4`. Let ook op de speling: wiebelt de bout veel in het gat?

**Kies:** het **kleinste** gat waar de bout vrij doorgaat zonder draaien.

## Stap 3 - R1-I: inserts

**Let op:** de soldeerbout en het insert zijn heet. Werk op een hittebestendige ondergrond en zorg voor ventilatie.

1. Zet de soldeerbout op ongeveer **220 °C**. Leg R1-I plat en stevig neer.
2. Zet een insert recht op gat `I1`, met de smalle kant naar beneden.
3. Zet de punt van de soldeerbout in het insert. Druk **licht en recht** naar beneden. Laat de warmte het werk doen; duw niet hard.
4. Stop als het insert nog ongeveer 0,5 mm boven het oppervlak staat. Haal de soldeerbout weg.
5. Druk direct het vlakke metalen voorwerp op het insert, tot het vlak ligt met de bovenkant van de boss. Houd 5-10 seconden vast tot het afgekoeld is.
6. Doe hetzelfde voor `I2` tot en met `I5`. Laat alles helemaal afkoelen.
7. **Controleer:** staat het insert recht (draai een bout erin en kijk of die loodrecht staat)? Ligt het vlak? Zie je scheuren of een uitgebolde boss? Draait het insert of komt het omhoog?
8. **Vast/los-test:** leg R1-C op R1-I, met het gekozen gat uit stap 2 boven het insert. Draai de M3 × 10 erin en zet hem stevig vast met de inbussleutel (normaal handvast, niet met maximale kracht). Draai hem weer los. Doe dit **3 keer** per insert.

**Goed als:** het insert staat recht en vlak, de boss scheurt niet, en het insert draait niet mee of komt niet omhoog bij vastdraaien en losdraaien.
Als meerdere inserts goed zijn: schrijf ze allemaal op als goed, en noteer welke het beste voelde.

## Stap 4 en 5 - R1-V en R1-H: lagerzittingen

De werkwijze is voor beide platen gelijk.
Bij R1-V druk je het lager van boven naar beneden.
Bij R1-H druk je het lager horizontaal in de open kant van het buisstukje, aan de voorrand van de plaat.

1. **Controleer het lager.** Het draait vrij en is schoon.
2. **Druk het lager erin.** Zet het recht op de zitting. Druk met je duim **op de buitenring**, niet op het midden. Druk tot het lager tegen de rand achterin (de schouder) zit.
3. **Beoordeel het inzetten:** valt erin / licht / stevig met de duim / alleen met veel kracht / gaat niet.
4. **Wiebelt het?** Duw met een vinger schuin op de binnenring. Voel je het lager kantelen of ratelen in de zitting?
5. **Draait het vrij?** Draai de binnenring met een M3-bout. Het moet net zo vrij draaien als buiten de zitting. Als het stroef is, drukt de zitting het lager te veel samen.
6. **Haal het lager eruit.** Duw van de achterkant door het gat van 6 mm, met het stompe voorwerp. Duw rustig. Beoordeel: makkelijk / met moeite / niet.
7. **Controleer het lager en de zitting.** Draait het lager nog vrij? Is de zitting gescheurd of vervormd? Bij `H-CR`: zijn de ribbels platgedrukt of afgeschraapt?

**Goed als:** het lager zit stevig, het wiebelt niet, het draait nog vrij en er scheurt niets.
Een variant die alleen met veel kracht erin gaat, is te strak.
Een variant waar het lager vanzelf uitvalt of wiebelt, is te ruim.

**Er zijn maar 4 lagers.**
Als een lager na een test niet meer vrij draait, leg het apart en schrijf op bij welke variant dat gebeurde.
Dat is ook een resultaat: die variant is te strak.

Bij R1-H zijn er twee soorten: `H-FT` (vlakke bovenkant) en `H-CR` (ribbels).
Kies uit alle acht de beste.
Als een `H-FT` en een `H-CR` even goed zijn: schrijf dat op, dan kiezen we samen.

## Stap 6 - Resultaten invullen

Vul per variant in wat je zag.
Kies daarna per plaat de beste variant.
Als **geen** variant van een plaat goed is: kies niets en schrijf op wat er misging. Dan maken we een tweede ronde.

### Algemeen

|  |  |
| --- | --- |
| Testdatum |  |
| PLA merk en kleur (van de print) | bijv. Prusament PLA Galaxy Black |
| Maat A: binnenring buiten (mm) | bijv. 4,6 |
| Maat B: afdichting binnen (mm) | bijv. 6,1 |

### R1-C - schroefgaten

| Label | Bout erdoor? | Speling | Opmerking |
| --- | --- | --- | --- |
| C1 D3.10 |  |  |  |
| C2 D3.20 |  |  |  |
| C3 D3.30 |  |  |  |
| C4 D3.40 |  |  |  |

Gekozen:- nog niet / geen goed -Bout:M3 x 10 DIN 912

### R1-I - inserts

| Label | Recht? | Vlak? | Boss | Vast/los 3x | Opmerking |
| --- | --- | --- | --- | --- | --- |
| I1 D3.90 |  |  |  |  |  |
| I2 D4.00 |  |  |  |  |  |
| I3 D4.10 |  |  |  |  |  |
| I4 D4.20 |  |  |  |  |  |
| I5 D4.40 |  |  |  |  |  |

Gekozen:- nog niet / geen goed -

### R1-V - staande lagerzittingen

| Label | Erin | Wiebelt? | Draait vrij? | Eruit | Opmerking |
| --- | --- | --- | --- | --- | --- |
| V D7.90 |  |  |  |  |  |
| V D8.00 |  |  |  |  |  |
| V D8.10 |  |  |  |  |  |
| V D8.20 |  |  |  |  |  |
| V D8.30 |  |  |  |  |  |

Gekozen:- nog niet / geen goed -

### R1-H - liggende lagerzittingen

| Label | Erin | Wiebelt? | Draait vrij? | Eruit | Opmerking |
| --- | --- | --- | --- | --- | --- |
| H-FT D7.90 |  |  |  |  |  |
| H-FT D8.00 |  |  |  |  |  |
| H-FT D8.10 |  |  |  |  |  |
| H-FT D8.20 |  |  |  |  |  |
| H-FT D8.30 |  |  |  |  |  |
| H-CR D7.80 |  |  |  |  |  |
| H-CR D7.90 |  |  |  |  |  |
| H-CR D8.00 |  |  |  |  |  |

Gekozen:- nog niet / geen goed -

### Overige opmerkingen

|  |  |
| --- | --- |
| Alles wat opviel (printkwaliteit, beschadigde lagers, twijfels) |  |

De knop kopieert een samenvatting en een JSON-blok naar je klembord. Stuur die naar Kraiwin. Open het bestand direct in je browser; dan blijft je invoer bewaard als je de pagina sluit.

## Vragen?

Als iets anders gaat dan hier staat: niet gokken, maar eerst vragen of het opschrijven.
Elke waarneming is nuttig, ook als een test mislukt.
