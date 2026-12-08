# Verificatie van Microgreens_Y_01

Het native Fusion-ontwerp staat in `Microgreens_Y_01.f3d`.
Het ontwerp is via de actieve Fusion-sessie gebouwd en doorgerekend.
De cloudversie van het oorspronkelijke document is niet opgeslagen.

## Uitvoering

Het lege Part-document is omgezet naar Hybrid om een apart component te kunnen maken.
Het oorspronkelijke hoofdcomponent en Sketch1 zijn behouden.
Het nieuwe component bevat één gesloten materiaalbody met drie open, ringvormige poorten.
Alle vijf nieuwe schetsen zijn volledig constrained.
De tijdlijn bevat native extrudes, een loft, een fillet en een buitenwaartse shell.
Alle tijdlijnitems zijn gezond na de laatste volledige herberekening.

De eerste route met drie verbonden cilinders en een fillet liet een vlakke schouder onder de invoer staan.
Die route is vervangen door een loft van de invoercirkel naar een ellips bij het theoretische knooppunt.
De halve ellipsassen zijn `r_end / cos(theta)` en `r_end`.
De extra parameter `l_transition = 2 * r_end` bepaalt de lengte van deze overgang vóór het knooppunt.
Bij de baseline loopt de cilindrische invoer 120 mm recht door en volgt een overgang van 80 mm.
De referentielengte `l_in` blijft 200 mm.
De overgangsranden zijn afgerond met `r_blend = 5 mm`.
Daarna maakt de shell de wand 2,2 mm naar buiten.
De poortposities blijven gelijk aan de handoff.

## Basismaten

| Maat | Gemeten |
| --- | ---: |
| Binnenstraal invoer | 56,568542 mm |
| Binnendiameter invoer | 113,137085 mm |
| Buitendiameter invoer | 117,537085 mm |
| Binnenstraal uitgangen | 40 mm |
| Binnendiameter uitgangen | 80 mm |
| Buitendiameter uitgangen | 84,4 mm |
| Wanddikte | 2,2 mm |
| Halve openingshoek | 15 graden |
| Dochterlengte | 240 mm |
| Hartafstand uitgangen | 124,233142 mm |

`r_end` is geïnterpreteerd als binnenstraal.
De uitgangen hebben dus een vrije diameter van 80 mm.
De som van de vrije uitgangsoppervlakken is bij `alpha = 2` gelijk aan het vrije invoeroppervlak.

## Regeneratie

Iedere wijziging is afzonderlijk vanuit de baseline getest.
Na iedere proef zijn de oorspronkelijke waarden hersteld.
Alle tien wijzigingen slaagden zonder featurefouten.
De controles omvatten poortmaten, poortnormalen, één materiaalbody, schetsconstraints, symmetrie en normale wandoffsets op twintig vlakmonsters per proef.

| Parameter | Geteste waarden |
| --- | --- |
| alpha | 1,8 en 2,5 |
| r_end | 30 en 45 mm |
| theta | 10 en 20 graden |
| wall | 1,5 en 3 mm |
| l_out_base | 300 mm |
| r_blend | 6 mm |

Bij `theta = 10 deg` wordt `l_out` automatisch 271,813967 mm.
De uitgangsstraal blijft bij veranderingen van alpha gelijk.
Bij veranderingen van wall blijven de binnenmaten gelijk.

## Aanvullende baselinecontrole

De wandoffset is op 156 oppervlakpunten gecontroleerd.
De grootste afwijking van de verwachte normale offset was kleiner dan 0,000001 mm.
De spiegelcontrole op deze oppervlakpunten gaf eveneens minder dan 0,000001 mm afwijking.
De tangentie is op 90 punten langs niet-terminale overgangsranden gecontroleerd.
De grootste hoekafwijking was kleiner dan 0,000001 graad.
Deze controles vallen ruim binnen de maatcontrolegrens van 0,01 mm.
Alleen de drie ringvormige poortvlakken zijn vlak.
Er zijn geen vlakke schouders in de overgang overgebleven.

De controles zijn steekproeven op exacte BRep-oppervlakken, aangevuld met feature health en de geldige solid uit de Fusion-kernel.
Er is geen aparte, exhaustieve zelfdoorsnijdingsanalyse uitgevoerd.
Niet-geteste combinaties van parameters zijn niet gevalideerd.
De extra parameter `input_validity` controleert de geldigheidsvoorwaarden met native expressies.
De waarde is 1 bij geldige invoer.
De parameter `l_transition` gebruikt daarom `2 * r_end * input_validity`.
Dertien grensproeven bevestigden de verwachte geldigheid of ongeldigheid van deze expressie.
Fusion kan bij ongeldige expressies de laatst geldige geometrie blijven tonen.
Controleer daarom de parameterexpressies en niet alleen de feature health.
Hanteer de geldigheidsvoorwaarden uit de handoff en controleer de feature health na andere wijzigingen.
Het ontwerp bewijst niet dat microgreens zonder blokkade doorstromen.
Daarvoor is een fysiek prototype of een afzonderlijke deeltjesstudie nodig.

## Inspectie

`doorsnede.png` toont de binnenovergang in het XZ-vlak.
`model.png` toont het volledige onderdeel.
`uitgangen.png` toont beide open uitgangen.
De opgeslagen section analysis heet `Lumen_XZ_inspection`.
Deze analyse staat uit in de standaardweergave.
Het model heeft geen permanente uitsnede.
De ruwe meetwaarden staan in `meetresultaten.json`.
