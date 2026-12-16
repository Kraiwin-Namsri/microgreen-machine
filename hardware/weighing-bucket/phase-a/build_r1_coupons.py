# Weighing Bucket - Phase A, coupon round R1 (specification Revision 6, section 11).
# Fusion 360 API script. Run through Fusion MCP (featureType "script") or as a Fusion script.
# It deletes the whole timeline of the active design and rebuilds the four R1 coupons as separate bodies.
# Print frame: model Z is up, the XY plane is the print bed.

import math
import adsk.core
import adsk.fusion

app = adsk.core.Application.get()
des = adsk.fusion.Design.cast(app.activeProduct)
root = des.rootComponent
VI = adsk.core.ValueInput
P3 = adsk.core.Point3D
DO = adsk.fusion.DimensionOrientations
FO = adsk.fusion.FeatureOperations


def mm(v):
    return v / 10.0


# ---------------------------------------------------------------- parameters
PARAMS = [
    # hardware (agreed)
    ("bearing_od", "8 mm", "mm", "Agreed hardware: bearing 3 x 8 x 4"),
    ("bearing_id", "3 mm", "mm", "Agreed hardware"),
    ("bearing_width", "4 mm", "mm", "Agreed hardware"),
    ("insert_od", "5 mm", "mm", "M3 heat-set insert OD (user inventory)"),
    ("insert_length", "6 mm", "mm", "M3 heat-set insert length (user inventory)"),
    # hinge stub geometry (spec section 4 / 11)
    ("bearing_shoulder", "1 mm", "mm", "Agreed test value: axial retention on one side of the outer race"),
    ("knuckle_length", "bearing_width + bearing_shoulder", "mm", "Agreed test value 5.0: stub length"),
    ("knuckle_axis_height", "6 mm", "mm", "Agreed test value: axis above the bed (bearing radius 4 + floor 2)"),
    ("hinge_tube_od", "2 * knuckle_axis_height", "mm", "Suggested 12: tube touches the bed"),
    ("hinge_tube_bore", "6 mm", "mm", "Suggested: hollow core / shoulder hole"),
    ("seat_depth", "knuckle_length - bearing_shoulder", "mm", "Derived: bearing seat depth"),
    ("seat_chamfer", "0.4 mm", "mm", "Agreed test value: entry chamfer 0.4 x 45 deg"),
    ("seat_flat_width", "4 mm", "mm", "R1-H flat-top: width of the flat bridge above the teardrop"),
    # crush-rib variant
    ("cr_base_dia", "8.40 mm", "mm", "R1-H crush-rib: flat-top base diameter"),
    ("cr_rib_count", "6", "", "R1-H crush-rib: number of ribs"),
    ("cr_rib_width", "0.8 mm", "mm", "R1-H crush-rib: rib width (Suggested)"),
    ("cr_rib_embed", "0.5 mm", "mm", "R1-H crush-rib: rib root depth into the seat wall (modelling only)"),
    # test series (suggested nominal CAD test values)
    ("R1H_FT_D1", "7.90 mm", "mm", "H-FT D7.90"),
    ("R1H_FT_D2", "8.00 mm", "mm", "H-FT D8.00"),
    ("R1H_FT_D3", "8.10 mm", "mm", "H-FT D8.10"),
    ("R1H_FT_D4", "8.20 mm", "mm", "H-FT D8.20"),
    ("R1H_FT_D5", "8.30 mm", "mm", "H-FT D8.30"),
    ("R1H_CR_D1", "7.80 mm", "mm", "H-CR D7.80 rib tip diameter"),
    ("R1H_CR_D2", "7.90 mm", "mm", "H-CR D7.90 rib tip diameter"),
    ("R1H_CR_D3", "8.00 mm", "mm", "H-CR D8.00 rib tip diameter"),
    ("R1V_D1", "7.90 mm", "mm", "V D7.90"),
    ("R1V_D2", "8.00 mm", "mm", "V D8.00"),
    ("R1V_D3", "8.10 mm", "mm", "V D8.10"),
    ("R1V_D4", "8.20 mm", "mm", "V D8.20"),
    ("R1V_D5", "8.30 mm", "mm", "V D8.30"),
    ("v_boss_od", "hinge_tube_od", "mm", "R1-V: seat boss OD (wall 2.0 around the bearing, as in the tube)"),
    ("R1I_D1", "3.90 mm", "mm", "I1 D3.90 insert pilot"),
    ("R1I_D2", "4.00 mm", "mm", "I2 D4.00 insert pilot"),
    ("R1I_D3", "4.10 mm", "mm", "I3 D4.10 insert pilot"),
    ("R1I_D4", "4.20 mm", "mm", "I4 D4.20 insert pilot"),
    ("R1I_D5", "4.40 mm", "mm", "I5 D4.40 insert pilot"),
    ("insert_pilot_depth", "7 mm", "mm", "Suggested: blind depth for a 6 mm insert"),
    ("insert_floor", "2 mm", "mm", "Suggested: material below the blind pilot"),
    ("insert_boss_od", "10 mm", "mm", "Suggested: boss OD around the pilot (wall 2.5 around the insert)"),
    ("insert_chamfer", "0.5 mm", "mm", "Suggested: pilot entry chamfer"),
    ("R1C_D1", "3.10 mm", "mm", "C1 D3.10 clearance hole"),
    ("R1C_D2", "3.20 mm", "mm", "C2 D3.20 clearance hole"),
    ("R1C_D3", "3.30 mm", "mm", "C3 D3.30 clearance hole"),
    ("R1C_D4", "3.40 mm", "mm", "C4 D3.40 clearance hole"),
    ("clear_plate_thickness", "4 mm", "mm", "R1-C plate thickness; also the clamped part for the insert torque check (M3 x 10)"),
    # coupon base and labels
    ("coupon_base_thickness", "1.2 mm", "mm", "Thin common base plate"),
    ("label_relief", "0.4 mm", "mm", "Label relief height (spec: 0.4)"),
]


