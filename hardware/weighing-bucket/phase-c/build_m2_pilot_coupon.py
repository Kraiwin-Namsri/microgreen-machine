# Weighing Bucket - M2 insert pilot coupon (spec section 5, "Crank-horn interface", requirement 4).
# Fusion 360 API script. Run through Fusion MCP (featureType "script").
#
# The R1-I coupon tested only the M3 inserts, and there is no supplier pilot value for the M2 inserts
# (3.27 OD x 4.02 long, user measured). This coupon tests five M2 pilots before the crank print.
# It copies the crank situation: the pilots open on the bed face (the crank prints horn face down),
# same depth (insert length + 0.5) and the same 0.3 x 45 deg entry chamfer.
#
# The script opens a new, temporary design, builds the coupon, writes STL and 3MF to phase-c/print
# with the writers from export_print_meshes.py, and closes the temporary design without saving.
# Selection: press an insert into each pilot from the bed face; choose the smallest diameter where the
# insert goes in straight and flush, the wall stays intact, and an M2 screw tightens and loosens 3 times.
# Then set m2_insert_pilot_dia in the Phase C design (or in build_phase_c.py) and export the crank.

import adsk.core
import adsk.fusion

EXPORT = "/path/to/microgreen-machine/hardware/weighing-bucket/phase-c/export_print_meshes.py"
OUT = "/path/to/microgreen-machine/hardware/weighing-bucket/phase-c/print/"
IMAGES = "/path/to/microgreen-machine/hardware/weighing-bucket/phase-c/images/"
NAME = "WB-C-M2-PILOT-COUPON"

DIAS = (2.9, 3.0, 3.1, 3.2, 3.3)  # mm; 3.1 is the PROVISIONAL m2_insert_pilot_dia in the crank
INSERT_LENGTH = 4.02
PILOT_DEPTH = INSERT_LENGTH + 0.5  # m2_insert_pilot_depth
CHAMFER = 0.3  # m2_insert_chamfer
PITCH = 10.0
HEIGHT = PILOT_DEPTH + 2.0  # floor 2 above the pilot bottom
WIDTH = 16.0
LENGTH = PITCH * len(DIAS) + 4.0
LABEL_DEPTH = 0.4

VI = adsk.core.ValueInput
P3 = adsk.core.Point3D
FO = adsk.fusion.FeatureOperations


def cm(v):
    return v / 10.0


def plane(comp, z):
    inp = comp.constructionPlanes.createInput()
    inp.setByOffset(comp.xYConstructionPlane, VI.createByReal(cm(z)))
    return comp.constructionPlanes.add(inp)


def cut(comp, profiles, dist, body, negative=False, taper=None):
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(profiles, FO.CutFeatureOperation)
    d = adsk.fusion.ExtentDirections.NegativeExtentDirection if negative else \
        adsk.fusion.ExtentDirections.PositiveExtentDirection
    if taper:
        inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByReal(cm(dist))), d,
                             VI.createByString(taper))
    else:
        inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByReal(cm(dist))), d)
    inp.participantBodies = [body]
    return ext.add(inp)


def pilot_sketch(comp, pl):
    sk = comp.sketches.add(pl)
    for i, d in enumerate(DIAS):
        x = 2.0 + PITCH / 2 + i * PITCH
        sk.sketchCurves.sketchCircles.addByCenterRadius(P3.create(cm(x), cm(WIDTH / 2 - 2), 0), cm(d / 2))
    c = adsk.core.ObjectCollection.create()
    for p in sk.profiles:
        c.add(p)
    return c


def build(comp):
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.sketchCurves.sketchLines.addTwoPointRectangle(P3.create(0, 0, 0), P3.create(cm(LENGTH), cm(WIDTH), 0))
    ext = comp.features.extrudeFeatures
    body = ext.addSimple(sk.profiles.item(0), VI.createByReal(cm(HEIGHT)), FO.NewBodyFeatureOperation).bodies.item(0)
    body.name = NAME
    cut(comp, pilot_sketch(comp, comp.xYConstructionPlane), PILOT_DEPTH, body)
    # chamfer on the bed face: profile at Z = CHAMFER, cut toward Z = 0, widening (taper rule of the crank)
    cut(comp, pilot_sketch(comp, plane(comp, CHAMFER)), CHAMFER, body, negative=True, taper="45 deg")
    # labels on the top face, read from above: diameter under each pilot, coupon ID on the free strip
    top = plane(comp, HEIGHT)
    sk = comp.sketches.add(top)
    # (text, centre x, centre y, height, box width)
    texts = [("%.1f" % d, 2.0 + PITCH / 2 + i * PITCH, WIDTH / 2 - 2, 2.5, 9.6) for i, d in enumerate(DIAS)]
    texts.append(("M2 PILOT", LENGTH / 2, WIDTH - 3.2, 2.5, 30.0))
    for t, x, y, h, w in texts:
        ti = sk.sketchTexts.createInput2(t, cm(h))
        ti.setAsMultiLine(P3.create(cm(x - w / 2), cm(y - h / 2 - 0.3), 0), P3.create(cm(x + w / 2), cm(y + h / 2 + 0.3), 0),
                          adsk.core.HorizontalAlignments.CenterHorizontalAlignment,
                          adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
        ti.fontName = "Arial"
        ti.textStyle = adsk.fusion.TextStyles.TextStyleBold
        cut(comp, sk.sketchTexts.add(ti), LABEL_DEPTH, body, negative=True)
    return body


def run(_context: str):
    app = adsk.core.Application.get()
    home = app.activeDocument
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    try:
        des = adsk.fusion.Design.cast(app.activeProduct)
        des.designType = adsk.fusion.DesignTypes.ParametricDesignType
        body = build(des.rootComponent)
        if not body.isSolid or body.lumps.count != 1:
            raise RuntimeError("coupon body is not one solid")
        vp = app.activeViewport
        for name, eye in (("top", (0, 0, 1)), ("bed", (0, 0, -1))):
            cam = vp.camera
            cam.target = P3.create(cm(LENGTH / 2), cm(WIDTH / 2), cm(HEIGHT / 2))
            cam.eye = P3.create(cm(LENGTH / 2), cm(WIDTH / 2) - 0.001, cm(HEIGHT / 2) + 10 * eye[2])
            cam.upVector = adsk.core.Vector3D.create(0, 1, 0)
            cam.isFitView = True
            vp.camera = cam
            vp.refresh()
            vp.saveAsImageFile(IMAGES + "m2-pilot-coupon-%s.png" % name, 1400, 600)
        ns = {"__name__": "export_print_meshes"}
        exec(compile(open(EXPORT).read(), EXPORT, "exec"), ns)
        ident = ((1, 0, 0), (0, 1, 0), (0, 0, 1))  # built bed face down
        pts, tris, size = ns["mesh"](body, ident)
        if ns["open_edges"](tris):
            raise RuntimeError("coupon mesh is not closed")
        cx, cy = ns["BED_CENTRE"]
        pts = [(p[0] + cx, p[1] + cy, p[2]) for p in pts]
        ns["write_stl"](OUT + NAME + ".stl", NAME, pts, tris)
        ns["write_3mf"](OUT + NAME + ".3mf", NAME, pts, tris)
        print("%s %.1f x %.1f x %.1f mm, %d triangles, closed; pilots %s, depth %.2f" %
              (NAME, size[0], size[1], size[2], len(tris), ", ".join("%.1f" % d for d in DIAS), PILOT_DEPTH))
    finally:
        doc.close(False)
        home.activate()
