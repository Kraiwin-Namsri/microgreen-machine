"""Zet alle PNG-figuren met bijschrift in een Word-document per taal."""

import os
import sys

from docx import Document
from docx.shared import Cm, Pt

CAPTIONS = {
    "nl": [
        "Systeemoverzicht van de portioneermachine (proof of concept). Een slurf op een XYZ-portaal zuigt microgreens laag voor laag uit een krat op een weegcel (1, 2). In de expansiekamer daalt de luchtsnelheid onder de valsnelheid van de plukjes, waardoor het product uitvalt (3). Een passieve tuimelklep stort porties van circa 4 g in een Da Vinci-vertakking (4, 5), die het product door zwaartekracht verdeelt over vier weegbakjes (6). Bij ten minste 11 g en een aanwezig verpakkingsbakje stort een weegbakje via een wisselbaar opzetstuk (7) in het verpakkingsbakje (8). h: afstand tussen mond en product, bepaald met de formule van Schulz et al.",
        "Vertakking volgens de regel van Da Vinci. (a) De som van de doorsneden van de takken is gelijk aan de doorsnede van de stam. (b) Ruimtelijke 2 × 2-vertakking in bovenaanzicht; de smalste tak d_min wordt bepaald met een valtest en via de regel teruggerekend naar de stam. (c) Gemiddelde stroomsnelheid per vertakkingsniveau ten opzichte van de stam volgens Da Vinci (constante totale doorsnede) en de wet van Murray (constante som van D³), bij gelijke verdeling over de takken.",
        "Werking van de passieve tuimelklep, naar analogie van de trickle valve onder een industriële cycloon. (a) De onderdruk Δp en het contragewicht houden de klep dicht terwijl het product zich ophoopt. (b) Zodra het moment van de portie groter is dan het sluitmoment, valt de klep open. (c) Daarna valt de klep vanzelf terug dicht. m_p: massa van de portie; m_c: contragewicht; A: klepoppervlak; r_p, r_A, r_c: armen ten opzichte van het scharnier.",
        "Besturing per weegbakje. (a) Beslislogica. (b) Illustratief verloop van de massa in één weegbakje: porties van circa 1 g, storten zodra de drempel van 11 g is bereikt en er een verpakkingsbakje aanwezig is. Zonder verpakkingsbakje buffert het weegbakje (grijs).",
        "Besturings- en loggingarchitectuur. Eén microcontroller leest vijf weegcellen (via HX711) en vier sensoren uit en stuurt de vier klepjes en het portaal aan. Alle gewichten worden met één klok gelogd, zodat de hoeveelheid product onderweg uit de massabalans volgt.",
        "(a) Direct storten in de eerste versie. (b) Combineren als subset selection problem (SSP), voorbereid als uitbreiding. De getoonde massa’s zijn illustratief.",
        "Bekende failure modes, waar ze in de meetdata zichtbaar worden en de voorbereide ingreep. Een ingreep wordt pas uitgevoerd als de failure mode zich in de tests voordoet.",
        "Volgorde van ontwikkelen, met de bepalende test per fase en het succescriterium van het project.",
    ],
    "en": [
        "System overview of the portioning machine (proof of concept). A suction trunk on an XYZ gantry picks up microgreens layer by layer from a crate on a load cell (1, 2). In the expansion chamber the air velocity drops below the settling velocity of the tufts, so the product falls out (3). A passive tipping valve releases portions of about 4 g into a Da Vinci branching (4, 5), which distributes the product by gravity over four weigh buckets (6). Once a bucket holds at least 11 g and a packaging tray is present, it dumps through an exchangeable adapter spout (7) into the tray (8). h: nozzle-to-product distance, set using the formula of Schulz et al.",
        "Branching according to Da Vinci’s rule. (a) The sum of the branch cross-sections equals the cross-section of the trunk. (b) Spatial 2 × 2 branching in top view; the narrowest branch d_min is determined with a drop test and scaled back to the trunk using the rule. (c) Mean flow velocity per branching level relative to the trunk for Da Vinci (constant total cross-section) and Murray’s law (constant sum of D³), assuming an equal split.",
        "Working principle of the passive tipping valve, analogous to the trickle valve below an industrial cyclone. (a) The vacuum Δp and the counterweight keep the valve closed while product accumulates. (b) As soon as the moment of the portion exceeds the closing moment, the valve opens. (c) The valve then falls back closed by itself. m_p: portion mass; m_c: counterweight; A: valve area; r_p, r_A, r_c: lever arms relative to the pivot.",
        "Control per weigh bucket. (a) Decision logic. (b) Illustrative mass history of one weigh bucket: portions of about 1 g, dumping once the 11 g threshold is reached and a packaging tray is present. Without a tray the bucket buffers (grey).",
        "Control and logging architecture. A single microcontroller reads five load cells (via HX711) and four sensors and drives the four flaps and the gantry. All weights are logged on a single clock, so the amount of product in transit follows from the mass balance.",
        "(a) Direct dumping in the first version. (b) Combining as a subset selection problem (SSP), prepared as an extension. The masses shown are illustrative.",
        "Known failure modes, where they become visible in the measured data, and the prepared intervention. An intervention is only implemented if the failure mode occurs during testing.",
        "Order of development, with the governing test per phase and the project success criterion.",
    ],
}

WORD = {"nl": "Figuur", "en": "Figure"}

here = os.path.dirname(os.path.abspath(__file__))
for lang in ("nl", "en"):
    files = sorted(f for f in os.listdir(os.path.join(here, "png", lang)) if f.endswith(".png"))
    doc = Document()
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Cm(2.5)
    style = doc.styles["Normal"]
    style.font.name = "Arial"
    style.font.size = Pt(10)
    for k, (f, cap) in enumerate(zip(files, CAPTIONS[lang]), start=1):
        doc.add_picture(os.path.join(here, "png", lang, f), width=Cm(16))
        p = doc.add_paragraph(style="Caption")
        r = p.add_run(f"{WORD[lang]} {k}. ")
        r.bold = True
        p.add_run(cap)
        if k < len(files):
            doc.add_page_break()
    out = os.path.join(here, f"figuren_portioneermachine_{lang}.docx")
    doc.save(out)
    print(out)