def set_params():
    up = des.userParameters
    for n, e, u, c in PARAMS:
        p = up.itemByName(n)
        if p:
            p.expression = e
            p.comment = c
        else:
            up.add(n, VI.createByString(e), u, c)


def pv(name):
    return des.userParameters.itemByName(name).value  # cm


# ---------------------------------------------------------------- helpers
def sp(sk, x, y, z):
    return sk.modelToSketchSpace(P3.create(mm(x), mm(y), mm(z)))


def dim_expr(d, expr):
    d.parameter.expression = expr
    return d


def coll(*items):
    c = adsk.core.ObjectCollection.create()
    for i in items:
        c.add(i)
    return c


def offset_plane(comp, base, expr, name):
    inp = comp.constructionPlanes.createInput()
    inp.setByOffset(base, VI.createByString(expr))
    pl = comp.constructionPlanes.add(inp)
    pl.name = name
    return pl


def extrude(comp, profiles, dist_expr, op, bodies=None, start_expr=None, name=None):
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(profiles, op)
    if start_expr:
        inp.startExtent = adsk.fusion.OffsetStartDefinition.create(VI.createByString(start_expr))
    inp.setDistanceExtent(False, VI.createByString(dist_expr))
    if bodies:
        inp.participantBodies = bodies
    f = ext.add(inp)
    if name:
        f.name = name
    return f


def chamfer(comp, edges, expr, name):
    ch = comp.features.chamferFeatures
    inp = ch.createInput2()
    inp.chamferEdgeSets.addEqualDistanceChamferEdgeSet(coll(*edges), VI.createByString(expr), False)
    f = ch.add(inp)
    f.name = name
    return f


def circle_radius(curve):
    g = curve.geometry
    if isinstance(g, adsk.core.Circle3D):
        return g.radius
    return None


