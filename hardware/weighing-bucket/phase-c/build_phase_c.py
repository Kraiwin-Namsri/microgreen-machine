# Weighing Bucket - Phase C, complete bucket assembly (specification Revision 7).
# Fusion 360 API script. Run through Fusion MCP (featureType "script") or as a Fusion script.
#
# Precondition: phase-a/apply_phase_b_results.py has already run in the active design.
# This script never writes the fit parameters (bearing_seat_*, insert_pilot_dia, m3_clearance_dia,
# phase_b_status). It only refers to them.
#
# The script deletes every component and timeline item it made before, then rebuilds the assembly.
# Coordinates (spec section 3): X along the cavity and the hinge axes, Y across, Z up.
# Origin at the centre of the closed V seam on the product surface. -X is the rear (actuator) end.
#
# Every sketch vertex is fixed with two dimensions to the sketch origin. Each dimension is an
# expression of named parameters, so parameter changes move the geometry without broken references.
# Sketches lie on the YZ plane (sketch x = -Z, sketch y = +Y); extrusions start at an offset in X.

import math
import adsk.core
import adsk.fusion

app = adsk.core.Application.get()
des = adsk.fusion.Design.cast(app.activeProduct)
root = des.rootComponent
UM = des.unitsManager
VI = adsk.core.ValueInput
P3 = adsk.core.Point3D
DO = adsk.fusion.DimensionOrientations
FO = adsk.fusion.FeatureOperations

FIT_PARAMS = ("bearing_seat_variant", "bearing_seat_profile", "bearing_seat_dia", "bearing_seat_base_dia",
              "bearing_seat_v_dia", "insert_pilot_dia", "m3_clearance_dia", "phase_b_status")

