# Weighing Bucket - sessieverslag Fase C (18 november 2026)

Dit verslag is de overdracht voor een volgende sessie: toetsing van het Fase C-model aan de spec.
Spec: `weighing-bucket-design-specification.md`, Revision 7.
Technische details staan in `phase-c/C-result-sheet.md` (Engels).
De spec zelf is in deze sessie niet aangepast.

## Toetsingssessie (18 november 2026): opgeloste fouten

Een volgende sessie heeft het model getoetst aan Revision 7.
Deze fouten zijn opgelost; de rest van de toetsing staat nog open.

**Fout 2 - verouderde gemeten parameters (bridge-bug).**
Het model had `bearing_race_land_dia = 4.2` en `bearing_seal_id = 5.6` als "gemeten", terwijl `phase-b-results.json` beide `null` heeft.
Oorzaak: `apply_phase_b_results.py` maakte gemeten parameters aan, maar verwijderde ze nooit bij `null`.
Fix: het script verwijdert nu een gemeten parameter zonder waarde in de JSON.
Verwijst een andere parameter ernaar, dan stopt het script vóór elke wijziging.
Vier tests toegevoegd in `phase-a/test_apply_phase_b_results.py` (23 tests, alle groen).
In het model zijn beide parameters weg.

**Fout 1 - printrichting body (F5 in het resultaatblad).**
Het interfaceblok stak 12 mm boven de bandrand uit.
Daardoor raakte alleen het blok het printbed, en hing de hele bandrand 12 mm in de lucht.
Via dat blok hangt de hele bucket aan de load cell, en het blok moet over de achterste wang heen.
Met de bandrand op het bed kon die brug maar 4,5 mm hoog worden: te zwak als de servo blokkeert.
Kraiwin koos richting E: een uitsparing in de top van elke wang, bij de naad.
De brug loopt daar doorheen en is nu 28 × 11,5 mm (Z 88,5 tot 100).
Beide wangen van het deurcomponent hebben de uitsparing, dus de deuren blijven identiek.
De rand van de uitsparing is een boog om de scharnieras; bij openen gaat de wang alleen van de brug af.
Gemeten speling brug-deuren: 0,50 / 1,53 / 4,46 / 40,0 mm bij 0 / 5 / 10 / 50°.
Na de rebuild: timeline gezond, joints geldig, motion study gelijk aan eerder.
De body ligt nu met de bandrand op het bed; overhang alleen nog boven de horizontale insert-gaten (F4).
Kosten: bij de naad overlapt de wang de eindwand 8 mm in plaats van 15 mm, over ongeveer 31 mm breedte. Lekrisico niet getest.
Afgewezen: blok alleen onder het dak (4,5 mm, te zwak), los blok, support, body rechtop printen (alle gaten opnieuw).
Uitleg met beelden: `.lavish/fout1-printrichting.html`.

## Status in één oogopslag

- Het volledige parametrische model van de bucket staat in Fusion, gebouwd op de parameter-bridge.
- Alle fit-maten zijn PENDING-plaatshouders: `phase_b_status` = `PENDING - no Phase B results; fit parameters are placeholders`.
- De printvrijgave is dicht.
- Er is niets geprint of fysiek getest.
- De afgesproken lageropbouw (lager in de deur, insert in een vaste tab, schroefkop buiten) is behouden.
- Vier bevindingen (F1-F4) wachten op een beslissing van Kraiwin.

## Wat er is gebouwd

