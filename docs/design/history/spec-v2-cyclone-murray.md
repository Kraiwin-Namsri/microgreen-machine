# Spec: portioneermachine met slurf, cycloon en Murray-verdeling

> **Superseded by spec v3:** [Spec: portioneermachine met slurf, Da Vinci-vertakking en weegbakjes](../spec-v3-davinci.md).

Spec voor het proof of concept van de portioneermachine voor Growy, versie met slurf, cycloon en Murray-verdeling.
Gebaseerd op de brainstorm van 30 september en een grilling-sessie daarna.
Dit concept is een compromis tussen het eerdere idee van de olifantenslurf en de ramp met erosiepatronen en combinatieweger uit de "Spec: proof of concept portioneermachine met productspecifieke ramp" (brainstorm van 29 september).
## Probleemstelling
Growy verpakt microgreens en kruiden in kleine kartonnen bakjes met minimaal 11 gram product, omdat dat gewicht op de verpakking staat.
Dat gebeurt nu met de hand, en ongeveer 20% van de bakjes moet worden nagewerkt, vooral door afwijkend gewicht en uitstekende takjes.
Een eerder automatiseringsproject strandde omdat het duur was en afhing van onderdelen die getraind moesten worden, zoals camera vision en robotbewegingen.
Bestaande machines grijpen het product, en dat schaalt slecht.
Growy wil een machine die simpel en robuust is, lang meegaat, weinig energie gebruikt, zo min mogelijk AI nodig heeft en uit ethisch verkrijgbare onderdelen bestaat.
## Oplossing
Een machine die een hele krat geoogste microgreens in één keer verwerkt tot gevulde bakjes, zonder het product te grijpen.
1. **Invoer**: de operator zet een hele krat met geoogste, losse microgreens in de machine.
2. **Slurf**: een zuigslurf beweegt automatisch over de krat en zuigt het product gedoseerd op.
3. **Cycloon (vortexfilter)**: scheidt het product van de zuiglucht en trekt kluitjes mogelijk uit elkaar.
4. **Verdeelbak**: verdeelt het product via vertakkingen, geïnspireerd op de wet van Murray, over een aantal weegbakjes.
5. **Weegbakjes**: elk weegbakje heeft een weegcel en een klepje en stort zijn inhoud in een verpakkingsbakje zodra dat 11 tot 15 gram oplevert.
De weegcellen sturen de slurf terug: als de weegbakjes vol raken, zuigt de slurf minder of stopt hij.
## User stories
1. Als Growy wil ik dat elk verpakkingsbakje minimaal 11 gram product bevat, zodat het gewicht op de verpakking klopt.
2. Als Growy wil ik dat een bakje niet meer dan 15 gram bevat, zodat ik geen product weggeef.
3. Als Growy wil ik dat er geen takjes uit het bakje steken, zodat het bakje zonder nawerk gesealed kan worden.
4. Als Growy wil ik dat minimaal 80% van de bakjes in één keer goed is, zodat de machine minstens zo goed presteert als handwerk.
5. Als Growy wil ik dat het product niet beschadigd raakt door zuigen, de cycloon of het verdelen, zodat het er in de supermarkt vers uitziet.
6. Als Growy wil ik een machine met weinig onderdelen en zonder camera vision of training, zodat hij zelfstandig kan draaien.
7. Als Growy wil ik dat de machine weinig energie gebruikt, zodat hij past bij mijn duurzaamheidsdoelen.
8. Als Growy wil ik dat de machine materiaal aankan zoals het uit mijn oogst komt, zodat ik mijn oogstproces niet hoef aan te passen.
9. Als operator wil ik een hele krat in de machine kunnen zetten, zodat ik het product niet eerst hoef over te scheppen.
10. Als operator wil ik dat de slurf zelf over de krat beweegt, zodat ik de aanvoer niet hoef te sturen.
11. Als operator wil ik lege verpakkingsbakjes eenvoudig onder de weegbakjes kunnen zetten, zodat het vullen doorloopt.
12. Als operator wil ik dat de machine niet doorvult als er geen verpakkingsbakje klaarstaat, zodat er geen product wordt gemorst.
13. Als operator wil ik dat de slurf, de cycloon en de verdeelbak eenvoudig schoon te maken zijn, zodat de machine bruikbaar blijft voor voedsel.
14. Als projectteam wil ik het gewicht van elk weegbakje over de tijd loggen, zodat ik de verdeling kan beoordelen en achteraf ook de strategie met combineren kan simuleren.
15. Als projectteam wil ik meten of de kluitjes na het zuigen en de cycloon klein genoeg zijn, zodat ik weet of een bakje in één keer onder 15 gram kan blijven.
16. Als projectteam wil ik de vertakking van de verdeelbak kunnen onderbouwen met een biologisch model, zodat het ontwerp past binnen de minor biomimicry.
17. Als projectteam wil ik specifiek kunnen benoemen welke eigenschappen van de olifantenslurf (of slang) we nabootsen, zodat de biomimicry concreet is, zoals gevraagd bij de pre-proposal.
18. Als projectteam wil ik de modules los kunnen ontwikkelen en testen, zodat we in duo's kunnen werken.
19. Als beoordelaar wil ik een meetbaar succescriterium zien, zodat ik het resultaat objectief kan beoordelen.
## Ontwerpbesluiten
- **Invoer**: hele kratten met microgreens die al geoogst zijn en los in de krat liggen. Oogsten valt buiten de machine.
- **Slurf**: zuigt het product op en beweegt automatisch over de krat om te doseren.
- **Dosering**: voorlopig met terugkoppeling van de weegcellen naar de slurf (minder zuigen of stoppen als de weegbakjes vol raken), tenzij iets anders nodig blijkt. De slurf krijgt dan geen eigen sensor.
- **Cycloon**: scheidt het product van de zuiglucht. Of de cycloon (of het zuigen zelf) de kluitjes voldoende uit elkaar trekt, wordt getest.
- **Erosiepatronen**: vervallen als ontwerpmethode. De verdeling wordt nu gebaseerd op vertakkingen.
- **Verdeelbak**: vertakkingen geïnspireerd op de wet van Murray. De precieze vorm kan eventueel worden gegenereerd met een evolutionair algoritme.
- **Verdeling**: uitgangspunt is een gelijke verdeling over de weegbakjes. Die is nodig als de weegbakjes direct in een verpakkingsbakje storten.
- **Bekende aandachtspunten voor de slurf** (uit de brainstorm): hitte van de zuigende lucht, kiemgroente die aan de binnenkant plakt kiemgroente die in het filter vast blijft zitten, en de zuiglucht moet ook uit het systeem kunnen ontsnappen.
- **Relatie met de eerdere spec**: de verwisselbare, productspecifieke ramp vervalt. De eis per bakje (11 tot 15 gram, zonder uitstekende takjes), het referentieproduct (alfalfa) en de succescriteria blijven gelijk.
## Achtergrond: wat de wet van Murray optimaliseert
De wet van Murray minimaliseert de totale kosten van een vatenstelsel: de pompenergie om bloed door een vat te duwen (dunne vaten geven meer weerstand) plus de energie om het bloedvolume in stand te houden (dikke vaten bevatten meer bloed).
Het optimum is dat de stroom door een vat evenredig is met de straal tot de derde macht.
Bij een vertakking verdeelt de stroom zich daardoor in de verhouding r1³ : r2³: symmetrische vertakkingen verdelen gelijk, asymmetrische ongelijk.
De afleiding geldt voor vloeistofstroming (Poiseuille).
Microgreens die door zwaartekracht of trillen bewegen, gedragen zich als granulair materiaal, dus voor deze machine is Murray een ontwerpprincipe en geen exacte natuurwet.
Een binaire Murray-boom geeft vanzelf 2, 4, 8 of 16 uitgangen.
Dit vraagt nog verder onderzoek.
## Testbesluiten
- **Een goede test meet alleen het externe gedrag**: wat er in de weegbakjes en de verpakkingsbakjes terechtkomt, niet hoe een onderdeel dat intern doet.
- **Hoofdmeetpunt: de weegcellen.** Het gewicht van elk weegbakje wordt over de tijd gelogd. Daaraan is te zien hoe gelijk de verdeelbak verdeelt, en gewichtssprongen laten zien wanneer grote kluitjes binnenkomen.
- **Tweede meetpunt: het gevulde verpakkingsbakje.** Hier worden het eindgewicht (11 tot 15 gram), uitstekende takjes en beschadiging beoordeeld.
- **Ontwarren**: of de cycloon of het zuigen de kluitjes uit elkaar trekt, wordt getest.
- **Succes van het project**: minimaal 80% van de verpakkingsbakjes goedgekeurd, gelijk aan het huidige handwerk.
- **Testmateriaal**: echt product van Growy, zodra dat beschikbaar is.
## Buiten de scope
- Oogsten en snijden van het product.
- Sealen van de bakjes en transport naar een sealmachine.
- Voedselveiligheid (buiten scope volgens het teamoverleg van 23 september).
- Capaciteit en snelheid.
- Kosten (lage prioriteit volgens het teamoverleg).
## Open vragen
- **Combineren of direct storten**: het team is het nog niet eens. Bij direct storten stort elk weegbakje zodra het 11 gram bereikt. Bij combineren kiest een combinatieweger bakjes die samen 11 tot 15 gram wegen, wat meer kans op een goed bakje geeft. De hardware per weegbakje (weegcel en klepje) is in beide gevallen hetzelfde. Als het gewicht van elk bakje wordt gelogd, kan combineren achteraf met dezelfde data worden gesimuleerd.
- **Maximale kluitgrootte**: bij direct storten mag het laatste kluitje plus het product dat nog valt samen niet meer dan ongeveer 4 gram zijn (van net onder 11 naar maximaal 15 gram). Is dat een eis voor het ontwarren, bijvoorbeeld een zwaarste kluitje van ten hoogste ongeveer 2 gram, en testen we dat los door kluitjes op te vangen en te wegen?
- **Moment van storten en te volle weegbakjes**: gaat het klepje open, stort het en gaat het weer dicht, zodat het weegbakje de volgende portie als buffer opvangt? En stopt de slurf als een weegbakje vol is terwijl er nog geen nieuw verpakkingsbakje klaarstaat?
- **Vorm van de machine**: een achthoek of ring (past bij één centrale trechter en combineren, of met een verpakkingsbakje per weegbakje rond de machine) of een rechthoekig grid (past bij een tray met verpakkingsbakjes onder de weegbakjes). Beide opties blijven open.
- **Aantal weegbakjes**: 3x3, 4x4, 2x4 of 8 in een ring. Een binaire Murray-boom past het best bij 2, 4, 8 of 16 uitgangen.
- **Transport na de cycloon**: trillen lijkt het meest geschikt, maar daar is het team het nog niet over eens.
- **Beweging van de slurf**: lijkt het meest op een muscular hydrostat (flexibel, zonder gewrichten), maar kan ook meer op een slang gaan lijken. Een alternatief is een gewone XY-portaalrobot met een zuigslang, waarbij het zuigen het biomimicry-element is.
- **Biomimicry-elementen van de slurf**: welke eigenschappen nemen we specifiek over (zuigen, flexibele vorm, binnenkant tegen plakken)? Meerdere aspecten tellen volgens de opdracht als meerdere biomimicry-elementen.
- **Onderzoek naar de verdeling**: past de wet van Murray als model voor een gelijke verdeling van granulair materiaal, en hoe ziet de fitnessfunctie eruit als we een evolutionair algoritme gebruiken?
- **Volgorde van ontwikkelen**: de slurf komt als laatste. De prioriteit van de cycloon, de verdeelbak en de weegbakjes bespreken we nog.
- **Vragen voor Growy**: hoe worden de verpakkingsbakjes aangeleverd (bepaalt de vorm van de machine), wat zijn de afmetingen van de kratten, en hoe verstrengeld is het geoogste product?