# ---------------------------------------------------------------- parameters
# (name, expression, unit, comment). Status labels follow the specification.
PARAMS = [
    # envelope (spec section 4)
    ("cavity_length", "150 mm", "mm", "Provisional; internal X between cheek faces"),
    ("cavity_width", "160 mm", "mm", "Provisional; internal Y at the band"),
    ("door_slope", "45 deg", "deg", "Provisional; door face angle above horizontal"),
    ("v_height", "(cavity_width / 2) * tan(door_slope)", "mm", "Derived; 80 at 45 deg"),
    ("door_slant", "(cavity_width / 2) / cos(door_slope)", "mm", "Derived; 113.1 at 45 deg"),
    ("band_height", "20 mm", "mm", "Provisional"),
    ("body_height", "v_height + band_height", "mm", "Derived; band top"),
    ("wall_thickness", "2.4 mm", "mm", "Suggested"),
    ("door_thickness", "2.4 mm", "mm", "Suggested"),
    ("cheek_thickness", "2.4 mm", "mm", "Suggested"),
    ("cheek_overlap", "15 mm", "mm", "Suggested; cheek height above Z = v_height"),
    ("cheek_clearance", "0.5 mm", "mm", "Suggested; gap cheek - band end wall"),
    ("band_inner_length", "cavity_length - 2 * (wall_thickness + cheek_clearance)", "mm", "Derived; 144.2"),
    ("band_x_out", "band_inner_length / 2 + wall_thickness", "mm", "Derived; X of the band end wall outer face"),
    ("door_centre_gap", "0.5 mm", "mm", "Suggested; TOTAL closed gap at the V seam and the cheek butt seam"),
    ("front_seam_max", "1.0 mm", "mm", "Agreed; max total V-seam gap at the front with 20 g"),
    # hinge (spec sections 4 and 6)
    ("bearing_od", "8 mm", "mm", "Agreed hardware 3 x 8 x 4"),
    ("bearing_id", "3 mm", "mm", "Agreed hardware"),
    ("bearing_width", "4 mm", "mm", "Agreed hardware"),
    ("bearing_shoulder", "1 mm", "mm", "Agreed test value; axial retention of the outer race (inboard side)"),
    ("knuckle_length", "bearing_width + bearing_shoulder", "mm", "Agreed test value 5.0"),
    ("seat_depth", "knuckle_length - bearing_shoulder", "mm", "Derived; bearing seat depth"),
    ("seat_chamfer", "0.4 mm", "mm", "Agreed test value; entry chamfer 0.4 x 45 deg"),
    ("seat_flat_width", "4 mm", "mm", "As R1-H; flat bridge of the teardrop seat"),
    ("cr_rib_count", "6", "", "As R1-H; crush ribs"),
    ("cr_rib_width", "0.8 mm", "mm", "As R1-H"),
    ("cr_rib_embed", "0.5 mm", "mm", "As R1-H; modelling only"),
    ("knuckle_axis_height", "6 mm", "mm", "Agreed test value; axis above the bed in the door print"),
    ("hinge_axis_offset", "knuckle_axis_height - door_thickness", "mm", "Derived 3.6; axis to product-face plane"),
    ("hinge_tube_od", "2 * knuckle_axis_height", "mm", "Suggested 12; tube touches the bed"),
    ("hinge_tube_bore", "6 mm", "mm", "Suggested; hollow core and shoulder hole"),
    ("hinge_gap", "0.5 mm", "mm", "Suggested; radial gap tube - band lip / end-wall cut-out"),
    ("hinge_axis_y", "cavity_width / 2 - hinge_axis_offset * sin(door_slope)", "mm", "Derived 77.45; door A axis Y"),
    ("hinge_axis_z", "v_height + hinge_axis_offset * cos(door_slope)", "mm", "Derived 82.55; axis Z"),
    ("moving_clearance", "0.4 mm", "mm", "Suggested local separation"),
    ("door_open_max", "45 deg", "deg", "Agreed nominal full opening"),
    ("door_overtravel", "5 deg", "deg", "Suggested; extra travel the geometry must clear (spec: up to about 50 deg)"),
    ("slot_angle_A", "18.4 deg", "deg", "Derived starting value, package A; set in software"),
    ("slot_angle_B", "30.4 deg", "deg", "Derived starting value, tray; set in software"),
    # cheek and band lip
    ("cheek_top_z", "v_height + cheek_overlap", "mm", "Derived; cheek top edge"),
    ("cheek_radius", "cheek_top_z - hinge_axis_z", "mm", "Derived; the cheek stays inside this radius about the axis"),
    ("cheek_q_angle", "door_slope - 90 deg + acos(knuckle_axis_height / cheek_radius)", "deg",
     "Derived; where the cheek outline meets the plate outer face"),
    ("cheek_seam_radius", "hinge_axis_y - door_centre_gap / 2", "mm",
     "Derived; cheek seam edge above the axis is an arc of this radius (no cheek collision on opening)"),
    ("lip_thickness", "wall_thickness", "mm", "Suggested"),
    ("lip_r_in", "hinge_tube_od / 2 + hinge_gap", "mm", "Derived; lip and end-wall cut-out radius"),
    ("lip_r_out", "lip_r_in + lip_thickness", "mm", "Derived"),
    ("lip_clear_angle", "10 deg", "deg", "Spec section 6: angular clearance lip end - plate at door_open_max"),
    ("lip_angle_low", "door_slope - 90 deg + door_open_max + lip_clear_angle", "deg", "Derived; lower lip end"),
    ("lip_angle_top", "acos((cavity_width / 2 + wall_thickness - hinge_axis_y) / lip_r_out)", "deg",
     "Derived; lip outer arc meets the band outer face"),
    # tube-end stack: cheek | tab (body) | knuckle (door) with the bearing (feasibility flag, spec section 6)
    ("insert_od", "5 mm", "mm", "M3 heat-set insert OD"),
    ("insert_length", "6 mm", "mm", "M3 heat-set insert length"),
    ("insert_pilot_depth", "7 mm", "mm", "Suggested; blind depth for a 6 mm insert"),
    ("insert_floor", "2 mm", "mm", "As R1-I; material below a blind pilot"),
    ("insert_boss_od", "10 mm", "mm", "As R1-I; boss OD around a pilot"),
    ("insert_chamfer", "0.5 mm", "mm", "As R1-I; pilot entry chamfer"),
    ("tab_gap", "moving_clearance", "mm", "Suggested; axial gap cheek - tab and tab - knuckle"),
    ("tab_thickness", "insert_pilot_depth + insert_floor", "mm", "Suggested 9; fixed body tab with blind insert"),
    ("tab_width", "8 mm", "mm", "Suggested; tab stem width"),
    ("tab_boss_od", "insert_boss_od", "mm", "Suggested; tab boss around the insert"),
    ("bridge_r_in", "tab_boss_od / 2 + moving_clearance", "mm", "Derived; door bridge around the tab boss"),
    ("bridge_r_out", "8 mm", "mm", "Suggested; door bridge outer radius (trimmed by the print bed)"),
    ("bridge_margin", "2 deg", "deg", "Suggested; extra angular margin bridge - tab stem"),
    ("bridge_keep_half", "asin((tab_width / 2 + moving_clearance) / bridge_r_in)", "deg",
     "Derived; half angle of the tab stem plus moving_clearance at bridge_r_in"),
    ("assembly_angle", "10 deg", "deg", "Suggested; door angle while it is placed onto the tabs"),
    ("assembly_dir", "255 deg", "deg",
     "Suggested; door A placement path (direction of removal, from +Y toward +Z); tab, lip and end-wall notch allow it"),
    ("spacer_counterbore", "0.5 mm", "mm", "Suggested; tab-face counterbore that centres the inner spacer"),
    ("x_cheek_in", "cavity_length / 2", "mm", "Derived; X of the cheek inner face"),
    ("x_cheek_out", "x_cheek_in + cheek_thickness", "mm", "Derived"),
    ("x_tab_in", "x_cheek_out + tab_gap", "mm", "Derived"),
    ("x_tab_out", "x_tab_in + tab_thickness", "mm", "Derived; tab face with the insert"),
    ("x_knuckle_in", "x_tab_out + tab_gap", "mm", "Derived"),
    ("x_knuckle_out", "x_knuckle_in + knuckle_length", "mm", "Derived; knuckle outer face, seat opening"),
    ("roof_z0", "cheek_top_z + cheek_clearance", "mm", "Derived; underside of the roof over the cheek"),
    # body - bracket bridge over the rear cheek: the cheek top has a notch at the seam, so the bridge can sit
    # below the band top (band top on the print bed) and still be tall enough
    ("cheek_notch_overlap", "8 mm", "mm", "Suggested; cheek height above Z = v_height in the notch under the bridge"),
    ("cheek_notch_z", "v_height + cheek_notch_overlap", "mm", "Derived; cheek notch floor"),
    ("bridge_z0", "cheek_notch_z + cheek_clearance", "mm", "Derived; underside of the body - bracket bridge"),
    ("cheek_notch_clearance", "1 mm", "mm", "Suggested; radial gap notch edge - bridge corner"),
    ("cheek_notch_radius",
     "sqrt((hinge_axis_y - bracket_width / 2) ^ 2 + (bridge_z0 - hinge_axis_z) ^ 2) - cheek_notch_clearance", "mm",
     "Derived; notch side edge is an arc of this radius about the axis (the cheek moves away on opening)"),
    # door arm (linkage input); values from the linkage study (phase-c/linkage_study.py)
    ("arm_length", "16 mm", "mm", "Linkage study; axis to arm pin"),
    ("arm_angle", "228.6 deg", "deg", "Linkage study; arm direction at 0 deg, door A frame, from +Y toward +Z"),
    ("label_depth", "0.4 mm", "mm", "Engraved part ID depth (spec: 0.4)"),
    ("arm_width", "10 mm", "mm", "Suggested"),
    ("arm_boss_od", "insert_boss_od", "mm", "Suggested; boss around the arm pin insert"),
    # linkage (phase-c/linkage_study.py; servo axis parallel to X at Y = 0)
    ("servo_axis_z", "65.5 mm", "mm", "Linkage study; servo output axis Z (Y = 0)"),
    ("crank_rA", "8 mm", "mm", "Linkage study; crank pin A radius (drives door A, +Y)"),
    ("crank_rB", "8.5 mm", "mm", "Linkage study; crank pin B radius (drives door B, -Y)"),
    ("crank_phase_B", "-178.3 deg", "deg", "Linkage study; angle pin B - pin A"),
    ("crank_closed_angle", "-133.1 deg", "deg", "Linkage study; pin A angle with both doors closed"),
    ("crank_open_angle", "-45.4 deg", "deg", "Linkage study; pin A angle at door_open_max (door A 45.0, door B 45.1)"),
    ("pinA_y", "crank_rA * cos(crank_closed_angle)", "mm", "Derived; crank pin A at closed"),
    ("pinA_z", "servo_axis_z + crank_rA * sin(crank_closed_angle)", "mm", "Derived"),
    ("pinB_y", "crank_rB * cos(crank_closed_angle + crank_phase_B)", "mm", "Derived; crank pin B at closed"),
    ("pinB_z", "servo_axis_z + crank_rB * sin(crank_closed_angle + crank_phase_B)", "mm", "Derived"),
    ("tipA_y", "hinge_axis_y + arm_length * cos(arm_angle)", "mm", "Derived; door A arm pin at closed"),
    ("tipA_z", "hinge_axis_z + arm_length * sin(arm_angle)", "mm", "Derived"),
    ("link_A_length", "sqrt((tipA_y - pinA_y) ^ 2 + (tipA_z - pinA_z) ^ 2)", "mm", "Derived; 73.15"),
    ("link_B_length", "sqrt((-tipA_y - pinB_y) ^ 2 + (tipA_z - pinB_z) ^ 2)", "mm", "Derived; 72.50 (door B arm pin at -tipA_y)"),
    ("link_thickness", "4 mm", "mm", "Suggested"),
    ("link_width", "8 mm", "mm", "Suggested"),
    ("link_end_od", "11 mm", "mm", "Suggested"),
    ("link_gap", "moving_clearance", "mm", "Suggested; axial gap between linkage planes"),
    ("bushing_od", "5 mm", "mm", "Suggested; printed pin bushing, clamped by the M3 screw"),
    ("bushing_collar_od", "7 mm", "mm", "Suggested; collar that spaces a link into its plane"),
    ("pin_clearance", "0.3 mm", "mm", "Suggested; diametral clearance link hole - bushing; tune in print"),
    ("x_linkA_in", "x_knuckle_out + link_gap", "mm", "Derived; link A plane (next to the arms)"),
    ("x_linkB_in", "x_linkA_in + link_thickness + link_gap", "mm", "Derived; link B plane"),
    ("x_crank_in", "x_linkB_in + link_thickness + link_gap", "mm", "Derived; crank front face"),
    ("crank_thickness", "insert_pilot_depth + insert_floor", "mm", "Suggested; pin inserts from the front face"),
    ("x_crank_out", "x_crank_in + crank_thickness", "mm", "Derived; crank face on the servo horn"),
    ("crank_od", "2 * (crank_rB + arm_boss_od / 2 + 1 mm)", "mm", "Suggested"),
    # crank - horn interface (spec section 5, "Crank-horn interface", decided 20 Nov 2026)
    ("crank_horn_hole_radius", "7.5 mm", "mm", "User measured; radius of the horn holes used"),
    ("crank_horn_hole_phase", "45 deg", "deg",
     "Spec; first M2 pilot angle from pin A; the others at 90 deg steps (4 holes, equal spacing assumed)"),
    ("m2_insert_od", "3.27 mm", "mm", "User measured; M2 heat-set insert"),
    ("m2_insert_length", "4.02 mm", "mm", "User measured; M2 heat-set insert"),
    ("m2_insert_pilot_dia", "3.1 mm", "mm",
     "Guess, not fit-tested; user chose to test it on the crank print (20 Nov 2026) instead of a coupon"),
    ("m2_insert_pilot_depth", "m2_insert_length + 0.5 mm", "mm", "Spec; insert length + 0.5"),
    ("m2_insert_chamfer", "0.3 mm", "mm", "Suggested; pilot entry chamfer"),
    ("crank_centre_hole_dia", "4 mm", "mm", "Spec; through-hole for the central horn screw (head 2.9) and the screwdriver"),
    ("m2_screw_length", "7.82 mm", "mm", "User measured; M2 overall length including the head"),
    ("m2_head_dia", "3.7 mm", "mm", "User measured"),
    ("m2_head_height", "1.95 mm", "mm", "User measured"),
    ("m2_clearance_dia", "2.2 mm", "mm", "Spec; horn holes drilled out from 1.5 to M2 clearance"),
    ("horn_screw_head_dia", "2.9 mm", "mm", "User measured; central horn screw head"),
    ("m2_engagement", "m2_screw_length - m2_head_height - servo_horn_thickness", "mm",
     "Derived; screw length in the insert (3.37 with the PROVISIONAL horn thickness)"),
    ("servo_shaft_offset", "servo_shaft_to_far_hole - servo_hole_pitch_length / 2", "mm",
     "Derived 10.15; shaft above the body centre along the body length"),
    # servo position from the measurement on print 1 (20 Nov 2026, spec Q32): with the horn against the crank,
    # the ear underside stood 9.1 in front of the servo plate of the printed bracket
    ("servo_print1_ear_x", "135.7 mm", "mm", "servo_ear_x of the printed bracket (export 20 Nov 2026, 12:03)"),
    ("servo_print1_gap", "9.1 mm", "mm",
     "User measured 20 Nov 2026 (photo, inside jaws): horn against the crank, ear underside to servo plate, print 1"),
    ("servo_ear_x", "servo_print1_ear_x - servo_print1_gap", "mm",
     "Derived 126.6; |X| of the ear underside = servo mount plate front face"),
    ("servo_top_x", "x_crank_out + servo_horn_thickness + servo_spline_height", "mm",
     "Derived; |X| of the servo top face (shaft side). Reference geometry only; the bracket follows servo_ear_x"),
    # packages and references
    ("package_A_length", "175 mm", "mm", "Agreed; clear internal mouth"),
    ("package_A_width", "60 mm", "mm", "Agreed"),
    ("package_A_height", "45 mm", "mm", "Agreed; tapered, bottom unknown"),
    ("package_B_length", "165 mm", "mm", "Agreed; tray"),
    ("package_B_width", "105 mm", "mm", "Agreed"),
    ("package_B_height", "30 mm", "mm", "Agreed"),
    ("package_gap", "70 mm", "mm", "Provisional; closed seam (Z = 0) to the package mouth"),
    ("slide_angle_max", "60 deg", "deg", "Agreed acceptance criterion"),
    ("cg_y_tolerance", "10 mm", "mm", "Suggested"),
    ("spout_dia", "60 mm", "mm", "PROVISIONAL placeholder; spout diameter unresolved"),
    ("spout_clearance", "10 mm", "mm", "PROVISIONAL placeholder; spout outlet above the band top"),
    # load cell and rear bracket
    ("bracket_width", "28 mm", "mm", "Suggested; rear bracket and body interface block width (Y)"),
    ("bracket_rise", "12 mm", "mm", "Suggested; bracket beam top above the band top (bracket only; the body stays below the band top)"),
    ("bracket_plate", "5 mm", "mm", "Suggested; servo plate and side members thickness"),
    ("bracket_body_plate", "6 mm", "mm",
     "Agreed 20 Nov 2026 (Q27); bracket front plate on the body interface block (room for the head counterbores)"),
    ("bracket_screw_y", "8 mm", "mm", "Suggested; M3 screws body - bracket at Y = +-8"),
    ("loadcell_x_free", "x_tab_out + bracket_body_plate + 1 mm", "mm", "Derived; |X| of the measured (M4) end of the cell"),
    ("loadcell_pad", "1 mm", "mm", "Suggested; raised pad under the bracket at the measured end"),
    ("loadcell_pad_length", "loadcell_end_offset + loadcell_measured_pitch + 3 mm", "mm",
     "Suggested; the pad stays clear of the sensing section"),
    ("loadcell_potting_total", "14.9 mm", "mm",
     "User measured 20 Nov 2026; cell height over the putty potting at the sensing section (top and bottom)"),
    ("loadcell_potting_length", "17 mm", "mm", "User measured 20 Nov 2026; potting length along the cell"),
    ("loadcell_potting_height", "(loadcell_potting_total - loadcell_height) / 2", "mm",
     "Derived; potting height per face, assumes equal top and bottom"),
    ("loadcell_potting_clearance", "1 mm", "mm", "Suggested; gap between the bracket and the potting"),
    ("m4_clearance_dia", "4.5 mm", "mm", "Suggested; M4 screw availability unconfirmed"),
    ("servo_window_clearance", "0.3 mm", "mm", "Suggested"),
    ("cell_side_gap", "2 mm", "mm", "Suggested; bracket side members beside the cell"),
    # pivot stack hardware
    ("m3_head_dia", "5 mm", "mm", "User measured"),
    ("m3_head_height", "3 mm", "mm", "User measured"),
    ("bracket_screw_cbore_dia", "m3_head_dia + 0.4 mm", "mm", "Suggested 5.4; counterbore for the body - bracket M3 heads"),
    ("bracket_screw_cbore_depth", "m3_head_height + 0.2 mm", "mm",
     "Suggested 3.2; the head sits 0.2 below the rear face of the front plate"),
    ("bracket_screw_length", "8 mm", "mm", "Agreed 20 Nov 2026 (Q30); M3 x 8 body - bracket, engagement 5.2"),
    ("m3_washer_od", "8.75 mm", "mm", "User measured; not in the bearing stack"),
    ("m3_washer_thickness", "0.91 mm", "mm", "User measured"),
    ("spacer_od", "4.6 mm", "mm", "PROVISIONAL; must stay below bearing_seal_id (not yet measured)"),
    ("spacer_inner_length", "bearing_shoulder + tab_gap + spacer_counterbore", "mm",
     "Derived 1.9; inner race to the counterbore floor in the tab face"),
    ("spacer_outer_length", "1 mm", "mm", "Suggested; keeps the screw head off the seals"),
    ("pivot_screw_length", "12 mm", "mm", "M3 x 12 socket head; engagement = 12 - 1 - 4 - 1.9 = 5.1"),
    # load cell (spec section 5)
    ("loadcell_length", "80 mm", "mm", "User supplied"),
    ("loadcell_width", "12.75 mm", "mm", "User supplied"),
    ("loadcell_height", "12.75 mm", "mm", "User supplied"),
    ("loadcell_fixed_pitch", "15 mm", "mm", "User supplied (M5 end)"),
    ("loadcell_measured_pitch", "15 mm", "mm", "User supplied (M4 end)"),
    ("loadcell_end_offset", "5 mm", "mm", "Typical; verify on the actual cell"),
    ("loadcell_z", "v_height + band_height / 2 + 2 mm", "mm",
     "Agreed 20 Nov 2026 (Q28); was + 1 mm. 1.98 between the bottom potting and the servo ears"),
    # servo (spec section 5, reseller drawing)
    ("servo_body_length", "40 mm", "mm", "Reseller drawing"),
    ("servo_body_width", "20 mm", "mm", "Reseller drawing"),
    ("servo_body_height", "40.45 mm", "mm", "Reseller drawing"),
    ("servo_ear_span", "54.44 mm", "mm", "Reseller drawing"),
    ("servo_hole_pitch_length", "48.6 mm", "mm", "Reseller drawing"),
    ("servo_hole_pitch_width", "9.8 mm", "mm", "Reseller drawing"),
    ("servo_shaft_to_far_hole", "34.45 mm", "mm", "Reseller drawing"),
    ("servo_ear_thickness", "2.5 mm", "mm", "PROVISIONAL; to measure"),
    ("servo_ear_from_bottom", "servo_body_height - (servo_ear_x - servo_top_x)", "mm",
     "Derived; reference only. Measured A = 14.5 (top to ear) does not fit the 9.1 measurement; to check"),
    ("servo_spline_height", "2 mm", "mm",
     "PROVISIONAL; horn underside to servo top face (the M2 heads, 1.95, sit here). Reference geometry only"),
    ("servo_horn_thickness", "2.5 mm", "mm", "PROVISIONAL; supplied horn, to measure"),
    ("servo_horn_dia", "22 mm", "mm", "PROVISIONAL; supplied horn envelope, to measure"),
]


