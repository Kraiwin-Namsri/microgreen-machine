# Tree Design choices 

## Trilling:

Uit testen blijkt, dat de kiemgroente te veel blijft haken op de splitsing punten in de vertakking. Het blijft haken wanneer er meer kiemgroente bij komt. Dit zorgt voor een opstopping en ophoping wat de openingen bij de splitsing blokkeert. Dus, er is besloten om een tril mechanisme toe te passen.

- Uit testen blijkt dat trilling in de Y-as effectiever werkt dan trillingen in de X-as, omdat plantjes over het splitsingpunt heen knakken (dus een deel zit links en een deel zit rechts van 1 plantje). X-as richting van trilling helpt daar niet bij, maar Y-as trilling wel. Hierdoor komen de plantjes even omhoog van het splitsing punt en verplaatsen ze wel eens geheel naar ofwel links ofwel rechts en wordt de verstopping verholpen.

Tril motor op de buizen aansluiten. Maar we willen niet dat de hele machine gaat trillen, want alles zit natuurlijk aangesloten op 1 plaat. Dus dan kunnen de buizen losjes op de houders liggen, de houders zitten aan de plaat geschroefd. En dan in de houders iets van een schok dempend materiaal toevoegen zodat de rest van de machine minimaal meetrilt.

Besteld is: 2_Vibration_Motor_Order_€31,43_Group_1.xlsx

- [[Tril motor 24Vdc 0.35A \| Ben's Electronics](https://www.benselectronics.nl/products/tril-motor-24vdc-035a?Title=Default+Title)](https://www.benselectronics.nl/products/tril-motor-24vdc-035a?Title=Default+Title) tril motor heeft afmetingen van hieronder.

- DC contra stekker

- Tril motor

Maattekening van de leverancier (niet opgenomen, bron van derden): [Tril motor 24Vdc 0.35A | Ben's Electronics](https://www.benselectronics.nl/products/tril-motor-24vdc-035a?Title=Default+Title)

## Vertakkingssysteem:

### Verbinden van de buizen:

Opties:

- Bayonet mount: <img src="../../assets/design-choices-tree/864ee80e9300ce109c9f53963f586c81d81069ef.png" style="width:2.60417in;height:1.42708in" />

  - De kleine vertakking

- Woud working joint / dove tail joint

### Prototype 1:

<img src="../../assets/design-choices-tree/540b38d8750a77a2c01dc23b8d096c9ec9155b74.png" style="width:2.23206in;height:3.84375in" />Heb zelf een bayonet mount ontworpen. Deze bayonetmout zit in de buisverwerkt. Er is geen gat langs de zijkant --\> verbeterd de stevigheid van de buis.\
De mount heeft een uitsteeksel van 1mm en de afstand tussen de binnen en buiten buis is 0.5 mm.\
--\> 0.5 mm lijkt te ruim te zijn, want de buizen kunnen heen en weer wiebelen. De vraag is of dit wenselijk is i.v.m. het trillen.\
--\> Dit kan komen omdat nu aan 1 kant van de buis een bayonet mount zit. Dus verbeterpunt is om minimaal 2, liever 3 of 4 bayonet mounts te hebben per verbindingsstuk.\
\
Daarbij is deze bayonet mount met een hoek van 90 graden gemaakt. Dit kan relatief makkelijk loskomen, dus verbeterpunt is om deze hoek eerder richting de 45 graden te maken, zodat hij niet uit zichzelf los zal kunnen trillen.\
--\> Triltest: lijkt niet gemakkelijk los te draaien door de frictie van de 3D filamenten.

<img src="../../assets/design-choices-tree/d995aae1f7d2d8618574bcfef936395e7ced17e0.png" style="width:2.78289in;height:2.62537in" /><img src="../../assets/design-choices-tree/a40a0f65672b240596691982468e2df3a57dada8.png" style="width:2.5347in;height:2.59411in" />

### Buizen monteren aan frame

Afhankelijk van de afstand van de weighing buckets tot het frame, want daar moet de divider boven uit komen.\
\
Eisen:

- Bouten moeten veerring hebben of zelfborgende moeren zijn

Opties:

- Slangenklem --\> daar de buis in laten hangen

<!-- -->

- Grote diameter moeten hebben

- Iets dempends aan de binnenkant van de slangen klem maken

### Afmetingen

#### Radius

- Kleinste: r=4.5cm (binnen diameter = 9cm, buiten diameter van 10cm past zeker binnen weighing bucket van 15.5cm, dus binnen diameter)

- Volgens <img src="../../assets/design-choices-tree/7bee98745e5bcab73e272c958b75aff2f0c71e60.png" style="width:1.77108in;height:0.64459in" /> volgt dan een straal van de moedertak van:

  - 
    ``` math
    \pi \times {4.5}^{2} = 63.617\, cm\,
    ```

  - 
    ``` math
    63.617 \times 2 = 127.234\,\ 
    ```

  - 
    ``` math
    r = \sqrt{\left( \frac{127.234}{\pi} \right)} = \, 6.364
    ```

--\> dus de straal van de moedertak 1 r1=6.364 cm Dit geeft: diameter: 12.728cm = 127.28 mm

- Straal moedertak 2, r2:

  - 
    ``` math
    127.234 \times 2\, = \, 254.468\ 
    ```

  - 
    ``` math
    r = \sqrt{\frac{254.468}{\pi}} = \, 8.9999822287 \approx 9
    ```

--\> r2= 9cm

## Attempt 1: Verbinding tussen buizen

### Heat inserts

De heatinserts moeten diameter van 3.95 hebben en een fillet langs de bovenkant van 1.5mm, zodat je ze er mooi op kan leggen om er vervolgens in te smelten.

Heated inserts moeten in de splitsing stukken, want laten fungeren als de bout. En dus schroef je als laatste de schroef in de heated insert. Je kan niet vanaf de onderkant van de vertakking schroeven, dus vandaar is voor deze aanpak gekomen.

--\> o.b.v. roze (eerste) splitsingstuk, moet de fillet aan de naar buiten wijzende zijdes zijn en niet naar binnen (dochtertakken dus aan onderkant en moedertak aan bovenkant).

### TPU ringen tussen verbindingen

Heb een 3D honeycomb gebruikt in een tussenring, dit is 5 mm dik. Heeft genoeg "bounce". Verder zijn de gaten van de tussenringen even breed als de gaten van de schroef die er doorheen gaan. Infill = 20% van 3D honeycomb

## Motor vastmaken

Schuifsysteem

Prototype 1: dimensies net een beetje vergroten, want is nu te strak. (0.5 aan hoogte en breedte erbij)

Prototype 2: Nogsteeds te strak --\> nog 0.5 mm aan beide kanten erbij. Deze zit heel strak, maarrrr past opzich wel.