| Component | Inhoud | Geprint |
|---|---|---|
| BucketBody | Band, holle lippen, eindwanden met uitsparing en montagesleuf, daken, vier tabs met insert, interfaceblok achter (onder de bandrand) | Ja, bovenrand op het bed |
| Door (2 occurrences, identiek) | Plaat, wangen met uitsparing bij de naad, holle scharnierbuis, brug om de tab, knokkel met lagerzitting, arm aan beide uiteinden | Ja, buitenvlak op het bed; twee keer printen |
| RearBracket | Voorplaat op de body, balk boven de cel met verhoogde pad, zijdelen, servoplaat | Ja, op de -Y-zijkant (sinds 20 november 2026; eerst balk-bovenkant op het bed) |
| ServoCrank | Crank met twee pin-inserts; horn als PROVISIONAL referentie | Ja, hornzijde op het bed |
| Link_A, Link_B | Twee links met verschillende lengte (73,15 en 72,50), gegraveerd LINK A / LINK B | Ja, plat |
| PivotHardware | 4 lagers, 4 × M3 × 12, binnen- en buitenspacers, 4 inserts | Nee |
| Servo, LoadCell | TD-8130MG-omhulling (oren PROVISIONAL); 1 kg-staafcel met M4/M5-gaten | Nee |
| References, Reference_FixedFrame | Verpakking A, tray, spout-plaatshouder (Ø 60, 10 boven de band), frameblok op het M5-uiteinde | Nee |

Gegraveerde ID's (0,4 diep, op niet-passende vlakken): WB-C DOOR, WB-C BODY, WB-C BRACKET, LINK A, LINK B, C (crank).

## Uitgevoerde controles

| Controle | Resultaat |
|---|---|
| Timeline | Alles gezond; `[crush-rib]`-features onderdrukt voor de flat-top-plaatshouder |
| Bodies | Elke body is één solid |
| Parameter-bridge | Getest met crush-rib (H-CR D7.90, H-CR D7.80) en flat-top (H-FT D8.20): gezond. Ribs nagemeten: tip 7,80, basis 8,40, 6 ribs. JSON daarna exact hersteld |
| Robuustheid | door_slope 50 en 40, band_height 25 en 15, cavity_length 160 en 140, package_gap 80 en 60, apart en samen: alles gezond en solid |
| Beweging 0-50° (13 standen) | Lussluiting 0,0000 mm. Deur-body/beugel ≥ 0,40. Deur-deur ≥ 0,50. Links-vast ≥ 5,15. Crank-vast ≥ 2,5 |
| Interferentie bij 0, 18,4, 30,4, 45, 50° | Alleen de inserts in hun gaten (bedoeld) |
| Buis-lip-spleet | 0,5 door constructie (concentrisch met de as) |
| Deurtips tot verpakking | Verpakking A ≥ 44,4; tray ≥ 39,6 |
| Montageweg deuren | Beide deuren ≥ 0,40 speling over 40 mm |
| Massa | Na fout 1: 361 g, gerekend als massief PLA (deuren 2 × 98,2, body 46,6, beugel 32,0, crank 7,1, links 2 × 3,2, hardware incl. servo 72,8) |
| Zwaartepunt (dicht, leeg) | X -37,6, Y -0,03, Z 64,7; Y binnen cg_y_tolerance (gemeten vóór fout 1, niet opnieuw) |
| Moment op de load cell | Gelijk aan 1 kg op 35 mm (spec-schatting: 55 mm) |
| Testexport meshes | Gesloten meshes, passen op het MK4-bed. Niet vrijgegeven |

## Linkage

- Eén crank op de servo met twee pinnen. Link A op pin A drijft deur A, link B op pin B drijft deur B.
- De armen zijn gelijk (identieke deuren). De links verschillen in lengte.
- Servo-as Z 65,5 op Y = 0, onder de cel. Pinstralen 8,0 en 8,5. Arm 16,0 onder 228,6°.
- Hoekverschil tussen de deuren: hoogstens 0,16° over 0-50°.
- Crankrotatie vanaf dicht: 34,2° voor 18,4° (slot_angle_A), 56,2° voor 30,4° (slot_angle_B), 87,7° voor 45°, 102,5° voor 50°.
- Geen dood punt in 0-50°. Tussenstanden houdt de servo vast.
- 0-45° deurhoek is ongeveer 975 µs pulsbreedte (500-2500 µs voor 180°).