def set_params():
    """Create or update PARAMS. PARAMS is grouped by topic, not by dependency, so a derived
    parameter can come before its inputs; it is retried in the next pass (empty design rebuild)."""
    up = des.userParameters
    for n, _e, _u, _c in PARAMS:
        if n in FIT_PARAMS:
            raise RuntimeError("build script must not write fit parameter " + n)
    todo = list(PARAMS)
    while todo:
        deferred = []
        for n, e, u, c in todo:
            p = up.itemByName(n)
            try:
                if p:
                    if p.expression != e:
                        p.expression = e
                    p.comment = c
                else:
                    up.add(n, VI.createByString(e), u, c)
            except RuntimeError:
                deferred.append((n, e, u, c))
        if len(deferred) == len(todo):
            raise RuntimeError("parameters with unresolved expressions: "
                               + ", ".join("%s = %s" % (n, e) for n, e, _u, _c in deferred))
        todo = deferred


def add_params(rows):
    up = des.userParameters
    for n, e, u, c in rows:
        p = up.itemByName(n)
        if p:
            if p.expression != e:
                p.expression = e
            p.comment = c
        else:
            up.add(n, VI.createByString(e), u, c)


def check_bridge():
    up = des.userParameters
    missing = [n for n in FIT_PARAMS if up.itemByName(n) is None]
    if missing:
        raise RuntimeError("run phase-a/apply_phase_b_results.py first; missing: " + ", ".join(missing))


def ev(expr):
    """Evaluate a length expression; returns cm."""
    return UM.evaluateExpression(expr, "cm")


def coll(*items):
    c = adsk.core.ObjectCollection.create()
    for i in items:
        c.add(i)
    return c


# ---------------------------------------------------------------- YZ sketch with expression-fixed vertices
class YZ:
    """Sketch on the YZ plane of a component. Every vertex is fixed by two expression dimensions."""

    def __init__(self, comp, name):
        self.comp = comp
        self.sk = comp.sketches.add(comp.yZConstructionPlane)
        self.sk.name = name
        self.sk.isComputeDeferred = True
        self.O = self.sk.originPoint
        self.dims = self.sk.sketchDimensions
        self.gc = self.sk.geometricConstraints
        self.n = 0

    def pt(self, y, z):
        """y, z: expressions in mm (model coordinates)."""
        try:
            return self._pt(y, z)
        except Exception as ex:
            raise RuntimeError("%s: vertex (%s, %s): %s" % (self.sk.name, y, z, ex))

    def _pt(self, y, z):
        yv, zv = ev(y), ev(z)
        self.n += 1
        # Create the point slightly off its target: a point on the exact Y or Z of an earlier point
        # makes Fusion report an over-constrained sketch. The two dimensions then move it exactly.
        j = 0.003 + 0.0007 * (self.n % 11)
        p = self.sk.sketchPoints.add(self.sk.modelToSketchSpace(P3.create(0, yv + j, zv + j)))
        off = 0.3 + 0.05 * (self.n % 7)
        # sketch x = -Z (horizontal), sketch y = +Y (vertical)
        if abs(zv) < 1e-9:
            self.gc.addVerticalPoints(self.O, p)  # Z = 0: same sketch x as the origin
        else:
            d = self.dims.addDistanceDimension(self.O, p, DO.HorizontalDimensionOrientation,
                                               self.sk.modelToSketchSpace(P3.create(0, yv + off, zv / 2)))
            d.parameter.expression = "abs(%s)" % z
        if abs(yv) < 1e-9:
            self.gc.addHorizontalPoints(self.O, p)  # Y = 0: same sketch y as the origin
            return p
        d = self.dims.addDistanceDimension(self.O, p, DO.VerticalDimensionOrientation,
                                           self.sk.modelToSketchSpace(P3.create(0, yv / 2, zv + off)))
        d.parameter.expression = "abs(%s)" % y
        return p

    def polar(self, cy, cz, r, a):
        """Point at radius r and angle a (from +Y toward +Z) about (cy, cz). Door B side: pass sy=-1 via cy/r."""
        return self.pt("%s + (%s) * cos(%s)" % (cy, r, a), "%s + (%s) * sin(%s)" % (cz, r, a))

    def poly(self, pts):
        L = self.sk.sketchCurves.sketchLines
        for i in range(len(pts)):
            L.addByTwoPoints(pts[i], pts[(i + 1) % len(pts)])

    def circle(self, c, dia_expr):
        cc = self.sk.sketchCurves.sketchCircles.addByCenterRadius(c, ev(dia_expr) / 2)
        g = cc.geometry.center
        d = self.dims.addDiameterDimension(cc, P3.create(g.x + ev(dia_expr), g.y + ev(dia_expr), 0))
        d.parameter.expression = dia_expr
        return cc

    def done(self):
        self.sk.isComputeDeferred = False
        return self.sk

    def profiles(self):
        return coll(*[p for p in self.sk.profiles])

    def profile_loops(self, nloops):
        return coll(*[p for p in self.sk.profiles if p.profileLoops.count == nloops])


def extrude(comp, profiles, start, dist, op, bodies=None, name=None, taper=None, symmetric=False, negative=False):
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(profiles, op)
    if symmetric:
        inp.setSymmetricExtent(VI.createByString(dist), True)
    else:
        if start:
            inp.startExtent = adsk.fusion.OffsetStartDefinition.create(VI.createByString(start))
        dirn = adsk.fusion.ExtentDirections.NegativeExtentDirection if negative else \
            adsk.fusion.ExtentDirections.PositiveExtentDirection
        if taper:
            inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByString(dist)), dirn,
                                 VI.createByString(taper))
        else:
            inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByString(dist)), dirn)
    if bodies:
        inp.participantBodies = list(bodies)
    f = ext.add(inp)
    if name:
        f.name = name
    return f


def ends(front_start, rear_start):
    """[(tag, start)] for the front (+X) and the rear (-X) copy of an end feature."""
    return [("front", front_start), ("rear", rear_start)]


# ---------------------------------------------------------------- door
AXY, AXZ = "hinge_axis_y", "hinge_axis_z"
KAH = "knuckle_axis_height"


def door_section_points(s, sy=""):
    """sy = '' for door A (+Y) geometry in the door component."""
    g = "door_centre_gap / 2"
    pts = {}
    pts["tip_prod"] = s.pt(g, "%s * tan(door_slope)" % g)
    pts["tip_out"] = s.pt(g, "%s * tan(door_slope) - door_thickness / cos(door_slope)" % g)
    return pts


