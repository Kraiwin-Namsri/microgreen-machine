# Fout 1: printrichting body

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Dit gaat over één verbinding: het **interfaceblok** op de body, waar de RearBracket aan vastschroeft.
Via dat blok hangt de hele bucket aan de load cell.
Het blok steekt nu 12 mm boven de bandrand uit, en daardoor print de body verkeerd.
Alle beelden komen uit het Fusion-model.

## Gebouwd: richting E staat in het model

Je koos richting E. Die staat nu in `build_phase_c.py` en in het model (volledige rebuild).
Timeline gezond, joints geldig, motion study gelijk aan eerder, model geëxporteerd naar `phase-c/WB-phase-c-assembly.f3d`.

![Gebouwd: achterkant zonder bracket](assets/fout1-printrichting/M2-achter-body.png)

**Achterkant, zonder bracket.** Het blok zit onder de bandrand en loopt door de uitsparing in de wangen.

![Gebouwd: achterkant met bracket](assets/fout1-printrichting/M1-achter-met-bracket.png)

**Met RearBracket.** De plaat loopt nu door tot Z 88.5; de balk blijft 12 mm boven de rand.

![Gebouwd: uitsparing in beide deuren](assets/fout1-printrichting/M3-deur-wang.png)

**Beide deuren**, uitsparing bij de naad. Het label staat 4 mm verder van de uitsparing.

![Gebouwd: body in printstand](assets/fout1-printrichting/M4-print-body.png)

**Body in printstand.** Bandrand op het bed (2268 mm² contact). Overhang alleen nog boven de horizontale insert-gaten (144 mm², punt F4).

| Controle na de rebuild | Resultaat |
| --- | --- |
| Motion study 0-50° (13 standen) | Deur - body/bracket 0.40, deur - deur 0.50, links - vast 5.15: gelijk aan eerder. Interferentie alleen de inserts in hun gaten (bedoeld). |
| Brug - deuren | 0.50 / 1.53 / 4.46 / 40.0 mm bij 0 / 5 / 10 / 50° |
| Overhang deur | Geen nieuwe overhang door de uitsparing |
| Massa (massief PLA) | 361 g (was 365 g) |
| Niet opnieuw gemeten | Zwaartepunt en moment op de load cell; verandering is klein (enkele grammen bij de achterwand) |

Bijgewerkt: `C-result-sheet.md` (nieuw punt F5) en `C-sessieverslag.md`.

## Uitwerking vóór de bouw

## Richting E uitgewerkt: uitsparing in de deurwang

**Idee:** maak een kleine uitsparing in de top van de deurwang, bij de naad.
Dan kan de brug over de wang 11.5 mm hoog worden in plaats van 4.5 mm.
De bandrand blijft op het bed liggen, en de assen blijven parallel aan het bed.
Dit is een tijdelijke preview in Fusion; het model is niet veranderd.

BucketBody (bestaand)
nieuw materiaal body (blok + brug)
weg uit de deurwang
deuren
RearBracket (nog niet aangepast)

![Doorsnede door het vlak van de wang, dicht](assets/fout1-printrichting/E3b-wang-zoom.png)

**Doorsnede door de wang, deuren dicht**, gezien van achteren. De twee wangen hebben samen een uitsparing van 31 mm breed en 7 mm diep. De groene brug (28 x 11.5 mm) loopt erdoorheen, met 0.5 mm speling onder en ongeveer 1.5 mm opzij.

![Achterkant met richting E](assets/fout1-printrichting/E2-achter.png)

**Achterkant, deuren dicht.** Het blok zit nu onder de bandrand. Het groene deel is nieuw; het deel boven de rand is weg.

![Deuren 25 graden open](assets/fout1-printrichting/E4-wang-25.png)

**25° open.** De wangen zakken weg van de brug.

![Deuren 50 graden open](assets/fout1-printrichting/E5-wang-50.png)

**50° open.** Ruim vrij.

![Doorsnede op de schroeflijn](assets/fout1-printrichting/E6-doorsnede.png)