## Feasibility flag (spec sectie 6): uitkomst

- De afgesproken opbouw past en beweegt.
- Per buiseinde, van de holte naar buiten: wang (deur) | spleet 0,4 | tab 9 dik met insert (body) | spleet 0,4 | knokkel 5 met het lager (deur).
- De tab hangt aan een dak boven de wang. De deur verbindt wang en knokkel met een brug om de tab heen.
- Stack van buiten naar binnen: kop, buitenspacer 1,0, lager, binnenspacer, insertvlak. M3 × 12 geeft 5,1 mm grip in de insert.
- Optie (b) (lager in de tab, insert in de deur) is voor de beweging niet nodig. Zij lost F1 en F2 ook niet op.
- Doorsnede: `images/pivot-stack-section-rear-door-A.png`.

## Bevindingen die op een beslissing wachten

**F1 - Montage: sleuf in de eindwanden.**
Een deur kan zonder aanpassing niet op zijn plaats.
Aan beide uiteinden zitten een wang en een knokkel, dus de deur kan niet langs X inschuiven.
De lip en de eindwanden omsluiten de buis samen over meer dan 180°.
Ik heb een sleuf onder elke as in de eindwanden gezet (`assembly_dir` 255°, `assembly_angle` 10°).
Volgorde: eerst deur A, die openzwaaien, dan deur B.
Nadeel: in de vier hoeken bij de buis ontstaat een zakje van 2,9 mm diep, dat de wang afsluit.
Dit is een wijziging van de geometrie: graag bevestigen.

**F2 - Binnenste spacer via de lagerzitting.**
Na het plaatsen is de ruimte tussen tab en knokkel maar 0,4 mm.
De spacer gaat daarom door de lege lagerzitting naar binnen, vóór het lager.
Een verzinking van 0,5 mm in de tab centreert hem.
De spacer wordt daardoor 1,9 mm lang (met 0,5 mm-shims: 4 shims, 2,0 mm).

**F3 - Naad tussen de wangen.**
Boven de as botsten de wangen bij het openen, tot ongeveer 0,75 mm per wang bij 5-15°.
Die rand is nu een boog om de as.
De naad blijft 0,5 mm waar product kan zitten. Hij opent tot ongeveer 2,5 mm aan de bovenkant, buiten de eindwand.

**F4 - Fits in een andere printrichting.**
De inserts in tabs, interfaceblok en armen en de schroefgaten van de beugel printen horizontaal.
R1-I en R1-C testten die verticaal.
Spec sectie 11 vraagt dan een nieuwe fit-test.
Voorstel: twee horizontale pilots en twee horizontale gaten aan de R1-print toevoegen, of ze controleren op de eerste Fase C-print.

## Afwijkingen en aanvullingen ten opzichte van de spec

Elke waarde is een benoemde parameter in het model. Status: Suggested of Provisional.

| Onderwerp | Waarde | Spec-verwijzing |
|---|---|---|
| Tab: dikte / breedte / boss | 9 / 8 / Ø 10 | Sectie 6, feasibility flag |
| Spleet wang-tab-knokkel | 0,4 (moving_clearance) | Sectie 6 |
| Brug om de tab | r 5,4-8, bijgesneden door het printbed | Sectie 6 |
| Lip: dikte / hoekspeling | 2,4 / 10° bij 45° (5° bij 50°) | Sectie 6 |
| Naad wangen boven de as | Boog, straal hinge_axis_y - gap/2 | F3 |
| Montagesleuf | assembly_dir 255°, assembly_angle 10° | F1 |
| Binnenspacer | 1,9 lang, verzinking 0,5 | F2; sectie 5 noemde 1,4 |
| spacer_od | 4,6 | PROVISIONAL tot bearing_seal_id gemeten is |
| Links | Verschillende lengte, dikte 4, breedte 8 | Sectie 7 noemt Link_A / Link_B |
| Pinnen | Geprinte bussen, door M3 geklemd; ringen toegestaan buiten de lagerstack | Sectie 5 |
| loadcell_z | Bandmidden + 1 mm | Sectie 5 "at band height"; geeft 2 mm boven de servo-oren |
| Interfaceblok achter | Z 88,5 tot 100, door een uitsparing in de wang (cheek_notch_overlap 8, cheek_notch_clearance 1) | Sectie 6 noemt de interface, geen maat; fout 1 |
| Servo-maten | Oren, 21,65-referentie, spline, horn: PROVISIONAL | Sectie 5, te meten |
| Spout | Ø 60, 10 boven de band | PROVISIONAL plaatshouder |