def build_door(comp):
    # plate
    s = YZ(comp, "door plate section")
    g = "door_centre_gap / 2"
    tip_out = s.pt(g, "%s * tan(door_slope) - door_thickness / cos(door_slope)" % g)
    tip_prod = s.pt(g, "%s * tan(door_slope)" % g)
    corner = s.pt("cavity_width / 2", "v_height")
    t_out = s.pt("%s + %s * sin(door_slope)" % (AXY, KAH), "%s - %s * cos(door_slope)" % (AXZ, KAH))
    s.poly([tip_out, tip_prod, corner, t_out])
    s.done()
    f = extrude(comp, s.profiles(), None, "cavity_length", FO.NewBodyFeatureOperation, name="door plate",
                symmetric=True)
    body = f.bodies.item(0)
    body.name = "Door"

    # hinge tube along the full cavity length
    s = YZ(comp, "door hinge tube")
    c = s.pt(AXY, AXZ)
    s.circle(c, "hinge_tube_od")
    s.circle(c, "hinge_tube_bore")
    s.done()
    extrude(comp, s.profile_loops(2), None, "cavity_length", FO.JoinFeatureOperation, [body], "door hinge tube",
            symmetric=True)

    # cheek (closes the tube end); outline stays inside cheek_radius about the axis
    s = YZ(comp, "door cheek")
    # Seam edge: straight (Y = gap/2) up to the axis height, then an arc of radius cheek_seam_radius about
    # the axis. Above the axis the cheek moves toward Y = 0 when the door opens; inside this radius it
    # never crosses the gap/2 plane, so the two cheeks cannot collide. The wider seam there lies outside
    # the band end wall, so it does not open the cavity.
    # Notch at the top of the seam: floor at cheek_notch_z, side edge an arc of cheek_notch_radius about the
    # axis. The body - bracket bridge passes through it at the rear; both cheeks get it, so the two doors
    # stay one part. The cheek only moves away from the bridge on opening (rotation about the axis).
    p0 = s.pt(g, "%s * tan(door_slope) - door_thickness / cos(door_slope)" % g)
    pa = s.pt(g, AXZ)
    hn = "(cheek_notch_z - %s)" % AXZ
    top_a = "(180 deg - asin(%s / cheek_seam_radius))" % hn
    pb = s.polar(AXY, AXZ, "cheek_seam_radius", "(180 deg + 2 * %s) / 3" % top_a)
    pc = s.polar(AXY, AXZ, "cheek_seam_radius", "(360 deg + %s) / 3" % top_a)
    p1 = s.pt("%s - sqrt(cheek_seam_radius ^ 2 - %s ^ 2)" % (AXY, hn), "cheek_notch_z")
    nf = s.pt("%s - sqrt(cheek_notch_radius ^ 2 - %s ^ 2)" % (AXY, hn), "cheek_notch_z")
    na = "(180 deg - asin(%s / cheek_notch_radius))" % hn
    nb = "(180 deg - asin(cheek_radius / cheek_notch_radius))"
    nm = s.polar(AXY, AXZ, "cheek_notch_radius", "(%s + %s) / 2" % (na, nb))
    nt = s.pt("%s - sqrt(cheek_notch_radius ^ 2 - cheek_radius ^ 2)" % AXY, "cheek_top_z")
    p2 = s.pt(AXY, "cheek_top_z")
    m2 = s.polar(AXY, AXZ, "cheek_radius", "cheek_q_angle + (90 deg - cheek_q_angle) * 2 / 3")
    m1 = s.polar(AXY, AXZ, "cheek_radius", "cheek_q_angle + (90 deg - cheek_q_angle) / 3")
    q = s.polar(AXY, AXZ, "cheek_radius", "cheek_q_angle")
    s.poly([p0, pa, pc, pb, p1, nf, nm, nt, p2, m2, m1, q])
    s.done()
    for tag, st in ends("x_cheek_in", "-x_cheek_out"):
        extrude(comp, s.profiles(), st, "cheek_thickness", FO.JoinFeatureOperation, [body], "door cheek " + tag)

    # bridge around the tab: annulus through the tab slab, minus the tab keep-out wedge
    s = YZ(comp, "door bridge")
    c = s.pt(AXY, AXZ)
    s.circle(c, "2 * bridge_r_out")
    s.circle(c, "2 * bridge_r_in")
    s.done()
    for tag, st in ends("x_cheek_out", "-x_knuckle_in"):
        extrude(comp, s.profile_loops(2), st, "x_knuckle_in - x_cheek_out", FO.JoinFeatureOperation, [body],
                "door bridge " + tag)
    s = YZ(comp, "door bridge keep-out")
    a1 = "90 deg - bridge_keep_half - door_open_max - door_overtravel - bridge_margin"
    a2 = "90 deg + bridge_keep_half + bridge_margin"
    c = s.pt(AXY, AXZ)
    w = [s.polar(AXY, AXZ, "20 mm", a1),
         s.polar(AXY, AXZ, "26 mm", "(%s) + ((%s) - (%s)) / 3" % (a1, a2, a1)),
         s.polar(AXY, AXZ, "26 mm", "(%s) + ((%s) - (%s)) * 2 / 3" % (a1, a2, a1)),
         s.polar(AXY, AXZ, "20 mm", a2)]
    s.poly([c] + w)
    s.done()
    for tag, st in ends("x_cheek_out", "-x_knuckle_in"):
        extrude(comp, s.profiles(), st, "x_knuckle_in - x_cheek_out", FO.CutFeatureOperation, [body],
                "door bridge keep-out " + tag)
    return body


def seat_sketch(comp, name):
    """Flat-top teardrop seat as in R1-H; the teardrop points to the print top (door frame: 90 deg + door_slope)."""
    s = YZ(comp, name)
    up = "(90 deg + door_slope)"
    r = "bearing_seat_base_dia / 2"
    c = s.pt(AXY, AXZ)
    s.circle(c, "bearing_seat_base_dia")
    t1 = s.polar(AXY, AXZ, r, "%s - 45 deg" % up)
    t2 = s.polar(AXY, AXZ, r, "%s + 45 deg" % up)
    hf = "(%s * sqrt(2) - seat_flat_width / 2)" % r
    f1 = s.pt("%s + %s * cos(%s) + seat_flat_width / 2 * cos(%s - 90 deg)" % (AXY, hf, up, up),
              "%s + %s * sin(%s) + seat_flat_width / 2 * sin(%s - 90 deg)" % (AXZ, hf, up, up))
    f2 = s.pt("%s + %s * cos(%s) + seat_flat_width / 2 * cos(%s + 90 deg)" % (AXY, hf, up, up),
              "%s + %s * sin(%s) + seat_flat_width / 2 * sin(%s + 90 deg)" % (AXZ, hf, up, up))
    s.poly([t1, f1, f2, t2])
    s.done()
    return s


def build_knuckle(comp, body):
    # knuckle slab: hub, arm and arm-tip boss (one sketch, all profiles joined)
    s = YZ(comp, "door knuckle and arm")
    c = s.pt(AXY, AXZ)
    s.circle(c, "hinge_tube_od")
    tip_y = "%s + arm_length * cos(arm_angle)" % AXY
    tip_z = "%s + arm_length * sin(arm_angle)" % AXZ
    pts = []
    for (base_y, base_z), sgn in (((AXY, AXZ), "-"), ((tip_y, tip_z), "-"), ((tip_y, tip_z), "+"), ((AXY, AXZ), "+")):
        pts.append(s.pt("%s + arm_width / 2 * cos(arm_angle %s 90 deg)" % (base_y, sgn),
                        "%s + arm_width / 2 * sin(arm_angle %s 90 deg)" % (base_z, sgn)))
    s.poly(pts)
    tip = s.pt(tip_y, tip_z)
    s.circle(tip, "arm_boss_od")
    s.done()
    for tag, st in ends("x_knuckle_in", "-x_knuckle_out"):
        extrude(comp, s.profiles(), st, "knuckle_length", FO.JoinFeatureOperation, [body], "door knuckle " + tag)
    # arm-tip boss through the tab slab (insert depth)
    s = YZ(comp, "door arm boss")
    s.circle(s.pt(tip_y, tip_z), "arm_boss_od")
    s.done()
    for tag, st in ends("x_cheek_out", "-x_knuckle_in"):
        extrude(comp, s.profiles(), st, "x_knuckle_in - x_cheek_out", FO.JoinFeatureOperation, [body],
                "door arm boss " + tag)
    # arm pin insert pilot
    s = YZ(comp, "door arm insert pilot")
    s.circle(s.pt(tip_y, tip_z), "insert_pilot_dia")
    s.done()
    for tag, st in ends("x_knuckle_out - insert_pilot_depth", "-x_knuckle_out"):
        extrude(comp, s.profiles(), st, "insert_pilot_depth", FO.CutFeatureOperation, [body],
                "door arm insert pilot " + tag)
    for tag, st, neg in (("front", "x_knuckle_out - insert_chamfer", False),
                         ("rear", "-x_knuckle_out + insert_chamfer", True)):
        extrude(comp, s.profiles(), st, "insert_chamfer", FO.CutFeatureOperation, [body],
                "door arm insert chamfer " + tag, taper="45 deg", negative=neg)
    # shoulder hole (tube bore) through the knuckle
    s = YZ(comp, "door shoulder hole")
    s.circle(s.pt(AXY, AXZ), "hinge_tube_bore")
    s.done()
    for tag, st in ends("x_knuckle_in", "-x_knuckle_out"):
        extrude(comp, s.profiles(), st, "knuckle_length", FO.CutFeatureOperation, [body], "door shoulder hole " + tag)
    # bearing seat: bore bearing_seat_base_dia, depth seat_depth from the outer knuckle face
    s = seat_sketch(comp, "door bearing seat")
    for tag, st in ends("x_knuckle_out - seat_depth", "-x_knuckle_out"):
        extrude(comp, s.profiles(), st, "seat_depth", FO.CutFeatureOperation, [body], "door bearing seat " + tag)
    for tag, st, neg in (("front", "x_knuckle_out - seat_chamfer", False),
                         ("rear", "-x_knuckle_out + seat_chamfer", True)):
        extrude(comp, s.profiles(), st, "seat_chamfer", FO.CutFeatureOperation, [body],
                "door seat entry chamfer " + tag, taper="45 deg", negative=neg)
    # crush ribs [crush-rib]: suppressed by apply_phase_b_results.py for a flat-top seat
    s = YZ(comp, "door seat rib [crush-rib]")
    ra = "(90 deg + door_slope + 30 deg)"
    rt, ro = "bearing_seat_dia / 2", "bearing_seat_base_dia / 2 + cr_rib_embed"
    pts = []
    for rr, sgn in ((rt, "-"), (ro, "-"), (ro, "+"), (rt, "+")):
        pts.append(s.pt("%s + (%s) * cos(%s) + cr_rib_width / 2 * cos(%s %s 90 deg)" % (AXY, rr, ra, ra, sgn),
                        "%s + (%s) * sin(%s) + cr_rib_width / 2 * sin(%s %s 90 deg)" % (AXZ, rr, ra, ra, sgn)))
    s.poly(pts)
    s.done()
    hub_face = None
    for f in body.faces:
        g = f.geometry
        if isinstance(g, adsk.core.Cylinder) and abs(g.radius - ev("hinge_tube_od") / 2) < 1e-5 \
                and abs(g.origin.y - ev(AXY)) < 1e-5 and abs(g.origin.z - ev(AXZ)) < 1e-5:
            hub_face = f
            break
    ai = comp.constructionAxes.createInput()
    ai.setByCircularFace(hub_face)
    axis = comp.constructionAxes.add(ai)
    axis.name = "door hinge axis"
    for tag, st in ends("x_knuckle_out - seat_depth", "-x_knuckle_out + seat_chamfer"):
        rib = extrude(comp, s.profiles(), st, "seat_depth - seat_chamfer", FO.JoinFeatureOperation, [body],
                      "door seat rib %s [crush-rib]" % tag)
        cp = comp.features.circularPatternFeatures
        ci = cp.createInput(coll(rib), axis)
        ci.quantity = VI.createByString("cr_rib_count")
        ci.totalAngle = VI.createByString("360 deg")
        ci.isSymmetric = False
        cp.add(ci).name = "door seat rib pattern %s [crush-rib]" % tag


