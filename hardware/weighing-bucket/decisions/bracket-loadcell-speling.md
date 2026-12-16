# Weighing Bucket - bracket-schroeven en loadcell-speling

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Weighing Bucket · Phase C · WB-C-BRACKET · 20 november 2026 · nog niets veranderd in CAD

# Twee botsingen rond de loadcell

Ik heb de geometrie uit `build_phase_c.py` nagerekend.
Alle maten zijn in mm en op schaal getekend.
Hieronder staan de twee problemen, mijn voorstel per probleem en vier vragen.

**1. Schroefkoppen in de loadcell**
De M3-koppen body-bracket steken 2.0 mm in de cell. Voorstel: verzinking in de bracket-plaat.

**2. Loadcell raakt de servo**
0.98 mm onder de potting, met grommets te weinig. Voorstel: `loadcell_z` +1 mm.

bracket
body
loadcell
potting
servo
botsing
na de fix

## 1. Schroefkoppen body-bracket

Bovenaanzicht (XY) op de hoogte van de schroeven, Z 94.25.
De achterkant (-X) ligt links.
De cell begint maar 1 mm achter de bracket-plaat, en de kop is 3 mm hoog.

**Nu**
![figure 1](assets/bracket-loadcell-speling/fig-01.png)

Kop op de plaat, X -91.8 tot -94.8. De cell begint op X -92.8, dus elke kop zit 2.0 mm in de cell (pijl). In Y overlapt Y 5.5 - 6.375 (rood blokje).

**Voorstel: verzinking Ø5.4 x 3.2**
![figure 2](assets/bracket-loadcell-speling/fig-02.png)

De kop ligt 0.2 verzonken in de plaat. Tot de cell blijft 1.2 vrij (pijl). Onder de kop blijft 1.8 plaat over.

| Schroef | Lengte in de body | Pilot 7 diep | Oordeel |
| --- | --- | --- | --- |
| M3x10, zonder verzinking | 10 - 5 = 5.0 | 2.0 over | Kop botst met de cell |
| M3x10, met verzinking | 10 - 1.8 = 8.2 | 1.2 te lang | Komt op de bodem van de pilot (rode stippellijn) |
| **M3x8, met verzinking** | 8 - 1.8 = 6.2 | 0.8 over | **Past, volle insert-lengte** |

## 2. Speling loadcell - servo

Zijaanzicht (XZ).
De potting onder de cell zit precies boven de servo-oren en de bracket servo-plaat.
De grommet bij het bovenste oorgat (Z 79.65) is groen gestippeld; de maat is een schatting.

**Overzicht (vereenvoudigd)**

![figure 3](assets/bracket-loadcell-speling/fig-03.png)

Het rode kader is het detail hieronder.

**Nu: `loadcell_z` = 91**
![figure 4](assets/bracket-loadcell-speling/fig-04.png)

0.98 tussen potting en oren (rode maat). Met de grommet en de trilling van de servo raakt het.

**Voorstel: `loadcell_z` = 92 (+1 mm)**
![figure 5](assets/bracket-loadcell-speling/fig-05.png)

1.98 onder de potting (groene maat), 3.05 onder het aluminium.

**Wat verandert**

- Parameter: `v_height + band_height / 2 + 1 mm` wordt `+ 2 mm`.
- Alleen de bracket: pad, balk en zijdelen schuiven 1 mm omhoog.
- Opnieuw exporteren: `WB-C-BRACKET` en de small-parts plate.

**Wat niet verandert**

- Servo, crank en linkage: de servo verlagen verandert de linkage, dus dat doe ik niet.
- De body: `loadcell_z` komt niet in de body voor.
- De schroefkoppen botsen na +1 mm nog steeds, dus de verzinking blijft nodig.

## Vier vragen voordat ik begin

**Q1 - Hoe maak ik de koppen vlak?**
(x) **Aanbevolen:** verzinking Ø5.4 x 3.2 in de plaat van 5 mm. Er blijft 1.8 onder de kop.
( ) Plaat 6 mm met verzinking. Er blijft 2.8 onder de kop, maar de cell en de potting schuiven 1 mm naar achter.

**Q2 - Welke M3-schroeven heb je voor body-bracket?**
( ) Ik heb M3x8. Dat past na de verzinking.
( ) Alleen M3x10. Dan moet de pilot in de body dieper, of de verzinking ondieper.
( ) Een andere lengte (zie opmerking).

**Q3 - Zit er een rubber flens tussen het servo-oor en de bracket-plaat?**

Als dat zo is, schuift de servo ook in X. Dan klopt `servo_ear_x` niet meer, en daarmee de horn/crank-stack.

( ) Nee. Het gaat alleen om de speling in Z naar de loadcell.
( ) Ja. De flensdikte staat in de opmerking.
( ) Weet ik niet, ik meet het.

**Q4 - Mag het vaste einde (M5) van de cell 1 mm omhoog?**

Dat einde zit niet in het model. Als de cell 1 mm omhoog gaat, moet dat bevestigingspunt ook 1 mm omhoog.

(x) Ja, dat pas ik zelf aan.
( ) Nee, de cell blijft op dezelfde hoogte. Zoek een andere oplossing.
