# Hoe de linkage vastzit

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

**Kort antwoord op je vraag:** de ronde crank zit nog **niet** vast aan de servo-horn.
In het model raakt de crank de horn alleen; er is geen schroef, gat of spline.
De achterkant van de geprinte crank is een gladde schijf.
Dit stond in het resultaatblad als open punt ("crank-to-horn screw pattern is not modelled"), maar ik had het moeten melden voordat je de kleine onderdelen printte.
Hieronder: eerst hoe de rest werkt, dan een voorstel voor de horn.

## 1. Hoe het geheel werkt

De servo draait de horn. De crank zit op de horn en heeft twee pinnen. Elke pin trekt een link. Elke link draait een arm aan het achtereinde van een deur.
Link A gaat naar deur A, link B naar deur B. De twee links liggen in twee lagen achter elkaar, zodat ze elkaar kruisen zonder te botsen.

![Achteraanzicht, deuren dicht](assets/linkage-uitleg/1-achter-dicht.png)

**Dicht**, gezien van achteren (servo en bracket verborgen). Crank in het midden, links naar de armen bij de scharnieren.

![Achteraanzicht, deuren 45 graden open](assets/linkage-uitleg/7-achter-open-45.png)

**45° open.** De crank is 87,7° gedraaid. Beide links duwen de armen naar buiten.

![Isometrisch, deuren dicht](assets/linkage-uitleg/2-iso-dicht.png)

**Schuin van achteren.** Je ziet de hornkant van de crank (de ronde schijf vooraan).

## 2. Welke bus waar

**Regel:** elke link krijgt **één bus met kraag** en **één gewone bus**.
Link A: kraag-bus aan de **servo-kant** (crank), gewone bus aan de deur.
Link B: andersom - gewone bus aan de crank, kraag-bus aan de **deur**.
De kraag wijst altijd naar het deel met de insert.

![Bus met kraag](assets/linkage-uitleg/b1-bushing-step.png)

**Bus met kraag** - `WB-C-BUSHING-STEP`. Kraag Ø7 x 4,6, bus Ø5 x 4,4, totaal 9 lang. Je hebt er 2.

![Gewone bus](assets/linkage-uitleg/b2-bushing.png)

**Gewone bus** - `WB-C-BUSHING`. Ø5 x 4,6. Je hebt er 2. (Zelfde schaal als links.)

**Waarom het verschil?** De twee links liggen in twee lagen. Link A ligt het dichtst bij de deur, link B het dichtst bij de servo.
Waar een link in de verre laag ligt, zit er een gat van één linkdikte tussen de link en het deel met de insert. De kraag vult dat gat.
Bij de crank is dat link A; bij de deur is dat link B.

### Herkennen wat A en wat B is

- **Link A / link B:** staat op de link gegraveerd.
- **Deur A:** de linkerdeur als je van achteren kijkt (vanaf de servo-kant). Deur B is de rechter. De deuren zijn gelijk; de plaats bepaalt de naam.
- **Pin A op de crank:** het gat naast de letter **C**. Het andere gat is pin B.
- De links kruisen elkaar: link A gaat van de crank naar de linkerdeur, link B naar de rechterdeur.

![figure 1](assets/linkage-uitleg/fig-01.png)

Crank, gat bij C. Schroef van de deur-kant.

![figure 2](assets/linkage-uitleg/fig-02.png)

Arm van deur A. Schroef van de servo-kant.

![figure 3](assets/linkage-uitleg/fig-03.png)

Crank, ander gat. **M3 x 12**, niet x 16 (zie 3).

![figure 4](assets/linkage-uitleg/fig-04.png)

Arm van deur B. Schroef van de servo-kant.

## 3. Doorsnede: hoe het in elkaar zit

Elke pin is hetzelfde principe: een **M3-schroef** klemt een **geprinte bus** vast tegen een **heat-set insert**.
De link draait om de bus (gat 5,3 om bus 5,0). De bus is 0,4 tot 0,6 mm langer dan de link dik is, dus de schroef klemt de bus en niet de link.
Een bus met kraag (`WB-C-BUSHING-STEP`) vult met de kraag het lege vlak, zodat de link in zijn eigen vlak blijft.

Link ALink B
BUSHING-STEP (kraag + bus)BUSHING
heat-set insertschroefkop / schacht
horn (geen verbinding)deurarm

![figure 5](assets/linkage-uitleg/fig-05.png)

**Bij de crank** (doorsnede langs de pin, maten op schaal). Schroeven komen van de deurkant.

![figure 6](assets/linkage-uitleg/fig-06.png)

**Bij de deurarmen.** Schroeven komen van de servokant.

![Zijaanzicht van de stapel](assets/linkage-uitleg/3-zij-stapel.png)

Zijaanzicht uit het model: servo links, crank met horn, de twee linkvlakken, deur rechts.