def door_bed_trim(comp, body):
    """Cut everything on the outer side of the plate outer-face plane (print bed), outside the cavity."""
    s = YZ(comp, "door print bed trim")
    g = "door_centre_gap / 2"
    zt = "%s * tan(door_slope) - door_thickness / cos(door_slope)" % g
    a = s.pt(g, zt)
    b = s.pt("%s + 140 mm * cos(door_slope)" % g, "%s + 140 mm * sin(door_slope)" % zt)
    b2 = s.pt("%s + 140 mm * cos(door_slope) + 40 mm * sin(door_slope)" % g,
              "%s + 140 mm * sin(door_slope) - 40 mm * cos(door_slope)" % zt)
    a2 = s.pt("%s + 40 mm * sin(door_slope)" % g, "%s - 40 mm * cos(door_slope)" % zt)
    s.poly([a, b, b2, a2])
    s.done()
    for tag, st in ends("x_cheek_out", "-x_knuckle_out - 30 mm"):
        extrude(comp, s.profiles(), st, "x_knuckle_out + 30 mm - x_cheek_out", FO.CutFeatureOperation, [body],
                "door print bed trim " + tag)


# ---------------------------------------------------------------- body
def side_wall_sketch(comp, sy):
    s = YZ(comp, "band side wall %s" % ("+Y" if not sy else "-Y"))

    def P(y, z):
        return s.pt("%s(%s)" % (sy, y), z)

    def PP(r, a):
        return s.pt("%s(%s + (%s) * cos(%s))" % (sy, AXY, r, a), "%s + (%s) * sin(%s)" % (AXZ, r, a))

    v1 = P("cavity_width / 2", "body_height")
    v2 = P("cavity_width / 2 + wall_thickness", "body_height")
    v3 = PP("lip_r_out", "lip_angle_top")
    vm = PP("lip_r_out", "(lip_angle_top + lip_angle_low) / 2")
    v4 = PP("lip_r_out", "lip_angle_low")
    v5 = PP("hinge_tube_od / 2", "lip_angle_low")
    v7 = P("cavity_width / 2", "%s + hinge_axis_offset" % AXZ)
    s.poly([v1, v2, v3, vm, v4, v5, v7])
    s.done()
    return s


def build_body(comp):
    s = side_wall_sketch(comp, "")
    f = extrude(comp, s.profiles(), None, "2 * band_x_out", FO.NewBodyFeatureOperation,
                name="band side wall +Y", symmetric=True)
    body = f.bodies.item(0)
    body.name = "BucketBody"
    # end walls
    s = YZ(comp, "band end wall")
    w = "cavity_width / 2 + wall_thickness"
    s.poly([s.pt(w, "v_height"), s.pt(w, "body_height"), s.pt("-(%s)" % w, "body_height"),
            s.pt("-(%s)" % w, "v_height")])
    s.done()
    for tag, st in ends("band_inner_length / 2", "-band_x_out"):
        extrude(comp, s.profiles(), st, "wall_thickness", FO.JoinFeatureOperation, [body], "band end wall " + tag)
    s = side_wall_sketch(comp, "-")
    extrude(comp, s.profiles(), None, "2 * band_x_out", FO.JoinFeatureOperation, [body], "band side wall -Y",
            symmetric=True)
    # roofs and tabs at the four tube ends
    for sy in ("", "-"):
        side = "+Y" if not sy else "-Y"
        s = YZ(comp, "roof %s" % side)
        y0, y1 = "%s(%s - tab_width / 2)" % (sy, AXY), "%s(cavity_width / 2 + wall_thickness)" % sy
        s.poly([s.pt(y0, "roof_z0"), s.pt(y0, "body_height"), s.pt(y1, "body_height"), s.pt(y1, "roof_z0")])
        s.done()
        for tag, st in ends("band_inner_length / 2", "-x_tab_out"):
            extrude(comp, s.profiles(), st, "x_tab_out - band_inner_length / 2", FO.JoinFeatureOperation, [body],
                    "roof %s %s" % (side, tag))
        s = YZ(comp, "tab %s" % side)
        c = s.pt("%s%s" % (sy, AXY), AXZ)
        s.circle(c, "tab_boss_od")
        ya, yb = "%s(%s - tab_width / 2)" % (sy, AXY), "%s(%s + tab_width / 2)" % (sy, AXY)
        s.poly([s.pt(ya, AXZ), s.pt(ya, "body_height"), s.pt(yb, "body_height"), s.pt(yb, AXZ)])
        s.done()
        for tag, st in ends("x_tab_in", "-x_tab_out"):
            extrude(comp, s.profiles(), st, "tab_thickness", FO.JoinFeatureOperation, [body],
                    "tab %s %s" % (side, tag))
    # rear interface block for the RearBracket (two M3 inserts along X). It bridges the rear cheek through the
    # cheek notch and stays below the band top, so the band top lies on the print bed.
    s = YZ(comp, "rear interface block")
    yb = "bracket_width / 2"
    s.poly([s.pt(yb, "bridge_z0"), s.pt(yb, "body_height"), s.pt("-(%s)" % yb, "body_height"),
            s.pt("-(%s)" % yb, "bridge_z0")])
    s.done()
    extrude(comp, s.profiles(), "-x_tab_out", "x_tab_out - band_inner_length / 2", FO.JoinFeatureOperation, [body],
            "rear interface block")
    s = YZ(comp, "rear interface inserts")
    for sy in ("", "-"):
        s.circle(s.pt("%sbracket_screw_y" % sy, "(bridge_z0 + body_height) / 2"), "insert_pilot_dia")
    s.done()
    extrude(comp, s.profiles(), "-x_tab_out", "insert_pilot_depth", FO.CutFeatureOperation, [body],
            "rear interface insert pilots")
    extrude(comp, s.profiles(), "-x_tab_out + insert_chamfer", "insert_chamfer", FO.CutFeatureOperation, [body],
            "rear interface insert chamfers", taper="45 deg", negative=True)
    # tab insert pilots (stationary pivot screws)
    s = YZ(comp, "tab insert pilots")
    for sy in ("", "-"):
        s.circle(s.pt("%s%s" % (sy, AXY), AXZ), "insert_pilot_dia")
    s.done()
    for tag, st in ends("x_tab_out - insert_pilot_depth", "-x_tab_out"):
        extrude(comp, s.profiles(), st, "insert_pilot_depth", FO.CutFeatureOperation, [body], "tab insert pilots " + tag)
    for tag, st, neg in (("front", "x_tab_out - insert_chamfer", False), ("rear", "-x_tab_out + insert_chamfer", True)):
        extrude(comp, s.profiles(), st, "insert_chamfer", FO.CutFeatureOperation, [body], "tab insert chamfers " + tag,
                taper="45 deg", negative=neg)
    # tab-face counterbore: centres the inner spacer, which goes in through the seat before the bearing
    s = YZ(comp, "tab spacer counterbores")
    for sy in ("", "-"):
        s.circle(s.pt("%s%s" % (sy, AXY), AXZ), "spacer_od + 0.2 mm")
    s.done()
    for tag, st in ends("x_tab_out - spacer_counterbore", "-x_tab_out"):
        extrude(comp, s.profiles(), st, "spacer_counterbore", FO.CutFeatureOperation, [body],
                "tab spacer counterbores " + tag)
    # end-wall assembly notch: a corridor of width 2 * lip_r_in from the axis along assembly_dir.
    # Without it the lip (above-outside) and the end wall (above-inside) hold the tube over more than
    # 180 deg, and a door with cheeks and knuckles at both ends cannot be placed.
    for sy, side in (("", "+Y"), ("-", "-Y")):
        s = YZ(comp, "end wall assembly notch %s" % side)
        d = "(%s)" % ("assembly_dir" if not sy else "180 deg - assembly_dir")
        cy = "%s%s" % (sy, AXY)
        pts = []
        for along, across in (("0 mm", "lip_r_in"), ("30 mm", "lip_r_in"), ("30 mm", "-lip_r_in"), ("0 mm", "-lip_r_in")):
            pts.append(s.pt("%s + %s * cos(%s) - (%s) * sin(%s)" % (cy, along, d, across, d),
                            "%s + %s * sin(%s) + (%s) * cos(%s)" % (AXZ, along, d, across, d)))
        s.poly(pts)
        s.done()
        for tag, st in ends("band_inner_length / 2", "-band_x_out"):
            extrude(comp, s.profiles(), st, "wall_thickness", FO.CutFeatureOperation, [body],
                    "end wall assembly notch %s %s" % (side, tag))
    # tube clearance: lip inner surface and end-wall cut-outs (constant hinge_gap)
    for sy in ("", "-"):
        s = YZ(comp, "hinge clearance %s" % ("+Y" if not sy else "-Y"))
        s.circle(s.pt("%s%s" % (sy, AXY), AXZ), "2 * lip_r_in")
        s.done()
        extrude(comp, s.profiles(), None, "2 * band_x_out", FO.CutFeatureOperation, [body],
                "hinge clearance %s" % ("+Y" if not sy else "-Y"), symmetric=True)
    return body


# ---------------------------------------------------------------- simple solids
def cyl(comp, name, y, z, dia, x0, length, op=FO.NewBodyFeatureOperation, bodies=None, inner=None):
    """Cylinder (or tube with inner diameter) along X from x0 over length (expressions)."""
    s = YZ(comp, name)
    c = s.pt(y, z)
    s.circle(c, dia)
    if inner:
        s.circle(c, inner)
    s.done()
    prof = s.profile_loops(2) if inner else s.profiles()
    f = extrude(comp, prof, x0, length, op, bodies, name)
    if op == FO.NewBodyFeatureOperation:
        f.bodies.item(0).name = name
        return f.bodies.item(0)
    return f


