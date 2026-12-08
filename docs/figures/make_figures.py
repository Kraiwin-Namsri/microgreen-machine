"""Genereert de figuren voor het proposal (portioneermachine met slurf,
Da Vinci-vertakking en weegbakjes) als SVG in het Nederlands en Engels.

Gebruik: python3 make_figures.py  -> schrijft svg/<lang>/figN_*.svg
"""

import math
import os
import re

FONT = "Arial, Helvetica, sans-serif"
INK = "#1a1a1a"
GREY = "#6e6e6e"
LIGHT = "#e9e9e9"
MID = "#bdbdbd"
GREEN = "#009E73"      # productstroom (Okabe-Ito)
GREEN_FILL = "#cfeadf"
BLUE = "#0072B2"       # luchtstroom
ORANGE = "#D55E00"     # aansturing / actuatoren
YELLOW = "#E69F00"
CARD = "#ead9b8"       # karton

# --------------------------------------------------------------------------
# Teksten
# --------------------------------------------------------------------------

S = {
    # Figuur 1
    "f1_1": ("Krat op weegcel", "Crate on load cell"),
    "f1_2": ("Slurf (zuigslang) op\nXYZ-portaal", "Suction trunk (hose)\non XYZ gantry"),
    "f1_3": ("Expansiekamer met gaas", "Expansion chamber\nwith mesh"),
    "f1_4": ("Passieve tuimelklep\nmet contragewicht", "Passive tipping valve\nwith counterweight"),
    "f1_5": ("Da Vinci-vertakking (1 → 4)", "Da Vinci branching (1 → 4)"),
    "f1_6": ("Weegbakje met weegcel\nen klepje", "Weigh bucket with\nload cell and flap"),
    "f1_7": ("Opzetstuk (uitlooptrechter)", "Adapter spout"),
    "f1_8": ("Verpakkingsbakje op\nsensorpositie", "Packaging tray on\nsensor position"),
    "f1_prod": ("Productstroom", "Product flow"),
    "f1_air": ("Luchtstroom", "Air flow"),
    "f1_fan": ("naar ventilator", "to fan"),
    "f1_mesh": ("gaas\n(vangnet)", "mesh\n(safety net)"),
    "f1_vel": ("v_{lucht} < v_{val}", "v_{air} < v_{settling}"),
    "f1_layers": ("laag voor laag", "layer by layer"),
    "f1_h": ("h", "h"),
    "f1_note": ("Schematisch zijaanzicht; de vier uitgangen liggen in werkelijkheid in een 2 × 2-opstelling (Fig. 2).",
                "Schematic side view; in reality the four outlets are arranged 2 × 2 (Fig. 2)."),
    "f1_legend": ("Onderdelen", "Components"),
    "f1_hose": ("product + lucht", "product + air"),
    # Figuur 2
    "f2_a": ("Regel van Da Vinci", "Da Vinci’s rule"),
    "f2_b": ("2 × 2-vertakking (bovenaanzicht)", "2 × 2 branching (top view)"),
    "f2_c": ("Stroomsnelheid per niveau", "Flow velocity per level"),
    "f2_stam": ("stam", "trunk"),
    "f2_tak": ("tak", "branch"),
    "f2_rule1": ("A_{0} = A_{1} + A_{2}", "A_{0} = A_{1} + A_{2}"),
    "f2_rule2": ("bij gelijke takken: D_{1} = D_{0} / √2", "equal branches: D_{1} = D_{0} / √2"),
    "f2_bucket": ("weegbakje", "weigh bucket"),
    "f2_l1": ("niveau 1", "level 1"),
    "f2_l2": ("niveau 2", "level 2"),
    "f2_size1": ("Maatgevend: smalste tak d_{min} (valtest)", "Governing: narrowest branch d_{min} (drop test)"),
    "f2_size2": ("→ D_{2} = d_{min},  D_{1} = √2·d_{min},  D_{0} = 2·d_{min}",
                 "→ D_{2} = d_{min},  D_{1} = √2·d_{min},  D_{0} = 2·d_{min}"),
    "f2_yaxis": ("v / v_{stam}", "v / v_{trunk}"),
    "f2_xaxis": ("vertakkingsniveau", "branching level"),
    "f2_dv": ("Da Vinci (ΣA constant)", "Da Vinci (ΣA constant)"),
    "f2_mu": ("Murray (ΣD^{3} constant)", "Murray (ΣD^{3} constant)"),
    "f2_angle": ("α > α_{glij} (kanteltest)", "α > α_{slide} (tilt test)"),
    "f2_assume": ("Aanname: gelijke verdeling over de takken.", "Assumption: equal split between branches."),
    # Figuur 3
    "f3_a": ("Dicht: product hoopt op", "Closed: product accumulates"),
    "f3_b": ("Open: portie valt", "Open: portion drops"),
    "f3_c": ("Dicht: klep valt terug", "Closed: valve falls back"),
    "f3_chamber": ("expansiekamer (onderdruk)", "expansion chamber (vacuum)"),
    "f3_branch": ("naar vertakking", "to branching"),
    "f3_pivot": ("scharnier", "pivot"),
    "f3_cw": ("contragewicht", "counterweight"),
    "f3_eq_lbl": ("Klep opent zodra", "Valve opens when"),
    "f3_eq": ("m_{p}·g·r_{p}  >  Δp·A·r_{A}  +  m_{c}·g·r_{c}",
              "m_{p}·g·r_{p}  >  Δp·A·r_{A}  +  m_{c}·g·r_{c}"),
    "f3_eq2": ("Portie m_{p} ≈ 4 g, instelbaar met contragewicht m_{c} of arm r_{c}. Geen aandrijving nodig.",
               "Portion m_{p} ≈ 4 g, adjustable via counterweight m_{c} or arm r_{c}. No actuator required."),
    # Figuur 4
    "f4_a": ("Besturing per weegbakje", "Control per weigh bucket"),
    "f4_b": ("Massa in weegbakje (illustratief)", "Mass in weigh bucket (illustrative)"),
    "f4_n1": ("Portie (≈ 1 g) valt\nin weegbakje i", "Portion (≈ 1 g) drops\ninto weigh bucket i"),
    "f4_d1": ("m_{i} ≥ 11 g?", "m_{i} ≥ 11 g?"),
    "f4_d2": ("Verpakkingsbakje\naanwezig?", "Packaging tray\npresent?"),
    "f4_n2": ("Klepje open gedurende\nvaste tijd t_{open}", "Flap open for\nfixed time t_{open}"),
    "f4_n3": ("Klepje dicht,\nlog m_{i}(t) naar CSV", "Flap closed,\nlog m_{i}(t) to CSV"),
    "f4_yes": ("ja", "yes"),
    "f4_no": ("nee", "no"),
    "f4_wait": ("volgende portie", "next portion"),
    "f4_buf": ("bufferen", "buffer"),
    "f4_y": ("m_{i} (g)", "m_{i} (g)"),
    "f4_x": ("tijd", "time"),
    "f4_thr": ("drempel 11 g", "threshold 11 g"),
    "f4_open": ("klepje open", "flap open"),
    "f4_absent": ("geen verpakkingsbakje:\nweegbakje buffert", "no packaging tray:\nbucket buffers"),
    "f4_step": ("portie", "portion"),
    # Figuur 5
    "f5_mcu": ("Microcontroller", "Microcontroller"),
    "f5_mcu2": ("ESP32 / Arduino", "ESP32 / Arduino"),
    "f5_in": ("Sensoren", "Sensors"),
    "f5_out": ("Actuatoren", "Actuators"),
    "f5_lc0": ("Weegcel krat", "Crate load cell"),
    "f5_lc": ("4 × weegcel weegbakje", "4 × weigh bucket load cell"),
    "f5_hx": ("HX711", "HX711"),
    "f5_sens": ("4 × sensor verpakkingsbakje", "4 × packaging tray sensor"),
    "f5_sens2": ("microswitch of IR", "microswitch or IR"),
    "f5_flap": ("4 × klepje weegbakje", "4 × weigh bucket flap"),
    "f5_gantry": ("XYZ-portaal slurf", "XYZ gantry of trunk"),
    "f5_gantry2": ("3 assen (hoogte per laag)", "3 axes (height per layer)"),
    "f5_laptop": ("Laptop: logging naar CSV", "Laptop: logging to CSV"),
    "f5_laptop2": ("alle gewichten met tijdstempel, één klok", "all weights time-stamped, single clock"),
    "f5_usb": ("USB (serieel)", "USB (serial)"),
    "f5_mb_t": ("Massabalans (product onderweg)", "Mass balance (product in transit)"),
    "f5_mb": ("m_{systeem}(t) = Δm_{krat}(t) − Σ m_{i}(t)", "m_{system}(t) = Δm_{crate}(t) − Σ m_{i}(t)"),
    "f5_mod": ("Elke module heeft een eigen stekker en een eigen stuk code.",
               "Each module has its own connector and its own code module."),
    "f5_meas": ("meting", "measurement"),
    "f5_cmd": ("aansturing", "command"),
    # Figuur 6
    "f6_a": ("Direct storten (eerste versie)", "Direct dumping (first version)"),
    "f6_b": ("Combineren via SSP (uitbreiding)", "Combining via SSP (extension)"),
    "f6_rule_a": ("Elk weegbakje stort bij m_{i} ≥ 11 g\nin zijn eigen verpakkingsbakje.",
                  "Each bucket dumps into its own\npackaging tray once m_{i} ≥ 11 g."),
    "f6_rule_b": ("Kies deelverzameling S met 11 g ≤ Σ_{i∈S} m_{i} ≤ 15 g,\nzo dicht mogelijk bij 11 g.",
                  "Choose subset S with 11 g ≤ Σ_{i∈S} m_{i} ≤ 15 g,\nas close to 11 g as possible."),
    "f6_common": ("gezamenlijke trechter", "common funnel"),
    "f6_own": ("eigen opzetstuk", "own spout"),
    "f6_sum": ("5,8 + 5,2 = 11,0 g", "5.8 + 5.2 = 11.0 g"),
    "f6_trigger": ("Overstappen als minder dan 80% van de bakjes goed is; eerst simuleren op gelogde data.",
                   "Switch when fewer than 80% of trays pass; simulate on logged data first."),
    "f6_same": ("Zelfde weegbakjes, weegcellen en klepjes; alleen ander opzetstuk + software.",
                "Same weigh buckets, load cells and flaps; only a different spout + software."),
    "f6_sel": ("geselecteerd", "selected"),
    # Figuur 7
    "f7_h1": ("Failure mode", "Failure mode"),
    "f7_h2": ("Waar zichtbaar in de meetdata", "Where visible in the measured data"),
    "f7_h3": ("Voorbereide ingreep", "Prepared intervention"),
    "f7_r1": ("Tegenstroom bij de\ntuimelklep", "Backflow at the\ntipping valve"),
    "f7_r1b": ("Product blaast terug; porties\nkomen onregelmatig aan", "Product is blown back; portions\narrive irregularly"),
    "f7_r1c": ("Dubbele klep (sluis)", "Double valve (airlock)"),
    "f7_r2": ("Product blijft hangen\nin de vertakking", "Product gets stuck\nin the branching"),
    "f7_r2b": ("Een of meer weegbakjes\nblijven achter in gewicht", "One or more buckets\nlag behind in mass"),
    "f7_r2c": ("Trilmotor op het\nvertakkingselement", "Vibration motor on the\nbranching element"),
    "f7_r3": ("Te veel spreiding\ntussen weegbakjes", "Too much spread\nbetween buckets"),
    "f7_r3b": ("< 80% goede bakjes;\nspreiding in de log", "< 80% passing trays;\nspread in the log"),
    "f7_r3c": ("SSP: gezamenlijke\ntrechter + software", "SSP: common funnel\n+ software"),
    "f7_r4": ("Aanvoer schommelt\nper laag", "Supply fluctuates\nper layer"),
    "f7_r4b": ("Weegcel krat:\nafname per laag", "Crate load cell:\ndecrease per layer"),
    "f7_r4c": ("Hoogte slurf regelen op\nde weegcel van de krat", "Control trunk height on\nthe crate load cell"),
    "f7_r5": ("Vertraging: te veel\nproduct onderweg", "Delay: too much\nproduct in transit"),
    "f7_r5b": ("m_{systeem} = Δm_{krat} − Σ m_{i}", "m_{system} = Δm_{crate} − Σ m_{i}"),
    "f7_r5c": ("Slurf sneller omhoog, sneller legen,\nmeer uitgangen of trager aanvoeren", "Raise trunk faster, empty faster,\nmore outlets or slower supply"),
    "f7_ku": ("known unknown", "known unknown"),
    # Figuur 8
    "f8_p1": ("Eén weegbakje", "Single weigh bucket"),
    "f8_p1b": ("één weegbakje vult één\nverpakkingsbakje; met de\nhand gevoed",
               "one bucket fills one\npackaging tray;\nfed by hand"),
    "f8_p2": ("Vertakking +\nvier weegbakjes", "Branching +\nfour weigh buckets"),
    "f8_p2b": ("kern van het proof of concept;\nmet de hand bovenin\ngestrooid",
               "core of the proof of concept;\nproduct sprinkled in\nat the top by hand"),
    "f8_p3": ("Afscheider +\ntuimelklep", "Separator +\ntipping valve"),
    "f8_p3b": ("expansiekamer\ngedimensioneerd\nop de valsnelheid", "expansion chamber\nsized on the\nsettling velocity"),
    "f8_p4": ("Slurf +\nXYZ-portaal", "Trunk +\nXYZ gantry"),
    "f8_p4b": ("volledige keten:\nkrat → verpakkingsbakje", "full chain:\ncrate → packaging tray"),
    "f8_par": ("Zuigtest slurf (onafhankelijk, start direct)", "Trunk suction test (independent, starts immediately)"),
    "f8_t1": ("weegtest → gewicht verpakkingsbakje", "weighing test → tray weight"),
    "f8_t2": ("valtest buizen → d_{min}", "tube drop test → d_{min}"),
    "f8_t3b": ("valtest plukjes → v_{val}", "tuft drop test → v_{settling}"),
    "f8_t3": ("zuigtest → h (Schulz et al.)", "suction test → h (Schulz et al.)"),
    "f8_goal": ("Succescriterium: ≥ 80% van de verpakkingsbakjes\nin één keer goed (gelijk aan handwerk)",
                "Success criterion: ≥ 80% of packaging trays\npass first time (equal to manual work)"),
    "f8_phase": ("Fase", "Phase"),
    "f8_test": ("Bepalende test", "Governing test"),
    "f8_order": ("volgorde van ontwikkelen", "order of development"),
}


