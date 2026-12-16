# Weighing Bucket - scharnierkeuzes Q1 en Q2

> Converted from an interactive decision page (HTML) to Markdown. Figures are static captures; sliders and answer forms are not interactive here.

Weighing Bucket · grilling ronde 1 · uitleg bij Q1 en Q2

# Waar komt het lager, en hoe printen we de deur?

Deze pagina gaat over één scharnierpunt van één deur.
Elke deur heeft er twee, aan elke X-eind één.
De tekeningen zijn doorsneden over de scharnieras, op schaal, met geschatte maten.
Het zijn nog geen CAD-maten.

## Q1 - Welke ring draait mee?

Beide opties gebruiken dezelfde stack: kop, spacer, lager, spacer, insert.
Het verschil zit in **welk onderdeel het lager vasthoudt** en **welk onderdeel de insert vasthoudt**.
Daaruit volgt wat er meedraait.

### Overzicht: waar zit dit scharnierpunt?

Er zijn twee deuren, aan weerszijden van de naad Y = 0.
Elke deur draait om zijn eigen as langs de lange rand.
Dat geeft vier scharnierpunten, één op elke hoek.
De doorsneden verderop tonen alleen **P1**: de achterkant (servokant) van de deur aan de kant Y−.
De andere drie punten zijn spiegelingen van P1.

#### Vooraanzicht (je kijkt naar de achterkant, −X)

![figure 1](assets/scharnier-keuzes/fig-01.png)

De deuren zijn dicht (vol) en 95° open (gestippeld).
Elke as staat hier als een punt, want hij loopt de tekening in.

#### Onderaanzicht (je kijkt omhoog)

![figure 2](assets/scharnier-keuzes/fig-02.png)

Variant (a): de deuroog zit buiten de body-lug. De lug ligt binnen de deurlengte, dus het deurblad heeft daar een uitsparing nodig.

**Correctie op ronde 1:** ik schreef dat bij (b) de schroef in de insert loopt en losdraait.
Dat klopt niet.
De schroef, de spacers, de binnenring en de deur draaien bij (b) als één geklemd geheel.
Er is geen relatieve beweging in de schroefdraad.
Het echte verschil staat hieronder.

deur (geprint)
body (geprint)
M3-schroef en lager
spacer (alleen binnenring)
M3-insert
draait mee met de deur

### (a) Lager in de deur

![figure 3](assets/scharnier-keuzes/fig-03.png)

De deur zit **buiten** de body-boss.
De schroef staat stil.
Alleen de deur en de buitenring draaien.

### (b) Lager in de body

![figure 4](assets/scharnier-keuzes/fig-04.png)

De body-boss zit **buiten** de deur.
De schroef, de spacers en de binnenring draaien met de deur mee.
Alleen de buitenring staat stil.

**Beide doorsneden tonen P1.** Links is buiten (de achterkant, waar de servo zit) en rechts is binnen (richting het midden van de deur).
De snede loopt over de scharnieras, in de X-richting.

De kop zit in beide gevallen buiten, zodat je de schroef langs de X-as bereikt.
Daardoor ligt de volgorde vast: het onderdeel met de insert ligt binnen, het onderdeel met het lager ligt buiten.
De schroef is in deze schets een M3×12.

| Aspect | (a) Lager in de deur | (b) Lager in de body |
| --- | --- | --- |
| **Mislukte lagerzitting** | +Je print één deur opnieuw: klein en snel. | -Je print de hele body opnieuw: dat is de grootste print van het ontwerp. |
| **Waar zit de insert?** | +In de vaste body-boss. Die mag groot en stevig zijn, want hij beweegt niet. | -In de bewegende deur. De boss moet in de draaicirkel passen en de deur wordt zwaarder. |
| **Draaicirkel deur** | -Het deuroog draagt het lager van 8 mm, dus het oog is ongeveer 13 mm diameter. | +Het deuroog draagt alleen een insert van 5 mm, dus het oog is ongeveer 10 mm diameter. |
| **Lengte in X** | -De deur grijpt om de body heen en is dus langer. Aan de achterkant zit het oog dicht bij de servo en de linkage. | +De deur blijft binnen de bosses van de body. |
| **Wat draait er?** | +Alleen de deur en de buitenring. De kop staat stil, dus geen draaiende kop naast een vast vlak. | 0De kop draait mee, op 1 mm van de vaste boss. Dat werkt, maar die speling is kritisch. |
| **Botsing met het deurblad** | -De body-lug zit binnen de lengte van de deur. Het deurblad heeft daar een uitsparing nodig, of de as moet verder naar buiten. | +De body-boss zit voorbij het einde van de deur. Er is geen uitsparing nodig. |
| **Aandrijfarm (achterkant)** | +Het deuroog is het buitenste onderdeel. De arm naar de linkage komt direct aan het oog. | -De body-boss zit buiten het deuroog. De arm moet om de boss heen naar de linkage. |
| **Printrichting zitting** | 0Horizontaal gat (deur plat geprint). | 0Ook horizontaal (body rechtop geprint, as langs X). Dit geeft dus geen voordeel. |
| **Deur wisselen** | 0Twee schroeven los. De lagers blijven in de deur. | 0Twee schroeven los. De lagers blijven in de body. |