def box(comp, name, y0, y1, z0, z1, x0, length, op=FO.NewBodyFeatureOperation, bodies=None):
    s = YZ(comp, name)
    s.poly([s.pt(y0, z0), s.pt(y0, z1), s.pt(y1, z1), s.pt(y1, z0)])
    s.done()
    f = extrude(comp, s.profiles(), x0, length, op, bodies, name)
    if op == FO.NewBodyFeatureOperation:
        f.bodies.item(0).name = name
        return f.bodies.item(0)
    return f


def stadium(comp, name, a, b, end_od, width, x0, length, op=FO.NewBodyFeatureOperation, bodies=None):
    """Link outline between points a and b (pairs of expressions)."""
    s = YZ(comp, name)
    (ay, az), (by, bz) = a, b
    L = "sqrt((%s - %s) ^ 2 + (%s - %s) ^ 2)" % (by, ay, bz, az)
    uy, uz = "(%s - %s) / %s" % (by, ay, L), "(%s - %s) / %s" % (bz, az, L)
    h = "%s / 2" % width
    pts = [s.pt("%s - %s * %s" % (ay, h, uz), "%s + %s * %s" % (az, h, uy)),
           s.pt("%s - %s * %s" % (by, h, uz), "%s + %s * %s" % (bz, h, uy)),
           s.pt("%s + %s * %s" % (by, h, uz), "%s - %s * %s" % (bz, h, uy)),
           s.pt("%s + %s * %s" % (ay, h, uz), "%s - %s * %s" % (az, h, uy))]
    s.poly(pts)
    s.circle(s.pt(ay, az), end_od)
    s.circle(s.pt(by, bz), end_od)
    s.done()
    f = extrude(comp, s.profiles(), x0, length, op, bodies, name)
    if op == FO.NewBodyFeatureOperation:
        f.bodies.item(0).name = name
        return f.bodies.item(0)
    return f


def new_comp(name, matrix=None):
    occ = root.occurrences.addNewComponent(matrix or adsk.core.Matrix3D.create())
    occ.component.name = name
    return occ


# ---------------------------------------------------------------- pivot hardware (stationary, axisymmetric)
def build_pivot_hardware(comp):
    """Stack per tube end, from outboard: head, outer spacer, bearing, inner spacer, insert face (spec section 5)."""
    for sy, dname in (("", "A"), ("-", "B")):
        y = "%s%s" % (sy, AXY)
        for end, sg in (("front", ""), ("rear", "-")):
            tag = "%s %s" % (dname, end)

            def X(lo, ln):
                # slab [lo, lo + ln] at the front; mirrored at the rear
                return lo if not sg else "-(%s) - (%s)" % (lo, ln)
            cyl(comp, "HW bearing %s" % tag, y, AXZ, "bearing_od", X("x_knuckle_out - bearing_width", "bearing_width"),
                "bearing_width", inner="bearing_id")
            cyl(comp, "HW spacer inner %s" % tag, y, AXZ, "spacer_od",
                X("x_tab_out - spacer_counterbore", "spacer_inner_length"),
                "spacer_inner_length", inner="m3_clearance_dia")
            cyl(comp, "HW spacer outer %s" % tag, y, AXZ, "spacer_od", X("x_knuckle_out", "spacer_outer_length"),
                "spacer_outer_length", inner="m3_clearance_dia")
            cyl(comp, "HW screw head %s" % tag, y, AXZ, "m3_head_dia",
                X("x_knuckle_out + spacer_outer_length", "m3_head_height"), "m3_head_height")
            cyl(comp, "HW screw M3x12 shank %s" % tag, y, AXZ, "bearing_id",
                X("x_knuckle_out + spacer_outer_length - pivot_screw_length", "pivot_screw_length"),
                "pivot_screw_length")
            cyl(comp, "HW insert %s" % tag, y, AXZ, "insert_od",
                X("x_tab_out - spacer_counterbore - insert_length", "insert_length"),
                "insert_length", inner="bearing_id")


# ---------------------------------------------------------------- linkage
TIPB = ("-tipA_y", "tipA_z")


def pin_stack(comp, tag, y, z, x_face, plane_in, collar_len):
    """Bushing on a pin: optional collar from x_face, then the bushing through one link plane, washer, head."""
    if collar_len:
        cyl(comp, "HW collar %s" % tag, y, z, "bushing_collar_od", x_face, collar_len, inner="m3_clearance_dia")
    cyl(comp, "HW bushing %s" % tag, y, z, "bushing_od", plane_in, "link_thickness + link_gap / 2",
        inner="m3_clearance_dia")


def build_links(comp_a, comp_b):
    a = stadium(comp_a, "Link_A", ("pinA_y", "pinA_z"), ("tipA_y", "tipA_z"), "link_end_od", "link_width",
                "-x_linkA_in - link_thickness", "link_thickness")
    b = stadium(comp_b, "Link_B", ("pinB_y", "pinB_z"), TIPB, "link_end_od", "link_width",
                "-x_linkB_in - link_thickness", "link_thickness")
    for comp, body, pts, x0 in ((comp_a, a, (("pinA_y", "pinA_z"), ("tipA_y", "tipA_z")), "-x_linkA_in - link_thickness"),
                                (comp_b, b, (("pinB_y", "pinB_z"), TIPB), "-x_linkB_in - link_thickness")):
        s = YZ(comp, body.name + " pin holes")
        for (yy, zz) in pts:
            s.circle(s.pt(yy, zz), "bushing_od + pin_clearance")
        s.done()
        extrude(comp, s.profiles(), x0, "link_thickness", FO.CutFeatureOperation, [body], body.name + " pin holes")
    # pin hardware (axisymmetric about each pin, so it can ride in the link component)
    # arm pin A: bushing through link A plane, washer, head toward -X
    cyl(comp_a, "HW bushing arm A", "tipA_y", "tipA_z", "bushing_od", "-x_linkA_in - link_thickness - link_gap / 2",
        "link_thickness + link_gap * 1.5", inner="m3_clearance_dia")
    cyl(comp_a, "HW washer arm A", "tipA_y", "tipA_z", "m3_washer_od",
        "-x_linkA_in - link_thickness - link_gap / 2 - m3_washer_thickness", "m3_washer_thickness")
    cyl(comp_a, "HW head arm A M3x12", "tipA_y", "tipA_z", "m3_head_dia",
        "-x_linkA_in - link_thickness - link_gap / 2 - m3_washer_thickness - m3_head_height", "m3_head_height")
    # arm pin B: collar through link A plane, bushing through link B plane
    cyl(comp_b, "HW collar arm B", TIPB[0], TIPB[1], "bushing_collar_od", "-x_linkB_in + link_gap / 2",
        "x_linkB_in - x_knuckle_out - link_gap / 2", inner="m3_clearance_dia")
    cyl(comp_b, "HW bushing arm B", TIPB[0], TIPB[1], "bushing_od", "-x_linkB_in - link_thickness - link_gap / 2",
        "link_thickness + link_gap", inner="m3_clearance_dia")
    cyl(comp_b, "HW washer arm B", TIPB[0], TIPB[1], "m3_washer_od",
        "-x_linkB_in - link_thickness - link_gap / 2 - m3_washer_thickness", "m3_washer_thickness")
    cyl(comp_b, "HW head arm B M3x16", TIPB[0], TIPB[1], "m3_head_dia",
        "-x_linkB_in - link_thickness - link_gap / 2 - m3_washer_thickness - m3_head_height", "m3_head_height")
    return a, b


def build_crank(comp):
    S = ("crank_rA * 0 + 0.001 mm", "servo_axis_z")
    s = YZ(comp, "Crank outline")
    s.circle(s.pt("0 mm", "servo_axis_z"), "crank_od")
    s.done()
    body = extrude(comp, s.profiles(), "-x_crank_out", "crank_thickness", FO.NewBodyFeatureOperation,
                   name="Crank").bodies.item(0)
    body.name = "Crank"
    s = YZ(comp, "Crank pin inserts")
    s.circle(s.pt("pinA_y", "pinA_z"), "insert_pilot_dia")
    s.circle(s.pt("pinB_y", "pinB_z"), "insert_pilot_dia")
    s.done()
    extrude(comp, s.profiles(), "-x_crank_in - insert_pilot_depth", "insert_pilot_depth", FO.CutFeatureOperation,
            [body], "Crank pin insert pilots")
    extrude(comp, s.profiles(), "-x_crank_in - insert_chamfer", "insert_chamfer", FO.CutFeatureOperation, [body],
            "Crank pin insert chamfers", taper="45 deg")
    # crank pin hardware: pin A collar through the link B plane, bushing through link A; pin B bushing only
    cyl(comp, "HW collar crank A", "pinA_y", "pinA_z", "bushing_collar_od", "-x_crank_in",
        "x_crank_in - x_linkB_in + link_gap / 2", inner="m3_clearance_dia")
    cyl(comp, "HW bushing crank A", "pinA_y", "pinA_z", "bushing_od", "-x_linkB_in + link_gap / 2",
        "x_linkB_in - x_linkA_in", inner="m3_clearance_dia")
    cyl(comp, "HW bushing crank B", "pinB_y", "pinB_z", "bushing_od", "-x_crank_in",
        "x_crank_in - x_linkB_in + link_gap / 2", inner="m3_clearance_dia")
    # pin A has the collar, so it takes the longer screw (spec section 5, assembly order)
    for pin, yy, zz, x_in, screw in (("A", "pinA_y", "pinA_z", "x_linkA_in - link_gap / 2", "M3x16"),
                                     ("B", "pinB_y", "pinB_z", "x_linkB_in - link_gap / 2", "M3x12")):
        cyl(comp, "HW washer crank %s" % pin, yy, zz, "m3_washer_od", "-(%s)" % x_in, "m3_washer_thickness")
        cyl(comp, "HW head crank %s %s" % (pin, screw), yy, zz, "m3_head_dia", "-(%s) + m3_washer_thickness" % x_in,
            "m3_head_height")
    build_crank_horn_interface(comp, body)
    return body


def horn_hole_angle(k):
    """Angle (from +Y toward +Z) of horn hole k = 0..3 at the closed position: 45 deg from pin A, 90 deg steps."""
    return "crank_closed_angle + crank_horn_hole_phase + %d * 90 deg" % k


def horn_hole_sketch(comp, name, dia):
    s = YZ(comp, name)
    for k in range(4):
        s.circle(s.polar("0 mm", "servo_axis_z", "crank_horn_hole_radius", horn_hole_angle(k)), dia)
    s.done()
    return s


