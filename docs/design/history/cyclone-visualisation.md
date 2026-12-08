# Visualisatie: cycloonconcept met achthoek en vierkant

Visualisatie van het cycloonconcept uit de brainstorm van 30 september, met de achthoek en het vierkant als opties voor de vorm van de machine. Gebaseerd op de "Spec: portioneermachine met slurf, cycloon en Murray-verdeling".
De interactieve versie (3D-model met live simulatie) staat onderaan als HTML-bestand. Download het en open het in een browser (internet nodig voor de 3D-bibliotheken). De screenshots hieronder laten de belangrijkste beelden zien.
> Let op: de simulatie is illustratief. Kluitgewichten, debiet en de kleine afwijking per vertakking zijn aannames, geen meetdata. Uitstekende takjes en beschadiging worden niet gesimuleerd.
## De keten
Krat → Slurf → **Cycloon** → **Verdeelbak (Murray)** → Weegbakjes → Verpakkingsbakjes. In de cycloon gaan product en lucht uit elkaar. De slurf krijgt geen eigen sensor: de weegcellen bepalen hoe hard hij zuigt, en raken de weegbakjes vol, dan zuigt hij minder of stopt hij.
![05-keten.png](../../assets/cyclone-visualisation/05-keten.png)
## De machine in 3D
In het interactieve bestand kun je wisselen tussen vier opstellingen: achthoek met een verpakkingsbakje per weegbakje, achthoek met een centrale trechter (combineren), vierkant 2x4 en vierkant 4x4. Met schuifjes pas je de kluitgrootte na de cycloon en de wisseltijd van de operator aan. Het paneel toont live het gewicht per weegbakje, de zuigkracht van de slurf, het percentage goedgekeurde bakjes (11 tot 15 gram), het gemiddelde gewicht en de spreiding tussen de weegbakjes.
### Achthoek, bakje per weegbakje
![01-achthoek-direct.png](../../assets/cyclone-visualisation/01-achthoek-direct.png)
### Achthoek, centrale trechter (combineren)
![02-achthoek-trechter.png](../../assets/cyclone-visualisation/02-achthoek-trechter.png)
### Vierkant 2x4
![03-vierkant-2x4.png](../../assets/cyclone-visualisation/03-vierkant-2x4.png)
### Vierkant 4x4
![04-vierkant-4x4.png](../../assets/cyclone-visualisation/04-vierkant-4x4.png)
## Cycloon (vortexfilter)
Vier zorgen uit de brainstorm komen samen in de cycloon: hitte van de zuigende lucht, plakken aan de binnenkant, product dat in het filter blijft hangen, en lucht die weg moet kunnen. Een cycloon pakt de laatste twee direct aan, omdat het product het filter niet meer bereikt.
1. **Tangentiële inlaat**: product en lucht komen langs de wand binnen, zodat een wervel ontstaat. De kluitjes worden tegen de wand geslingerd en spiralen naar beneden.
2. **Gladde wand tegen plakken**: het product raakt hier de wand, dus het materiaal en de afwerking van de wand tellen mee.
3. **Filter blijft schoon**: het filter zit alleen in de luchtstroom. Het product komt er niet meer, alleen losse blaadjes en stof.
4. **Lucht en warmte eruit**: de lucht draait in een binnenste wervel omhoog door de vortex finder naar buiten, en neemt de warmte van de zuiglucht mee.
5. **Ontwarren (te testen)**: trekt de wervel of het zuigen zelf de kluitjes genoeg uit elkaar? Bij direct storten mag het zwaarste kluitje ongeveer 2 gram zijn. Test: kluitjes opvangen en wegen.
6. **Uitlaat onder vacuüm (nog niet besproken)**: de onderkant van de cycloon staat onder onderdruk. Het product moet eruit zonder dat er lucht binnenlekt, bijvoorbeeld met een klepsluis of cellenradsluis. Dit staat nog niet in de spec.
![06-cycloon.png](../../assets/cyclone-visualisation/06-cycloon.png)
## Verdeelbak: Murray-vertakking
Bij de wet van Murray is de stroom door een vat evenredig met r³. Bij een splitsing geldt r0³ = r1³ + r2³, dus symmetrische takken verdelen 50/50 en r(kind) = r(ouder) / ∛2. Een binaire boom geeft vanzelf 2, 4, 8 of 16 uitgangen.