## Openstaande punten

- **Opslaan in de cloud:** Fusion stond offline ("CB_NA - System in offline state"). Het model staat lokaal als `phase-c/WB-phase-c-assembly.f3d`. Het open document heet nog "Untitled". Opslaan als `phase-c` in project Biomimicry, map "Weighing Bucket V3" zodra Fusion online is.
- **Joints in Fusion (opgelost in de joints-sessie, 18 november 2026):** de Fusion-joints sturen nu de gesloten lus aan.
  Drive Joints op "servo output" draait de crank, en link A, link B en beide deuren volgen.
  Positief = open: de crankhoek vanaf dicht is de jointwaarde, de deurhoek is de waarde van "hinge door A" en "hinge door B".
  Gemeten via de API: crank 34,2 / 56,2 / 87,7 / 102,5° geeft deur A 18,38 / 30,38 / 44,99 / 50,00° en deur B 18,33 / 30,22 / 45,12 / 50,16°; alles binnen 0,1° van de kinematica.
  Een sweep van 213 stappen (sprongen 0 - 102,5 - 0 en per 1° heen en terug) geeft geen takwissel; het grootste verschil A - B is 0,17°.
  Er waren vier oorzaken, alle vier in `joints.py`:
  1. Verkeerde as: bij een cilindervlak is de joint-Z de cilinderas (wereld-X). `XAxisJointDirection` draaide om wereld-Z, en zo zat de lus vast. Nu `ZAxisJointDirection`.
  2. Beide `Door`-occurrences krijgen bij de build `isGroundToParent = True`. Een vastgezette deur blokkeert de hele lus. `joints.py` zet dat nu voor alle occurrences uit.
  3. Zonder limieten springt deur B bij een grote stap naar de tweede oplossing van de vierstangen (82° of meer). De scharnieren hebben nu limieten van -1° tot `door_open_max + door_overtravel` + 1°. Die 1° is alleen tolerantie: deur B loopt bij 50° 0,16° voor op deur A.
  4. Zonder limieten op "servo output" kon de crank in de UI voorbij dicht draaien (slepen, Animate Joint). De deuren kunnen niet voorbij dicht, dus de solver koos een fysiek onmogelijke stand: bij crank -106,6° stond deur A op 9,6° en deur B op 0,5° (scheef dicht). "servo output" heeft nu limieten van 0 tot de crankhoek bij deur A = `door_open_max + door_overtravel` (102,489°). `joints.py` laat Fusion die hoek zelf bepalen: het stuurt scharnier A naar de limiet en leest de crank af.
  Getest: sprongen op de servo-joint, beide scharnieren en twee pinnen (ook naar -106,6°, 200° en 300°) geven nooit meer een scheve stand.
  Verder staat het bewegende onderdeel nu eerst in elke revolute joint, zodat positief openen betekent.
  `motion_study.py` geeft na de wijziging exact dezelfde uitvoer (lussluiting 0, zelfde spelingen).
  Let op: `motion_study.py` verplaatst onderdelen met `transform2` en zet ze aan het eind dicht terug. Na handmatig sturen: kies "Revert" (positie niet vastleggen), dan blijven de joints op 0.
  De rebuild is getest in een leeg document; daarbij bleek `build_phase_c.py` te falen op parameters die vóór hun invoer staan (bijvoorbeeld `servo_shaft_offset`). `set_params` probeert zulke parameters nu in een volgende ronde opnieuw.
  Niet getest: de Drive Joints-dialoog zelf in de Fusion-UI. De API-aanroep (`jointMotion.rotationValue`) en een schermafbeelding van de viewport bij 87,7° tonen hetzelfde gedrag.