def t(key, lang):
    return S[key][0 if lang == "nl" else 1]


# --------------------------------------------------------------------------
# SVG-hulpfuncties
# --------------------------------------------------------------------------

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rich(s):
    """Zet m_{i} en D^{3} om naar tspans met sub- en superscript."""
    out = []
    pos = 0
    for m in re.finditer(r"([_^])\{([^}]*)\}", s):
        out.append(esc(s[pos:m.start()]))
        dy = "0.3em" if m.group(1) == "_" else "-0.45em"
        back = "-0.3em" if m.group(1) == "_" else "0.45em"
        out.append(f'<tspan dy="{dy}" font-size="72%">{esc(m.group(2))}</tspan><tspan dy="{back}">​</tspan>')
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out)


def text(x, y, s, size=26, anchor="start", weight="normal", fill=INK, italic=False, lh=1.22):
    lines = s.split("\n")
    style = ' font-style="italic"' if italic else ""
    parts = []
    for i, line in enumerate(lines):
        parts.append(f'<tspan x="{x}" y="{y + i * size * lh:.1f}">{rich(line)}</tspan>')
    return (f'<text font-family="{FONT}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{fill}"{style}>{"".join(parts)}</text>')


def line(x1, y1, x2, y2, stroke=INK, w=3, dash=None, marker=None, cap="butt"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{w}" stroke-linecap="{cap}"{d}{m}/>')


def rect(x, y, w, h, fill="none", stroke=INK, sw=3, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d}/>')


def path(d, fill="none", stroke=INK, w=3, dash=None, marker=None, join="round", cap="round", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
            f'stroke-linejoin="{join}" stroke-linecap="{cap}"{da}{m}{extra}/>')


def circle(cx, cy, r, fill="none", stroke=INK, sw=3):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def callout(n, x, y, tx, ty):
    """Genummerde marker op (x, y) met een aanwijslijn naar (tx, ty)."""
    return (line(x, y, tx, ty, stroke=INK, w=2) + circle(tx, ty, 4, fill=INK, sw=0)
            + circle(x, y, 23, fill="white", stroke=INK, sw=2.5)
            + text(x, y + 10, str(n), size=29, anchor="middle", weight="bold"))


def panel_label(x, y, letter, title):
    return (text(x, y, f"({letter})", size=30, weight="bold")
            + text(x + 52, y, title, size=28, weight="bold"))


def arrow_markers():
    out = []
    for name, col in (("aInk", INK), ("aGreen", GREEN), ("aBlue", BLUE), ("aOrange", ORANGE), ("aGrey", GREY)):
        out.append(
            f'<marker id="{name}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4.2" '
            f'markerHeight="4.2" orient="auto-start-reverse" markerUnits="strokeWidth">'
            f'<path d="M0,0.5 L10,5 L0,9.5 z" fill="{col}"/></marker>')
    return "<defs>" + "".join(out) + "</defs>"


def svg(width, height, body):
    mm_w = 160
    mm_h = mm_w * height / width
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{mm_w}mm" height="{mm_h:.2f}mm" '
            f'viewBox="0 0 {width} {height}">'
            f'{arrow_markers()}<rect width="{width}" height="{height}" fill="white"/>{body}</svg>\n')