def profile_has_circle(prof, radius_cm, tol=1e-4):
    for loop in prof.profileLoops:
        for pc in loop.profileCurves:
            g = pc.geometry
            if isinstance(g, adsk.core.Circle3D) and abs(g.radius - radius_cm) < tol:
                return True
    return False


def plate(comp, x0, y0, x1, y1, thick_expr, name, corner_r=3.0):
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.name = name + " plate"
    sk.sketchCurves.sketchLines.addTwoPointRectangle(sp(sk, x0, y0, 0), sp(sk, x1, y1, 0))
    f = extrude(comp, sk.profiles.item(0), thick_expr, FO.NewBodyFeatureOperation, name=name + " plate")
    body = f.bodies.item(0)
    body.name = name
    vertical = []
    for e in body.edges:
        g = e.geometry
        if isinstance(g, adsk.core.Line3D):
            d = g.startPoint.vectorTo(g.endPoint)
            if abs(d.x) < 1e-6 and abs(d.y) < 1e-6:
                vertical.append(e)
    fl = comp.features.filletFeatures
    inp = fl.createInput()
    inp.edgeSetInputs.addConstantRadiusEdgeSet(coll(*vertical), VI.createByReal(mm(corner_r)), False)
    fl.add(inp).name = name + " corners"
    return body


