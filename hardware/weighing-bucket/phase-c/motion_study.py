# Weighing Bucket - Phase C motion and clearance study (specification Revision 7, section 7 step 10).
# Fusion 360 API script. Run through Fusion MCP after build_phase_c.py.
#
# The crank turns; the door angles follow from the real linkage (link lengths and pin positions are
# read from the design parameters, not imposed). For each crank position the script places the
# moving occurrences, checks the loop closure on the CAD geometry, measures minimum distances
# between part pairs and runs an interference analysis. At the end it restores the closed position.

import math
import adsk.core
import adsk.fusion

app = adsk.core.Application.get()
des = adsk.fusion.Design.cast(app.activeProduct)
root = des.rootComponent
UM = des.unitsManager

DOOR_TARGETS = [0, 5, 10, 15, 18.4, 20, 25, 30, 30.4, 35, 40, 45, 50]  # door A angle; door B follows


def pv(name, unit="mm"):
    """Lengths in mm, angles in rad. evaluateExpression returns internal units (cm, rad)."""
    v = UM.evaluateExpression(name, unit)
    return v * 10 if unit == "mm" else v


def occ(name, index=0):
    found = [o for o in root.occurrences if o.component.name == name]
    return found[index]


def e(a):
    return (math.cos(a), math.sin(a))


class Mech:
    def __init__(self):
        self.ay, self.az = pv("hinge_axis_y"), pv("hinge_axis_z")
        self.ra, self.beta = pv("arm_length"), pv("arm_angle", "rad")
        self.zs = pv("servo_axis_z")
        self.rA, self.rB = pv("crank_rA"), pv("crank_rB")
        self.dB, self.ph0 = pv("crank_phase_B", "rad"), pv("crank_closed_angle", "rad")
        self.LA, self.LB = pv("link_A_length"), pv("link_B_length")

    def pin(self, which, ph):
        r, a = (self.rA, ph) if which == "A" else (self.rB, ph + self.dB)
        return (r * math.cos(a), self.zs + r * math.sin(a))

    def tip(self, th, side):
        # side +1: door A (+Y). side -1: door B, mirror image
        y, z = self.ay + self.ra * math.cos(self.beta + th), self.az + self.ra * math.sin(self.beta + th)
        return (side * y, z)

    def door(self, side, L, P, th_prev):
        """Door angle th (rad) with |tip(th) - P| = L, on the branch continuous with th_prev."""
        Py = side * P[0]
        dy, dz = Py - self.ay, P[1] - self.az
        d = math.hypot(dy, dz)
        c = (self.ra ** 2 + d * d - L * L) / (2 * self.ra * d)
        if abs(c) > 1:
            return None
        psi, g = math.atan2(dz, dy), math.acos(c)
        best = None
        for a in (psi + g, psi - g):
            th = (a - self.beta + math.pi) % (2 * math.pi) - math.pi
            if best is None or abs(th - th_prev) < abs(best - th_prev):
                best = th
        return best

    def state(self, ph, prev=(0.0, 0.0)):
        ta = self.door(1, self.LA, self.pin("A", ph), prev[0])
        tb = self.door(-1, self.LB, self.pin("B", ph), prev[1])
        return ta, tb

    def crank_for(self, target_a):
        """Crank angle (rad) for a door A angle (rad), by bisection on the monotonic opening branch."""
        lo, hi = self.ph0, self.ph0 + math.radians(160)
        prev = (0.0, 0.0)
        # march to keep the branch
        ph, last = lo, (0.0, 0.0)
        step = math.radians(0.25)
        while ph < hi:
            ta, tb = self.state(ph + step, last)
            if ta is None:
                raise RuntimeError("linkage cannot reach door A %.1f deg" % math.degrees(target_a))
            if ta >= target_a:
                a, b = ph, ph + step
                for _ in range(50):
                    m = (a + b) / 2
                    tm, _tb = self.state(m, last)
                    if tm < target_a:
                        a = m
                    else:
                        b = m
                return (a + b) / 2, self.state((a + b) / 2, last)
            last = (ta, tb)
            ph += step
        raise RuntimeError("door A does not reach %.1f deg" % math.degrees(target_a))


def rot_x(angle, cy, cz):
    """Rotation about the X-parallel line through (0, cy, cz), in cm."""
    m = adsk.core.Matrix3D.create()
    m.setToRotation(angle, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Point3D.create(0, cy / 10, cz / 10))
    return m


def link_transform(p0, t0, p1, t1):
    """Planar rigid motion (about X) mapping p0 -> p1 and direction p0t0 -> p1t1 (mm)."""
    a0 = math.atan2(t0[1] - p0[1], t0[0] - p0[0])
    a1 = math.atan2(t1[1] - p1[1], t1[0] - p1[0])
    m = rot_x(a1 - a0, p0[0], p0[1])
    tr = adsk.core.Matrix3D.create()
    tr.translation = adsk.core.Vector3D.create(0, (p1[0] - p0[0]) / 10, (p1[1] - p0[1]) / 10)
    m.transformBy(tr)
    return m


