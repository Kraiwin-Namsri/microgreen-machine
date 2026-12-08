# Weighing Bucket - servo-oor meten

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Weighing Bucket · Phase C · TD-8130MG · Q32 · 20 november 2026

# Welke maat meet je op de servo?

Meet maat **A**: van de bovenkant van de kast tot de onderkant van de oren.
Jij hebt gemeten: **A = 14.5** en de hele stapel **F = 31**. Die staan nu in het model.
Alle tekeningen zijn zijaanzichten op schaal (1 mm = 5 px).

**A - hoofdmaat**
Kast-bovenkant tot oor-onderkant. Gemeten: 14.5.

**D - graag ook**
Niet meer nodig: de gemeten stapel F vervangt de spline- en hornmaten.

**Resultaat**
Crank-hornzijde tot servo-plaat = F - 9 = 22.0.

## Hoeveel dichterbij staat de servo nu?

Servo-plaat ten opzichte van print 1

9.1 mm

dichter bij de crank (135.7 naar 126.6)

Bron

jouw foto

binnenbekken, horn tegen de crank: oor tot plaat 9.10

![figure 1](assets/servo-oor-meting/fig-01.png)

Op schaal (1 mm = 4 px). De crank staat vast; de servo-plaat (paars) schuift 9.1 naar de crank. Het servo-lijf is referentie; alleen de plaat bepaalt het bracket.

![Schuifmaat 9.10 mm tussen servo-oor en bracket-plaat, horn tegen de crank](assets/servo-oor-meting/servo-meting-foto.jpg)

Print 1: horn tegen de crank, oor tot servo-plaat 9.10 mm.

Nog open: je maat A = 14.5 past niet bij deze 9.1. Dan blijft er maar 1.7 over voor horn en M2-koppen. Voor het bracket maakt A niet uit; waar heb je A gemeten?

## 1. De maten op de servo

De as wijst omhoog.
De oren zijn de flenzen met de vier schroefgaten; hun onderkant ligt straks op de bracket-plaat.
De gestippelde oren tonen het oude model (18.8 onder de bovenkant).

![figure 2](assets/servo-oor-meting/fig-02.png)

Rood: de twee vlakken voor maat A.
Blauw: maat D, vanaf hetzelfde bovenvlak.
Rechts twee controlematen: als A klopt, is de oor-onderkant tot de kast-onderkant 29.65.

## 2. Zo zet je de schuifmaat

![figure 3](assets/servo-oor-meting/fig-03.png)

1. Gebruik de **buitenbekken**.
2. Leg de bovenste bek **plat op de kast**, naast de spline. Niet op de spline en niet op een opstaande ring rond de as.
3. Schuif de onderste bek **onder het oor**, tegen het vlak dat straks op de bracket-plaat ligt.
4. Houd de bekken haaks op de as. Lees af: dat is **A**.
5. Meet daarna **D** met de diepte-pen: pen op de spline-top, kont op hetzelfde kastvlak.

Heeft de bovenkant een opstaande rand of ring? Meet A en D dan allebei vanaf hetzelfde vlak, en noem welk vlak. Alleen de som A + D bepaalt de plek van de servo-plaat.

## 3. Nieuwe meting: de hele stapel

Jij mat A = 14.5. Met de +8 uit de bucket hoort A = 10.8 te zijn. Er mist 3.7, waarschijnlijk tussen horn en servo. Daarom meet je nu de hele stapel in een keer.

Zet servo, horn en crank in elkaar, precies zoals in de bucket.
De bovenkant van de crank en de onderkant van het oor wijzen van elkaar af.
Daar passen de buitenbekken dus goed op.

![figure 4](assets/servo-oor-meting/fig-04.png)

Rood: de twee vlakken voor maat F. Op schaal met de modelwaarden van nu. F - t = 17.3 is wat het bracket gebruikt.

1. Bouw servo + horn + crank op, met de M2-schroeven vast.
2. Meet **F**: bovenste bek op de **bovenkant van de crank**, onderste bek **onder het oor**.
3. Meet **t**: de dikte van de crank, op dezelfde plek.
4. Geef me F en t. Ik reken F - t uit en zet de servo-plaat daarop.

|  | F | F - t |
| --- | --- | --- |
| Oud model | 34.3 | 25.3 |
| Model nu (+8) | 26.3 | 17.3 |
| Met A = 14.5, rest gelijk | 30.0 | 21.0 |

## Bron

Parameters in `phase-c/build_phase_c.py`: `servo_ear_x = servo_top_x + servo_body_height - servo_ear_from_bottom`, met `servo_top_x = x_crank_out + servo_horn_thickness + servo_spline_height`.

Nu: `servo_ear_from_bottom` = 29.65, dus A = 40.45 - 29.65 = 10.8. `servo_spline_height` = 4 en `servo_horn_thickness` = 2.5 zijn PROVISIONAL.