def tube(points, width, outline=INK, fill="white", cap="butt"):
    """Buis als dikke lijn: eerst de omtrek, dan het binnenste."""
    d = "M" + " L".join(f"{x},{y}" for x, y in points)
    return (path(d, stroke=outline, w=width + 6, join="round", cap=cap),
            path(d, stroke=fill, w=width, join="round", cap=cap))


def fork(base, junction, tops, w_trunk, w_branch):
    """Gesloten omtrek van een Y-vertakking (stam met twee takken)."""
    def off(p, q, h, side):
        dx, dy = q[0] - p[0], q[1] - p[1]
        n = math.hypot(dx, dy)
        nx, ny = -dy / n * side, dx / n * side
        return (p[0] + nx * h, p[1] + ny * h), (q[0] + nx * h, q[1] + ny * h)

    def meet(a1, a2, b1, b2):
        d = (a2[0] - a1[0]) * (b2[1] - b1[1]) - (a2[1] - a1[1]) * (b2[0] - b1[0])
        u = ((b1[0] - a1[0]) * (b2[1] - b1[1]) - (b1[1] - a1[1]) * (b2[0] - b1[0])) / d
        return (a1[0] + u * (a2[0] - a1[0]), a1[1] + u * (a2[1] - a1[1]))

    ht, hb = w_trunk / 2, w_branch / 2
    l, r = tops
    tl = off(base, junction, ht, -1)
    tr = off(base, junction, ht, 1)
    lo = off(junction, l, hb, -1)
    li = off(junction, l, hb, 1)
    ro = off(junction, r, hb, 1)
    ri = off(junction, r, hb, -1)
    p1 = meet(*tl, *lo)
    crotch = meet(*li, *ri)
    p2 = meet(*tr, *ro)
    pts = [tl[0], p1, lo[1], li[1], crotch, ri[1], ro[1], p2, tr[0]]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def blob(cx, cy, r=7, fill=GREEN):
    """Plukje microgreens: drie overlappende cirkels."""
    return (f'<g fill="{fill}">'
            f'<circle cx="{cx}" cy="{cy}" r="{r}"/><circle cx="{cx + r * 0.9}" cy="{cy - r * 0.5}" r="{r * 0.75}"/>'
            f'<circle cx="{cx - r * 0.8}" cy="{cy - r * 0.6}" r="{r * 0.65}"/></g>')


# --------------------------------------------------------------------------
# Figuur 1: systeemoverzicht
# --------------------------------------------------------------------------