def place(mech, ph, ta, tb, occs):
    base_b = adsk.core.Matrix3D.create()
    base_b.setToRotation(math.pi, adsk.core.Vector3D.create(0, 0, 1), adsk.core.Point3D.create(0, 0, 0))
    occs["doorA"].transform2 = rot_x(ta, mech.ay, mech.az)
    mb = base_b.copy()
    mb.transformBy(rot_x(-tb, -mech.ay, mech.az))
    occs["doorB"].transform2 = mb
    occs["crank"].transform2 = rot_x(ph - mech.ph0, 0, mech.zs)
    occs["linkA"].transform2 = link_transform(mech.pin("A", mech.ph0), mech.tip(0, 1),
                                              mech.pin("A", ph), mech.tip(ta, 1))
    occs["linkB"].transform2 = link_transform(mech.pin("B", mech.ph0), mech.tip(0, -1),
                                              mech.pin("B", ph), mech.tip(tb, -1))


def proxies(o, names=None, hw=True):
    out = []
    for b in o.component.bRepBodies:
        if not b.isVisible and False:
            continue
        if not hw and b.name.startswith("HW "):
            continue
        if names and b.name not in names:
            continue
        out.append(b.createForAssemblyContext(o))
    return out


def min_dist(a_list, b_list):
    best = None
    mm = app.measureManager
    for a in a_list:
        for b in b_list:
            d = mm.measureMinimumDistance(a, b).value * 10
            if best is None or d < best[0]:
                best = (d, a.name, b.name)
    return best


def closure(mech, ph, ta, tb, occs):
    """Check on the placed CAD geometry: link hole centres coincide with the arm pin and crank pin."""
    res = []
    for key, which, side, th in (("linkA", "A", 1, ta), ("linkB", "B", -1, tb)):
        o = occs[key]
        body = [b for b in o.component.bRepBodies if b.name in ("Link_A", "Link_B")][0]
        r_hole = (pv("bushing_od + pin_clearance")) / 2
        centres = []
        for edge in body.edges:
            g = edge.geometry
            if isinstance(g, adsk.core.Circle3D) and abs(g.radius * 10 - r_hole) < 1e-4:
                c = g.center.copy()
                c.transformBy(o.transform2)
                centres.append((c.y * 10, c.z * 10))
        tip, pin = mech.tip(th, side), mech.pin(which, ph)
        err_tip = min(math.hypot(c[0] - tip[0], c[1] - tip[1]) for c in centres)
        err_pin = min(math.hypot(c[0] - pin[0], c[1] - pin[1]) for c in centres)
        res.append(max(err_tip, err_pin))
    return max(res)


def interference(occs_all):
    inp = des.createInterferenceInput(adsk.core.ObjectCollection.createWithArray(occs_all))
    inp.areCoincidentFacesIncluded = False
    results = des.analyzeInterference(inp)
    out = []
    for r in results:
        out.append((r.entityOne.name, r.entityTwo.name, r.interferenceBody.volume * 1000))
    return out


def run(_context: str):
    if _context == "assembly":
        return assembly_check()
    return motion(_context)