def build_crank_horn_interface(comp, body):
    """Spec section 5, "Crank-horn interface": four M2 heat-set insert pilots in the horn face, on the horn
    hole radius, 45 deg from the pins; a through-hole on the axis for the central horn screw."""
    s = horn_hole_sketch(comp, "Crank M2 insert pilots", "m2_insert_pilot_dia")
    extrude(comp, s.profiles(), "-x_crank_out", "m2_insert_pilot_depth", FO.CutFeatureOperation, [body],
            "Crank M2 insert pilots")
    # entry chamfer: widens toward the horn face (same taper rule as the pin insert chamfers)
    extrude(comp, s.profiles(), "-x_crank_out + m2_insert_chamfer", "m2_insert_chamfer", FO.CutFeatureOperation,
            [body], "Crank M2 insert chamfers", taper="45 deg", negative=True)
    s = YZ(comp, "Crank centre hole")
    s.circle(s.pt("0 mm", "servo_axis_z"), "crank_centre_hole_dia")
    s.done()
    extrude(comp, s.profiles(), "-x_crank_out", "crank_thickness", FO.CutFeatureOperation, [body],
            "Crank centre hole")
    # supplied horn (hardware reference): disc PROVISIONAL, the four used holes drilled to M2 clearance
    horn = cyl(comp, "HW servo horn PROVISIONAL", "0 mm", "servo_axis_z", "servo_horn_dia",
               "-x_crank_out - servo_horn_thickness", "servo_horn_thickness")
    s = horn_hole_sketch(comp, "Horn M2 clearance holes", "m2_clearance_dia")
    extrude(comp, s.profiles(), "-x_crank_out - servo_horn_thickness", "servo_horn_thickness",
            FO.CutFeatureOperation, [horn], "Horn M2 clearance holes")
    # M2 screws from the servo side through the horn into the crank inserts (hardware reference)
    for k in range(4):
        y = "(crank_horn_hole_radius) * cos(%s)" % horn_hole_angle(k)
        z = "servo_axis_z + (crank_horn_hole_radius) * sin(%s)" % horn_hole_angle(k)
        cyl(comp, "HW M2 head %d" % (k + 1), y, z, "m2_head_dia",
            "-x_crank_out - servo_horn_thickness - m2_head_height", "m2_head_height")
        cyl(comp, "HW M2 shank %d" % (k + 1), y, z, "2 mm", "-x_crank_out - servo_horn_thickness",
            "m2_screw_length - m2_head_height")


def build_servo(comp):
    zc = "servo_axis_z - servo_shaft_offset"
    sb = box(comp, "HW servo body TD-8130MG (ears PROVISIONAL)", "-servo_body_width / 2", "servo_body_width / 2",
        "%s - servo_body_length / 2" % zc, "%s + servo_body_length / 2" % zc,
        "-servo_top_x - servo_body_height", "servo_body_height")
    box(comp, "servo ears", "-servo_body_width / 2", "servo_body_width / 2",
        "%s - servo_ear_span / 2" % zc, "%s + servo_ear_span / 2" % zc,
        "-servo_ear_x", "servo_ear_thickness", FO.JoinFeatureOperation, [sb])
    cyl(comp, "HW servo spline PROVISIONAL", "0 mm", "servo_axis_z", "5.9 mm",
        "-servo_top_x", "servo_spline_height")


def build_loadcell(comp):
    h = "loadcell_height / 2"
    w = "loadcell_width / 2"
    body = box(comp, "HW load cell 1 kg (M4 measured end at -X small)", "-%s" % w, w,
               "loadcell_z - %s" % h, "loadcell_z + %s" % h, "-loadcell_x_free - loadcell_length", "loadcell_length")
    # vertical tapped holes: modelled as cuts with sketches on the XY plane
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.name = "load cell hole pattern"
    holes = [("loadcell_x_free + loadcell_end_offset", "4 mm"),
             ("loadcell_x_free + loadcell_end_offset + loadcell_measured_pitch", "4 mm"),
             ("loadcell_x_free + loadcell_length - loadcell_end_offset - loadcell_fixed_pitch", "5 mm"),
             ("loadcell_x_free + loadcell_length - loadcell_end_offset", "5 mm")]
    O = sk.originPoint
    for i, (xe, d) in enumerate(holes):
        xv = -ev(xe)
        c = sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(P3.create(xv + 0.01, 0.013, 0)), ev(d) / 2)
        dd = sk.sketchDimensions.addDiameterDimension(c, sk.modelToSketchSpace(P3.create(xv + 1, 1, 0)))
        dd.parameter.expression = d
        dx = sk.sketchDimensions.addDistanceDimension(O, c.centerSketchPoint, DO.HorizontalDimensionOrientation,
                                                      sk.modelToSketchSpace(P3.create(xv / 2, -1 - i * 0.3, 0)))
        dx.parameter.expression = xe
        sk.geometricConstraints.addHorizontalPoints(O, c.centerSketchPoint)
    f = comp.features.extrudeFeatures
    inp = f.createInput(coll(*[p for p in sk.profiles]), FO.CutFeatureOperation)
    inp.setAllExtent(adsk.fusion.ExtentDirections.SymmetricExtentDirection)
    inp.participantBodies = [body]
    f.add(inp).name = "load cell holes M4 measured / M5 fixed"
    return body


def build_bracket(comp):
    zt = "body_height + bracket_rise"
    zb = "loadcell_z + loadcell_height / 2 + loadcell_pad"
    yb = "bracket_width / 2"
    # front plate on the body interface block
    body = box(comp, "RearBracket", "-(%s)" % yb, yb, "bridge_z0", zt, "-x_tab_out - bracket_body_plate",
               "bracket_body_plate")
    # top beam above the cell, back to the servo mount plate
    box(comp, "bracket beam", "-(%s)" % yb, yb, zb, zt, "-servo_ear_x - bracket_plate", "servo_ear_x + bracket_plate - x_tab_out",
        FO.JoinFeatureOperation, [body])
    # raised pad on the measured end of the cell
    box(comp, "bracket load-cell pad", "-loadcell_width / 2", "loadcell_width / 2",
        "loadcell_z + loadcell_height / 2", zb, "-loadcell_x_free - loadcell_pad_length", "loadcell_pad_length",
        FO.JoinFeatureOperation, [body])
    # side members beside the cell, down to the servo mount plate
    for sy in ("", "-"):
        box(comp, "bracket side %s" % ("+Y" if not sy else "-Y"), "%s(loadcell_width / 2 + cell_side_gap)" % sy,
            "%s(%s)" % (sy, yb), "servo_axis_z - servo_shaft_offset + servo_ear_span / 2", zb,
            "-servo_ear_x - bracket_plate", "bracket_plate", FO.JoinFeatureOperation, [body])
    # servo mount plate behind the ears, with the body window
    zc = "servo_axis_z - servo_shaft_offset"
    box(comp, "bracket servo plate", "-(%s)" % yb, yb, "%s - servo_ear_span / 2" % zc, "%s + servo_ear_span / 2" % zc,
        "-servo_ear_x - bracket_plate", "bracket_plate", FO.JoinFeatureOperation, [body])
    box(comp, "bracket servo window", "-(servo_body_width / 2 + servo_window_clearance)",
        "servo_body_width / 2 + servo_window_clearance",
        "%s - servo_body_length / 2 - servo_window_clearance" % zc, "%s + servo_body_length / 2 + servo_window_clearance" % zc,
        "-servo_ear_x - bracket_plate", "bracket_plate", FO.CutFeatureOperation, [body])
    # relief over the sensing section: the putty potting on the top face of the cell must not touch the beam
    # (a second load path past the sensing section). Runs from the end of the pad to the rear end of the beam,
    # between the side members, so the side members stay joined to the beam.
    box(comp, "bracket potting relief", "-(loadcell_width / 2 + cell_side_gap)", "loadcell_width / 2 + cell_side_gap",
        zb, "loadcell_z + loadcell_height / 2 + loadcell_potting_height + loadcell_potting_clearance",
        "-servo_ear_x - bracket_plate", "servo_ear_x + bracket_plate - loadcell_x_free - loadcell_pad_length",
        FO.CutFeatureOperation, [body])
    # servo ear screw holes (M3 clearance, nuts behind the plate)
    s = YZ(comp, "bracket servo holes")
    for sy in ("", "-"):
        for zz in ("servo_axis_z + servo_hole_pitch_length - servo_shaft_to_far_hole", "servo_axis_z - servo_shaft_to_far_hole"):
            s.circle(s.pt("%sservo_hole_pitch_width / 2" % sy, zz), "m3_clearance_dia")
    s.done()
    extrude(comp, s.profiles(), "-servo_ear_x - bracket_plate", "bracket_plate", FO.CutFeatureOperation, [body],
            "bracket servo holes")
    # body screws (M3 clearance) and load-cell screws (M4 clearance, vertical)
    s = YZ(comp, "bracket body screw holes")
    for sy in ("", "-"):
        s.circle(s.pt("%sbracket_screw_y" % sy, "(bridge_z0 + body_height) / 2"), "m3_clearance_dia")
    s.done()
    extrude(comp, s.profiles(), "-x_tab_out - bracket_body_plate", "bracket_body_plate", FO.CutFeatureOperation, [body],
            "bracket body screw holes")
    # counterbores from the rear face: the M3 heads must not reach the load cell (Bracket revision 2, Q27)
    s = YZ(comp, "bracket body screw counterbores")
    for sy in ("", "-"):
        s.circle(s.pt("%sbracket_screw_y" % sy, "(bridge_z0 + body_height) / 2"), "bracket_screw_cbore_dia")
    s.done()
    extrude(comp, s.profiles(), "-x_tab_out - bracket_body_plate", "bracket_screw_cbore_depth", FO.CutFeatureOperation,
            [body], "bracket body screw counterbores")
    # body - bracket screws (hardware reference): M3 x 8 head in the counterbore, shank into the body insert
    for sy in ("", "-"):
        tag = "+Y" if not sy else "-Y"
        y, z = "%sbracket_screw_y" % sy, "(bridge_z0 + body_height) / 2"
        cyl(comp, "HW screw head body-bracket %s" % tag, y, z, "m3_head_dia",
            "-x_tab_out - bracket_body_plate + bracket_screw_cbore_depth - m3_head_height", "m3_head_height")
        cyl(comp, "HW screw M3x8 shank body-bracket %s" % tag, y, z, "3 mm",
            "-x_tab_out - bracket_body_plate + bracket_screw_cbore_depth", "bracket_screw_length")
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.name = "bracket load-cell holes"
    O = sk.originPoint
    for i, xe in enumerate(("loadcell_x_free + loadcell_end_offset",
                            "loadcell_x_free + loadcell_end_offset + loadcell_measured_pitch")):
        xv = -ev(xe)
        c = sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(P3.create(xv + 0.01, 0.013, 0)), 0.2)
        sk.sketchDimensions.addDiameterDimension(c, sk.modelToSketchSpace(P3.create(xv + 1, 1, 0))).parameter.expression = "m4_clearance_dia"
        sk.sketchDimensions.addDistanceDimension(O, c.centerSketchPoint, DO.HorizontalDimensionOrientation,
                                                 sk.modelToSketchSpace(P3.create(xv / 2, -1 - i * 0.3, 0))).parameter.expression = xe
        sk.geometricConstraints.addHorizontalPoints(O, c.centerSketchPoint)
    f = comp.features.extrudeFeatures
    inp = f.createInput(coll(*[p for p in sk.profiles]), FO.CutFeatureOperation)
    inp.setAllExtent(adsk.fusion.ExtentDirections.SymmetricExtentDirection)
    inp.participantBodies = [body]
    f.add(inp).name = "bracket load-cell screw holes M4"
    return body


