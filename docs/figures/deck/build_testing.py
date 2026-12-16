"""Bouwt de testing-slides (13a, 13b, B4) in proposal-presentation.pptx.

Gebruik: python3 build_testing.py <deck.pptx> <out.pptx> <figdir>
"""
import os
import re
import shutil
import subprocess
import sys
import zipfile
from xml.sax.saxutils import escape

SKILL = os.environ.get("PPTX_SKILL_SCRIPTS", "/path/to/pptx/scripts")
EMU = 914400
ORANGE, GREEN, DARK, MUTED, BG = "ED6845", "009E73", "131313", "5B6E74", "EDECE9"
ORANGE_TINT, GREEN_TINT = "FBE1D8", "D9F0E7"

src, out, figdir = sys.argv[1:4]
work = "/tmp/build/deck"
shutil.rmtree(work, ignore_errors=True)
with zipfile.ZipFile(src) as z:
    z.extractall(work)


def e(v):
    return int(round(v * EMU))


def rd(p):
    return open(os.path.join(work, p), encoding="utf-8").read()


def wr(p, s):
    with open(os.path.join(work, p), "w", encoding="utf-8") as f:
        f.write(s)


def add_slide(after):
    r = subprocess.run([sys.executable, f"{SKILL}/add_slide.py", work, "slideLayout2.xml", "--after", after],
                       check=True, capture_output=True, text=True, cwd=SKILL)
    return re.search(r"(slide\d+\.xml)", r.stdout.split("Created")[-1]).group(1)


s13b = add_slide("slide9.xml")
sB4 = add_slide("slide25.xml")

# Kop, datum, voettekst en dianummer komen van de step-slide 'Pick up'.
ref = rd("ppt/slides/slide17.xml")
head = ref[:ref.find("<p:sp><p:nvSpPr><p:cNvPr id=\"7\" name=\"Step 1\"")]
head = head.replace("<a:t>1. Pick up</a:t>", "<a:t>{TITLE}</a:t>")
sid = [7]


def nid():
    sid[0] += 1
    return sid[0] - 1


def run(text, sz, color, b=False, i=False):
    return (f'<a:r><a:rPr lang="en-US" sz="{sz}" b="{int(b)}" i="{int(i)}" dirty="0"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill></a:rPr>'
            f'<a:t>{escape(text)}</a:t></a:r>')


def para(runs, algn="l", after=0):
    sp = f'<a:spcAft><a:spcPts val="{after}"/></a:spcAft>' if after else ""
    return f'<a:p><a:pPr algn="{algn}">{sp}</a:pPr>{"".join(runs)}</a:p>'


def shape(name, x, y, w, h, paras, geom="rect", fill=None, line=None, anchor="t", ins=(0, 0, 0, 0), txbox=False):
    i = nid()
    fill_x = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
    line_x = f'<a:ln w="12700"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>' if line else "<a:ln><a:noFill/></a:ln>"
    av = '<a:avLst><a:gd name="adj" fmla="val 12000"/></a:avLst>' if geom == "roundRect" else "<a:avLst/>"
    l, t, r, b = (e(v) for v in ins)
    xml = (f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{escape(name)}"/><p:cNvSpPr{" txBox=\"1\"" if txbox else ""}/><p:nvPr/></p:nvSpPr>'
           f'<p:spPr><a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'
           f'<a:prstGeom prst="{geom}">{av}</a:prstGeom>{fill_x}{line_x}</p:spPr>'
           f'<p:txBody><a:bodyPr wrap="square" rtlCol="0" anchor="{anchor}" lIns="{l}" tIns="{t}" rIns="{r}" bIns="{b}"><a:noAutofit/></a:bodyPr>'
           f'<a:lstStyle/>{"".join(paras) or "<a:p><a:endParaRPr lang=\"en-US\"/></a:p>"}</p:txBody></p:sp>')
    return i, xml