| Niveau | Takken | Straal (voorbeeld, r0 = 15 mm) |
| --- | --- | --- |
| Stam | 1 | 15,0 mm |
| Niveau 1 | 2 | 11,9 mm |
| Niveau 2 | 4 | 9,4 mm |
| Niveau 3 | 8 | 7,5 mm |
| Niveau 4 | 16 | 6,0 mm |

Nog onderzoeken: Murray is afgeleid voor vloeistof (Poiseuille), terwijl microgreens zich als granulair materiaal gedragen. Hier is het dus een ontwerpprincipe en geen natuurwet. Verder: transport na de cycloon (trillen?) en een eventuele fitnessfunctie voor een evolutionair algoritme (gelijkheid, geen verstopping, compactheid).
![07-murray.png](../../assets/cyclone-visualisation/07-murray.png)
## Achthoek of vierkant
Beide opties blijven open. De vorm volgt hoe Growy de verpakkingsbakjes aanlevert. De bovenaanzichten tonen dezelfde Murray-boom, anders uitgerold; de dikte van de lijnen volgt de Murray-stralen.
**Achthoek of ring (8 weegbakjes)**: een radiale boom 1 → 2 → 4 → 8 waarin alle takken even lang zijn.
- Past bij: één centrale trechter onder de ring met combineren, of een verpakkingsbakje per weegbakje rond de machine.
- Let op: bakjes rondom zijn lastiger te wisselen dan één tray, en er is ruimte nodig midden onder de boom.
**Vierkant grid (2x4 of 4x4)**: een H-boom waarin elke splitsing het grid halveert.
- Past bij: een tray met verpakkingsbakjes direct onder de weegbakjes en direct storten. Modulair: 2x4 kan groeien naar 4x4.
- Let op: 3x3 past niet in een binaire boom, bij 4x4 worden de laatste takken dun, en zonder combineren telt de kluitgrootte zwaarder.

| Opstelling | Weegbakjes | Vorm | Binaire boom |
| --- | --- | --- | --- |
| 8 in een ring | 8 | Achthoek | Past, 3 niveaus |
| 2x4 | 8 | Vierkant | Past, 3 niveaus |
| 4x4 | 16 | Vierkant | Past, 4 niveaus |
| 3x3 | 9 | Vierkant | Past niet |

![08-achthoek-vs-vierkant.png](../../assets/cyclone-visualisation/08-achthoek-vs-vierkant.png)
## Open vragen rond dit concept
- **Combineren of direct storten**: als we het gewicht per weegbakje loggen, kunnen we combineren achteraf simuleren met dezelfde data.
- **Maximale kluitgrootte**: van net onder 11 naar hooguit 15 gram. Het laatste kluitje plus wat nog valt mag samen ongeveer 4 gram zijn.
- **Moment van storten**: klepje open, storten, dicht, en buffert het weegbakje daarna de volgende portie? Stopt de slurf als er geen nieuw bakje klaarstaat?
- **Beweging van de slurf**: muscular hydrostat, slang, of een XY-portaal met zuigslang.
- **Volgorde van ontwikkelen**: de slurf komt als laatste. De prioriteit van cycloon, verdeelbak en weegbakjes moet nog worden besproken.
- **Vragen voor Growy**: hoe worden de verpakkingsbakjes aangeleverd, hoe groot zijn de kratten, en hoe verstrengeld is het product?
## Interactieve versie
Download het HTML-bestand hieronder en open het in een browser.
Bijlage: [portioneermachine-cycloon.html](../../assets/cyclone-visualisation/portioneermachine-cycloon.html)