def labels(comp, body, plane, z_top, items, name):
    """items: list of (text, x0, y0, x1, y1, height_mm, halign). Raised text on the top face."""
    sk = comp.sketches.add(plane)
    sk.name = name + " labels"
    texts = []
    for txt, x0, y0, x1, y1, h, al in items:
        ti = sk.sketchTexts.createInput2(txt, mm(h))
        ti.setAsMultiLine(sp(sk, x0, y0, z_top), sp(sk, x1, y1, z_top), al,
                          adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
        ti.fontName = "Arial"
        ti.textStyle = adsk.fusion.TextStyles.TextStyleBold
        texts.append(sk.sketchTexts.add(ti))
    for t in texts:
        extrude(comp, t, "label_relief", FO.JoinFeatureOperation, [body], name=name + " label " + t.text)


LEFT = adsk.core.HorizontalAlignments.LeftHorizontalAlignment
CENTER = adsk.core.HorizontalAlignments.CenterHorizontalAlignment


def new_comp(name):
    # Part Design documents hold one component: every coupon is a separate body in the root component.
    return root


# ---------------------------------------------------------------- R1-H: horizontal tube stubs
def stub_h(comp, body, yc, seat_param, tag, rib_tip_param=None):
    """Hinge-tube stub, axis parallel to X at (Y = yc, Z = knuckle_axis_height).
    Open seat face at X = 0 (YZ plane), shoulder at X = knuckle_length."""
    X0 = 0.0
    h = pv("knuckle_axis_height") * 10
    r = pv(seat_param) * 10 / 2
    w = pv("seat_flat_width") * 10
    sk = comp.sketches.add(comp.yZConstructionPlane)
    sk.name = tag + " seat"
    circles = sk.sketchCurves.sketchCircles
    lines = sk.sketchCurves.sketchLines
    dims = sk.sketchDimensions
    gc = sk.geometricConstraints
    O = sk.originPoint

    tube = circles.addByCenterRadius(sp(sk, X0, yc, h), mm(pv("hinge_tube_od") * 10 / 2))
    C = tube.centerSketchPoint
    dim_expr(dims.addDiameterDimension(tube, sp(sk, X0, yc + 9, h + 9)), "hinge_tube_od")
    # sketch x = -Z, sketch y = +Y on the YZ plane
    dim_expr(dims.addDistanceDimension(O, C, DO.HorizontalDimensionOrientation, sp(sk, X0, yc - 9, h / 2)),
             "knuckle_axis_height")
    dim_expr(dims.addDistanceDimension(O, C, DO.VerticalDimensionOrientation, sp(sk, X0, yc / 2, -3)),
             "%.3f mm" % yc)

    bore = circles.addByCenterRadius(C, mm(pv("hinge_tube_bore") * 10 / 2))
    dim_expr(dims.addDiameterDimension(bore, sp(sk, X0, yc + 1, h - 2)), "hinge_tube_bore")
    seat = circles.addByCenterRadius(C, mm(r))
    dim_expr(dims.addDiameterDimension(seat, sp(sk, X0, yc + 3, h - 6)), seat_param)

    # flat-top teardrop: 45 deg tangents from the seat circle, cut by a flat of seat_flat_width
    s = math.sqrt(0.5)
    zf = h + r * math.sqrt(2) - w / 2
    l1 = lines.addByTwoPoints(sp(sk, X0, yc + r * s, h + r * s), sp(sk, X0, yc + w / 2, zf))
    l2 = lines.addByTwoPoints(l1.endSketchPoint, sp(sk, X0, yc - w / 2, zf))
    l3 = lines.addByTwoPoints(l2.endSketchPoint, sp(sk, X0, yc - r * s, h + r * s))
    cl = lines.addByTwoPoints(C, sp(sk, X0, yc, h + 5))
    cl.isConstruction = True
    gc.addHorizontal(cl)  # model vertical = sketch x
    dim_expr(dims.addDistanceDimension(cl.startSketchPoint, cl.endSketchPoint, DO.AlignedDimensionOrientation,
                                       sp(sk, X0, yc - 2, h + 2.5)), "5 mm")
    gc.addCoincident(l1.startSketchPoint, seat)
    gc.addTangent(l1, seat)
    gc.addCoincident(l3.endSketchPoint, seat)
    gc.addTangent(l3, seat)
    gc.addSymmetry(l2.startSketchPoint, l2.endSketchPoint, cl)
    gc.addPerpendicular(l1, l3)
    dim_expr(dims.addDistanceDimension(l2.startSketchPoint, l2.endSketchPoint, DO.AlignedDimensionOrientation,
                                       sp(sk, X0, yc, zf + 2)), "seat_flat_width")

    wall, inner, bore_p = [], [], None
    rb = pv("hinge_tube_bore") / 2
    for p in sk.profiles:
        if profile_has_circle(p, pv("hinge_tube_od") / 2):
            wall.append(p)
        else:
            inner.append(p)
            if p.profileLoops.count == 1 and profile_has_circle(p, rb):
                bore_p = p
    allp = coll(*(wall + inner))
    extrude(comp, allp, "knuckle_length", FO.JoinFeatureOperation, [body], name=tag + " tube")
    extrude(comp, coll(*inner), "seat_depth", FO.CutFeatureOperation, [body], name=tag + " seat")
    extrude(comp, bore_p, "knuckle_length", FO.CutFeatureOperation, [body], name=tag + " shoulder bore")

    # Entry chamfer seat_chamfer x 45 deg as a tapered cut of the same profiles.
    # A chamfer feature on the seat edges loses its edge references when seat_flat_width changes.
    ext = comp.features.extrudeFeatures
    ci = ext.createInput(coll(*inner), FO.CutFeatureOperation)
    ci.startExtent = adsk.fusion.OffsetStartDefinition.create(VI.createByString("seat_chamfer"))
    ci.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByString("seat_chamfer")),
                        adsk.fusion.ExtentDirections.NegativeExtentDirection, VI.createByString("45 deg"))
    ci.participantBodies = [body]
    ext.add(ci).name = tag + " entry chamfer"

    if rib_tip_param:
        rt = pv(rib_tip_param) * 10 / 2
        ro = pv("cr_base_dia") * 10 / 2 + pv("cr_rib_embed") * 10
        rw = pv("cr_rib_width") * 10
        sk2 = comp.sketches.add(comp.yZConstructionPlane)
        sk2.name = tag + " rib"
        Cp = sk2.project(C).item(0)
        L = sk2.sketchCurves.sketchLines
        p1 = sp(sk2, X0, yc + rt, h - rw / 2)
        p2 = sp(sk2, X0, yc + ro, h - rw / 2)
        p3 = sp(sk2, X0, yc + ro, h + rw / 2)
        p4 = sp(sk2, X0, yc + rt, h + rw / 2)
        la = L.addByTwoPoints(p1, p2)
        lb = L.addByTwoPoints(la.endSketchPoint, p3)
        lc = L.addByTwoPoints(lb.endSketchPoint, p4)
        ld = L.addByTwoPoints(lc.endSketchPoint, la.startSketchPoint)
        g2 = sk2.geometricConstraints
        g2.addVertical(la)
        g2.addVertical(lc)
        g2.addHorizontal(lb)
        g2.addHorizontal(ld)
        d2 = sk2.sketchDimensions
        dim_expr(d2.addDistanceDimension(ld.startSketchPoint, ld.endSketchPoint, DO.AlignedDimensionOrientation,
                                         sp(sk2, X0, yc + rt - 1, h)), "cr_rib_width")
        dim_expr(d2.addDistanceDimension(la.startSketchPoint, la.endSketchPoint, DO.AlignedDimensionOrientation,
                                         sp(sk2, X0, yc + (rt + ro) / 2, h - 2)),
                 "cr_base_dia / 2 + cr_rib_embed - %s / 2" % rib_tip_param)
        dim_expr(d2.addDistanceDimension(Cp, la.startSketchPoint, DO.VerticalDimensionOrientation,
                                         sp(sk2, X0, yc + rt / 2, h - 3)), "%s / 2" % rib_tip_param)
        dim_expr(d2.addDistanceDimension(Cp, la.startSketchPoint, DO.HorizontalDimensionOrientation,
                                         sp(sk2, X0, yc + 1, h - 1.5)), "cr_rib_width / 2")
        rib = extrude(comp, sk2.profiles.item(0), "seat_depth - seat_chamfer", FO.JoinFeatureOperation, [body],
                      start_expr="seat_chamfer", name=tag + " rib")
        cyl = None
        for f in body.faces:
            g = f.geometry
            if isinstance(g, adsk.core.Cylinder) and abs(g.radius - pv("hinge_tube_od") / 2) < 1e-4 \
                    and abs(g.origin.y - mm(yc)) < 1e-4:
                cyl = f
                break
        ai = comp.constructionAxes.createInput()
        ai.setByCircularFace(cyl)
        axis = comp.constructionAxes.add(ai)
        axis.name = tag + " axis"
        cp = comp.features.circularPatternFeatures
        ci = cp.createInput(coll(rib), axis)
        ci.quantity = VI.createByString("cr_rib_count")
        ci.totalAngle = VI.createByString("360 deg")
        ci.isSymmetric = False
        cp.add(ci).name = tag + " rib pattern"