def build_references(comp):
    for name, L, W, H in (("Reference_PackageA mouth 175 x 60, depth 45", "package_A_length", "package_A_width", "package_A_height"),
                          ("Reference_PackageB tray 165 x 105 x 30", "package_B_length", "package_B_width", "package_B_height")):
        box(comp, name, "-%s / 2" % W, "%s / 2" % W, "-package_gap - %s" % H, "-package_gap", "-%s / 2" % L, L)
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.name = "Reference_FeedSpout"
    c = sk.sketchCurves.sketchCircles.addByCenterRadius(sk.originPoint, 3)
    sk.sketchDimensions.addDiameterDimension(c, P3.create(4, 4, 0)).parameter.expression = "spout_dia"
    f = extrude(comp, sk.profiles.item(0), "body_height + spout_clearance", "50 mm", FO.NewBodyFeatureOperation,
                name="Reference_FeedSpout")
    f.bodies.item(0).name = "Reference_FeedSpout PROVISIONAL"


# ---------------------------------------------------------------- engraved part IDs (non-mating faces)
def engrave(comp, body, base_plane, offset_expr, text, centre, right, normal, height_mm, box_mm):
    """Engraved, readable text on a face. centre: model point (mm). right: reading direction, normal: face normal
    toward the reader (model unit vectors). The cut goes into the part (against the normal)."""
    inp = comp.constructionPlanes.createInput()
    inp.setByOffset(base_plane, VI.createByString(offset_expr))
    pl = comp.constructionPlanes.add(inp)
    pl.name = "label plane " + text
    pl.isLightBulbOn = False
    sk = comp.sketches.add(pl)
    sk.name = "label " + text
    xd, yd = sk.xDirection, sk.yDirection
    r = adsk.core.Vector3D.create(*right)
    n = adsk.core.Vector3D.create(*normal)
    u = n.crossProduct(r)
    c = sk.modelToSketchSpace(P3.create(centre[0] / 10, centre[1] / 10, centre[2] / 10))
    h = box_mm / 20
    ti = sk.sketchTexts.createInput2(text, height_mm / 10)
    ti.setAsMultiLine(P3.create(c.x - h, c.y - height_mm / 10, 0), P3.create(c.x + h, c.y + height_mm / 10, 0),
                      adsk.core.HorizontalAlignments.CenterHorizontalAlignment,
                      adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
    ti.fontName = "Arial"
    ti.textStyle = adsk.fusion.TextStyles.TextStyleBold
    rs = (r.dotProduct(xd), r.dotProduct(yd))
    us = (u.dotProduct(xd), u.dotProduct(yd))
    ang = math.atan2(rs[1], rs[0]) % (2 * math.pi)
    ti.angle = ang
    if -math.sin(ang) * us[0] + math.cos(ang) * us[1] < 0:
        ti.isVerticalFlip = True
    t = sk.sketchTexts.add(ti)
    sn = xd.crossProduct(yd)
    into = sn.dotProduct(n) < 0
    ext = comp.features.extrudeFeatures
    ei = ext.createInput(t, FO.CutFeatureOperation)
    ei.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByString("label_depth")),
                        adsk.fusion.ExtentDirections.PositiveExtentDirection if into else
                        adsk.fusion.ExtentDirections.NegativeExtentDirection)
    ei.participantBodies = [body]
    f = ext.add(ei)
    f.name = "label " + text
    return f


def add_labels(parts):
    E = lambda x: ev(x) * 10
    door, body, br, ck, la, lb = parts
    # door: rear cheek outer face (door A frame), read from -X
    engrave(door["comp"], door["body"], door["comp"].yZConstructionPlane, "-x_cheek_out", "WB-C DOOR",
            (-E("x_cheek_out"), 40, E("cheek_top_z") - 8), (0, -1, 0), (-1, 0, 0), 5, 50)
    # body: +Y band wall outer face, read from +Y
    engrave(body["comp"], body["body"], body["comp"].xZConstructionPlane, "cavity_width / 2 + wall_thickness",
            "WB-C BODY", (0, E("cavity_width / 2 + wall_thickness"), E("body_height") - 5), (-1, 0, 0), (0, 1, 0), 5, 60)
    # bracket: +Y side of the beam, read from +Y
    zb = E("loadcell_z + loadcell_height / 2 + loadcell_pad")
    zt = E("body_height + bracket_rise")
    # centred on the beam, which runs from the front plate (-x_tab_out) to the servo plate rear face
    engrave(br["comp"], br["body"], br["comp"].xZConstructionPlane, "bracket_width / 2", "WB-C BRACKET",
            (-E("(x_tab_out + servo_ear_x + bracket_plate) / 2"), E("bracket_width / 2"), (zb + zt) / 2),
            (-1, 0, 0), (0, 1, 0), 4, 44)
    # links: outer face (toward the servo, normal -X), along the link
    for d, text, pin, tip, x_in in ((la, "LINK A", ("pinA_y", "pinA_z"), ("tipA_y", "tipA_z"), "x_linkA_in"),
                                    (lb, "LINK B", ("pinB_y", "pinB_z"), ("-tipA_y", "tipA_z"), "x_linkB_in")):
        py, pz, ty, tz = E(pin[0]), E(pin[1]), E(tip[0]), E(tip[1])
        L = math.hypot(ty - py, tz - pz)
        ry, rz = (ty - py) / L, (tz - pz) / L
        if ry > 0:  # reader at -X sees -Y as right
            ry, rz = -ry, -rz
        x = -E(x_in + " + link_thickness")
        engrave(d["comp"], d["body"], d["comp"].yZConstructionPlane, "-(%s + link_thickness)" % x_in, text,
                (x, (py + ty) / 2, (pz + tz) / 2), (0, ry, rz), (-1, 0, 0), 4, 30)
    # crank: front face (normal +X), below the centre
    # "C" marks pin A (assembly order, spec section 5); below the centre hole, clear of the hole edge
    engrave(ck["comp"], ck["body"], ck["comp"].yZConstructionPlane, "-x_crank_in", "C",
            (-E("x_crank_in"), 0, E("servo_axis_z") - E("crank_centre_hole_dia") / 2 - 2.6), (0, 1, 0), (1, 0, 0),
            4, 8)

def run(_context: str):
    check_bridge()
    des.designType = adsk.fusion.DesignTypes.ParametricDesignType
    # remove an earlier build
    tl = des.timeline
    if tl.count:
        tl.moveToBeginning()
        tl.deleteAllAfterMarker()
    for occ in list(root.occurrences):
        occ.deleteMe()
    set_params()
    occ_door = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    door = occ_door.component
    door.name = "Door"
    db = build_door(door)
    build_knuckle(door, db)
    door_bed_trim(door, db)
    m = adsk.core.Matrix3D.create()
    m.setToRotation(math.pi, adsk.core.Vector3D.create(0, 0, 1), P3.create(0, 0, 0))
    occ_door_b = root.occurrences.addExistingComponent(door, m)
    occ_body = new_comp("BucketBody")
    bc = occ_body.component
    build_body(bc)
    hw = new_comp("PivotHardware").component
    build_pivot_hardware(hw)
    br = new_comp("RearBracket").component
    build_bracket(br)
    lc = new_comp("LoadCell").component
    build_loadcell(lc)
    sv = new_comp("Servo").component
    build_servo(sv)
    ck = new_comp("ServoCrank").component
    build_crank(ck)
    la = new_comp("Link_A").component
    lb = new_comp("Link_B").component
    build_links(la, lb)
    ref = new_comp("References").component
    build_references(ref)
    add_labels(({"comp": door, "body": db}, {"comp": bc, "body": bc.bRepBodies.itemByName("BucketBody")},
                {"comp": br, "body": br.bRepBodies.itemByName("RearBracket")},
                {"comp": ck, "body": ck.bRepBodies.itemByName("Crank")},
                {"comp": la, "body": la.bRepBodies.itemByName("Link_A")},
                {"comp": lb, "body": lb.bRepBodies.itemByName("Link_B")}))
    ff = new_comp("Reference_FixedFrame").component
    box(ff, "Reference_FixedFrame PROVISIONAL (on the M5 end, outside the weighed assembly)",
        "-bracket_width / 2", "bracket_width / 2", "loadcell_z + loadcell_height / 2",
        "loadcell_z + loadcell_height / 2 + 10 mm",
        "-loadcell_x_free - loadcell_length", "loadcell_fixed_pitch + 2 * loadcell_end_offset")
    for i in range(des.timeline.count):
        it = des.timeline.item(i)
        if it.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState:
            print("UNHEALTHY", it.name, it.errorOrWarningMessage)
    for comp in (door, bc, br, ck, la, lb):
        for b in comp.bRepBodies:
            if b.name.startswith("HW "):
                continue
            bb = b.boundingBox
            print(comp.name, b.name, "solid" if b.isSolid else "NOT SOLID", "lumps", b.lumps.count,
                  "vol %.0f mm3" % (b.volume * 1000),
                  "bbox X %.2f..%.2f Y %.2f..%.2f Z %.2f..%.2f" % (bb.minPoint.x * 10, bb.maxPoint.x * 10,
                                                                   bb.minPoint.y * 10, bb.maxPoint.y * 10,
                                                                   bb.minPoint.z * 10, bb.maxPoint.z * 10))
