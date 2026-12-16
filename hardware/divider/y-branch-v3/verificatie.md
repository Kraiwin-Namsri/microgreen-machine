# Verificatie van de gecorrigeerde Y-vertakking

De gecorrigeerde versie is opgeslagen in het actieve Fusion-document `Vertakking v3`.
Het native bestand is `Microgreens_Y_01.f3d`.
De eerdere oplevering staat in `vorige-versie`.

## Correctie van de vrije doorsnede

De oude Junction ellipse gaf bij het knooppunt ongeveer 52% van het vrije invoeroppervlak door.
De oude overgang hield onvoldoende rekening met de overlap tussen de dochtertakken.

De nieuwe Junction ellipse heeft halve assen `r_in / sqrt(cos(theta))` en `r_in * sqrt(cos(theta))`.
Het nominale oppervlak van die ellips is daardoor exact `PI * r_in ^ 2`.
Twee native lofts verdelen deze doorsnede geleidelijk over de twee uitgangen.
Acht parametrische doorsneden per tak regelen de vorm van de overgang.
De profielmaten houden rekening met het gezamenlijke vrije oppervlak van de overlappende ellipsen.
De overlap telt één keer mee.
De laatste profielen sluiten aan op de nominale ronde uitgangen.
De rechte invoer sluit tangentieel aan op de eerste loft.
De knoop, de aansluiting bij de invoer en de aansluitingen op de uitgangen hebben afzonderlijke native afrondingen met `r_blend`.
Daarna maakt een buitenwaartse shell de constante wand.

Bij `alpha = 2` is de oppervlakteverdeling ongeveer constant door de gehele overgang.
Bij andere waarden van alpha zijn de poortoppervlakken volgens de gekozen exponent verschillend.
De overgang verloopt dan geleidelijk tussen die poortmaten.
Een constant oppervlak door het hele onderdeel is voor die andere exponenten niet opgelegd.

## Meting van de vrije doorsnede

De positieve BRep van de binnenruimte is vóór de shell gekopieerd voor tijdelijke metingen.
De eindgeometrie zelf bestaat volledig uit native parametrische features.
Er is geen vaste tijdelijke BRep als eindbody ingevoegd.

Er zijn 213 horizontale sneden gemeten, grotendeels met een stap van 2 mm.
De laatste snede ligt boven de eerste uitgangsrand, zodat het eindvlak de meting niet afsnijdt.
De twee losse doorsneden na de splitsing zijn bij elkaar opgeteld.

| Grootheid | Gemeten |
| --- | ---: |
| Vrij invoeroppervlak | 10053,096491 mm² |
| Kleinste gemeten vrije doorsnede | 10052,463416 mm² |
| Kleinste doorsnede ten opzichte van de invoer | 99,9937% |
| Grootste gemeten vrije doorsnede | 10517,238066 mm² |
| Grootste doorsnede ten opzichte van de invoer | 104,6169% |

De oorspronkelijke vernauwing is daarmee verwijderd.
Horizontale sneden door schuine cilindrische takken zijn groter dan sneden loodrecht op hun hartlijnen.
Bij 15 graden is die geometrische factor `1 / cos(theta)`, ongeveer 1,0353.
De lokale afrondingen geven daarnaast een kleine oppervlaktevariatie.
De normale poortoppervlakken blijven bij `alpha = 2` exact in de verhouding één invoer tegenover twee gelijke uitgangen.
De gemeten range is een steekproef van de CAD-geometrie en geen stromingsberekening.

## Maten en wand

| Maat | Baseline |
| --- | ---: |
| Binnenstraal invoer | 56,568542 mm |
| Binnendiameter invoer | 113,137085 mm |
| Binnenstraal per uitgang | 40 mm |
| Binnendiameter per uitgang | 80 mm |
| Wanddikte | 2,2 mm |
| Halve openingshoek | 15 graden |
| Dochterlengte | 240 mm |
| Afrondingsstraal | 5 mm |

`r_end` blijft een binnenstraal.
De oorspronkelijke parameters en de poortposities zijn behouden.
Het onderdeel bevat één gesloten materiaalbody en drie open ringvormige poorten.
Alle 22 nieuwe schetsen zijn volledig constrained.
Alle tijdlijnitems zijn gezond na de laatste volledige herberekening.

De wandoffset is op 354 oppervlakpunten gecontroleerd.
De grootste numerieke afwijking van de normale wandoffset is kleiner dan 0,000001 mm.
De spiegelcontrole op deze punten geeft minder dan 0,00001 mm afwijking.
De tangentie is op 240 punten langs niet-terminale overgangsranden gecontroleerd.
De grootste gemeten hoekafwijking is ongeveer 0,000286 graad.

## Regeneratie

Iedere wijziging is afzonderlijk vanuit de baseline getest.
Alle tien voorgeschreven parameterwijzigingen zijn geslaagd.
De controles omvatten feature health, poortmaten, poortnormalen, één solid, schetsconstraints, symmetrie en normale wandoffsets.
De baseline is daarna hersteld en opnieuw gecontroleerd.

| Parameter | Geteste waarden |
| --- | --- |
| alpha | 1,8 en 2,5 |
| r_end | 30 en 45 mm |
| theta | 10 en 20 graden |
| wall | 1,5 en 3 mm |
| l_out_base | 300 mm |
| r_blend | 6 mm |

Bij 10 graden wordt de dochterlengte automatisch 271,813967 mm.
Er is ook een aanvullende tangentieproef uitgevoerd voor zeven wijzigingen van hoek, exponent, eindstraal en afronding.
Na iedere proef is de baseline hersteld.
De grootste hoekafwijking in die aanvullende proeven blijft kleiner dan 0,0004 graad.
Hiermee is specifiek gecontroleerd dat de kleine knik niet terugkomt na regeneratie.

## Bestanden en beperkingen

`doorsnede.png` toont de brede binnenovergang in het XZ-vlak.
`model.png` toont het complete onderdeel.
`uitgangen.png` toont de open uitgangen.
De opgeslagen section analysis heet `Lumen_XZ_inspection`.
Deze analyse staat uit in de standaardweergave.
Het onderdeel heeft geen permanente uitsnede.

De meetwaarden staan in `meetresultaten.json`.
Het native archief is gecontroleerd op leesbare inhoud en integriteit.
Niet-geteste parametercombinaties zijn niet gevalideerd.
De bestaande parameter `input_validity` blijft behouden.
Fusion kan bij een ongeldige expressie de laatst geldige geometrie blijven tonen.
Controleer daarom ook de parameterexpressies na andere wijzigingen.
De controles bewijzen niet dat microgreens zonder blokkade doorstromen.
Daarvoor is een fysiek prototype of een aparte deeltjesstudie nodig.
