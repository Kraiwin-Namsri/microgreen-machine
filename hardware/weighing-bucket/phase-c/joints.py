# Weighing Bucket - Phase C joints (specification Revision 7, section 7 step 8).
# Run after build_phase_c.py. As-built joints: the parts are already in place.
# Fixed side: Reference_FixedFrame grounded; LoadCell, RearBracket, BucketBody, PivotHardware, Servo rigid.
# The load cell is treated as rigid (geometric layout only, not a structural model).
# Revolute joints: run them in the closed position (all moving parts at their build pose).
# - Direction: for a cylindrical face, the joint Z axis is the cylinder axis (world X here),
#   so ZAxisJointDirection. XAxisJointDirection turns about world Z and locks the loop.
# - Occurrence order: moving part first, so a positive value turns positive about +X
#   (servo output: crank opens the doors; hinges: the door opens).
# - Hinge limits -1 deg .. door_open_max + door_overtravel + 1 deg keep the solver on the spec branch;
#   without them door B can flip to the second four-bar solution (82 deg and more) on a large step.
#   The 1 deg margin is a tolerance only: door B leads door A by up to 0.16 deg at 50 deg.
# - Servo output limits 0 (closed) .. the crank angle at door A = door_open_max + door_overtravel.
#   Without them, dragging or Animate Joint turns the crank past closed or round, and the
#   solver puts the loop on a non-physical branch (crank -106.6 deg: door A 9.6, door B 0.5).
#   Fusion finds the crank angle itself: drive hinge A to the limit, read the servo joint.
import math
import adsk.core
import adsk.fusion

app = adsk.core.Application.get()
des = adsk.fusion.Design.cast(app.activeProduct)
root = des.rootComponent
UM = des.unitsManager


def occ(name, i=0):
    return [o for o in root.occurrences if o.component.name == name][i]


def cyl_face(o, body_name, radius_mm, cy_mm, cz_mm, x_sign=None):
    for b in o.component.bRepBodies:
        if b.name != body_name:
            continue
        for f in b.faces:
            g = f.geometry
            if isinstance(g, adsk.core.Cylinder) and abs(g.radius * 10 - radius_mm) < 1e-3 \
                    and abs(g.origin.y * 10 - cy_mm) < 1e-3 and abs(g.origin.z * 10 - cz_mm) < 1e-3 \
                    and abs(abs(g.axis.x) - 1) < 1e-6:
                if x_sign is None or f.boundingBox.minPoint.x * x_sign > 0:
                    return f.createForAssemblyContext(o)
    raise RuntimeError("face not found: %s %s r %.2f at %.2f, %.2f" % (o.name, body_name, radius_mm, cy_mm, cz_mm))


def mm(expr):
    return UM.evaluateExpression(expr, "mm") * 10


def revolute(name, fixed, moving, face, limits=None):
    g = adsk.fusion.JointGeometry.createByNonPlanarFace(face, adsk.fusion.JointKeyPointTypes.MiddleKeyPoint)
    inp = root.asBuiltJoints.createInput(moving, fixed, g)
    inp.setAsRevoluteJointMotion(adsk.fusion.JointDirections.ZAxisJointDirection)
    j = root.asBuiltJoints.add(inp)
    j.name = name
    if limits:
        lim = j.jointMotion.rotationLimits
        lim.minimumValue, lim.maximumValue = limits
        lim.isMinimumValueEnabled = lim.isMaximumValueEnabled = True
    return j


def rigid(name, o1, o2):
    inp = root.asBuiltJoints.createInput(o1, o2, None)
    inp.setAsRigidJointMotion()
    j = root.asBuiltJoints.add(inp)
    j.name = name
    return j


def run(_context: str):
    for j in list(root.asBuiltJoints):
        j.deleteMe()
    for j in list(root.joints):
        j.deleteMe()
    frame, cell, br, body = occ("Reference_FixedFrame"), occ("LoadCell"), occ("RearBracket"), occ("BucketBody")
    hw, sv, ck = occ("PivotHardware"), occ("Servo"), occ("ServoCrank")
    dA, dB, lA, lB = occ("Door", 0), occ("Door", 1), occ("Link_A"), occ("Link_B")
    for o in root.occurrences:
        o.isGroundToParent = False  # a grounded door locks the whole loop
    frame.isGrounded = True
    rigid("frame - load cell (M5 end)", frame, cell)
    rigid("load cell (M4 end) - bracket", cell, br)
    rigid("bracket - body", br, body)
    rigid("body - pivot hardware", body, hw)
    rigid("bracket - servo", br, sv)
    ay, az = mm("hinge_axis_y"), mm("hinge_axis_z")
    hub = mm("hinge_tube_od")
    door_lim = (UM.evaluateExpression("-1 deg", "deg"),
                UM.evaluateExpression("door_open_max + door_overtravel + 1 deg", "deg"))  # rad
    revolute("hinge door A", body, dA, cyl_face(dA, "Door", hub / 2, ay, az), door_lim)
    revolute("hinge door B", body, dB, cyl_face(dB, "Door", hub / 2, ay, az), door_lim)  # component frame
    revolute("servo output", sv, ck, cyl_face(ck, "Crank", mm("crank_od") / 2, 0, mm("servo_axis_z")))
    rb = mm("bushing_od") / 2
    revolute("pin crank - link A", ck, lA, cyl_face(ck, "HW bushing crank A", rb, mm("pinA_y"), mm("pinA_z")))
    revolute("pin crank - link B", ck, lB, cyl_face(ck, "HW bushing crank B", rb, mm("pinB_y"), mm("pinB_z")))
    revolute("pin link A - arm A", lA, dA, cyl_face(lA, "HW bushing arm A", rb, mm("tipA_y"), mm("tipA_z")))
    revolute("pin link B - arm B", lB, dB, cyl_face(lB, "HW bushing arm B", rb, -mm("tipA_y"), mm("tipA_z")))
    limit_servo(des.unitsManager.evaluateExpression("door_open_max + door_overtravel", "deg"))
    for j in root.asBuiltJoints:
        print(j.name, "valid" if j.isValid else "INVALID")


def limit_servo(door_max):
    """Limit "servo output" to 0 .. crank angle at door A = door_max (rad); joints at 0 afterwards."""
    J = {j.name: j for j in root.asBuiltJoints}
    hA, hB, sv = (J[n].jointMotion for n in ("hinge door A", "hinge door B", "servo output"))
    hA.rotationValue = door_max
    crank_max, a, b = sv.rotationValue, hA.rotationValue, hB.rotationValue
    if not (abs(a - door_max) < 1e-6 and abs(b - door_max) < math.radians(1) and 0 < crank_max < math.pi):
        raise RuntimeError("crank angle at the door limit not found: crank %.2f, door A %.2f, door B %.2f deg"
                           % tuple(math.degrees(v) for v in (crank_max, a, b)))
    sv.rotationValue = 0
    lim = sv.rotationLimits
    lim.minimumValue, lim.maximumValue = 0.0, crank_max
    lim.isMinimumValueEnabled = lim.isMaximumValueEnabled = True
    if des.snapshots.hasPendingSnapshot:
        des.snapshots.revertPendingSnapshot()
    print("servo output limits 0 .. %.3f deg" % math.degrees(crank_max))