def build_r1h():
    comp = new_comp("R1-H coupon")
    stubs = [(8, "R1H_FT_D1", "H-FT D7.90", None), (23, "R1H_FT_D2", "H-FT D8.00", None),
             (38, "R1H_FT_D3", "H-FT D8.10", None), (53, "R1H_FT_D4", "H-FT D8.20", None),
             (68, "R1H_FT_D5", "H-FT D8.30", None),
             (88, "cr_base_dia", "H-CR D7.80", "R1H_CR_D1"), (103, "cr_base_dia", "H-CR D7.90", "R1H_CR_D2"),
             (118, "cr_base_dia", "H-CR D8.00", "R1H_CR_D3")]
    body = plate(comp, 0, 0, 48, 140, "coupon_base_thickness", "R1-H")
    for yc, sp_, tag, rib in stubs:
        stub_h(comp, body, yc, sp_, tag, rib)
    top = offset_plane(comp, comp.xYConstructionPlane, "coupon_base_thickness", "R1-H base top")
    z = pv("coupon_base_thickness") * 10
    items = [(tag, 8, yc - 3, 47, yc + 3, 4, LEFT) for yc, _, tag, _ in stubs]
    items.append(("R1-H", 2, 127, 46, 137, 6, CENTER))
    labels(comp, body, top, z, items, "R1-H")


