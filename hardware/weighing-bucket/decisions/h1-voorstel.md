# Fases en voorstel H1-scharnier

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

## 1. De fases

| Fase | Inhoud | Status |
| --- | --- | --- |
| A - coupons | Testbanken R1-H, R1-V, R1-I, R1-C modelleren en printen | CAD klaar; nog niet geprint |
| B - fits kiezen | Coupons testen, `phase-b-results.json` invullen, parameters toepassen | Script klaar; wacht op jouw tests |
| A/B - H1 | Representatief scharnier: kort buisstuk, 2 lagers, M3-pivots, spacers, insert-verbinding, stukje bandlip. Printen na de fitkeuze, dan testen en vastleggen in B | **Nu: modelleren, fits PENDING** |
| Spec-update | Revision 7 met gekozen fits, exacte pivot-stack en H1-resultaat | Na B |
| **C - volledige bucket** | Band, twee deuren, linkage, servo, load cell, bewegingscontrole, printmeshes. Aparte sessie | Na B en Revision 7 |
| Validatie (§8) | Producttests, weegtests, cycli. Daarna de softwarespec | Na C |

## 2. Waarom H1 eerst een keuze nodig heeft

De stack is: kop → spacer → binnenring → spacer → insert-vlak. Kop en insert zitten dus aan twee kanten van het lager. Als het lager in het buiseinde zit, moet het vaste insert-deel **tussen** de buis en het lager zitten. Dat is precies het feasibility flag uit §6: een vaste tab tussen de wang en een losse knokkel met het lager. De deur verbindt de knokkel met de rest via een brug om de tab heen. H1 kan dit niet ontwijken. Daarom stel ik voor dat H1 meteen deze oplossing in het klein test.

![figure 1](assets/h1-voorstel/fig-01.png)

Axiale stack, buiten = rechts

![figure 2](assets/h1-voorstel/fig-02.png)

De brug blijft in de onderste helft over 0-50°; de tab blijft in de bovenste helft

## 3. Voorstel (alles Suggested)

| Stuk | Vorm | Print |
| --- | --- | --- |
| H1-MOV | Hoofdbuis Ø12/Ø6, 30 lang, met plaatstuk 2,4 × 22 als hendel. Aan beide einden: spleet 0,4, brug (r 5,4-8, sector 180-315° plus de plaat), knokkel 5 met lagerzitting (schouder 1 binnen, afschuining 0,4, profiel uit `bearing_seat_profile`) | Als de deur: buitenvlak plaat op het bed, as 6,0 boven het bed, geen support |
| H1-FIX | Twee tabs 9 dik met insert-boss Ø10 en arm 8 breed, verbonden door een bandwand-stuk 2,4 met holle lip (r 6,5-8,9, sector 10-67°, spleet 0,5) | As verticaal; onderste tab op het bed. **Support alleen onder de bovenste tab** (binnenvlak, geen contactvlak) |
| H1-SP1…4 | Spacers ID `m3_clearance_dia`, OD 4,6: 2 × 1,4 (binnen), 2 × 1,0 (buiten). Met breekbaar labellipje | Plat |
| Hardware | 2 lagers 3×8×4, 2 × M3 × 12, 2 M3-inserts |  |

Alle fitmaten komen uit de Phase B-parameters. Het buildscript leest ze in, net als R1. Bij `flat-top` worden de crush-ribs onderdrukt. Spacer-OD 4,6 is PENDING tot jij de seal-ID meet.

**Wat H1 niet nabootst:** de wang en de weg van de tab naar de band. In het echte lichaam moet de tab om de wang heen naar de band (boven Z = 95). Dat los ik op in fase C.

**Vraag:** akkoord met dit voorstel (tab tussen buis en knokkel, brug onder, FIX met support)? Of wil je eerst optie (b) uit de spec zien: lager in de tab, insert in de deur?
