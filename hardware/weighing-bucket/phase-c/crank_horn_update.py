# Weighing Bucket - Phase C, crank-horn interface (spec section 5, "Crank-horn interface", 20 Nov 2026).
# Fusion 360 API script. Run through Fusion MCP (featureType "script") in the existing Phase C design.
#
# Updates only the ServoCrank component of a design that build_phase_c.py built before the interface existed.
# A fresh build_phase_c.py run already contains the same geometry; then this script is not needed.
# It takes the crank geometry from build_phase_c.py (build_crank_horn_interface, the "C" label), so the
# two cannot drift apart. Joints and other components are not touched.

import adsk.core
import adsk.fusion

BUILD = "/path/to/microgreen-machine/hardware/weighing-bucket/phase-c/build_phase_c.py"


def feature(comp, name):
    """Extrude feature by name. Fusion appends " (1)" when a sketch already has the same name."""
    for f in comp.features.extrudeFeatures:
        if f.name == name or f.name == name + " (1)":
            return f
    return None


def run(_context: str):
    ns = {"__name__": "build_phase_c"}
    exec(compile(open(BUILD).read(), BUILD, "exec"), ns)
    des, root = ns["des"], ns["root"]
    ns["check_bridge"]()
    ck = [o for o in root.occurrences if o.component.name == "ServoCrank"][0].component
    if feature(ck, "Crank M2 insert pilots"):
        raise RuntimeError("the crank already has the horn interface")
    # new parameters only; existing parameters keep their expressions
    up = des.userParameters
    new = [r for r in ns["PARAMS"] if up.itemByName(r[0]) is None]
    ns["add_params"](new)
    print("parameters added:", ", ".join(r[0] for r in new))
    # old horn reference (plain disc) and old "C" label (too close to the new centre hole)
    for name in ("HW servo horn PROVISIONAL", "label C"):
        feature(ck, name).deleteMe()
        ck.sketches.itemByName(name).deleteMe()
    ck.constructionPlanes.itemByName("label plane C").deleteMe()
    ck.bRepBodies.itemByName("HW head crank B M3x16").name = "HW head crank B M3x12"
    body = ck.bRepBodies.itemByName("Crank")
    ns["build_crank_horn_interface"](ck, body)
    E = lambda x: ns["ev"](x) * 10
    ns["engrave"](ck, body, ck.yZConstructionPlane, "-x_crank_in", "C",
                  (-E("x_crank_in"), 0, E("servo_axis_z") - E("crank_centre_hole_dia") / 2 - 2.6), (0, 1, 0),
                  (1, 0, 0), 4, 8)
    bad = [des.timeline.item(i).name for i in range(des.timeline.count)
           if des.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
           and not des.timeline.item(i).isSuppressed]
    print("unhealthy (not suppressed):", bad)
    print("Crank solid:", body.isSolid, "lumps:", body.lumps.count, "volume %.1f mm3" % (body.volume * 1000))