def motion(_context):
    mech = Mech()
    occs = {"doorA": occ("Door", 0), "doorB": occ("Door", 1), "crank": occ("ServoCrank"),
            "linkA": occ("Link_A"), "linkB": occ("Link_B"), "body": occ("BucketBody"),
            "hw": occ("PivotHardware"), "bracket": occ("RearBracket"), "servo": occ("Servo"),
            "cell": occ("LoadCell"), "ref": occ("References")}
    # Part groups. Hardware is checked only against parts it does not mate with.
    def printed(key):
        return proxies(occs[key], hw=False)

    def hw(key):
        return [b for b in proxies(occs[key]) if b.name.startswith("HW ")]
    pivot_hw = [b for b in proxies(occs["hw"]) if not b.name.startswith("HW insert")
                and not b.name.startswith("HW bearing")]  # bearings mate with the door seat
    fixed_print = printed("body") + printed("bracket")
    fixed_hw = proxies(occs["servo"]) + proxies(occs["cell"])
    pkgA = proxies(occs["ref"], ["Reference_PackageA mouth 175 x 60, depth 45"])
    pkgB = proxies(occs["ref"], ["Reference_PackageB tray 165 x 105 x 30"])
    labels = ["doorA-body/bracket", "doorB-body/bracket", "doors-pivotHW(no bearing)", "doorA-doorB",
              "links-fixed", "linkA-linkB", "links-doors", "linkHW-doorsOther/fixed", "crank-doors/fixed",
              "crankHW-doors/fixed", "doors-servo/cell", "doors-pkgA", "doors-pkgB"]
    print("door_A door_B  diff   crank closure | " + " | ".join(labels))
    rows = []
    for tgt in DOOR_TARGETS:
        ph, (ta, tb) = mech.crank_for(math.radians(tgt))
        place(mech, ph, ta, tb, occs)
        clo = closure(mech, ph, ta, tb, occs)
        dA, dB = printed("doorA"), printed("doorB")
        lA, lB, ck = printed("linkA"), printed("linkB"), printed("crank")
        hA, hB, hC = hw("linkA"), hw("linkB"), hw("crank")
        fixed = fixed_print + fixed_hw
        r = [min_dist(dA, fixed_print), min_dist(dB, fixed_print), min_dist(dA + dB, pivot_hw), min_dist(dA, dB),
             min_dist(lA + lB, fixed + pivot_hw), min_dist(lA, lB), min_dist(lA + lB, dA + dB),
             min(min_dist(hA, dB + fixed + pivot_hw + ck + lB), min_dist(hB, dA + fixed + pivot_hw + ck))
             if True else None,
             min_dist(ck, dA + dB + fixed), min_dist(hC, dA + dB + fixed_print + fixed_hw),
             min_dist(dA + dB, fixed_hw), min_dist(dA + dB, pkgA), min_dist(dA + dB, pkgB)]
        rows.append((tgt, r))
        print("%5.1f %6.2f %5.2f %7.1f %.4f | %s" % (
            math.degrees(ta), math.degrees(tb), math.degrees(tb - ta), math.degrees(ph), clo,
            "  ".join("%.2f" % x[0] for x in r)))
    print("closest pairs per check (over all angles):")
    for i, lab in enumerate(labels):
        tgt, r = min(rows, key=lambda t: t[1][i][0])
        d, a, b = r[i]
        print("  %-28s %.2f mm at door A %.1f deg: %s / %s" % (lab, d, tgt, a, b))
    # interference at the slot angles and the ends
    all_occ = [occs[k] for k in ("doorA", "doorB", "crank", "linkA", "linkB", "body", "bracket", "servo", "cell", "hw")]
    for tgt in (0, 18.4, 30.4, 45, 50):
        ph, (ta, tb) = mech.crank_for(math.radians(tgt))
        place(mech, ph, ta, tb, occs)
        hits = [h for h in interference(all_occ)]
        print("interference at %.1f deg: %s" % (tgt, "none" if not hits else
                                               "; ".join("%s x %s %.2f mm3" % h for h in hits)))
    ph, (ta, tb) = mech.crank_for(0.0)
    place(mech, mech.ph0, 0.0, 0.0, occs)
    print("restored closed position")


def assembly_check(_context=None):
    """Door placement path: door at assembly_angle, moved along assembly_dir (removal direction) 0-40 mm.
    Door A first (door B absent), then door B with door A swung open to door_open_max + door_overtravel."""
    mech = Mech()
    th = pv("assembly_angle", "rad")
    d = pv("assembly_dir", "rad")
    oA, oB, body, hw = occ("Door", 0), occ("Door", 1), occ("BucketBody"), occ("PivotHardware")
    body_p = proxies(body)
    base_b = adsk.core.Matrix3D.create()
    base_b.setToRotation(math.pi, adsk.core.Vector3D.create(0, 0, 1), adsk.core.Point3D.create(0, 0, 0))
    worst = {}
    for which in ("A", "B"):
        for k in range(0, 41, 2):
            if which == "A":
                m = rot_x(th, mech.ay, mech.az)
                t = adsk.core.Matrix3D.create()
                t.translation = adsk.core.Vector3D.create(0, k * math.cos(d) / 10, k * math.sin(d) / 10)
                m.transformBy(t)
                oA.transform2 = m
                oB.transform2 = base_b  # irrelevant: door B not yet placed; excluded below
                others = body_p
                moving = proxies(oA, hw=False)
            else:
                oA.transform2 = rot_x(pv("door_open_max + door_overtravel", "rad"), mech.ay, mech.az)
                m = base_b.copy()
                m.transformBy(rot_x(-th, -mech.ay, mech.az))
                t = adsk.core.Matrix3D.create()
                t.translation = adsk.core.Vector3D.create(0, -k * math.cos(d) / 10, k * math.sin(d) / 10)
                m.transformBy(t)
                oB.transform2 = m
                others = body_p + proxies(oA, hw=False)
                moving = proxies(oB, hw=False)
            dmin = min_dist(moving, others)
            if which not in worst or dmin[0] < worst[which][0]:
                worst[which] = (dmin[0], k, dmin[1], dmin[2])
            if k in (0, 2, 6, 10, 20, 40):
                print("door %s offset %2d mm: min distance %.2f (%s / %s)" % (which, k, dmin[0], dmin[1], dmin[2]))
    for w, v in worst.items():
        print("door %s placement path: minimum %.2f mm at offset %d mm (%s / %s)" % (w, v[0], v[1], v[2], v[3]))
    oA.transform2 = adsk.core.Matrix3D.create()
    oB.transform2 = base_b
    print("restored")