def pic(name, rid, x, y, w, h, frame=False):
    i = nid()
    return i, (f'<p:pic><p:nvPicPr><p:cNvPr id="{i}" name="{escape(name)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
               f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
               f'<p:spPr><a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'
               + (f'<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 12000"/></a:avLst></a:prstGeom>'
                f'<a:ln w="12700"><a:solidFill><a:srgbClr val="A1AAAA"/></a:solidFill></a:ln>' if frame else
                '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>') + '</p:spPr></p:pic>')


def timing(clicks, text_ids):
    """clicks: lijst van lijsten met shape-id's; elke lijst verschijnt op één klik (fade)."""
    if not clicks:
        return ""
    c = [3]

    def n():
        c[0] += 1
        return c[0] - 1
    pars = []
    for group in clicks:
        a, b = n(), n()
        effs = []
        for k, s in enumerate(group):
            t1, t2, t3 = n(), n(), n()
            effs.append(
                f'<p:par><p:cTn id="{t1}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" '
                f'nodeType="{"clickEffect" if k == 0 else "withEffect"}"{" grpId=\"0\"" if s in text_ids else ""}>'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                f'<p:set><p:cBhvr><p:cTn id="{t2}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{s}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
                f'<p:to><p:strVal val="visible"/></p:to></p:set>'
                f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{t3}" dur="500"/>'
                f'<p:tgtEl><p:spTgt spid="{s}"/></p:tgtEl></p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par>')
        pars.append(f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
                    f'<p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                    f'{"".join(effs)}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    bld = "".join(f'<p:bldP spid="{s}" grpId="0"/>' for g in clicks for s in g if s in text_ids)
    return (f'<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
            f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{"".join(pars)}'
            f'</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
            f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
            f'</p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{bld}</p:bldLst></p:timing>')


def write_slide(fname, title, body, clicks, text_ids, images, notes):
    xml = (head.replace("{TITLE}", escape(title)) + "".join(body) + "</p:spTree></p:cSld>"
           '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>' + timing(clicks, text_ids) + "</p:sld>")
    wr(f"ppt/slides/{fname}", xml)
    num = re.search(r"\d+", fname).group(0)
    nfile = f"notesSlide{100 + int(num)}.xml"
    rels = ['<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout2.xml"/>',
            f'<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide" Target="../notesSlides/{nfile}"/>']
    for rid, media in images.items():
        rels.append(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{media}"/>')
    wr(f"ppt/slides/_rels/{fname}.rels",
       '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
       + "".join(rels) + "</Relationships>")
    # Speaker notes: notesSlide9 als sjabloon, met nieuwe tekst.
    tpl = rd("ppt/notesSlides/notesSlide9.xml")
    body_ps = "".join(f'<a:p><a:r><a:rPr lang="en-US" dirty="0"/><a:t>{escape(l)}</a:t></a:r></a:p>' if l else
                      '<a:p><a:endParaRPr lang="en-US" dirty="0"/></a:p>' for l in notes)
    tpl = re.sub(r'(<p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr><p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/>).*?(</p:txBody>)',
                 lambda m: m.group(1) + body_ps + m.group(2), tpl, flags=re.S)
    tpl = re.sub(r'<p:extLst>.*?</p:extLst>', "", tpl, flags=re.S)
    wr(f"ppt/notesSlides/{nfile}", tpl)
    wr(f"ppt/notesSlides/_rels/{nfile}.rels",
       '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
       '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesMaster" Target="../notesMasters/notesMaster1.xml"/>'
       f'<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="../slides/{fname}"/></Relationships>')
    ct = rd("[Content_Types].xml")
    part = f'<Override PartName="/ppt/notesSlides/{nfile}" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>'
    if part not in ct:
        wr("[Content_Types].xml", ct.replace("</Types>", part + "</Types>"))


for f, m in [("png/slides/s6_tray.png", "testing_tray.png"), ("png/slides/c4_weigh_fill.png", "testing_c4.png"),
             ("png/slides/c3_divide.png", "testing_c3.png"), ("png/slides/c1_pick_up.png", "testing_c1.png")]:
    shutil.copy(os.path.join(figdir, f), os.path.join(work, "ppt/media", m))

# ---------------------------------------------------------------- 13a
sid[0] = 7
body, text_ids = [], set()
TOP = 1.8
tray_h = 4.45
tray_w = tray_h * 1200 / 2233
_, x = pic("Tray top view", "rId3", 0.66, TOP - 0.05, tray_w, tray_h)
body.append(x)
checks = [("WEIGHT", "11-15 g on a reference scale"),
          ("SEALING RIM", "No plants on the 8 mm rim"),
          ("TWIGS", "Nothing above the rim"),
          ("DAMAGE", "Damage score below 2")]
cx0, cw, ch, gap = 3.55, 4.4, 1.35, 0.3
click1 = []
for k, (lab, txt) in enumerate(checks):
    cx = cx0 + (k % 2) * (cw + gap)
    cy = TOP + (k // 2) * (ch + gap)
    i, x = shape(f"Check {k + 1} card", cx, cy, cw, ch, [], geom="roundRect", fill=BG)
    body.append(x); click1.append(i); text_ids.add(i)
    i, x = shape(f"Check {k + 1} number", cx + 0.25, cy + (ch - 0.5) / 2, 0.5, 0.5,
                 [para([run(str(k + 1), 1800, "FFFFFF", b=True)], "ctr")], geom="ellipse", fill=ORANGE, anchor="ctr")
    body.append(x); click1.append(i); text_ids.add(i)
    i, x = shape(f"Check {k + 1} text", cx + 0.95, cy + 0.2, cw - 1.15, ch - 0.4,
                 [para([run(lab, 1200, ORANGE, b=True)], after=300), para([run(txt, 1800, DARK)])], anchor="ctr", txbox=True)
    body.append(x); click1.append(i); text_ids.add(i)
i, x = shape("Target", cx0, TOP + 2 * ch + 2 * gap + 0.1, 2 * cw + gap, 0.75,
             [para([run("Target: ≥ 80% of trays pass first time", 2000, "FFFFFF", b=True),
                    run("  -  as good as packing by hand", 2000, "FFFFFF")])],
             geom="roundRect", fill=ORANGE, anchor="ctr", ins=(0.18, 0.06, 0.18, 0.06))
body.append(x); text_ids.add(i)
write_slide("slide9.xml", "What is a pass?", body, [click1, [i]], text_ids, {"rId3": "testing_tray.png"}, [
    "Kraiwin (0:30)",
    "",
    "A machine only sells if it is at least as good as the hand.",
    "So what is good enough?",
    "[click] A tray passes when it meets four checks.",
    "Between eleven and fifteen grams on an independent scale.",
    "Nothing on the sealing rim.",
    "No twigs above the rim.",
    "And no clear damage.",
    "[click] Our target is eighty percent right first time.",
    "That is what hand-packing reaches at Growy today.",
    "We test fifty trays per product, with dill and one fine microgreen.",
])

# ---------------------------------------------------------------- 13b
sid[0] = 7
body, text_ids = [], set()
steps = [("4. Weigh and fill", 1.75, True), ("3. Divide", 1.15, True), ("2. Release", 1.25, False), ("1. Pick up", 1.25, True)]
x0 = 0.66
for name, w, on in steps:
    _, x = shape(f"Step {name[0]}", x0, 1.8, w, 0.34,
                 [para([run(name, 1200, "FFFFFF" if on else MUTED, b=on)], "ctr")],
                 geom="roundRect", fill=ORANGE if on else "FFFFFF", line=None if on else "A1AAAA", anchor="ctr")
    body.append(x)
    x0 += w + 0.12
_, x = shape("Selection", 0.66, 2.25, 12.0, 0.4,
             [para([run("15 failure modes", 1800, DARK, b=True), run(", each with a prepared fix.  ", 1800, DARK),
                    run("Today: 3, one per step.", 1800, ORANGE, b=True)])], txbox=True)
body.append(x)
CX, CW, AG = 3.95, 2.69, 0.32
heads = [("MEASURE", MUTED), ("FAILURE", ORANGE), ("PREPARED FIX", GREEN)]
for k, (lab, col) in enumerate(heads):
    _, x = shape(f"Header {lab}", CX + k * (CW + AG), 2.75, CW, 0.26, [para([run(lab, 1200, col, b=True)])], txbox=True)
    body.append(x)
rows = [("4. Weigh and fill", "rId3", "Score the sealing rim of every tray", "Product on the rim", "Narrower outlet or lower spout"),
        ("3. Divide", "rId4", "Compare the four bucket weights", "One bucket differs",
         "Vibration motor, level check → still uneven: combine buckets (SSP)"),
        ("1. Pick up", "rId5", "Suction test at different heights h", "Clumps instead of tufts", "Adjust h, suction and mouth shape")]
RY, RH, RG = 3.05, 0.85, 0.1
clicks = []
for r, (step, rid, m, f, fx) in enumerate(rows):
    y = RY + r * (RH + RG)
    g = []
    i, x = pic(f"Row {r + 1} module", rid, 0.66, y, RH * 1.6, RH, frame=True)
    body.append(x); g.append(i)
    i, x = shape(f"Row {r + 1} step", 0.66 + RH * 1.6 + 0.15, y, 1.8, RH, [para([run(step, 1600, ORANGE, b=True)])], anchor="ctr", txbox=True)
    body.append(x); g.append(i); text_ids.add(i)
    for k, (txt, fill) in enumerate([(m, BG), (f, ORANGE_TINT), (fx, GREEN_TINT)]):
        i, x = shape(f"Row {r + 1} {heads[k][0].lower()}", CX + k * (CW + AG), y, CW, RH,
                     [para([run(txt, 1500, DARK)])], geom="roundRect", fill=fill, anchor="ctr", ins=(0.14, 0.05, 0.14, 0.05))
        body.append(x); g.append(i); text_ids.add(i)
        if k < 2:
            i, x = shape(f"Row {r + 1} arrow {k + 1}", CX + k * (CW + AG) + CW, y, AG, RH,
                         [para([run("→", 1800, ORANGE, b=True)], "ctr")], anchor="ctr", txbox=True)
            body.append(x); g.append(i); text_ids.add(i)
    clicks.append(g)
i, x = shape("Core message", 0.66, RY + 3 * RH + 2 * RG + 0.12, 12.0, 0.5,
             [para([run("Every test result already points to a fix.", 2000, "FFFFFF", b=True)])],
             geom="roundRect", fill=ORANGE, anchor="ctr", ins=(0.18, 0.04, 0.18, 0.04))
body.append(x); text_ids.add(i); clicks.append([i])
write_slide(s13b, "Tested from tray to crate", body, clicks, text_ids,
            {"rId3": "testing_c4.png", "rId4": "testing_c3.png", "rId5": "testing_c1.png"}, [
    "Kraiwin (1:00)",
    "",
    "Our proposal lists fifteen failure modes, and each one has a prepared fix.",
    "Because of time, we show three today, one per step.",
    "And we go backwards, from tray to crate.",
    "[click] Weigh and fill.",
    "We check the sealing rim of every tray.",
    "If product lands on the rim, we make the spout outlet narrower, or lower.",
    "[click] Divide.",
    "We compare the four bucket weights.",
    "If one bucket differs, we add a vibration motor and check that the frame is level.",
    "If it stays uneven, we combine buckets.",
    "That is where nature-inspired algorithms come in, which we describe in the proposal.",
    "[click] Pick up.",
    "In the suction test we look at what the trunk lifts.",
    "If it takes clumps instead of tufts, we change the height, the suction or the mouth, just like the elephant.",
    "[click] So every test result already points to a fix.",
    "We test from tray to crate, because the tray is what Growy sells.",
    "That is also our first priority: weight.",
])

# ---------------------------------------------------------------- B4
sid[0] = 7
body = []
LX, LW, RX, RW = 0.66, 5.7, 6.96, 5.7
_, x = shape("Sample size label", LX, 1.8, LW, 0.3, [para([run("SAMPLE SIZE  (95% interval at p = 0.8)", 1200, ORANGE, b=True)])], txbox=True)
body.append(x)
for k, (num, cap) in enumerate([("18 pp", "20 trays (module test)"), ("11 pp", "50 trays (system test)")]):
    _, x = shape(f"Stat {k + 1}", LX + k * (LW / 2 + 0.15), 2.2, LW / 2 - 0.15, 1.45,
                 [para([run("± ", 3600, ORANGE if k else MUTED), run(num, 3600, ORANGE if k else MUTED, b=True)], "ctr"), para([run(cap, 1400, DARK)], "ctr")],
                 geom="roundRect", fill=BG, anchor="ctr")
    body.append(x)
_, x = shape("Formula", LX, 3.85, LW, 0.75,
             [para([run("p ± 1.96 · √( p (1 − p) / n )", 1800, DARK)], after=300),
              para([run("p = measured pass rate, n = number of trays", 1400, MUTED)])], txbox=True)
body.append(x)
_, x = shape("Sample size conclusion", LX, 4.85, LW, 0.65,
             [para([run("50 trays: measure ≥ 88% to claim ≥ 80%", 1800, "FFFFFF", b=True)])],
             geom="roundRect", fill=ORANGE, anchor="ctr", ins=(0.18, 0.05, 0.18, 0.05))
body.append(x)
_, x = shape("Damage label", RX, 1.8, RW, 0.3, [para([run("DAMAGE SCORE  (visual, per tray)", 1200, GREEN, b=True)])], txbox=True)
body.append(x)
for k, (num, txt, col) in enumerate([("0", "No visible damage", GREEN), ("1", "Light damage: creased leaves", "E69F00"),
                                     ("2", "Clear damage: bruised, broken or sap = fail", ORANGE)]):
    y = 2.2 + k * 0.62
    _, x = shape(f"Damage {num} number", RX, y, 0.48, 0.48, [para([run(num, 1800, "FFFFFF", b=True)], "ctr")],
                 geom="ellipse", fill=col, anchor="ctr")
    body.append(x)
    _, x = shape(f"Damage {num} text", RX + 0.65, y - 0.06, RW - 0.65, 0.6, [para([run(txt, 1600, DARK)])], anchor="ctr", txbox=True)
    body.append(x)
_, x = shape("Damage method", RX, 4.2, RW, 1.6,
             [para([run("Every test day: one tray filled by hand, scored the same way as a reference.", 1600, DARK)], after=600),
              para([run("Damage only on the first pass of fresh product. Reused batches only for weight, rim and distribution.", 1600, DARK)])],
             geom="roundRect", fill=BG, anchor="ctr", ins=(0.18, 0.08, 0.18, 0.08))
body.append(x)
write_slide(sB4, "Backup: why 50 trays?", body, [], set(), {}, [
    "Backup for the Q&A (proposal Sections 9.2 and 9.4).",
    "",
    "Is 80% on 50 trays significant? Only if we measure about 88% or more. We always report the pass rate with its confidence interval.",
    "How do you score damage objectively? A fixed three-point scale and a hand-filled reference tray on every test day.",
    "Do you have enough product for 50 trays? We pass a smaller batch through several times, but use reused batches only for weight, sealing rim and distribution, not for damage.",
])

# Oude notes van slide 9 worden wees; clean.py ruimt die en de oude afbeeldingen op.
subprocess.run([sys.executable, f"{SKILL}/clean.py", work], check=True, cwd=SKILL)
if os.path.exists(out):
    os.remove(out)
subprocess.run(["zip", "-qXr", os.path.abspath(out), "."], check=True, cwd=work)
print("built", out, s13b, sB4)
