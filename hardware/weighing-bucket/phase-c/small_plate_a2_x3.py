"""Three small-part sets (link A-2) on one MK4 plate (25 November 2026).

Source: print/WB-C-small-parts-plate.3mf (bracket, crank, link B, 2 step bushings, 2 bushings) plus the A-2
link from linkset_a.py. Body (174 x 172) and door (184 x 128) only fit one per plate, so they stay separate.
Links lie along X. Minimum gap between part outlines: 5 mm; margin to the bed edge: 5 mm.

Run: python small_plate_a2_x3.py   (needs manifold3d and numpy)
Output: print/WB-C-small-parts-plate-A2-x3.3mf
"""
import math
import os
import re
import zipfile
import linkset_a as ls

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "print", "WB-C-small-parts-plate.3mf")
DST = os.path.join(HERE, "print", "WB-C-small-parts-plate-A2-x3.3mf")
BED, GAP, MARGIN = (250.0, 210.0), 5.0, 5.0

# part -> list of (centre x, centre y, rotation deg about Z)
LAYOUT = {
    "WB-C-BRACKET": [(30, 50, 0), (80, 50, 0), (130, 50, 0)],
    "WB-C-LINK-A-2": [(50, 112, 0), (50, 137, 0), (50, 162, 0)],
    "WB-C-LINK-B": [(142, 112, 90), (142, 137, 90), (142, 162, 90)],
    "WB-C-CRANK": [(178, 25, 0), (215, 25, 0), (178, 63, 0)],
    "WB-C-BUSHING-STEP": [(207, 52, 0), (220, 52, 0), (233, 52, 0), (207, 65, 0), (220, 65, 0), (233, 65, 0)],
    "WB-C-BUSHING": [(207, 80, 0), (220, 80, 0), (233, 80, 0), (207, 91, 0), (220, 91, 0), (233, 91, 0)],
}


def read_source():
    model = zipfile.ZipFile(SRC).read("3D/3dmodel.model").decode()
    parts = {}
    for name, body in re.findall(r'<object id="\d+" name="([^"]+)" type="model">(.*?)</object>', model, re.S):
        base = re.sub(r"-\d$", "", name)
        if base in parts or base == "WB-C-LINK-A":
            continue
        pts = [tuple(map(float, v)) for v in re.findall(r'<vertex x="([-\d.]+)" y="([-\d.]+)" z="([-\d.]+)"/>', body)]
        tris = [tuple(map(int, t)) for t in re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"/>', body)]
        parts[base] = (pts, tris)
    length = ls.L_NOMINAL - 2.0
    parts["WB-C-LINK-A-2"] = ls.mesh_data(ls.link(length, "A-2"))
    return parts


def place(pts, cx, cy, rot):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = [((x - mx) * c - (y - my) * s + cx, (x - mx) * s + (y - my) * c + cy, z) for x, y, z in pts]
    zmin = min(p[2] for p in out)
    return [(x, y, z - zmin) for x, y, z in out]


def main():
    parts = read_source()
    objects, boxes = [], []
    for name, spots in LAYOUT.items():
        for i, (cx, cy, rot) in enumerate(spots, 1):
            pts = place(parts[name][0], cx, cy, rot)
            objects.append(("%s-%d" % (name, i), pts, parts[name][1]))
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            boxes.append(("%s-%d" % (name, i), min(xs), max(xs), min(ys), max(ys)))
    for n, x0, x1, y0, y1 in boxes:
        assert x0 >= MARGIN and y0 >= MARGIN and x1 <= BED[0] - MARGIN and y1 <= BED[1] - MARGIN, ("off bed", n, x0, x1, y0, y1)
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            sep = max(b[1] - a[2], a[1] - b[2], b[3] - a[4], a[3] - b[4])
            assert sep >= GAP, ("too close", a[0], b[0], round(sep, 2))
    ls.write_3mf_multi(DST, objects)
    print("written", DST, "objects", len(objects))


if __name__ == "__main__":
    main()