def fig1_parts(lang):
    """Figuur 1 per onderdeel, zodat de slides één module kunnen markeren."""
    parts = {}
    b = parts["floor"] = []
    floor = 1040
    b.append(line(40, floor, 1200, floor, stroke=GREY, w=2.5))
    for x in range(50, 1200, 28):
        b.append(line(x, floor, x - 14, floor + 14, stroke=MID, w=1.5))

    # 1. Krat op weegcel
    b = parts["crate"] = []
    b.append(rect(300, 994, 60, 46, fill="#4a4a4a", stroke=INK, sw=2))
    b.append(path("M308,1017 l8,-10 l8,20 l8,-20 l8,20 l8,-20 l6,10", stroke="white", w=2))
    b.append(rect(100, 980, 460, 14, fill=MID, stroke=INK, sw=2.5))
    prod_top = "M114,870 q22,-14 44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t28,0"
    b.append(path(prod_top + " L546,976 L114,976 Z", fill=GREEN_FILL, stroke="none"))
    b.append(path(prod_top, stroke=GREEN, w=3))
    for y in (906, 942):
        b.append(line(116, y, 544, y, stroke=GREEN, w=1.8, dash="8 8"))
    b.append(text(536, 934, t("f1_layers", lang), size=27, anchor="end", fill=GREEN, italic=True))
    b.append(path("M110,830 V978 H550 V830", stroke=INK, w=5, join="miter", cap="square"))

    # 2. Portaal en slurf
    b = parts["trunk"] = []
    b.append(rect(70, 392, 18, 588, fill=LIGHT, stroke=INK, sw=2.5))
    b.append(rect(572, 392, 18, 588, fill=LIGHT, stroke=INK, sw=2.5))
    b.append(rect(60, 376, 540, 18, fill=LIGHT, stroke=INK, sw=2.5))
    hose = "M330,790 V300 C330,200 380,170 470,170 L640,170 C720,170 730,270 800,270"
    b.append(path(hose, stroke=INK, w=30, cap="butt"))
    b.append(path(hose, stroke="white", w=22, cap="butt"))
    b.append(path(hose, stroke="#d9d9d9", w=22, cap="butt", dash="3 9"))
    b.append(path("M311,790 L292,836 L368,836 L349,790 Z", fill=LIGHT, stroke=INK, w=3))
    b.append(rect(296, 362, 68, 46, fill="white", stroke=INK, sw=3, rx=4))
    # productstroom langs slurf
    b.append(path("M470,132 L630,132", stroke=GREEN, w=4, marker="aGreen"))
    b.append(text(550, 114, t("f1_hose", lang), size=27, anchor="middle", fill=GREEN))
    b.append(path("M372,700 L372,560", stroke=GREEN, w=4, marker="aGreen"))
    # hoogte h boven product
    b.append(line(385, 836, 385, 868, stroke=INK, w=2))
    b.append(line(376, 836, 394, 836, stroke=INK, w=2))
    b.append(line(376, 868, 394, 868, stroke=INK, w=2))
    b.append(text(402, 866, t("f1_h", lang), size=32, italic=True))
    # assenkruis
    ox, oy = 150, 540
    b.append(path(f"M{ox},{oy} L{ox + 70},{oy}", stroke=INK, w=2.5, marker="aInk"))
    b.append(path(f"M{ox},{oy} L{ox},{oy - 70}", stroke=INK, w=2.5, marker="aInk"))
    b.append(path(f"M{ox},{oy} L{ox - 40},{oy + 40}", stroke=INK, w=2.5, marker="aInk"))
    b.append(text(ox + 82, oy + 10, "X", size=27, weight="bold"))
    b.append(text(ox - 9, oy - 84, "Z", size=27, weight="bold"))
    b.append(text(ox - 66, oy + 62, "Y", size=27, weight="bold"))
    b.append(path("M286,350 L246,350", stroke=INK, w=2.5, marker="aInk"))
    b.append(path("M374,350 L414,350", stroke=INK, w=2.5, marker="aInk"))

    # 3. Expansiekamer
    b = parts["chamber"] = []
    cx = 930
    b.append(path(f"M800,140 H1060 V340 L{cx + 25},420 V440 H{cx - 25} V420 L800,340 Z",
                  fill="#f4f8fb", stroke="none", w=0))
    b.append(path(f"M{cx - 25},440 V420 L800,340 V140 H1060 V340 L{cx + 25},420 V440", stroke=INK, w=4,
                  join="miter", cap="butt"))
    b.append(line(803, 178, 1057, 178, stroke=INK, w=2, dash="4 5"))
    b.append(path(f"M{cx - 22},140 V70 H1100", stroke=INK, w=4, join="miter", cap="butt"))
    b.append(path(f"M{cx + 22},140 V112 H1100", stroke=INK, w=4, join="miter", cap="butt"))
    b.append(rect(cx - 21, 136, 42, 8, fill="#f4f8fb", stroke="none", sw=0))
    b.append(circle(1135, 91, 32, fill="white", stroke=INK, sw=3))
    b.append(path("M1135,91 L1135,63 M1135,91 L1159,105 M1135,91 L1111,105", stroke=INK, w=3))
    b.append(path("M1000,91 L1060,91", stroke=BLUE, w=4, dash="10 7", marker="aBlue"))
    b.append(text(1135, 156, t("f1_fan", lang), size=27, anchor="middle", fill=BLUE))
    b.append(text(1052, 206, t("f1_mesh", lang), size=22, anchor="end", fill=GREY))
    # lucht vertraagt en gaat omhoog
    b.append(path("M812,270 L866,270", stroke=BLUE, w=4, dash="10 7", marker="aBlue"))
    b.append(path("M876,258 C890,240 895,220 895,190", stroke=BLUE, w=3.5, dash="10 7", marker="aBlue"))
    b.append(path(f"M{cx},170 L{cx},110", stroke=BLUE, w=3.5, dash="10 7", marker="aBlue"))
    # product valt uit
    for (x, y) in ((892, 312), (948, 300), (915, 345), (965, 335), (930, 392)):
        b.append(blob(x, y, 6))
    b.append(path("M846,292 L846,350", stroke=GREEN, w=3.5, marker="aGreen"))
    b.append(path("M1020,282 L1008,340", stroke=GREEN, w=3.5, marker="aGreen"))
    b.append(text(1048, 272, t("f1_vel", lang), size=27, anchor="end", italic=True))

    # 4. Tuimelklep
    b = parts["valve"] = []
    py = 442
    b.append(path(f"M{cx + 32},{py} L{cx - 28},{py}", stroke=INK, w=6, cap="round"))
    b.append(path(f"M{cx + 32},{py} L{cx + 92},{py - 14}", stroke=INK, w=3.5))
    b.append(rect(cx + 86, py - 34, 28, 26, fill=GREY, stroke=INK, sw=2.5))
    b.append(circle(cx + 32, py, 6, fill="white", stroke=INK, sw=2.5))

    # 5. Vertakking
    b = parts["branching"] = []
    b.append(path(f"M{cx - 52},466 L{cx - 22},500 M{cx + 52},466 L{cx + 22},500", stroke=INK, w=4))
    centres = [735, 865, 995, 1125]
    D0, D1, D2 = 44, 31, 22
    segs = [
        ([(cx, 500), (cx, 514)], D0),
        ([(cx, 512), (800, 690)], D1), ([(cx, 512), (1060, 690)], D1),
        ([(800, 688), (735, 790)], D2), ([(800, 688), (865, 790)], D2),
        ([(1060, 688), (995, 790)], D2), ([(1060, 688), (1125, 790)], D2),
    ]
    outer, inner = [], []
    for pts, w in segs:
        o, i = tube(pts, w, fill="#f0f0f0", cap="butt" if w == D0 else "round")
        outer.append(o)
        inner.append(i)
    b += outer + inner
    b.append(path(f"M{cx},490 L{cx},526", stroke=GREEN, w=3.5, marker="aGreen"))

    # 6-8. Weegbakjes, opzetstukken, verpakkingsbakjes
    b = parts["buckets"] = []
    for c in centres:
        b.append(path(f"M{c - 44},796 L{c + 44},796 L{c + 32},878 L{c - 32},878 Z", fill="white", stroke=INK, w=3))
        b.append(blob(c - 6, 866, 6))
        b.append(blob(c + 12, 868, 5))
        b.append(line(c - 32, 884, c + 26, 884, stroke=INK, w=5, cap="round"))
        b.append(circle(c - 32, 884, 4, fill="white", stroke=INK, sw=2))
        b.append(rect(c + 46, 800, 14, 26, fill="#4a4a4a", stroke=INK, sw=1.5))
        b.append(line(c + 60, 813, c + 70, 813, stroke=INK, w=2.5))
        b.append(line(c + 70, 800, c + 70, 826, stroke=INK, w=2.5))
        for k in range(3):
            b.append(line(c + 70, 803 + k * 9, c + 77, 797 + k * 9, stroke=INK, w=1.5))
        b.append(path(f"M{c - 38},896 L{c + 38},896 L{c + 22},950 L{c - 22},950 Z", fill=LIGHT, stroke=INK, w=3))
    b = parts["trays"] = []
    for c in centres:
        b.append(path(f"M{c - 46},964 L{c - 42},1008 L{c + 42},1008 L{c + 46},964", fill=CARD, stroke=INK, w=3,
                      join="miter"))
        b.append(rect(c - 9, 1010, 18, 10, fill=ORANGE, stroke=INK, sw=1.5))
    b.append(rect(670, 1008, 520, 14, fill=MID, stroke=INK, sw=2.5))
    for x in (690, 1170):
        b.append(line(x, 1022, x, floor, stroke=INK, w=4))

    # Genummerde markers
    b = parts["callouts"] = []
    b.append(callout(1, 240, 1015, 300, 1015))
    b.append(callout(2, 230, 650, 312, 650))
    b.append(callout(3, 1120, 300, 1060, 300))
    b.append(callout(4, 1130, 421, cx + 112, 421))
    b.append(callout(5, 1150, 610, 1030, 650))
    b.append(callout(6, 640, 820, 700, 820))
    b.append(callout(7, 640, 918, 710, 918))
    b.append(callout(8, 625, 990, 690, 990))

    b = parts["note"] = []
    b.append(text(40, 1090, t("f1_note", lang), size=21, fill=GREY, italic=True))

    # Legenda
    b = parts["legend"] = []
    lx, ly = 1250, 300
    b.append(text(lx, ly - 40, t("f1_legend", lang), size=26, weight="bold"))
    y = ly
    for n in range(1, 9):
        label = t(f"f1_{n}", lang)
        b.append(circle(lx + 16, y - 8, 16, fill="white", stroke=INK, sw=2))
        b.append(text(lx + 16, y, str(n), size=20, anchor="middle", weight="bold"))
        b.append(text(lx + 46, y, label, size=22))
        y += 38 + 27 * label.count("\n") + 14
    y += 14
    b.append(path(f"M{lx},{y} L{lx + 60},{y}", stroke=GREEN, w=4, marker="aGreen"))
    b.append(text(lx + 78, y + 8, t("f1_prod", lang), size=22))
    y += 44
    b.append(path(f"M{lx},{y} L{lx + 60},{y}", stroke=BLUE, w=4, dash="10 7", marker="aBlue"))
    b.append(text(lx + 78, y + 8, t("f1_air", lang), size=22))
    return parts


def fig1(lang):
    parts = fig1_parts(lang)
    return svg(1600, 1110, "".join("".join(p) for p in parts.values()))


# --------------------------------------------------------------------------
# Figuur 2: Da Vinci-vertakking
# --------------------------------------------------------------------------

def ellipse(cx, cy, rx, ry, rot=0, fill=YELLOW):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" '
            f'fill="{fill}" fill-opacity="0.85" stroke="{INK}" stroke-width="2"/>')