# ---------------------------------------------------------------- vertical bosses (R1-V, R1-I)
def boss_v(comp, body, xc, yc, od_param, hole_param, height_expr, cut_start, cut_depth,
           through_param, chamfer_param, tag):
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.name = tag + " boss"
    circles = sk.sketchCurves.sketchCircles
    dims = sk.sketchDimensions
    O = sk.originPoint
    boss = circles.addByCenterRadius(sp(sk, xc, yc, 0), pv(od_param) / 2)
    C = boss.centerSketchPoint
    dim_expr(dims.addDiameterDimension(boss, sp(sk, xc + 8, yc + 6, 0)), od_param)
    dim_expr(dims.addDistanceDimension(O, C, DO.HorizontalDimensionOrientation, sp(sk, xc / 2, yc - 4, 0)),
             "%.3f mm" % xc)
    dim_expr(dims.addDistanceDimension(O, C, DO.VerticalDimensionOrientation, sp(sk, xc - 8, yc / 2, 0)),
             "%.3f mm" % yc)
    hole = circles.addByCenterRadius(C, pv(hole_param) / 2)
    dim_expr(dims.addDiameterDimension(hole, sp(sk, xc + 2, yc - 3, 0)), hole_param)
    if through_param:
        th = circles.addByCenterRadius(C, pv(through_param) / 2)
        dim_expr(dims.addDiameterDimension(th, sp(sk, xc - 1, yc + 1, 0)), through_param)
    wall, inner, core = [], [], None
    for p in sk.profiles:
        if profile_has_circle(p, pv(od_param) / 2):
            wall.append(p)
        else:
            inner.append(p)
            if through_param and p.profileLoops.count == 1 and profile_has_circle(p, pv(through_param) / 2):
                core = p
    extrude(comp, coll(*(wall + inner)), height_expr, FO.JoinFeatureOperation, [body], name=tag + " boss")
    extrude(comp, coll(*inner), cut_depth, FO.CutFeatureOperation, [body], start_expr=cut_start,
            name=tag + " seat")
    if core:
        extrude(comp, core, height_expr, FO.CutFeatureOperation, [body], name=tag + " through bore")
    ztop = des.unitsManager.evaluateExpression(height_expr, "cm")
    edges = []
    for e in body.edges:
        g = e.geometry
        if isinstance(g, adsk.core.Circle3D) and abs(g.radius - pv(hole_param) / 2) < 1e-4 \
                and abs(g.center.z - ztop) < 1e-4 and abs(g.center.x - mm(xc)) < 1e-4 \
                and abs(g.center.y - mm(yc)) < 1e-4:
            edges.append(e)
    if len(edges) != 1:
        raise RuntimeError("entry edge not unique for %s: %d" % (tag, len(edges)))
    chamfer(comp, edges, chamfer_param, tag + " entry chamfer")


def build_r1v(ox):
    comp = new_comp("R1-V coupon")
    seats = [(8, "R1V_D1", "V D7.90"), (23, "R1V_D2", "V D8.00"), (38, "R1V_D3", "V D8.10"),
             (53, "R1V_D4", "V D8.20"), (68, "R1V_D5", "V D8.30")]
    body = plate(comp, ox, 0, ox + 48, 90, "coupon_base_thickness", "R1-V")
    for yc, prm, tag in seats:
        boss_v(comp, body, ox + 8, yc, "v_boss_od", prm, "knuckle_length", "bearing_shoulder", "seat_depth",
               "hinge_tube_bore", "seat_chamfer", tag)
    top = offset_plane(comp, comp.xYConstructionPlane, "coupon_base_thickness", "R1-V base top")
    z = pv("coupon_base_thickness") * 10
    items = [(tag, ox + 16, yc - 3, ox + 47, yc + 3, 4, LEFT) for yc, _, tag in seats]
    items.append(("R1-V", ox + 2, 77, ox + 46, 87, 6, CENTER))
    labels(comp, body, top, z, items, "R1-V")


