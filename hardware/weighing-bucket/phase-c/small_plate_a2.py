"""Small-parts plate with link A replaced by A-2 (25 November 2026).

The door-A test showed that link A-2 (hole to hole 71.15 instead of 73.15) closes both doors.
This script copies print/WB-C-small-parts-plate.3mf and swaps the WB-C-LINK-A object for the A-2 link from
linkset_a.py, placed along Y at the old link-A centre (125, 105). All other objects stay byte-identical.

Run: python small_plate_a2.py   (needs manifold3d and numpy, like linkset_a.py)
Output: print/WB-C-small-parts-plate-A2.3mf
"""
import os
import re
import zipfile
import linkset_a as ls

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "print", "WB-C-small-parts-plate.3mf")
DST = os.path.join(HERE, "print", "WB-C-small-parts-plate-A2.3mf")
DELTA, CENTRE = -2.0, (125.0, 105.0)


def a2_object(obj_id):
    length = ls.L_NOMINAL + DELTA
    m = ls.link(length, "A-2").rotate((0, 0, 90))  # link axis along +Y, first hole at the origin
    pts, tris = ls.mesh_data(m, (CENTRE[0], CENTRE[1] - length / 2))
    out = ['<object id="%s" name="WB-C-LINK-A-2" type="model"><mesh><vertices>' % obj_id]
    out += ['<vertex x="%.4f" y="%.4f" z="%.4f"/>' % p for p in pts]
    out.append("</vertices><triangles>")
    out += ['<triangle v1="%d" v2="%d" v3="%d"/>' % t for t in tris]
    out.append("</triangles></mesh></object>")
    return "\n".join(out)


def main():
    zin = zipfile.ZipFile(SRC)
    model = zin.read("3D/3dmodel.model").decode()
    pat = re.compile(r'<object id="(\d+)" name="WB-C-LINK-A" type="model">.*?</object>', re.S)
    found = pat.search(model)
    assert found, "WB-C-LINK-A not found on the source plate"
    model = model[:found.start()] + a2_object(found.group(1)) + model[found.end():]
    with zipfile.ZipFile(DST, "w", zipfile.ZIP_DEFLATED) as z:
        for item in zin.infolist():
            z.writestr(item.filename, model if item.filename == "3D/3dmodel.model" else zin.read(item.filename))
    print("written", DST)


if __name__ == "__main__":
    main()