def fig2(lang):
    b = []
    # (a) Regel: steile takken, hoek α ten opzichte van de horizontaal
    b.append(panel_label(30, 50, "a", t("f2_a", lang)))
    jx, jy, top = 240, 400, 170
    lx, rx = 150, 330
    b.append(path(fork((jx, 600), (jx, jy), ((lx, top), (rx, top)), 64, 45), fill=LIGHT, stroke=INK,
                  w=3, join="round"))
    ang = math.degrees(math.atan2(jy - top, rx - jx))
    ey = 268
    ex = jx + (rx - jx) * (jy - ey) / (jy - top)
    b.append(ellipse(jx, 520, 32, 10))
    b.append(ellipse(2 * jx - ex, ey, 22.5, 7.5, rot=-(90 - ang)))
    b.append(ellipse(ex, ey, 22.5, 7.5, rot=(90 - ang)))
    b.append(text(290, 530, "A_{0}", size=30))
    b.append(text(2 * jx - ex - 34, ey - 4, "A_{1}", size=30, anchor="end"))
    b.append(text(ex + 34, ey - 4, "A_{2}", size=30))
    # hoek van de rechtertak met de horizontaal
    r = 110
    a1 = math.radians(ang)
    b.append(line(jx, jy, jx + r + 30, jy, stroke=GREY, w=2, dash="6 5"))
    b.append(path(f"M{jx + r},{jy} A{r},{r} 0 0 0 {jx + r * math.cos(a1):.1f},{jy - r * math.sin(a1):.1f}",
                  stroke=ORANGE, w=3))
    am = math.radians(ang / 2)
    b.append(text(jx + (r + 18) * math.cos(am), jy - (r + 18) * math.sin(am) + 10, "α", size=30, fill=ORANGE,
                  italic=True))
    b.append(text(jx + 52, jy + 54, t("f2_angle", lang).replace(" (", "\n("), size=22, fill=ORANGE))
    b.append(text(jx, 642, t("f2_stam", lang), size=25, anchor="middle", fill=GREY, italic=True))
    b.append(text(jx, 145, t("f2_tak", lang), size=25, anchor="middle", fill=GREY, italic=True))
    b.append(text(jx, 702, t("f2_rule1", lang), size=32, anchor="middle", weight="bold"))
    b.append(text(jx, 746, t("f2_rule2", lang), size=26, anchor="middle"))

    # (b) Bovenaanzicht 2 x 2
    x0 = 520
    b.append(panel_label(x0, 50, "b", t("f2_b", lang)))
    cx, cy, a = 790, 370, 120
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.append(rect(cx + sx * a - 55, cy + sy * a - 55, 110, 110, fill="#f6f6f6", stroke=GREY, sw=2, dash="7 6"))
    b.append(text(cx + a, cy + a + 86, t("f2_bucket", lang), size=25, anchor="middle", fill=GREY, italic=True))
    outer, inner = [], []
    for pts, w in (([(cx, cy), (cx - a, cy)], 31), ([(cx, cy), (cx + a, cy)], 31),
                   ([(cx - a, cy - a), (cx - a, cy + a)], 22), ([(cx + a, cy - a), (cx + a, cy + a)], 22)):
        o, i = tube(pts, w, fill=LIGHT)
        outer.append(o)
        inner.append(i)
    b += outer + inner
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.append(circle(cx + sx * a, cy + sy * a, 11, fill=YELLOW, stroke=INK, sw=2))
    b.append(circle(cx, cy, 22, fill=YELLOW, stroke=INK, sw=2.5))
    b.append(text(cx, cy - 36, "D_{0}", size=29, anchor="middle", weight="bold"))
    b.append(text(cx - a / 2, cy + 46, "D_{1}", size=29, anchor="middle", weight="bold"))
    b.append(text(cx + a / 2, cy + 46, "D_{1}", size=29, anchor="middle", weight="bold"))
    b.append(text(cx - a - 22, cy - a / 2 + 8, "D_{2}", size=29, anchor="end", weight="bold"))
    b.append(text(cx + a + 22, cy - a / 2 + 8, "D_{2}", size=29, weight="bold"))
    b.append(path(f"M{cx - 40},{cy + 70} L{cx + 40},{cy + 70}", stroke=GREY, w=2.5, marker="aGrey"))
    b.append(text(cx, cy + 102, t("f2_l1", lang) + " (x)", size=20, anchor="middle", fill=GREY))
    b.append(path(f"M{cx - a - 70},{cy + 30} L{cx - a - 70},{cy + 100}", stroke=GREY, w=2.5, marker="aGrey"))
    b.append(text(cx - a - 82, cy + 72, t("f2_l2", lang) + " (y)", size=20, anchor="end", fill=GREY))
    b.append(text(x0 + 10, 682, t("f2_size1", lang), size=24))
    b.append(text(x0 + 10, 722, t("f2_size2", lang), size=24))

    # (c) Snelheid per niveau
    x0 = 1090
    b.append(panel_label(x0, 50, "c", t("f2_c", lang)))
    px, py, pw, ph = 1175, 150, 380, 420
    ymax = 1.2
    def Y(v):
        return py + ph - v / ymax * ph
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2):
        b.append(line(px, Y(v), px + pw, Y(v), stroke="#dddddd", w=1.5))
        b.append(line(px - 8, Y(v), px, Y(v), stroke=INK, w=2))
        b.append(text(px - 14, Y(v) + 8, f"{v:.1f}".replace(".", "," if lang == "nl" else "."), size=24, anchor="end"))
    b.append(line(px, py, px, py + ph, stroke=INK, w=2.5))
    b.append(line(px, py + ph, px + pw, py + ph, stroke=INK, w=2.5))
    # Murray bij gelijke splitsing: D_kind = D / 2^(1/3), dus totale doorsnede x 2^(1/3) per niveau
    murray = [2 ** (-k / 3) for k in range(3)]
    davinci = [1.0, 1.0, 1.0]
    bw = 44
    for k in range(3):
        gx = px + 70 + k * 120
        for j, (vals, col) in enumerate(((davinci, "#3a3a3a"), (murray, "#b9b9b9"))):
            v = vals[k]
            x = gx + j * (bw + 6)
            b.append(rect(x, Y(v), bw, Y(0) - Y(v), fill=col, stroke=INK, sw=1.5))
            lab = f"{v:.2f}"
            if lang == "nl":
                lab = lab.replace(".", ",")
            b.append(text(x + bw / 2, Y(v) - 10, lab, size=21, anchor="middle"))
        b.append(text(gx + bw + 3, py + ph + 36, str(k), size=26, anchor="middle"))
    b.append(text(px + pw / 2, py + ph + 76, t("f2_xaxis", lang), size=25, anchor="middle"))
    b.append(f'<g transform="translate({px - 70},{py + ph / 2}) rotate(-90)">'
             + text(0, 0, t("f2_yaxis", lang), size=25, anchor="middle") + "</g>")
    ly = 682
    b.append(rect(x0 + 10, ly - 20, 26, 22, fill="#3a3a3a", stroke=INK, sw=1.5))
    b.append(text(x0 + 48, ly, t("f2_dv", lang), size=24))
    b.append(rect(x0 + 10, ly + 16, 26, 22, fill="#b9b9b9", stroke=INK, sw=1.5))
    b.append(text(x0 + 48, ly + 37, t("f2_mu", lang), size=24))
    b.append(text(x0 + 10, ly + 78, t("f2_assume", lang), size=21, fill=GREY, italic=True))
    return svg(1600, 780, "".join(b))


# --------------------------------------------------------------------------
# Figuur 3: tuimelklep
# --------------------------------------------------------------------------