| Pin | Geprint deel | Link | Schroef | Insert in |
| --- | --- | --- | --- | --- |
| Crankpin A | BUSHING-STEP, kraag tegen de crank | Link A | M3 x 16 + ring, van de deurkant | Crank |
| Crankpin B | BUSHING | Link B | M3 x 12 + ring, van de deurkant (model zegt x 16: fout, zie hieronder) | Crank |
| Armpin A | BUSHING | Link A | M3 x 12 + ring, van de servokant | Arm van deur A |
| Armpin B | BUSHING-STEP, kraag tegen de arm | Link B | M3 x 16 + ring, van de servokant | Arm van deur B |

**Fout in het model: crankpin B.** Het resultaatblad zegt "crank pins 2 x M3 x 16".
Bij pin B begint de schroef 4,4 mm verder van de crank dan bij pin A (geen kraag).
Een M3 x 16 komt dan 3,5 mm voorbij de bodem van het insertgat en loopt vast op de 2 mm vloer voordat hij klemt.
Gebruik **M3 x 12** voor crankpin B (punt op 0,5 mm van de bodem, 6,5 mm draad in de insert). De andere drie lengtes kloppen.

## 4. Crank aan de horn: wat ontbreekt

![figure 7](assets/linkage-uitleg/fig-07.png)

**Crank, gezien van de hornkant.** Geel/bruin: insertgaten A en B (blind, achter 2 mm vloer). Rood vlak: vrij houden. Oranje ring: daar zitten meestal de gaten van een ronde horn. M: voorstel voor een middengat.

![Crank hornkant](assets/linkage-uitleg/4-crank-hornzijde.png)

Geprinte crank, hornkant: glad.

![Crank pinkant](assets/linkage-uitleg/5-crank-pinzijde.png)

Pinkant: twee insertgaten en het label C.

Twee problemen moeten samen opgelost worden:

1. **Koppel overbrengen.** De crank moet met de horn meedraaien. Nu is er niets dat dat doet.
2. **De centrale hornschroef.** Die zet de horn vast op de spline van de servo. De crank (29 mm) ligt er volledig overheen, dus je kunt die schroef niet meer bereiken.

### A. Schroeven door de hornadvies

- Gaten in de crank op het gatenpatroon van de horn; de kleine schroefjes van de horn gaan van de servokant door de horn in de crank.
- Doorgaand middengat (ongeveer 6 mm) voor de centrale hornschroef.
- Schroefgaten weg van de insertgaten A en B (rood vlak).
- Demonteerbaar, sterk genoeg, geen nieuwe X-maten.

**Snel:** de geprinte crank kun je zo ombouwen: horn als mal, gaatjes boren, middengat boren. **Netjes:** nieuwe crank in het model, opnieuw printen.

### B. Lijmen (epoxy)

- Eerst horn op de servo met de centrale schroef, dan crank erop lijmen.
- Werkt direct met de geprinte crank.
- Niet los te halen. Hoek van de crank ligt vast; bij een fout moet alles opnieuw.

### C. Spline in de crank printen

- Geen horn nodig.
- 25-tands spline in PLA slijt en slipt onder het servokoppel (30 kg·cm-klasse).
- Servo schuift 2,5 mm op: bracket en linkage-maten veranderen.

### Montagevolgorde met optie A

1. Heat-set inserts: twee in de pinkant van de crank, één in elke deurarm.
2. Links op de crank, schroeven van de deurkant: pin A = BUSHING-STEP (kraag tegen de crank), link A, ring, M3 x 16. Pin B = BUSHING, link B, ring, **M3 x 12**.
3. Crank op de horn: hornschroefjes van de servokant door de horn in de crank.
4. Horn + crank op de spline in de dichte stand, centrale schroef door het middengat.
5. Links aan de deurarmen, schroeven van de servokant: arm A = BUSHING, link A, ring, M3 x 12. Arm B = BUSHING-STEP (kraag tegen de arm), link B, ring, M3 x 16.
6. De spline heeft tanden (meestal 25, dus stappen van 14,4°). De exacte dichte stand stel je in de software in, niet mechanisch.

## 5. Jouw keuze en de maten van de horn

( ) A snel: de geprinte crank ombouwen met de horn als mal
( ) A netjes: nieuwe crank in het model (middengat + hornpatroon), opnieuw printen
( ) Allebei: nu boren om te testen, en het model bijwerken
( ) B: lijmen

**Maten van de horn** (schuifmaat; laat leeg wat je niet weet):

Type horn (rond, kruis, ster)

Aantal gaten dat je wilt gebruiken

Straal van die gaten vanaf het midden (mm)

Diameter van de gaten (mm)

Diameter kop centrale schroef (mm)

Hornschroefjes bijgeleverd? (maat)

Bron: Fusion-model `phase-c` (beelden en maten), `build_phase_c.py`, `C-result-sheet.md`. Doorsneden op schaal 13 px/mm.