def build_r1i(ox):
    comp = new_comp("R1-I coupon")
    pilots = [(8, "R1I_D1", "I1 D3.90"), (22, "R1I_D2", "I2 D4.00"), (36, "R1I_D3", "I3 D4.10"),
              (50, "R1I_D4", "I4 D4.20"), (64, "R1I_D5", "I5 D4.40")]
    body = plate(comp, ox, 0, ox + 48, 86, "coupon_base_thickness", "R1-I")
    for yc, prm, tag in pilots:
        boss_v(comp, body, ox + 8, yc, "insert_boss_od", prm, "insert_floor + insert_pilot_depth", "insert_floor",
               "insert_pilot_depth", None, "insert_chamfer", tag)
    top = offset_plane(comp, comp.xYConstructionPlane, "coupon_base_thickness", "R1-I base top")
    z = pv("coupon_base_thickness") * 10
    items = [(tag, ox + 15, yc - 3, ox + 47, yc + 3, 4, LEFT) for yc, _, tag in pilots]
    items.append(("R1-I", ox + 2, 73, ox + 46, 83, 6, CENTER))
    labels(comp, body, top, z, items, "R1-I")


# ---------------------------------------------------------------- R1-C: clearance holes
def build_r1c(ox):
    comp = new_comp("R1-C coupon")
    holes = [(8, "R1C_D1", "C1 D3.10"), (20, "R1C_D2", "C2 D3.20"), (32, "R1C_D3", "C3 D3.30"),
             (44, "R1C_D4", "C4 D3.40")]
    body = plate(comp, ox, 0, ox + 48, 66, "clear_plate_thickness", "R1-C")
    xc = ox + 6
    for yc, prm, tag in holes:
        sk = comp.sketches.add(comp.xYConstructionPlane)
        sk.name = tag + " hole"
        dims = sk.sketchDimensions
        O = sk.originPoint
        c = sk.sketchCurves.sketchCircles.addByCenterRadius(sp(sk, xc, yc, 0), pv(prm) / 2)
        dim_expr(dims.addDiameterDimension(c, sp(sk, xc + 3, yc + 3, 0)), prm)
        dim_expr(dims.addDistanceDimension(O, c.centerSketchPoint, DO.HorizontalDimensionOrientation,
                                           sp(sk, xc / 2, yc - 2, 0)), "%.3f mm" % xc)
        dim_expr(dims.addDistanceDimension(O, c.centerSketchPoint, DO.VerticalDimensionOrientation,
                                           sp(sk, xc - 4, yc / 2, 0)), "%.3f mm" % yc)
        extrude(comp, sk.profiles.item(0), "clear_plate_thickness", FO.CutFeatureOperation, [body],
                name=tag + " hole")
    top = offset_plane(comp, comp.xYConstructionPlane, "clear_plate_thickness", "R1-C top")
    z = pv("clear_plate_thickness") * 10
    items = [(tag, ox + 12, yc - 3, ox + 47, yc + 3, 4, LEFT) for yc, _, tag in holes]
    items.append(("R1-C", ox + 2, 53, ox + 46, 63, 6, CENTER))
    labels(comp, body, top, z, items, "R1-C")


def run(_context: str):
    des.designType = adsk.fusion.DesignTypes.ParametricDesignType
    tl = des.timeline
    while tl.count:
        ent = tl.item(tl.count - 1).entity
        ent.deleteMe()
    set_params()
    build_r1h()
    build_r1v(60)
    build_r1i(120)
    build_r1c(180)
    for i in range(des.timeline.count):
        it = des.timeline.item(i)
        if it.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState:
            print("UNHEALTHY", it.name, it.errorOrWarningMessage)
    for b in root.bRepBodies:
            print(b.name, "solid" if b.isSolid else "NOT SOLID",
                  "vol %.1f mm3" % (b.volume * 1000), "lumps", b.lumps.count)