**Doorsnede op de schroeflijn**, achterkant rechts. Groen blok van Z 88.5 tot 100, inserts horizontaal op Z 94.25. De bracket moet nog mee omlaag.

### Blijven de deuren identiek? Ja.

![Uitsparing in de wang van de deur](assets/fout1-printrichting/E1b-deur-zoom.png)

**Eén deur, top van de wang bij de naad.** Rood = het materiaal dat weg gaat. "WB-C DOOR" staat er vlak naast; dat label moet toch al weg van dit glijvlak (handoff punt 5).

Beide deuren zijn hetzelfde component. Deur 2 is deur 1, 180° gedraaid.
De voorste wang van de ene deur is dus de achterste wang van de andere.

Daarom krijgt het component de uitsparing in **beide** wangen.
Aan de voorkant zit geen brug; daar is de uitsparing alleen leeg.
Zo blijft het één deur die je twee keer print.

De rand van de uitsparing is een boog rond de scharnieras (R 62.2).
Daardoor komt de wang bij het openen nooit dichter bij de brug: hij zakt alleen weg.

### Gemeten en gerekend

|  | Nu | Optie A | Richting E |
| --- | --- | --- | --- |
| Hoogte brug over de wang | 16.5 mm | 4.5 mm | 11.5 mm |
| Bandrand op het bed, zonder support | nee | ja | ja |
| Spanning bij servo-blokkering (ruw) | ongeveer 2 MPa | ongeveer 17 MPa | ongeveer 3 MPa |
| Stijfheid brug t.o.v. nu | 1x | ongeveer 1/50 | ongeveer 1/3 |
| Kleinste afstand brug - deuren (gemeten, 0 / 5 / 10 / 50°) | - | - | 0.50 / 1.53 / 4.46 / 40.0 mm |
| Overlap wang - eindwand bij de naad | 15 mm | 15 mm | 8 mm (alleen over 31 mm breedte) |
| Deur printen (buitenvlak op het bed) | Uitsparing zit bovenaan een staande wand: geen overhang. | | |

**Open punt:** lekt er product langs de wang op die 8 mm overlap?
De spleet tussen wang en eindwand is 0.5 mm, en product moet 8 mm omhoog door die spleet.
Bij tuinkers verwacht ik dat niet. Dat is een inschatting, geen test.

**Advies:** richting E. Het is sterk genoeg, print zonder support, en de deuren blijven identiek.

( ) Bouw richting E in het model
( ) Richting E, maar pas eerst iets aan
( ) Nog niet bouwen, ik heb een vraag
Notitie (optioneel)

## Achtergrond (vorige versie van deze pagina)

## 1. Wat is wat

![Overzicht van de hele assembly](assets/fout1-printrichting/1-overzicht.png)

**Overzicht.** Bucket met twee deuren. Achteraan (links) de RearBracket, de load cell en de servo.

![Achterkant met bracket](assets/fout1-printrichting/2-achter-met-bracket.png)

**Achterkant, met RearBracket.** De bracket ligt tegen het blok en schroeft er met 2 x M3 in.

![Achterkant zonder bracket](assets/fout1-printrichting/3-achter-body.png)

**Achterkant, zonder bracket.** Het blok met de 2 insert-gaten staat bovenop de achterwand en steekt over de deurwang (met "WB-C DOOR").

## 2. Hoe de body nu print

![Body in printstand, zijaanzicht](assets/fout1-printrichting/6-print-nu.png)

**Zijaanzicht in printstand** (ondersteboven, achterkant rechts). Alleen het blok raakt het bed. De hele bandrand hangt 12 mm hoger.

![Body in printstand, iso](assets/fout1-printrichting/6b-print-nu-iso.png)

**Dezelfde stand, schuin.** Onder de hele rand (ongeveer 1856 mm²) is support nodig.

## 3. Waarom het blok zo hoog is: het draagt de bucket

BucketBody
deel boven de bandrand
nieuw in optie A
RearBracket
deurwang

![Doorsnede nu](assets/fout1-printrichting/4-doorsnede-nu.png)

