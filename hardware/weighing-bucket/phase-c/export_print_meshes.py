# Weighing Bucket - Phase C print meshes (specification Revision 7, section 11, Phase C step 5).
# Fusion 360 API script. Run through Fusion MCP after apply_phase_b_results.py.
#
# Gate: the script exports only when phase_b_status starts with COMPLETE (print release, spec section 11).
# TEST_DIR: set a directory to export anyway for an orientation test; the file names then carry "TEST-PENDING".
# Each part is meshed by Fusion, rotated into its print orientation (Z up, bottom on Z = 0) and written
# as binary STL and 3MF (mm). The design itself is not moved.

import math
import os
import struct
import zipfile
import adsk.core
import adsk.fusion

app = adsk.core.Application.get()
des = adsk.fusion.Design.cast(app.activeProduct)
root = des.rootComponent
UM = des.unitsManager

OUT_DIR = "/path/to/microgreen-machine/hardware/weighing-bucket/phase-c/print"
TEST_DIR = None
# EXPORT_ONLY: a set of file ids; only these single-part files are written. The small-parts plate is
# always written complete. None writes every part.
EXPORT_ONLY = None
# Parameters that must not be PROVISIONAL (comment prefix) before a part is exported (print release).
PART_GATES = {"WB-C-CRANK": ("m2_insert_pilot_dia",)}


def occ(name, i=0):
    return [o for o in root.occurrences if o.component.name == name][i]


def rot(axis, angle):
    c, n = math.cos(angle), math.sin(angle)
    return {"x": ((1, 0, 0), (0, c, -n), (0, n, c)),
            "y": ((c, 0, n), (0, 1, 0), (-n, 0, c)),
            "z": ((c, -n, 0), (n, c, 0), (0, 0, 1))}[axis]


def mesh(body, R):
    mc = body.meshManager.createMeshCalculator()
    mc.setQuality(adsk.fusion.TriangleMeshQualityOptions.VeryHighQualityTriangleMesh)
    m = mc.calculate()
    xyz = m.nodeCoordinatesAsDouble
    pts = []
    for i in range(0, len(xyz), 3):
        x, y, z = xyz[i] * 10, xyz[i + 1] * 10, xyz[i + 2] * 10  # cm -> mm
        pts.append(tuple(R[k][0] * x + R[k][1] * y + R[k][2] * z for k in range(3)))
    mn = [min(p[k] for p in pts) for k in range(3)]
    mx = [max(p[k] for p in pts) for k in range(3)]
    off = (-(mn[0] + mx[0]) / 2, -(mn[1] + mx[1]) / 2, -mn[2])  # centred on X/Y, bottom on Z = 0
    pts = [(p[0] + off[0], p[1] + off[1], p[2] + off[2]) for p in pts]
    tris = list(m.nodeIndices)
    tris = [tuple(tris[i:i + 3]) for i in range(0, len(tris), 3)]
    pts, tris = weld(pts, tris)
    return pts, tris, [mx[k] - mn[k] for k in range(3)]


def weld(pts, tris, digits=4):
    """Merge coincident vertices. Fusion gives each B-rep face its own vertices, so without this
    every face edge is an open edge and the mesh is not watertight."""
    index, out, remap = {}, [], []
    for p in pts:
        k = tuple(round(c, digits) for c in p)
        if k not in index:
            index[k] = len(out)
            out.append(p)
        remap.append(index[k])
    tris = [(remap[a], remap[b], remap[c]) for a, b, c in tris]
    return out, [t for t in tris if len(set(t)) == 3]


def open_edges(tris):
    """Number of edges not shared by exactly two triangles (0 for a closed mesh)."""
    count = {}
    for a, b, c in tris:
        for e in ((a, b), (b, c), (c, a)):
            e = (min(e), max(e))
            count[e] = count.get(e, 0) + 1
    return sum(1 for n in count.values() if n != 2)


