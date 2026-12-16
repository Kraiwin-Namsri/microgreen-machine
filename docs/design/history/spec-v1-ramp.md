# Spec: proof of concept portioneermachine met productspecifieke ramp

> **Superseded:** replaced by [spec v2](spec-v2-cyclone-murray.md) and then by [spec v3](../spec-v3-davinci.md).

Spec voor het proof of concept van de portioneermachine voor Growy.
Gebaseerd op de brainstorms "Plinko-erosieramp" en "Concept: generieke machine met productspecifieke ramp".
## Probleemstelling
Growy verpakt kruiden en microgreens in kleine kartonnen bakjes met minimaal 11 gram product, omdat dat gewicht op de verpakking staat.
Dat gebeurt nu met de hand, en ongeveer 20% van de bakjes moet worden nagewerkt, vooral door afwijkend gewicht en uitstekende takjes.
Bij een partij van 1500 bakjes peterselie is dat veel handwerk.
Een eerder automatiseringsproject strandde: het was duur, bestond uit veel onderdelen die getraind moesten worden (camera vision, repetitieve robotbewegingen) en was daardoor niet zelfstandig.
Een robotarm plette bijvoorbeeld bakjes als die niet precies op hun plek stonden.
Bestaande portioneer- en verpakkingsrobots voor basilicum en microgreens grijpen het product, en dat schaalt slecht: je kunt niet parallel werken door alleen extra grijpers toe te voegen.
Growy wil een machine die simpel en robuust is, lang meegaat, weinig energie gebruikt, zo min mogelijk AI nodig heeft en uit ethisch verkrijgbare onderdelen bestaat.
## Oplossing
Een generieke portioneermachine met een productspecifieke, passieve ramp.
Het product (alfalfa als referentie) wordt uit een krat aangevoerd, valt eventueel in kluitjes over een trillende ramp en wordt daardoor verdeeld over een aantal weegbakjes.
De vorm, het materiaal en de adhesie van de ramp bepalen hoe de weegbakjes vullen.
De verdeling is bewust niet uniform, zodat de weegbakjes op verschillende momenten verschillende deelgewichten hebben.
Een combinatieweger kiest een combinatie van weegbakjes die samen tussen 11 en 15 gram weegt, opent die bakjes en stort de inhoud via een trechter in het verpakkingsbakje.
Voor een ander product wissel je alleen de ramp; de rest van de machine blijft gelijk.
De ramp is ontworpen met simulaties, geïnspireerd op erosiepatronen en gezocht naar een passend biologisch model.
## User stories
1. Als Growy wil ik dat elk verpakkingsbakje minimaal 11 gram product bevat, zodat het gewicht op de verpakking klopt.
2. Als Growy wil ik dat een bakje niet meer dan 15 gram bevat, zodat ik geen product weggeef.
3. Als Growy wil ik dat er geen takjes uit het bakje steken, zodat het bakje zonder nawerk gesealed kan worden.
4. Als Growy wil ik dat minimaal 80% van de bakjes in één keer goed is, zodat de machine minstens zo goed presteert als handwerk.
5. Als Growy wil ik dat het product niet beschadigd raakt, zodat het er in de supermarkt vers uitziet.
6. Als Growy wil ik een machine met weinig onderdelen, zodat er weinig kapot kan gaan.
7. Als Growy wil ik een machine die zonder training of camera vision werkt, zodat hij zelfstandig kan draaien.
8. Als Growy wil ik dat de machine weinig energie gebruikt, zodat hij past bij mijn duurzaamheidsdoelen.
9. Als Growy wil ik dat de machine uit ethisch verkrijgbare onderdelen bestaat, zodat ik hem kan verantwoorden.
10. Als Growy wil ik dat de machine lang meegaat, zodat de investering zich terugverdient.
11. Als Growy wil ik dat de machine meerdere producten aankan door alleen de ramp te wisselen, zodat ik niet per product een nieuwe machine nodig heb.
12. Als Growy wil ik dat de machine materiaal aankan zoals het uit mijn oogst komt, zodat ik mijn oogstproces niet hoef aan te passen.
13. Als Growy wil ik dat product dat niet in een goede combinatie past niet verloren gaat, zodat ik geen oogst verspil.
14. Als Growy wil ik dat de machine later sneller kan worden gemaakt, zodat hij mee kan groeien met mijn productie.
15. Als operator wil ik een krat product in de machine kunnen storten, zodat ik niet met de hand hoef te portioneren.
16. Als operator wil ik lege verpakkingsbakjes eenvoudig onder de trechter kunnen zetten, zodat het vullen doorloopt.
17. Als operator wil ik de ramp snel en zonder gereedschap kunnen wisselen, zodat ik snel van product kan wisselen.
18. Als operator wil ik zien wanneer een bakje gevuld is, zodat ik het kan doorzetten naar het sealen.
19. Als operator wil ik weten wanneer de machine vastloopt of te weinig aanvoer heeft, zodat ik op tijd kan ingrijpen.
20. Als operator wil ik dat de machine eenvoudig schoon te maken is, zodat hij bruikbaar blijft voor voedsel.
21. Als onderhoudsmonteur wil ik dat onderdelen standaard en vervangbaar zijn, zodat reparaties snel en goedkoop zijn.
22. Als projectteam wil ik per rampvariant de vulsnelheid van elk weegbakje over de tijd vastleggen, zodat ik kan aantonen dat de vorm van de ramp de vulling stuurt.
23. Als projectteam wil ik de gemeten vulling vergelijken met de simulatie, zodat ik mijn ontwerpmethode kan valideren.
24. Als projectteam wil ik meerdere rampvarianten kunnen maken en testen, zodat ik vorm, materiaal en adhesie kan vergelijken.
25. Als projectteam wil ik de rampvarianten goedkoop kunnen produceren, zodat ik snel kan itereren.
26. Als projectteam wil ik per testrun het eindgewicht van elk verpakkingsbakje registreren, zodat ik het percentage goedgekeurde bakjes kan berekenen.
27. Als projectteam wil ik per testrun uitstekende takjes en beschadiging beoordelen, zodat ik ook die afkeurredenen meeneem.
28. Als projectteam wil ik weten of kluitjes op de ramp voldoende uit elkaar vallen, zodat ik kan beslissen of een aparte ontwarmodule nodig is.
29. Als projectteam wil ik de gewichtssprongen in de weegdata kunnen herkennen, zodat ik zie wanneer grote kluitjes in een weegbakje vallen.
30. Als projectteam wil ik de data van de combinatieweger gebruiken om de ramp bij te sturen, zodat elke volgende variant beter presteert.
31. Als projectteam wil ik de passieve verdeling kunnen onderbouwen met een biologisch model, zodat het ontwerp past binnen de minor biomimicry.
32. Als projectteam wil ik de afweging tussen actief en passief expliciet maken, zodat ik mijn ontwerpkeuzes kan verantwoorden.
33. Als projectteam wil ik testen met echt materiaal van Growy, zodat mijn resultaten representatief zijn.
34. Als projectteam wil ik weten wat Growy's invoer en sealproces zijn, zodat de machine erop aansluit.
35. Als beoordelaar wil ik een meetbaar succescriterium voor het proof of concept zien, zodat ik het resultaat objectief kan beoordelen.
## Ontwerpbesluiten
- **Machineonderdelen**: invoer, ontwarren (optioneel), aanvoer, verdelen (passieve ramp), wegen (combinatieweger), lossen in het verpakkingsbakje.
- **Referentieproduct**: alfalfa. Andere microgreens moeten ook kunnen, omdat we verwachten dat ze weinig verschillen. Kruiden zoals peterselie en basilicum zijn geen ontwerpdoel voor het proof of concept.
- **Eis per bakje**: minimaal 11 gram, maximaal 15 gram, zonder uitstekende takjes.
- **Definitie van passief**: een vaste vorm, waarbij constante energie zoals trillen en zwaartekracht mag. Mechanische terugkoppeling (bijv. contragewicht) telt als passieve tussenvorm.
- **Verdeling**: passief via de ramp, en bewust niet uniform. Als alle weegbakjes tegelijk vol zijn, moeten ze ook tegelijk open, en dan zijn er geen combinaties te maken.
- **Ramp**: productspecifiek en verwisselbaar op een generieke machine. Vorm, materiaal en adhesie zijn de ontwerpvariabelen. De vorm wordt ontworpen met simulaties op basis van erosiepatronen.
- **Wegen**: een combinatieweger met weegcellen en een eenvoudige besturing die een combinatie van weegbakjes kiest die samen tussen 11 en 15 gram weegt. Dit is het enige actieve, elektronische onderdeel.
- **Afgewezen alternatief voor wegen**: een mechanische kiepbak die bij 11 gram vanzelf opent. Het moment van openen is lastig te beheersen (het ene bakje kiept bij 11 gram, het andere bij 13), en op deze schaal is hij fysiek moeilijk te maken.
- **Ontwarren**: waarschijnlijk hoeft het product niet volledig uit elkaar. Kluitjes die over de ramp rollen, vallen mogelijk al genoeg uit elkaar. Kandidaten voor een aparte ontwarmodule als dat nodig blijkt: een draaiende trommel met luchtstroom, een cycloon (zoals in een Dyson-stofzuiger), kaarden, een trilzeef of water.
- **Koppeling ramp - combinatieweger**: de ramp levert het materiaal aan de weegbakjes, de combinatieweger levert meetdata terug waarmee de volgende rampvariant wordt ontworpen.
## Testbesluiten
- **Een goede test meet alleen het externe gedrag van de machine**: wat er in de weegbakjes en in het verpakkingsbakje terechtkomt, niet hoe een onderdeel dat intern doet.
- **Hoofdmeetpunt: de weegcellen van de combinatieweger.** Per rampvariant wordt de vulsnelheid van elk weegbakje over de tijd vastgelegd. Dit bewijst het proof of concept: de vorm van de ramp stuurt de vulling. Het meetpunt bestaat al en kost niets extra.
- **Tweede meetpunt: het gevulde verpakkingsbakje.** Hier worden het eindgewicht (11 tot 15 gram), uitstekende takjes en beschadiging beoordeeld.
- **Ontwarren en aanvoer worden niet apart gemeten.** Als die niet goed werken, is dat terug te zien in de vulsnelheden, bijvoorbeeld als gewichtssprongen door grote kluitjes.
- **Succes van het proof of concept**: aantonen dat verschillende rampvarianten meetbaar verschillende, voorspelbare vulpatronen over de weegbakjes geven.
- **Succes van het project**: minimaal 80% van de verpakkingsbakjes goedgekeurd, gelijk aan het huidige handwerk.
- **Testmateriaal**: echt product van Growy, zodra dat beschikbaar is.
## Buiten de scope
- Sealen van de bakjes.
- Transport van de bakjes naar een sealmachine.
- Oogsten en snijden van het product.
- Voedselveiligheid (buiten scope volgens het teamoverleg van 23 september).
- Capaciteit en snelheid. Die komen na het proof of concept, en opschalen lijkt relatief eenvoudig.
- Kosten (lage prioriteit volgens het teamoverleg).
- Kwaliteitscontrole als extra functie (door Growy genoemd als optionele toevoeging).
- Bestuiving (door Growy genoemd als apart probleem).
## Verdere notities
Open vragen die nog beslist moeten worden:
- **Biologisch model voor de verdeling**: erosiepatronen (geologisch, wel bruikbaar als ontwerpmethode), vertakkingen volgens de wet van Murray (bladnerven, bloedvaten), overloop volgens het verdringingsprincipe van mieren, of een combinatie.
- **Aparte ontwarmodule**: nodig, of doet de ramp genoeg? Voorstel: eerst zonder module testen.
- **Te volle weegbakjes** (boven 15 gram): recirculatie naar de invoer, een klepje per weegbakje (actief), of overloop naar een buurbakje (passief).
- **Aantal weegbakjes**: 4, 6 of 8 of meer. Met 6 zijn er 35 combinaties van 2 of 3 bakjes.
- **Uitvoering van de verwisselbare ramp**: de hele ramp als wisselstuk, een vast frame met (3D-geprinte) inzetplaten, of verstelbare pinnen.
- **Aantal testbakjes per run** om het percentage goedgekeurde bakjes betrouwbaar te bepalen.
- **Van weegbakje naar verpakkingsbakje**: een centrale trechter, eventueel met een trilmoment of aandrukker tegen uitstekende takjes.
- **Vragen voor Growy** (invoer, mate van verstrengeling, sealmachine, afmetingen van de bakjes, testmateriaal): zie de taak Bezoek Growy.
