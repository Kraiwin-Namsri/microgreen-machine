# Spec: portioneermachine met slurf, Da Vinci-vertakking en weegbakjes

Spec voor het proof of concept van de portioneermachine voor Growy, versie met slurf, Da Vinci-vertakking en weegbakjes.
Gebaseerd op de brainstorm van half oktober en een grilling-sessie op 15 oktober.
Deze spec vervangt de [Spec: portioneermachine met slurf, cycloon en Murray-verdeling](history/spec-v2-cyclone-murray.md) van 30 september.
De belangrijkste wijzigingen: de cycloon vervalt, de wet van Murray wordt vervangen door de regel van Da Vinci, en we storten eerst direct zonder combineren (SSP).
## Probleemstelling
Growy verpakt microgreens en kruiden in kleine kartonnen bakjes met minimaal 11 gram product, omdat dat gewicht op de verpakking staat.
Dat gebeurt nu met de hand, en ongeveer 20% van de bakjes moet worden nagewerkt, vooral door afwijkend gewicht en uitstekende takjes.
Growy wil een machine die simpel en robuust is, lang meegaat, weinig energie gebruikt, zo min mogelijk AI nodig heeft en uit ethisch verkrijgbare onderdelen bestaat.
## Oplossing
Een machine die een hele krat geoogste microgreens verwerkt tot gevulde bakjes, zonder het product te grijpen.
Leidend principe: zo simpel mogelijk beginnen, en pas ingrijpen als een failure mode zich echt voordoet.
1. **Krat op weegcel**: de operator zet een hele krat met losse microgreens in de machine. Een weegcel onder de krat meet hoeveel product eruit gaat.
2. **Slurf op XYZ-portaal**: een zuigslang met lage, continue zuigkracht beweegt over de krat en zuigt laag voor laag op. De lage zuigkracht trekt de plukjes voldoende uit elkaar (getest met een stofzuiger).
3. **Expansiekamer**: een brede kamer waarin de luchtsnelheid zo laag wordt dat het product uitvalt. Gaas bovenin dient alleen als vangnet.
4. **Passieve tuimelklep**: onder de kamer, met een instelbaar contragewicht. Stort een portie van ongeveer 4 gram in de vertakking.
5. **Da Vinci-vertakking**: verdeelt het product door zwaartekracht gelijk over 4 uitgangen in een 2 x 2-opstelling.
6. **Weegbakjes**: 4 weegbakjes, elk met een weegcel en een klepje.
7. **Opzetstuk**: een 3D-geprinte uitlooptrechter onder elk weegbakje, specifiek per verpakkingstype.
8. **Verpakkingsbakje**: een verpakkingsbakje per weegbakje.
## Ontwerpbesluiten
### Slurf en portaal
- **Beweging**: een XYZ-portaal met een zuigslang, geen zachte robot. Dit is de simpelste optie.
- **Zuiging**: continu en laag. Er wordt niet aan- en uitgeschakeld.
- **Hoogte**: in eerste instantie vaste lagen. De afstand tot het product wordt berekend met de formule van Schulz et al. en afgesteld met een test.
- **Later regelen**: de weegcel onder de krat staat er vanaf het begin, zodat de hoogte later met software geregeld kan worden op de aanvoer.
- **Ontwarren**: geen aparte module. Uitgangspunt is dat de slurf met lage zuigkracht klein genoeg doseert.
### Afscheider en tuimelklep
- **Afscheider**: een expansiekamer in plaats van een cycloon of zeef. Zo raakt het product het gaas nauwelijks en kan er niets in een filter vast komen te zitten.
- **Afmeting van de kamer**: de luchtsnelheid in de kamer moet onder de valsnelheid van een plukje microgreens liggen. De valsnelheid wordt gemeten met een valtest.
- **Tuimelklep**: werkt als een trickle valve onder een industriële cycloon. De onderdruk houdt de klep dicht, het product hoopt zich op, en zodra het gewicht wint van de onderdruk en het contragewicht valt de klep open. Daarna valt hij weer dicht. Er is geen aandrijving nodig.
- **Portie**: om mee te beginnen ongeveer 4 gram per keer, dus ongeveer 1 gram per weegbakje. Instelbaar via het contragewicht.
### Vertakking
- **Biologisch model**: de regel van Da Vinci voor de vertakkingen van een boom. De som van de doorsneden van de takken is gelijk aan de doorsnede van de stam.
- **Waarom Da Vinci**: bij gelijke doorsnede blijft de stroomsnelheid in het hele stelsel ongeveer gelijk. Dat past beter bij granulair materiaal dan de wet van Murray, die is afgeleid voor vloeistofstroming.
- **Aantal uitgangen**: 4, in 2 symmetrische niveaus. Uitbreiden naar meer kan later.
- **Opstelling**: 2 x 2 rond het midden, met een ruimtelijke vertakking. De weegbakjes liggen dicht bij elkaar, zodat SSP later met één gezamenlijke trechter kan.
- **Maatgevend**: de smalste tak. Die moet breed genoeg zijn om brugvorming te voorkomen, zodat plukjes geen boog over de opening vormen en de stroom blokkeren. Vanuit die maat wordt via Da Vinci teruggerekend naar de stam.
- **Breedte bepalen**: met een valtest door 3D-geprinte buizen van verschillende diameter. De kleinste diameter waarbij plukjes nooit blijven hangen, plus een marge.
- **Transport**: alleen zwaartekracht, met steile en gladde kanalen. Een plek voor een trilmotor wordt in het ontwerp meegenomen als optie.
### Weegbakjes en opzetstuk
- **Weegbakje**: weegcel en klepje. De inhoud is ongeveer die van een vol Growy-bakje (ongeveer 0,35 liter), zodat ook 15 gram van een volumineus product zoals dille past.
- **Moment van storten**: het klepje gaat open als het weegbakje 11 gram of meer weegt en er een verpakkingsbakje onder staat. Na een vaste tijd gaat het weer dicht. Het weegbakje vangt intussen de volgende portie op als buffer.
- **Detectie van het verpakkingsbakje**: een eenvoudige sensor per positie, zoals een microswitch of een IR-sensor.
- **Opzetstuk**: een 3D-geprinte, wisselbare uitlooptrechter per verpakkingstype. De vertakking en de weegbakjes blijven standaard. Aandachtspunt bij Growy: de opening is 62 x 175 mm, met een omgevouwen seal-rand van 8 mm waar geen product op mag komen.
### Combineren (SSP)
- **Eerst direct storten**: elk weegbakje stort in zijn eigen verpakkingsbakje. Er wordt nog niet gecombineerd.
- **SSP als kleine ingreep**: combineren is een subset selection problem. Omdat de weegbakjes al een weegcel en klepje hebben en in een 2 x 2-opstelling liggen, is SSP later alleen een ander opzetstuk (één gezamenlijke trechter) plus software.
- **Trigger**: minder dan 80% goede verpakkingsbakjes in de modus direct storten. De gelogde spreiding tussen de weegbakjes verklaart waarom. Een precieze grens op de spreiding wordt nu nog niet vastgelegd.
- **Eerst simuleren**: voordat SSP wordt gebouwd, wordt het gesimuleerd op de gelogde data van het direct storten.
### Besturing en logging
- **Eén microcontroller**: bijvoorbeeld een ESP32 of Arduino met HX711-versterkers. Die stuurt alles aan: 5 weegcellen, 4 klepjes, 4 sensoren voor verpakkingsbakjes en de assen van het portaal.
- **Logging**: alle gewichten met een tijdstempel naar CSV op een laptop. Eén klok voor alle data, zodat vertraging en spreiding te meten zijn.
- **Modulair**: elke module heeft een eigen stekker en een eigen stuk code, zodat duo's los kunnen ontwikkelen.
## Failure modes en bijbehorende ingrepen
We bouwen eerst de simpelste versie. Bij elke bekende failure mode ligt al een kleine ingreep klaar.
- **Tegenstroom bij de tuimelklep** (lucht die via de vertakking terugstroomt en product terugblaast): een dubbele klep (sluis).
- **Product blijft hangen in de vertakking**: een trilmotor op het vertakkingselement.
- **Te veel spreiding tussen de weegbakjes**: SSP.
- **Aanvoer schommelt per laag**: de hoogte regelen op de weegcel van de krat.
## Known unknown: vertraging en stoppen van de aanvoer
Tussen het opzuigen en de aankomst in het weegbakje zit een vertraging.
Er kan dus nog veel product in het systeem zitten als de weegbakjes vol raken, waardoor de slurf direct omhoog laten gaan niet meteen helpt.
Uitgangspunt: de slurf blijft staan als de weegbakjes vol zijn. Bij continue zuiging zuigt hij een kuil en verliest hij vanzelf contact met het product.
De hoeveelheid product in het systeem is te meten: het gewicht dat uit de krat is gegaan min de som van de weegbakjes.
Als dit een failure mode blijkt, zijn er meerdere knoppen:
- de slurf sneller omhoog laten reageren;
- de weegbakjes sneller laten legen;
- het aantal vertakkingen verhogen;
- de aanvoer langzamer maken.
Mogelijk is stoppen helemaal niet nodig als de weegbakjes snel genoeg legen.
## Biomimicry
- **Olifantenslurf**: de afstand tussen de mond en het product volgens de formule van Schulz et al., zuigen zonder het product te beschadigen, en de vorm van de mond.
- **Boom**: de regel van Da Vinci voor de vertakking.
## Testbesluiten
- **Een goede test meet alleen het externe gedrag**: wat er in de weegbakjes en de verpakkingsbakjes terechtkomt.
- **Hoofdmeetpunt**: de weegcellen van de weegbakjes, gelogd over de tijd. Daaraan is te zien hoe gelijk de vertakking verdeelt.
- **Weegcel onder de krat**: meet de aanvoer en de hoeveelheid product in het systeem.
- **Tweede meetpunt**: het gevulde verpakkingsbakje. Eindgewicht (11 tot 15 gram), uitstekende takjes en beschadiging.
- **Valtest buizen**: bepaalt de breedte van de smalste tak.
- **Valtest plukjes**: bepaalt de valsnelheid, en daarmee de afmeting van de expansiekamer.
- **Zuigtest slurf**: hoeveelheid opgezogen product bij verschillende hoogtes.
- **Succes van het project**: minimaal 80% van de verpakkingsbakjes in één keer goedgekeurd, gelijk aan het huidige handwerk.
- **Testmateriaal**: echt product van Growy.
## Volgorde van ontwikkelen
1. **Eén weegbakje**: een enkel weegbakje vult één verpakkingsbakje, met de hand gevoed. Growy heeft vooral een probleem met verpakken, dus we testen eerst of dit werkt.
2. **Vertakking met vier weegbakjes**: pas als het enkele weegbakje werkt, bouwen we er vier onder de vertakking. Dan kan de verdeling getest worden door met de hand product bovenin te strooien. Dit is de kern van het proof of concept.
3. **Afscheider met tuimelklep.**
4. **Slurf met portaal** als laatste.
Het duo voor de slurf kan wel meteen beginnen met de losse zuigtest, omdat die onafhankelijk is van de rest.
## Buiten de scope
- Oogsten en snijden van het product.
- Sealen van de bakjes en transport naar een sealmachine.
- Voedselveiligheid.
- Capaciteit en snelheid.
- Kosten.
## Open vragen
- **Afmetingen van de krat**: nog onbekend. Voorlopig uitgaan van een Euronorm-krat van 600 x 400 mm voor het bereik van het portaal.
- **Aanlevering van lege bakjes**: hoe levert Growy de lege verpakkingsbakjes aan (los of in een tray)? Dit bepaalt de vorm van het opzetstuk.
- **Uitbreiden naar meer uitgangen**: pas als de eerste tests daar aanleiding toe geven.