def write_stl(path, name, pts, tris):
    with open(path, "wb") as f:
        f.write(name.encode()[:80].ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        for a, b, c in tris:
            p, q, r = pts[a], pts[b], pts[c]
            u = [q[k] - p[k] for k in range(3)]
            v = [r[k] - p[k] for k in range(3)]
            n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            ln = math.sqrt(sum(x * x for x in n)) or 1
            f.write(struct.pack("<12fH", n[0] / ln, n[1] / ln, n[2] / ln, *p, *q, *r, 0))


def write_3mf(path, name, pts, tris):
    write_3mf_multi(path, [(name, pts, tris)])


def write_3mf_multi(path, objects):
    """Write one 3MF (mm) with one object per (name, pts, tris)."""
    model = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
             "<resources>"]
    for i, (name, pts, tris) in enumerate(objects, 1):
        model.append('<object id="%d" name="%s" type="model"><mesh><vertices>' % (i, name))
        model += ['<vertex x="%.4f" y="%.4f" z="%.4f"/>' % p for p in pts]
        model.append("</vertices><triangles>")
        model += ['<triangle v1="%d" v2="%d" v3="%d"/>' % t for t in tris]
        model.append("</triangles></mesh></object>")
    model.append("</resources><build>")
    model += ['<item objectid="%d"/>' % i for i in range(1, len(objects) + 1)]
    model.append("</build></model>")
    ct = ('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", "\n".join(model))


BED_CENTRE = (125.0, 105.0)  # MK4 bed 250 x 210; a single-part file opens in the middle of the bed

# Small parts on one MK4 plate (bed 250 x 210): part centre on the bed in mm.
# Body and door are too large to share a plate; they stay one file each.
# A list of centres gives that many copies on the plate.
SMALL_PLATE = {"WB-C-BRACKET": [(70, 105)], "WB-C-CRANK": [(70, 175)], "WB-C-LINK-A": [(125, 105)], "WB-C-LINK-B": [(155, 105)],
               "WB-C-BUSHING-STEP": [(190, 92), (190, 118)], "WB-C-BUSHING": [(212, 92), (212, 118)]}
SMALL_PLATE_GAP = 5.0  # minimum distance between part outlines


def parts():
    s = UM.evaluateExpression("door_slope", "rad")
    # (file id, occurrence, body name(s), rotation): the rotation puts the print bed face on -Z.
    # Several body names are united into one printed part. BED_WIDEST: the pin axis vertical,
    # with the widest end (the collar) on the bed.
    return [
        ("WB-C-DOOR", occ("Door", 0), "Door", rot("x", -s)),            # outer face down; print two
        ("WB-C-BODY", occ("BucketBody"), "BucketBody", rot("x", math.pi)),  # band top on the bed
        ("WB-C-BRACKET", occ("RearBracket"), "RearBracket", rot("x", math.pi / 2)),  # -Y side on the bed (load path in the layers; label on top)
        ("WB-C-CRANK", occ("ServoCrank"), "Crank", rot("y", -math.pi / 2)),  # horn face down
        ("WB-C-LINK-A", occ("Link_A"), "Link_A", rot("y", math.pi / 2)),  # bucket-side face down
        ("WB-C-LINK-B", occ("Link_B"), "Link_B", rot("y", math.pi / 2)),
        # Pin bushings: the links turn on them; the M3 screw clamps them. Crank pin A and arm pin B
        # have a collar + bushing (printed as one stepped part); crank pin B and arm pin A a plain bushing.
        ("WB-C-BUSHING-STEP", occ("ServoCrank"), ("HW collar crank A", "HW bushing crank A"), BED_WIDEST),
        ("WB-C-BUSHING", occ("Link_A"), ("HW bushing arm A",), BED_WIDEST),
    ]


BED_WIDEST = "bed-widest"

# The printed pin parts exist twice in the model; each pair must be identical (volume in mm3).
PIN_PAIRS = [(("ServoCrank", "HW collar crank A"), ("Link_B", "HW collar arm B")),
             (("ServoCrank", "HW bushing crank A"), ("Link_B", "HW bushing arm B")),
             (("Link_A", "HW bushing arm A"), ("ServoCrank", "HW bushing crank B"))]


def check_pin_pairs():
    for a, b in PIN_PAIRS:
        va = occ(a[0]).component.bRepBodies.itemByName(a[1]).volume * 1000
        vb = occ(b[0]).component.bRepBodies.itemByName(b[1]).volume * 1000
        if abs(va - vb) > 0.05:
            raise RuntimeError("%s (%.2f mm3) and %s (%.2f mm3) differ; one print file cannot serve both" % (a[1], va, b[1], vb))


def part_body(o, bname):
    """The B-rep body to print: one named body, or a temporary union of several."""
    if isinstance(bname, str):
        return o.component.bRepBodies.itemByName(bname)
    tb = adsk.fusion.TemporaryBRepManager.get()
    body = tb.copy(o.component.bRepBodies.itemByName(bname[0]))
    for n in bname[1:]:
        tb.booleanOperation(body, tb.copy(o.component.bRepBodies.itemByName(n)), adsk.fusion.BooleanTypes.UnionBooleanType)
    if body.lumps.count != 1:
        raise RuntimeError("%s: union is not one solid" % (bname,))
    return body


def footprint(pts):
    """Largest distance from the axis of the points on the bed (Z = 0)."""
    cx = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2
    cy = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
    return max(math.hypot(p[0] - cx, p[1] - cy) for p in pts if p[2] < 1e-3)


def mesh_oriented(body, R):
    if R != BED_WIDEST:
        return mesh(body, R)
    # pin axes run along X in the model
    options = [mesh(body, rot("y", a)) for a in (math.pi / 2, -math.pi / 2)]
    return max(options, key=lambda m: footprint(m[0]))


def run(_context: str):
    status = des.userParameters.itemByName("phase_b_status").textValue
    out = OUT_DIR
    tag = ""
    if not status.startswith("COMPLETE"):
        if not TEST_DIR:
            print("NOT EXPORTED: phase_b_status = %s. Print release needs COMPLETE (spec section 11)." % status)
            return
        out, tag = TEST_DIR, "-TEST-PENDING"
    blocked = ["%s (%s)" % (fid, n) for fid, names in PART_GATES.items() for n in names
               if des.userParameters.itemByName(n).comment.startswith("PROVISIONAL")]
    if blocked and not TEST_DIR:
        print("NOT EXPORTED: PROVISIONAL fit parameter for %s. Select it with its coupon first." % ", ".join(blocked))
        return
    os.makedirs(out, exist_ok=True)
    check_pin_pairs()
    plate = []
    for fid, o, bname, R in parts():
        body = part_body(o, bname)
        pts, tris, size = mesh_oriented(body, R)
        bad = open_edges(tris)
        if bad:
            raise RuntimeError("%s: mesh has %d open edges; not exported" % (fid, bad))
        on_bed = [(p[0] + BED_CENTRE[0], p[1] + BED_CENTRE[1], p[2]) for p in pts]
        if EXPORT_ONLY is None or fid in EXPORT_ONLY:
            write_stl(os.path.join(out, fid + tag + ".stl"), fid, on_bed, tris)
            write_3mf(os.path.join(out, fid + tag + ".3mf"), fid, on_bed, tris)
        print("%-14s %6.1f x %6.1f x %6.1f mm (X x Y x Z), %d triangles, closed" % (fid, size[0], size[1], size[2], len(tris)))
        for n, (cx, cy) in enumerate(SMALL_PLATE.get(fid, []), 1):
            name = fid if len(SMALL_PLATE[fid]) == 1 else "%s-%d" % (fid, n)
            plate.append((name, [(p[0] + cx, p[1] + cy, p[2]) for p in pts], tris))
    boxes = [(f, min(p[0] for p in v), max(p[0] for p in v), min(p[1] for p in v), max(p[1] for p in v)) for f, v, _ in plate]
    for f, x0, x1, y0, y1 in boxes:
        if x0 < 0 or y0 < 0 or x1 > 250 or y1 > 210:
            raise RuntimeError("%s is off the MK4 bed on the small-parts plate" % f)
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            if a[1] < b[2] + SMALL_PLATE_GAP and b[1] < a[2] + SMALL_PLATE_GAP and a[3] < b[4] + SMALL_PLATE_GAP and b[3] < a[4] + SMALL_PLATE_GAP:
                raise RuntimeError("%s and %s are too close on the small-parts plate" % (a[0], b[0]))
    write_3mf_multi(os.path.join(out, "WB-C-small-parts-plate" + tag + ".3mf"), plate)
    print("WB-C-small-parts-plate: %s" % ", ".join(f for f, _, _ in plate))
    print("exported to", out, "| phase_b_status =", status)
