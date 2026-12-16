"""Link A test set: shorter copies of WB-C-LINK-A for the door-A closing test (25 November 2026).

Door A (green) stays about 15 mm open at the seam while door B closes. Kinematics (linkage_study.py):
+5.2 deg per mm of link A near closed, so the fixed error is about 1.5 mm of link length.
Each link has the WB-C-LINK-A geometry (stadium, end OD 11, width 8, thickness 4, holes bushing_od 5.0 +
pin_clearance 0.3) with a shorter hole-to-hole length, and an engraved seven-segment label "A-1.5" etc.

Run: python linkset_a.py   (needs manifold3d and numpy)
Output: print/linkset-A/WB-C-LINK-A-<delta>.stl/.3mf and WB-C-LINKSET-A-plate.stl/.3mf
(3MF: same writer and MK4 bed centre as export_print_meshes.py; the plate 3MF has one object per link)
"""
import os
import struct
import zipfile
import numpy as np
from manifold3d import CrossSection, Manifold

L_NOMINAL = 73.15
DELTAS = (-0.5, -1.0, -1.25, -1.5, -1.75, -2.0)
END_OD, WIDTH, THICK, HOLE = 11.0, 8.0, 4.0, 5.3
ENGRAVE_DEPTH, CHAR_H, CHAR_W, STROKE, CHAR_GAP = 0.4, 4.0, 2.4, 0.7, 0.8
SEG = 64
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "print", "linkset-A")

# seven-segment layout: a top, b top-right, c bottom-right, d bottom, e bottom-left, f top-left, g middle
GLYPHS = {"0": "abcdef", "1": "bc", "2": "abged", "5": "afgcd", "7": "abc", "A": "abcefg", "-": "g"}


def segment(name, x0):
    w, h, t = CHAR_W, CHAR_H, STROKE
    rects = {"a": (0, h - t, w, t), "d": (0, 0, w, t), "g": (0, (h - t) / 2, w, t),
             "f": (0, h / 2, t, h / 2), "e": (0, 0, t, h / 2), "b": (w - t, h / 2, t, h / 2), "c": (w - t, 0, t, h / 2)}
    x, y, rw, rh = rects[name]
    return CrossSection.square((rw, rh)).translate((x0 + x, y))


def label(text):
    parts, x = [], 0.0
    for ch in text:
        if ch == ".":
            parts.append(CrossSection.square((STROKE, STROKE)).translate((x, 0)))
            x += STROKE + CHAR_GAP
            continue
        parts += [segment(s, x) for s in GLYPHS[ch]]
        x += CHAR_W + CHAR_GAP
    cs = parts[0]
    for p in parts[1:]:
        cs = cs + p
    return cs.translate((-(x - CHAR_GAP) / 2, -CHAR_H / 2)), x - CHAR_GAP


def link(length, text):
    outline = (CrossSection.circle(END_OD / 2, SEG) + CrossSection.circle(END_OD / 2, SEG).translate((length, 0))
               + CrossSection.square((length, WIDTH)).translate((0, -WIDTH / 2)))
    holes = CrossSection.circle(HOLE / 2, SEG) + CrossSection.circle(HOLE / 2, SEG).translate((length, 0))
    body = Manifold.extrude(outline - holes, THICK)
    lab, w = label(text)
    assert w < length - END_OD - 2, "label too long"
    cut = Manifold.extrude(lab.translate((length / 2, 0)), ENGRAVE_DEPTH + 0.2).translate((0, 0, THICK - ENGRAVE_DEPTH))
    return body - cut


def write_stl(path, m):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    tri = np.asarray(mesh.tri_verts)
    with open(path, "wb") as f:
        f.write(b"WB-C linkset A".ljust(80, b" "))
        f.write(struct.pack("<I", len(tri)))
        for a, b, c in tri:
            p0, p1, p2 = v[a], v[b], v[c]
            n = np.cross(p1 - p0, p2 - p0)
            n = n / (np.linalg.norm(n) or 1)
            f.write(struct.pack("<12fH", *n, *p0, *p1, *p2, 0))


BED_CENTRE = (125.0, 105.0)  # MK4 bed 250 x 210, as in export_print_meshes.py


def mesh_data(m, offset=(0.0, 0.0)):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3].astype(float)
    v[:, 0] += offset[0]
    v[:, 1] += offset[1]
    return [tuple(p) for p in v], [tuple(int(i) for i in t) for t in np.asarray(mesh.tri_verts)]


def write_3mf_multi(path, objects):
    """Write one 3MF (mm) with one object per (name, pts, tris). Copy of export_print_meshes.write_3mf_multi."""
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


def main():
    os.makedirs(OUT, exist_ok=True)
    plate, plate3 = None, []
    pitch = END_OD + 4
    for i, d in enumerate(DELTAS):
        tag = ("%.2f" % d).rstrip("0").rstrip(".")
        m = link(L_NOMINAL + d, "A" + tag)
        assert m.status().name == "NoError" if hasattr(m.status(), "name") else True
        write_stl(os.path.join(OUT, "WB-C-LINK-A%s.stl" % tag), m)
        length = L_NOMINAL + d
        name = "WB-C-LINK-A%s" % tag
        write_3mf_multi(os.path.join(OUT, name + ".3mf"), [(name, *mesh_data(m, (BED_CENTRE[0] - length / 2, BED_CENTRE[1])))])
        y = BED_CENTRE[1] + (i - (len(DELTAS) - 1) / 2) * pitch
        plate3.append((name, *mesh_data(m, (BED_CENTRE[0] - length / 2, y))))
        print("A%s  hole-to-hole %.2f  outside %.2f  volume %.0f mm3" % (tag, L_NOMINAL + d, L_NOMINAL + d + END_OD, m.volume()))
        placed = m.translate((0, i * pitch, 0))
        plate = placed if plate is None else plate + placed
    write_stl(os.path.join(OUT, "WB-C-LINKSET-A-plate.stl"), plate.translate((-L_NOMINAL / 2, -len(DELTAS) * pitch / 2, 0)))
    write_3mf_multi(os.path.join(OUT, "WB-C-LINKSET-A-plate.3mf"), plate3)


if __name__ == "__main__":
    main()