**Doorsnede nu**, op de schroeflijn (Y = 8), achterkant rechts. De grijze deurwang komt tot 0.5 mm onder het dak. Daarom moet de verbinding **over** de wang heen. Die brug is nu 16.5 mm hoog (blauw + rood).

![Doorsnede optie A](assets/fout1-printrichting/5-doorsnede-A.png)

**Doorsnede optie A.** Het groene blok hangt achter de wang. Maar de brug over de wang is nu alleen het blauwe dak: **4.5 mm**. De bracket is hier nog niet aangepast.

## 4. Jouw vraag: is dat dunne deel dik genoeg?

**Kort antwoord:** voor het gewicht wel, voor de servo waarschijnlijk niet.
Dit had ik bij optie A gemist.
De brug over de deurwang kan nooit dikker zijn dan 4.5 mm zolang de bandrand op het bed ligt: de wang zit op Z 95.5, het bed op Z 100.

| Belasting op de brug | Nu (16.5 mm hoog) | Optie A (4.5 mm hoog) | Oordeel optie A |
| --- | --- | --- | --- |
| Gewicht: body, deuren, beslag en 20 g product, ongeveer 0.28 kg op 87 mm afstand | ongeveer 0.2 MPa | ongeveer 2.6 MPa | ruim genoeg |
| Servo blokkeert (deuren dicht, geen aanslagen, 30 kg·cm klasse): de servo-torsie gaat via deze brug terug | ongeveer 2 MPa | ongeveer 17 MPa | te krap voor PLA met laaglijnen |
| Stijfheid (schaalt met hoogte³) | 1x | ongeveer 1/50 | bucket kan merkbaar meeveren |

Ruwe handberekening, geen FEM. Massa's uit het resultaatblad; servo-klasse uit spec §5. Het gaat om de verhouding, niet om de precieze MPa.

Het dak bij de voorste tab, waar je op klikte, is ook 4.5 mm.
Dat dak draagt alleen een tab met een deurscharnier, dus veel minder last.
Dat staat los van fout 1. Ik neem het mee als aparte controle.

## 5. Optie A in Fusion (ter vergelijking)

![Optie A achterkant](assets/fout1-printrichting/7-achter-A.png)

**Optie A, achterkant.** Het blok (groen) hangt onder de rand, achter de wang. Tijdelijke preview, het model is niet veranderd.

![Optie A printstand](assets/fout1-printrichting/8-print-A.png)

**Optie A in printstand.** Nu ligt de bandrand wel op het bed.

## 6. De echte vraag

Hoe krijg je een sterke verbinding over de deurwang heen, **en** een body die zonder support print?
Die twee botsen op de plek van de brug. Hieronder de richtingen die ik zie. Ik heb ze nog niet onderzocht.

### D - body rechtop printen afgewezen

- Blok en brug blijven zoals nu (16.5 mm).
- Onbekend: de holle lippen en de daken worden dan overhang. Daarom koos de vorige sessie de andere stand.

**Afgewezen:** dan moeten alle gaten opnieuw; de assen moeten parallel aan het bed blijven.

### E - deurwang plaatselijk lager

- Een uitsparing in de wangtop bij de naad (Y ±16).
- Dan kan de brug ongeveer 11.5 mm hoog worden, met de bandrand op het bed.
- Nadeel: wang overlapt de eindwand daar minder (15 naar ongeveer 8 mm).

**Te onderzoeken:** lekt product dan langs de wang?

### C - support accepteren

- Geen ontwerpwijziging.
- Correctie op mijn vorige pagina: de bovenrand is geen glijvlak voor product. Het nadeel is vooral printkwaliteit van dunne wanden op support en printtijd.

### A - blok omlaag zwak

- Print goed, maar brug 4.5 mm (zie tabel).
- Alleen zinvol samen met aanslagen (spec §6/§8), zodat de servo nooit op de brug blokkeert.

Los van fout 1: de aanslagen voor de dichte stand ontbreken nog (punt 4 van de handoff). Met aanslagen zakt de servo-belasting op deze brug sterk, in elke richting.

Bron: open Fusion-model (Fase C), 2026-11-18. Optie A is een tijdelijke preview (custom graphics); het model is niet veranderd.