def valve_panel(x0, state, lang, letter):
    b = []
    cx = x0 + 250
    titles = {"a": "f3_a", "b": "f3_b", "c": "f3_c"}
    b.append(panel_label(x0 + 10, 50, letter, t(titles[letter], lang)))
    # trechter van de expansiekamer
    b.append(path(f"M{cx - 160},110 L{cx - 40},200 V300 M{cx + 160},110 L{cx + 40},200 V300", stroke=INK, w=4,
                  join="miter"))
    b.append(text(cx, 110, t("f3_chamber", lang), size=19, anchor="middle", fill=GREY, italic=True))
    px, py = cx + 50, 305
    rot = -45 if state == "open" else 0
    if state == "closed_full":
        b.append(path(f"M{cx - 38},300 Q{cx - 20},230 {cx},236 Q{cx + 20},230 {cx + 38},300 Z",
                      fill=GREEN_FILL, stroke=GREEN, w=2.5))
        for (x, y) in ((cx - 15, 270), (cx + 10, 255), (cx + 18, 285), (cx - 4, 290)):
            b.append(blob(x, y, 5))
    if state == "open":
        for (x, y) in ((cx - 24, 396), (cx - 6, 424), (cx - 30, 448)):
            b.append(blob(x, y, 6))
        b.append(path(f"M{cx + 18},392 L{cx + 18},450", stroke=GREEN, w=4, marker="aGreen"))
    g = [f'<g transform="rotate({rot} {px} {py})">',
         line(px, py, cx - 46, py, stroke=INK, w=8, cap="round"),
         line(px, py, px + 92, py - 18, stroke=INK, w=4, cap="round"),
         rect(px + 80, py - 46, 34, 30, fill=GREY, stroke=INK, sw=2.5),
         "</g>"]
    b += g
    b.append(circle(px, py, 7, fill="white", stroke=INK, sw=2.5))
    if state == "closed_full":
        b.append(path(f"M{cx - 20},360 L{cx - 20},318", stroke=BLUE, w=4, marker="aBlue"))
        b.append(text(cx - 30, 370, "Δp·A", size=22, anchor="end", fill=BLUE))
        b.append(path(f"M{cx + 12},250 L{cx + 12},292", stroke=GREEN, w=4, marker="aGreen"))
        b.append(text(cx + 22, 228, "m_{p}·g", size=22, fill=GREEN))
        b.append(path(f"M{px + 97},{py - 14} L{px + 97},{py + 34}", stroke=ORANGE, w=4, marker="aOrange"))
        b.append(text(px + 110, py + 32, "m_{c}·g", size=22, fill=ORANGE))
        b.append(text(px + 60, py - 62, t("f3_cw", lang), size=19, fill=GREY, italic=True))
        b.append(text(px - 4, py + 46, t("f3_pivot", lang), size=19, anchor="middle", fill=GREY, italic=True))
        # armen
        b.append(line(cx - 10, py + 70, px, py + 70, stroke=GREY, w=1.5))
        b.append(line(cx - 10, py + 62, cx - 10, py + 78, stroke=GREY, w=1.5))
        b.append(line(px, py + 62, px, py + 78, stroke=GREY, w=1.5))
        b.append(text((cx - 10 + px) / 2, py + 98, "r_{p}", size=20, anchor="middle", fill=GREY))
    if state == "closed_empty":
        b.append(path(f"M{cx - 50},{py + 90} A100,100 0 0 0 {cx - 30},{py + 20}", stroke=GREY, w=3,
                      dash="6 5", marker="aGrey"))
    b.append(path(f"M{cx},{py + 175} L{cx},{py + 225}", stroke=INK, w=3, marker="aInk"))
    b.append(text(cx + 14, py + 210, t("f3_branch", lang), size=19, fill=GREY, italic=True))
    return "".join(b)


def fig3(lang):
    b = [valve_panel(0, "closed_full", lang, "a"), valve_panel(530, "open", lang, "b"),
         valve_panel(1060, "closed_empty", lang, "c")]
    b.append(line(40, 580, 1560, 580, stroke=MID, w=1.5))
    b.append(text(60, 636, t("f3_eq_lbl", lang), size=26))
    b.append(text(800, 636, t("f3_eq", lang), size=32, anchor="middle", weight="bold"))
    b.append(text(60, 690, t("f3_eq2", lang), size=22, fill=GREY))
    return svg(1600, 720, "".join(b))


# --------------------------------------------------------------------------
# Figuur 4: besturing weegbakje
# --------------------------------------------------------------------------

def box(cx, cy, w, h, label, fill="white", stroke=INK, rx=14, size=22):
    n = label.count("\n")
    return (rect(cx - w / 2, cy - h / 2, w, h, fill=fill, stroke=stroke, sw=2.5, rx=rx)
            + text(cx, cy + 8 - n * size * 1.22 / 2, label, size=size, anchor="middle"))


def diamond(cx, cy, w, h, label, size=22):
    n = label.count("\n")
    d = f"M{cx},{cy - h / 2} L{cx + w / 2},{cy} L{cx},{cy + h / 2} L{cx - w / 2},{cy} Z"
    return path(d, fill="#fff6e5", stroke=INK, w=2.5) + text(cx, cy + 8 - n * size * 1.22 / 2, label, size=size,
                                                            anchor="middle")


def fig4(lang):
    b = []
    b.append(panel_label(30, 50, "a", t("f4_a", lang)))
    cx = 330
    b.append(box(cx, 130, 320, 80, t("f4_n1", lang), fill=GREEN_FILL))
    b.append(diamond(cx, 275, 300, 120, t("f4_d1", lang)))
    b.append(diamond(cx, 445, 330, 140, t("f4_d2", lang)))
    b.append(box(cx, 600, 320, 80, t("f4_n2", lang), fill="#fde3d2"))
    b.append(box(cx, 720, 320, 80, t("f4_n3", lang)))
    for y1, y2 in ((170, 213), (335, 373), (515, 558), (640, 678)):
        b.append(path(f"M{cx},{y1} L{cx},{y2}", stroke=INK, w=2.5, marker="aInk"))
    b.append(text(cx + 12, 360, t("f4_yes", lang), size=20, fill=GREY))
    b.append(text(cx + 12, 543, t("f4_yes", lang), size=20, fill=GREY))
    # nee-lussen
    b.append(path(f"M{cx - 150},275 H70 V130 H{cx - 168}", stroke=INK, w=2.5, marker="aInk", join="miter"))
    b.append(text(cx - 160, 265, t("f4_no", lang), size=20, anchor="end", fill=GREY))
    b.append(text(78, 210, t("f4_wait", lang), size=19, fill=GREY, italic=True))
    b.append(path(f"M{cx + 165},445 H{cx + 245} V130 H{cx + 168}", stroke=INK, w=2.5, marker="aInk", join="miter"))
    b.append(text(cx + 175, 435, t("f4_no", lang), size=20, fill=GREY))
    b.append(text(cx + 253, 300, t("f4_buf", lang), size=19, fill=GREY, italic=True))
    b.append(path(f"M{cx - 160},720 H40 V112 H{cx - 168}", stroke=INK, w=2.5, marker="aInk", join="miter"))

    # (b) tijdsverloop
    x0 = 700
    b.append(panel_label(x0, 50, "b", t("f4_b", lang)))
    px, py, pw, ph = 800, 120, 740, 520
    ymax = 16

    portions = [1.1, 0.9, 1.0, 1.2, 0.8, 1.0, 1.1, 0.9, 1.0, 1.2, 0.9,     # cyclus 1
                1.0, 1.1, 0.9, 1.0, 1.2, 1.0, 0.8, 1.1, 1.0, 0.9, 1.1,     # cyclus 2
                1.0, 0.9, 1.2]
    dt, t_open = 1.0, 0.8
    pts = [(0.0, 0.0)]
    tt, m = 0.4, 0.0
    shade = []
    absent_until = 25.0   # in cyclus 2 is er even geen verpakkingsbakje
    second = False
    absent = None
    for k, p in enumerate(portions):
        pts.append((tt, m))
        m += p
        pts.append((tt, m))
        tt += dt
        if m >= 11:
            if second and tt < absent_until:
                if absent is None:
                    absent = tt - dt
                continue
            pts.append((tt - 0.6, m))
            shade.append((tt - 0.6, tt - 0.6 + t_open))
            pts.append((tt - 0.6 + t_open, 0.0))
            m = 0.0
            tt += t_open - 0.6 + 0.2
            second = True
    pts.append((tt, m))
    tmax = tt + 0.3

    def X(v):
        return px + v / tmax * pw

    def Y(v):
        return py + ph - v / ymax * ph

    absent_end = shade[-1][0]
    b.append(rect(X(absent), py, X(absent_end) - X(absent), ph, fill="#efefef", stroke="none", sw=0))
    for (a, c) in shade:
        b.append(rect(X(a), py, X(c) - X(a), ph, fill="#fde3d2", stroke="none", sw=0))
        b.append(text((X(a) + X(c)) / 2, py - 12, t("f4_open", lang), size=22, anchor="middle", fill=ORANGE))
    for v in range(0, 17, 2):
        b.append(line(px - 8, Y(v), px, Y(v), stroke=INK, w=2))
        b.append(text(px - 14, Y(v) + 8, str(v), size=24, anchor="end"))
    b.append(line(px, Y(11), px + pw, Y(11), stroke=ORANGE, w=2.5, dash="10 7"))
    b.append(text(px + 12, Y(11) - 12, t("f4_thr", lang), size=24, fill=ORANGE))
    b.append(line(px, Y(15), px + pw, Y(15), stroke=MID, w=1.5, dash="4 6"))
    b.append(text(px + 12, Y(15) - 12, "15 g", size=22, fill=GREY))
    d = "M" + " L".join(f"{X(a):.1f},{Y(v):.1f}" for a, v in pts)
    b.append(path(d, stroke=GREEN, w=3.5, join="miter"))
    b.append(line(px, py, px, py + ph, stroke=INK, w=2.5))
    b.append(path(f"M{px},{py + ph} L{px + pw + 20},{py + ph}", stroke=INK, w=2.5, marker="aInk"))
    b.append(text(px + pw / 2, py + ph + 46, t("f4_x", lang), size=26, anchor="middle"))
    b.append(f'<g transform="translate({px - 60},{py + ph / 2}) rotate(-90)">'
             + text(0, 0, t("f4_y", lang), size=26, anchor="middle") + "</g>")
    # annotaties
    b.append(text(X(absent) - 10, Y(13.8), t("f4_absent", lang), size=22, anchor="end", fill=GREY, italic=True))
    b.append(path(f"M{X(3.0) - 4},{Y(1.4)} L{X(2.4) + 8},{Y(2.4)}", stroke=GREY, w=2, marker="aGrey"))
    b.append(text(X(3.0), Y(1.0), t("f4_step", lang) + " ≈ 1 g", size=22, fill=GREY, italic=True))
    return svg(1600, 790, "".join(b))


