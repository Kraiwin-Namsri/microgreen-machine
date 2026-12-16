# Compacte printtest van de Y-vertakking

De hoek van 15 graden per tak is behouden op verzoek van de gebruiker.
De uitgangen hebben een binnenstraal van 7,5 mm.
De totale hoogte is 44,45 mm.
De hoogte wijkt af van het doel van 25 mm om ruimte te houden voor de vloeiende splitsing en twee afzonderlijke uitgangen.
Dit is geen bewijs dat 44,45 mm de kleinste mogelijke uitvoering is.

| Grootheid | Waarde |
| --- | ---: |
| Totale hoogte | 44,4526 mm |
| Totale breedte | 36,2071 mm |
| Totale diepte | 23,6132 mm |
| Binnenstraal uitgangen | 7,5 mm |
| Binnendiameter uitgangen | 15 mm |
| Binnenstraal invoer | 10,6066 mm |
| Binnendiameter invoer | 21,2132 mm |
| Wanddikte | 1,2 mm |
| Halve openingshoek | 15 graden |
| Afrondingsstraal | 1,5 mm |
| Referentielengte invoer | 6 mm |
| Lengte eerste overgang | 3 mm |
| Materiaalvolume | 4,0124 cm³ |

De rechte stukken zijn korter gemaakt.
De minimumlengte voor gescheiden uitgangen blijft actief met `outlet_gap = 2 mm`.
De Da Vinci-relatie `r_in = r_end * 2 ^ (1 / alpha)` blijft actief.
De baseline gebruikt `alpha = 2`.
Het ontwerp bevat één materiaalbody, één invoer en twee afzonderlijke open uitgangen.
De volledige parametrische tijdlijn blijft bewerkbaar.

## Controle

Alle tijdlijnitems zijn gezond na volledige herberekening.
Alle 22 schetsen van het onderdeel zijn volledig constrained.
De normale wandoffset is op 418 oppervlakpunten gecontroleerd.
De grootste restfout is kleiner dan 0,000001 mm.
De tangentie is op 288 punten gecontroleerd.
De grootste gemeten hoekafwijking is kleiner dan 0,001 graad.
De spiegelafwijking is kleiner dan 0,00001 mm.

Op 162 horizontale doorsneden is het gezamenlijke vrije oppervlak gemeten.
Dit ligt tussen 99,9866% en 105,5467% van het invoeroppervlak.
De overlap tussen de takken telt hierbij één keer mee.
Een horizontale snede door de schuine takken is groter dan een snede loodrecht op hun hartlijnen.
De splitsing heeft geen sterke vernauwing zoals de oude Junction ellipse.

Afzonderlijke proeven met `alpha = 1.8` en `2.5`, `r_end = 7 mm` en `8 mm`, en `wall = 1 mm` en `1.3 mm` zijn geslaagd.
Na iedere proef zijn de baselinewaarden hersteld.
Na de laatste proef zijn de wand, tangentie, symmetrie en doorsneden opnieuw gecontroleerd.
Andere combinaties zijn niet gevalideerd.

## Printbestanden

`Microgreens_Y_print_test.3mf` bevat de geometrie met expliciete millimetereenheden.
Dit bestand bevat geen slicerinstellingen.
`Microgreens_Y_print_test.stl` bevat dezelfde geometrie en is in millimeters geëxporteerd.
De STL heeft geen ingebouwd eenhedenveld.
`Microgreens_Y_print_test.f3d` bevat het native parametrische ontwerp.

Beide printmeshes hebben 55186 driehoeken.
Elke mesh-rand hoort bij precies twee driehoeken.
De meshes sluiten het materiaalvolume volledig af en hebben geen niet-manifold randen in deze controle.
Het meshvolume wijkt ongeveer 0,13% af van het exacte CAD-volume.
De meshhoogte wijkt minder dan 0,001 mm af van het CAD-model.

De volledige grote versie is bewaard als `origineel-voor-verkleining.f3d`.
`doorsnede.png` toont de binnenruimte als section analysis.
Het printmodel zelf heeft geen permanente uitsnede.
De ruwe controles staan in `meetresultaten.json` en `meshcontrole.json`.

Het exacte materiaalvolume is ongeveer 99% kleiner dan dat van de grote versie.
Dat percentage is geen voorspelling van de printtijd.
Er is geen slicerberekening of fysieke doorstroomproef uitgevoerd.