**Mijn advies: (a).**
De doorslag geeft de herprint: de lagerzitting is de onzekerste passing, en een fout in die zitting kost bij (a) alleen een deur.
De aandrijfarm helpt (a) ook.
De nadelen van (a) zijn ongeveer 3 mm meer oogdiameter, een iets langere deur en een uitsparing in het deurblad bij de lug.
Die nadelen controleren we in Phase C met de bewegingsstudie.
Dit advies is minder sterk dan eerst: (b) is een redelijk alternatief.

( ) (a) lager in de deur
( ) (b) lager in de body
( ) nog niet, ik heb een vraag

## Q2 - Good practices als plat printen onzeker is

De deur ligt plat, met het productvlak op het bed.
Het scharnieroog groeit vanuit de plaat omhoog.
De scharnieras ligt dan **evenwijdig aan het bed**, en de lagerzitting is een horizontaal gat.
Het risico zit vooral aan de bovenkant van dat gat.

### Deur in printoriëntatie (doorsnede loodrecht op de as)

![figure 5](assets/scharnier-keuzes/fig-05.png)

Maten indicatief: oog ongeveer 13 mm, zitting 8 mm, plaat 2,4 mm.

### 1. Kies een gatprofiel dat de overhang verdraagt

![figure 6](assets/scharnier-keuzes/fig-06.png)

Rond

De bovenkant zakt door. Het lager klemt boven en heeft speling opzij. Niet gebruiken.

![figure 7](assets/scharnier-keuzes/fig-07.png)

Teardrop

De punt van 45° print zonder support. Het lager steunt alleen onder en opzij, dus het kan omhoog bewegen.

![figure 8](assets/scharnier-keuzes/fig-08.png)

Flat-top

Een teardrop met een korte brug van ongeveer 4 mm erop. Bijna rond, en de brug print schoon.

![figure 9](assets/scharnier-keuzes/fig-09.png)

Flat-top + crush ribs

Een iets ruimere zitting met 5 tot 6 smalle ribben. De ribben vervormen bij het inpersen. Dit is minder gevoelig voor print-afwijking.

### 2. Overige good practices

- A

  **De coupon kopieert het echte oog.** Gebruik hetzelfde profiel, dezelfde wanddikte rond de zitting, dezelfde oriëntatie en dezelfde afstand tot het bed. Een los gat in een blok zegt weinig over het oog.
- B

  **Borg axiaal met geometrie, niet met perspassing.** Een schouder aan één kant houdt de buitenring tegen. Zo mag de radiale passing licht blijven, en vervormt de lagerring niet.
- C

  **Maak het oog laag en breed.** De belasting op het oog trekt de layers uit elkaar. Een oog dat diep in de plaat doorloopt, met een fillet, is sterker dan een los oog op de plaat.
- D

  **Houd het zittingprofiel parametrisch.** Gebruik één parameterset (diameter, brugbreedte, aantal ribben). Zo vervang je het profiel zonder het oog opnieuw te modelleren.
- E

  **Let op de eerste layer.** Het productvlak ligt op het bed. Elephant's foot maakt de plaatrand breder, en dat raakt de middennaad van 0,5 mm. Geef de onderrand een kleine afschuining.

### 3. Terugvalladder als plat printen faalt

- **Stap 1**
  Plat, oog integraal, flat-top of crush ribs
- **Stap 2**
  Plat deurblad + aparte lagerdrager, rechtop geprint (zitting verticaal)
- **Stap 3**
  Deur rechtop printen: valt af

| Stap | Wint | Kost |
| --- | --- | --- |
| 1 | Minste onderdelen, past bij "flat-printed doors" | De passing is het minst voorspelbaar |
| 2 | Ronde zitting van verticaal printen; de drager is klein en snel opnieuw te printen | 4 extra onderdelen, extra inserts of schroeven, en een uitlijnfout tussen de drager en de deur |
| 3 | - | Een plaat van 160 × 2,4 mm rechtop wiebelt en print slecht. Het productvlak heeft layer lines. Dit gaat in tegen een agreed punt |

Daarom de coupon met twee banken (Q3): R1-H test stap 1, en R1-V levert de maat voor stap 2.
Faalt R1-H, dan ga je zonder nieuwe coupon door naar stap 2.

**Mijn advies:** begin met stap 1.
Zet in de H-bank zowel **flat-top** als **flat-top + crush ribs**, elk in de diameterreeks.
Houd stap 2 klaar als gedocumenteerde fallback.

**Q2 beantwoord:** stap 1 (flat-top en flat-top + crush ribs in de H-bank), met stap 2 als fallback.

( ) Advies volgen (stap 1, fallback stap 2)
( ) Direct stap 2
( ) Nog niet, ik heb een vraag

Q3 tot en met Q7 uit ronde 1 staan nog open in de chat.