# --------------------------------------------------------------------------
# Figuur 5: besturing en logging
# --------------------------------------------------------------------------

def fig5(lang):
    b = []
    mx, my, mw, mh = 610, 300, 380, 170
    b.append(rect(mx, my, mw, mh, fill="#f1f1f1", stroke=INK, sw=3.5, rx=12))
    b.append(text(mx + mw / 2, my + 72, t("f5_mcu", lang), size=30, anchor="middle", weight="bold"))
    b.append(text(mx + mw / 2, my + 112, t("f5_mcu2", lang), size=24, anchor="middle"))

    b.append(text(40, 60, t("f5_in", lang), size=28, weight="bold"))
    b.append(text(1560, 60, t("f5_out", lang), size=28, weight="bold", anchor="end"))

    ins = [(140, t("f5_lc0", lang), "HX711", True),
           (310, t("f5_lc", lang), "4 × HX711", True),
           (480, t("f5_sens", lang), t("f5_sens2", lang), False)]
    for (y, lab, sub, hx) in ins:
        b.append(rect(40, y - 45, 360, 90, fill="white", stroke=INK, sw=2.5, rx=10))
        b.append(text(220, y - 6, lab, size=22, anchor="middle"))
        if hx:
            b.append(rect(420, y - 24, 110, 48, fill="#e8eef6", stroke=INK, sw=2, rx=6))
            b.append(text(475, y + 8, "HX711" if "4" not in sub else "4 × HX711", size=18, anchor="middle"))
            b.append(line(400, y, 420, y, stroke=INK, w=2.5))
            b.append(path(f"M530,{y} C570,{y} 570,{my + mh / 2} {mx - 4},{my + mh / 2 + (y - 310) / 6}",
                          stroke=INK, w=2.5, marker="aInk"))
        else:
            b.append(text(220, y + 26, sub, size=19, anchor="middle", fill=GREY, italic=True))
            b.append(path(f"M400,{y} C570,{y} 570,{my + mh / 2 + 40} {mx - 4},{my + mh / 2 + 40}",
                          stroke=INK, w=2.5, marker="aInk"))

    outs = [(220, t("f5_flap", lang), ""), (420, t("f5_gantry", lang), t("f5_gantry2", lang))]
    for (y, lab, sub) in outs:
        b.append(rect(1200, y - 45, 360, 90, fill="white", stroke=ORANGE, sw=2.5, rx=10))
        b.append(text(1380, y + (8 if not sub else -6), lab, size=22, anchor="middle"))
        if sub:
            b.append(text(1380, y + 26, sub, size=19, anchor="middle", fill=GREY, italic=True))
        b.append(path(f"M{mx + mw + 4},{my + mh / 2 + (y - 320) / 5} C1100,{my + mh / 2 + (y - 320) / 5} 1100,{y} 1196,{y}",
                      stroke=ORANGE, w=2.5, marker="aOrange"))

    # laptop
    b.append(rect(560, 600, 480, 100, fill="white", stroke=INK, sw=2.5, rx=10))
    b.append(text(800, 640, t("f5_laptop", lang), size=23, anchor="middle", weight="bold"))
    b.append(text(800, 676, t("f5_laptop2", lang), size=19, anchor="middle", fill=GREY, italic=True))
    b.append(path(f"M800,{my + mh + 4} L800,596", stroke=INK, w=2.5, marker="aInk"))
    b.append(text(814, 540, t("f5_usb", lang), size=19, fill=GREY))

    # massabalans
    b.append(rect(1130, 570, 430, 150, fill="#f3f8f5", stroke=GREEN, sw=2.5, rx=10))
    b.append(text(1345, 612, t("f5_mb_t", lang), size=21, anchor="middle", weight="bold"))
    b.append(text(1345, 664, t("f5_mb", lang), size=25, anchor="middle"))
    b.append(path("M1044,650 L1126,650", stroke=GREEN, w=2.5, marker="aGreen", dash="7 5"))

    # legenda
    b.append(path("M40,640 L110,640", stroke=INK, w=2.5, marker="aInk"))
    b.append(text(124, 648, t("f5_meas", lang), size=20))
    b.append(path("M40,684 L110,684", stroke=ORANGE, w=2.5, marker="aOrange"))
    b.append(text(124, 692, t("f5_cmd", lang), size=20))
    b.append(text(40, 760, t("f5_mod", lang), size=20, fill=GREY, italic=True))
    return svg(1600, 790, "".join(b))


# --------------------------------------------------------------------------
# Figuur 6: direct storten versus SSP
# --------------------------------------------------------------------------

