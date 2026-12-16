"""Four WB-C-DOOR parts on one Prusa XL plate (360 x 360) in a pinwheel layout.

A plain grid holds only 2 doors (2 x 184.4 > 360). The pinwheel puts the doors
around a small centre square, so the block is (a + b + gap) square.
Doors stay flat, outer face down; they only turn about Z.

Output: print/WB-C-DOOR-XL-x4.3mf. Optional: pass a PrusaSlicer .ini as argv[1]
to embed it as Metadata/Slic3r_PE.config, so the file opens with XL settings.
"""
import os
import re
import sys
import zipfile
import linkset_a as ls
from small_plate_a2_x3 import place

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "print", "WB-C-DOOR.3mf")
DST = os.path.join(HERE, "print", "WB-C-DOOR-XL-x4.3mf")
BED, GAP, MARGIN = (360.0, 360.0), 6.0, 5.0


def read_door():
    model = zipfile.ZipFile(SRC).read("3D/3dmodel.model").decode()
    pts = [tuple(map(float, v)) for v in re.findall(r'<vertex x="([-\d.]+)" y="([-\d.]+)" z="([-\d.]+)"/>', model)]
    tris = [tuple(map(int, t)) for t in re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"/>', model)]
    return pts, tris


def embed_config(ini, path=DST):
    """Turn path (default DST) into a PrusaSlicer project: mark it as a PrusaSlicer 3MF and add the
    full config, so the GUI opens it with the embedded printer and its bed."""
    with zipfile.ZipFile(path) as z:
        files = {n: z.read(n) for n in z.namelist()}
    model = files["3D/3dmodel.model"].decode()
    head = '<metadata name="slic3rpe:Version3mf">1</metadata><metadata name="Application">PrusaSlicer-2.9.1</metadata>'
    model = re.sub(r'(<model [^>]*?)>', r'\1 xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">' + head, model, count=1)
    files["3D/3dmodel.model"] = model.encode()
    lines = [l for l in open(ini).read().splitlines() if l and not l.startswith("#")]
    files["Metadata/Slic3r_PE.config"] = ("\n".join("; " + l for l in lines) + "\n").encode()
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for n, data in files.items():
            z.writestr(n, data)


def main():
    pts, tris = read_door()
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    a, b = max(xs) - min(xs), max(ys) - min(ys)  # extent along X and Y at rot 0
    s = a + b + GAP
    ox, oy = (BED[0] - s) / 2, (BED[1] - s) / 2
    spots = [  # centre x, centre y, rotation; pinwheel around the centre square
        (a / 2, b / 2, 0),
        (a + GAP + b / 2, a / 2, 90),
        (b + GAP + a / 2, a + GAP + b / 2, 180),
        (b / 2, b + GAP + a / 2, 270),
    ]
    objects, boxes = [], []
    for i, (cx, cy, rot) in enumerate(spots, 1):
        p = place(pts, ox + cx, oy + cy, rot)
        name = "WB-C-DOOR-%d" % i
        objects.append((name, p, tris))
        px, py = [q[0] for q in p], [q[1] for q in p]
        boxes.append((name, min(px), max(px), min(py), max(py)))
    for n, x0, x1, y0, y1 in boxes:
        assert x0 >= MARGIN and y0 >= MARGIN and x1 <= BED[0] - MARGIN and y1 <= BED[1] - MARGIN, ("off bed", n, x0, x1, y0, y1)
    for i, p in enumerate(boxes):
        for q in boxes[i + 1:]:
            sep = max(q[1] - p[2], p[1] - q[2], q[3] - p[4], p[3] - q[4])
            assert sep >= GAP - 1e-6, ("too close", p[0], q[0], round(sep, 2))
    ls.write_3mf_multi(DST, objects)
    if len(sys.argv) > 1:
        embed_config(sys.argv[1])
    print("written", DST, "door %.1f x %.1f, block %.1f, margin %.1f" % (a, b, s, ox))


if __name__ == "__main__":
    main()