- **Printbestanden:** niet gemaakt, want de fit-maten zijn nog plaatshouders. `export_print_meshes.py` exporteert pas als `phase_b_status` met COMPLETE begint.
- **Te meten:** servo-oren, de 21,65-referentie, spline-hoogte en het schroefpatroon van de horn. Let op: de crankpinnen op r 8 en 8,5 kunnen met de hornschroeven botsen. Verder de diameter van de lagerloopring en de afdichting, het gatenpatroon (5/15/40) en de pijlrichting van de load cell, en of er M4-schroeven zijn.
- **Sterkte daken boven de wang (vraag van Kraiwin, toetsingssessie):** elke pivot-tab hangt aan een dak van 4,5 mm boven de wang (roof_z0 95,5 tot 100). Dat dak draagt de deurlast naar de band. Nog niet gerekend of getest; meenemen bij de aanslagen (punt 4) en de eerste print.
- **Bestellen:** metalen shims 3 × 5 × 0,5 (buitendiameter onder de gemeten afdichtingsdiameter).
- **Niet gemodelleerd:** torsie van de voornaad met 20 g (front_seam_max) blijft een fysieke test.
- **Massa:** gerekend als massief PLA; met de echte infill is het minder.
- **Linkage:** opgelost voor door_slope 45° en de huidige X-stack. Na een wijziging daarvan `linkage_study.py` opnieuw draaien en de linkage-parameters bijwerken.

## Observatie

Bij de "flat-top" zitting uit R1-H ligt de vlakke bovenkant onder de top van de cirkel (vlak op 3,73, cirkeltop op 4,05).
De zitting gedraagt zich dus als een ronde zitting met twee kleine zijwiggen.
Fase C gebruikt dezelfde constructie, dus het coupon-resultaat geldt ook hier.

## Bestanden in `phase-c/`

| Bestand | Inhoud |
|---|---|
| `C-result-sheet.md` | Technisch resultaatblad (Engels) |
| `C-sessieverslag.md` | Dit verslag |
| `WB-phase-c-assembly.f3d` | Native Fusion-archief met componenten, parameters en joints |
| `build_phase_c.py` | Bouwt de volledige assembly opnieuw op uit de parameters; schrijft nooit een fit-parameter |
| `joints.py` | As-built joints; servo output stuurt de gesloten lus aan (positief = open) |
| `motion_study.py` | Beweging 0-50°, lussluiting, spelingen, interferentie; met context "assembly" de montageweg |
| `linkage_study.py` | Optimalisatie van crank, arm en links (numpy, scipy) |
| `export_print_meshes.py` | Georiënteerde STL en 3MF per printdeel, alleen bij COMPLETE |
| `images/` | Aanzichten bij 0, 30,4 en 45°, achteraanzichten, doorsnede pivot-stack, doorsnede crush-rib-zitting |

Opnieuw opbouwen: leeg design openen, `phase-a/apply_phase_b_results.py`, dan `build_phase_c.py`, dan `joints.py`, dan `apply_phase_b_results.py` opnieuw (dat zet de `[crush-rib]`-onderdrukking).
Scripts draaien via de Fusion MCP op `http://127.0.0.1:27181/mcp` (featureType "script").

## Voorstel voor de toetsingssessie

1. Elke eis uit spec sectie 2, 6, 7 en 8 langslopen tegen dit verslag en het resultaatblad.
2. Beslissen over F1-F4.
3. Daarna Revision 8 van de spec schrijven met de aangenomen wijzigingen en de nieuwe parameters.