def buckets_row(x0, masses, lang, selected=None, common=False):
    b = []
    centres = [x0 + 90 + k * 140 for k in range(4)]
    for k, c in enumerate(centres):
        sel = selected is None or k in selected
        col = ORANGE if (selected is not None and sel) else INK
        b.append(path(f"M{c - 50},170 L{c + 50},170 L{c + 36},270 L{c - 36},270 Z", fill="white", stroke=col, w=3))
        b.append(path(f"M{c - 30},{270 - 30} Q{c},{270 - 60} {c + 30},{270 - 30} L{c + 34},266 L{c - 34},266 Z",
                      fill=GREEN_FILL, stroke=GREEN, w=2))
        val = f"{masses[k]:.1f}"
        if lang == "nl":
            val = val.replace(".", ",")
        b.append(text(c, 215, f"{val} g", size=22, anchor="middle", weight="bold", fill=col))
        if sel:
            b.append(path(f"M{c - 36},276 L{c - 10},300", stroke=col, w=5))
        else:
            b.append(line(c - 36, 276, c + 30, 276, stroke=INK, w=5))
        b.append(f'<text font-family="{FONT}" font-size="20" x="{c}" y="150" text-anchor="middle" fill="{GREY}">{k + 1}</text>')
    if not common:
        for k, c in enumerate(centres):
            b.append(path(f"M{c - 40},312 L{c + 40},312 L{c + 22},380 L{c - 22},380 Z", fill=LIGHT, stroke=INK, w=3))
            b.append(path(f"M{c - 46},400 L{c - 42},450 L{c + 42},450 L{c + 46},400", fill=CARD, stroke=INK, w=3,
                          join="miter"))
            b.append(path(f"M{c},325 L{c},372", stroke=GREEN, w=3.5, marker="aGreen"))
        b.append(text(centres[0] - 60, 352, t("f6_own", lang), size=19, anchor="end", fill=GREY, italic=True))
    else:
        l, r = centres[0] - 50, centres[-1] + 50
        mid = (centres[1] + centres[2]) / 2
        b.append(path(f"M{l},312 L{r},312 L{mid + 30},390 L{mid - 30},390 Z", fill=LIGHT, stroke=INK, w=3))
        b.append(path(f"M{mid - 46},410 L{mid - 42},460 L{mid + 42},460 L{mid + 46},410", fill=CARD, stroke=INK, w=3,
                      join="miter"))
        for k in selected:
            c = centres[k]
            b.append(path(f"M{c},322 L{(c + mid) / 2 + (mid - c) * 0.25},372", stroke=GREEN, w=3.5, marker="aGreen"))
        b.append(text(l - 10, 352, t("f6_common", lang), size=19, anchor="end", fill=GREY, italic=True))
        b.append(text(mid + 64, 446, "Σ = " + t("f6_sum", lang), size=21, fill=ORANGE, weight="bold"))
    return "".join(b)


def fig6(lang):
    b = []
    b.append(panel_label(30, 50, "a", t("f6_a", lang)))
    b.append(buckets_row(170, [11.4, 12.1, 11.0, 13.2], lang))
    b.append(text(40, 510, t("f6_rule_a", lang), size=22))
    b.append(line(800, 90, 800, 560, stroke=MID, w=1.5))
    b.append(panel_label(830, 50, "b", t("f6_b", lang)))
    b.append(buckets_row(1000, [5.8, 4.1, 6.3, 5.2], lang, selected=[0, 3], common=True))
    b.append(text(830, 510, t("f6_rule_b", lang), size=22))
    b.append(line(40, 580, 1560, 580, stroke=MID, w=1.5))
    b.append(text(40, 630, t("f6_same", lang), size=22))
    b.append(text(40, 670, t("f6_trigger", lang), size=22, fill=GREY, italic=True))
    return svg(1600, 700, "".join(b))


# --------------------------------------------------------------------------
# Figuur 7: failure modes en ingrepen
# --------------------------------------------------------------------------

def fig7(lang):
    b = []
    cols = [(40, 440), (540, 520), (1120, 440)]
    hy = 60
    for (x, w), key in zip(cols, ("f7_h1", "f7_h2", "f7_h3")):
        b.append(text(x + w / 2, hy, t(key, lang), size=25, anchor="middle", weight="bold"))
    b.append(line(40, hy + 22, 1560, hy + 22, stroke=INK, w=2.5))
    rows = ["f7_r1", "f7_r2", "f7_r3", "f7_r4", "f7_r5"]
    rh = 120
    for k, r in enumerate(rows):
        y = hy + 50 + k * rh
        cy = y + rh / 2 - 14
        last = r == "f7_r5"
        for j, ((x, w), suffix) in enumerate(zip(cols, ("", "b", "c"))):
            fill = ("#fbe9e2", "#f4f4f4", "#e5f3ec")[j]
            stroke = (ORANGE, GREY, GREEN)[j]
            b.append(rect(x, y, w, rh - 28, fill=fill, stroke=stroke, sw=2, rx=10,
                          dash="8 6" if (last and j == 0) else None))
            label = t(r + suffix, lang)
            n = label.count("\n")
            b.append(text(x + w / 2, cy + 8 - n * 22 * 1.22 / 2, label, size=22, anchor="middle"))
        b.append(path(f"M{cols[0][0] + cols[0][1] + 6},{cy} L{cols[1][0] - 8},{cy}", stroke=GREY, w=2.5, marker="aGrey"))
        b.append(path(f"M{cols[1][0] + cols[1][1] + 6},{cy} L{cols[2][0] - 8},{cy}", stroke=GREEN, w=2.5, marker="aGreen"))
        if last:
            lab = t("f7_ku", lang)
            b.append(rect(cols[0][0] + 16, y - 13, len(lab) * 9.6 + 20, 26, fill="white", stroke="none", sw=0))
            b.append(text(cols[0][0] + 26, y + 6, lab, size=18, fill=ORANGE, italic=True))
    return svg(1600, hy + 50 + len(rows) * rh, "".join(b))


# --------------------------------------------------------------------------
# Figuur 8: volgorde van ontwikkelen
# --------------------------------------------------------------------------

def fig8(lang):
    b = []
    w, gap, h = 365, 40, 230
    xs = [40 + k * (w + gap) for k in range(4)]
    phases = [("f8_p1", "f8_p1b", "f8_t1"), ("f8_p2", "f8_p2b", "f8_t2"),
              ("f8_p3", "f8_p3b", "f8_t3b"), ("f8_p4", "f8_p4b", None)]
    y = 60
    for k, (x, (p, pb, tst)) in enumerate(zip(xs, phases)):
        last = k == len(xs) - 1
        tip = 0 if last else 34
        d = (f"M{x},{y} L{x + w - tip},{y} L{x + w},{y + h / 2} L{x + w - tip},{y + h} L{x},{y + h} "
             + (f"L{x + 34},{y + h / 2} Z" if k else "Z"))
        fill = ("#f3f7e6", "#e5f3ec", "#eef3f9", "#f6f1e6")[k]
        b.append(path(d, fill=fill, stroke=INK, w=2.5, join="miter"))
        tx = x + (60 if k else 26)
        b.append(text(tx, y + 40, f"{t('f8_phase', lang)} {k + 1}", size=20, fill=GREY, weight="bold"))
        b.append(text(tx, y + 74, t(p, lang), size=23, weight="bold"))
        b.append(text(tx, y + 146, t(pb, lang), size=18, fill="#333333"))
        if tst:
            b.append(text(tx, y + h + 52, t(tst, lang), size=19, fill=GREY, italic=True))
            b.append(path(f"M{tx + 10},{y + h + 24} L{tx + 10},{y + h + 6}", stroke=GREY, w=2, marker="aGrey"))
    # parallel spoor
    py = y + h + 90
    b.append(rect(40, py, 760, 70, fill="white", stroke=INK, sw=2.5, rx=10, dash="9 6"))
    b.append(text(64, py + 44, t("f8_par", lang), size=22))
    x4 = xs[3]
    ax = x4 + 90
    b.append(path(f"M800,{py + 35} L{ax - 20},{py + 35} Q{ax},{py + 35} {ax},{py + 15} L{ax},{y + h + 6}",
                  stroke=GREY, w=2.5, dash="7 6", marker="aGrey"))
    b.append(text(66, py + 122, t("f8_t3", lang), size=20, fill=GREY, italic=True))
    b.append(path(f"M76,{py + 94} L76,{py + 76}", stroke=GREY, w=2, marker="aGrey"))
    # doel
    gy = py + 90
    b.append(rect(1080, gy, 540, 96, fill="white", stroke=GREEN, sw=3, rx=10))
    b.append(text(1104, gy + 40, t("f8_goal", lang), size=21))
    return svg(1660, gy + 120, "".join(b))


FIGS = {
    "fig1_systeemoverzicht": fig1,
    "fig2_da_vinci_vertakking": fig2,
    "fig3_tuimelklep": fig3,
    "fig4_besturing_weegbakje": fig4,
    "fig5_besturing_logging": fig5,
    "fig6_direct_vs_ssp": fig6,
    "fig7_failure_modes": fig7,
    "fig8_ontwikkelvolgorde": fig8,
}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for lang in ("nl", "en"):
        out = os.path.join(here, "svg", lang)
        os.makedirs(out, exist_ok=True)
        for name, fn in FIGS.items():
            with open(os.path.join(out, f"{name}.svg"), "w", encoding="utf-8") as f:
                f.write(fn(lang))
    print("ok")
