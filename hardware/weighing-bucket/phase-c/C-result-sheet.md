# Weighing Bucket - Phase C result sheet

Specification: Revision 7, sections 6, 7 and 11 · Modelled: 18 November 2026 · Units: mm

## Status

The complete bucket assembly is modelled in Fusion, parametric, on the Phase B parameter bridge.
The Phase B results R1 are applied (19 November 2026): `phase_b_status` = `COMPLETE R1`.
Fits: bearing seat H-FT D8.20 (flat-top, `[crush-rib]` features suppressed), V D8.10, insert pilot I1 D3.90, M3 clearance C3 D3.30.
Measured in the B-rep after the update: door seats 8.20, body pilots 3.90, bracket and link holes 3.30; timeline healthy, every body one solid lump.
Open before print release: the insert type (the pilot was tested with inserts "m3-4.0mm-20", not confirmed as 5 × 6) and the bearing land / seal diameters for `spacer_od`.
Nothing of the bucket is printed or physically tested yet.

The bearing arrangement is the agreed one (bearing in the door, insert in a fixed body tab, screw head outboard).
CAD shows that it fits and moves.
CAD also shows an assembly problem that the specification did not cover; see "Findings for your decision".

## Files

| File | Content |
|---|---|
| `WB-phase-c-assembly.f3d` | Native Fusion archive with all components, parameters and joints |
| `build_phase_c.py` | Fusion API script that rebuilds the full assembly from the parameters; it never writes a fit parameter |
| `joints.py` | As-built joints: grounded frame, rigid fixed side, revolute hinges (limited), servo output and four link pins; driving servo output moves the closed loop |
| `motion_study.py` | Drives the real linkage through 0-50 deg; loop closure, clearances, interference; door placement path check |
| `linkage_study.py` | Offline optimisation of the crank, arm and link geometry (numpy, scipy) |
| `export_print_meshes.py` | Oriented STL and 3MF per printed part; exports only when `phase_b_status` starts with `COMPLETE` |
| `print/` | Released meshes (19 November 2026): `WB-C-BODY`, `WB-C-DOOR` (print two), `WB-C-BRACKET`, `WB-C-CRANK`, `WB-C-LINK-A`, `WB-C-LINK-B` as STL and 3MF, each centred on the MK4 bed; `WB-C-BUSHING-STEP` (collar 7 x 4.6 + bushing 5 x 4.4, bore 3.3; crank pin A and arm pin B) and `WB-C-BUSHING` (5 x 4.6, bore 3.3; crank pin B and arm pin A), printed upright, collar on the bed. `WB-C-small-parts-plate.3mf` holds bracket, crank, both links and 2 + 2 bushings on one plate (1 h 38, 25 g) |
| `images/` | Assembly views at 0, 30.4 and 45 deg, rear end views, pivot-stack section, crush-rib seat section (bridge test) |

The open Fusion document is not yet saved in the cloud: Fusion reported "CB_NA - System in offline state".
The `.f3d` archive holds the same design.
When Fusion is online, save the open document as `phase-c` in project Biomimicry, folder "Weighing Bucket V3".

How to rebuild: open an empty design, run `phase-a/apply_phase_b_results.py`, then `build_phase_c.py`, then `joints.py`, then `apply_phase_b_results.py` again (it sets the `[crush-rib]` suppression).

## Components

| Component | Content | Printed |
|---|---|---|
| BucketBody | Band, hollow lips, end walls with cut-outs and assembly notch, roofs, four tabs with inserts, rear interface block below the band top (F5) | Yes, band top on the bed |
| Door (2 occurrences) | Plate, cheeks with a notch at the seam (F5), hollow hinge tube, bridge around the tab, knuckle with bearing seat, arm at both ends | Yes, outer face on the bed; print two |
| RearBracket | Front plate on the body interface block (down to `bridge_z0`), beam over the cell with a raised pad, side members, servo mount plate | Yes, -Y side on the bed (since 20 November 2026; was beam top) |
| ServoCrank | Crank with two pin inserts; supplied horn as PROVISIONAL reference | Yes, horn face on the bed |
| Link_A, Link_B | Two links of different length (73.15 and 72.50), engraved LINK A / LINK B | Yes, flat |
| PivotHardware | 4 bearings, 4 M3 x 12, inner and outer spacers, 4 inserts | No |
| Servo, LoadCell | TD-8130MG envelope with PROVISIONAL ears; 1 kg bar cell with M4 / M5 hole pattern | No |
| References, Reference_FixedFrame | Package A, tray, PROVISIONAL spout (dia 60, 10 above the band), PROVISIONAL frame block on the M5 end | No |

Engraved IDs (0.4 deep, non-mating faces): WB-C DOOR, WB-C BODY, WB-C BRACKET, LINK A, LINK B, C (crank).

## Feasibility flag (spec section 6): result

The agreed arrangement works in CAD.
Each tube end has, from the cavity outward: cheek (door) | gap 0.4 | tab 9 thick with insert (body) | gap 0.4 | knuckle 5 with the bearing (door).
The tab hangs from a roof over the cheek; the roof underside is 0.5 above the highest cheek point.
The door joins the cheek to the knuckle with a bridge around the tab (annulus r 5.4-8, open where the tab stem passes).
The opening is sized for 0-50 deg plus moving_clearance; the minimum clearance door-tab is 0.40 over the full travel.
Pivot stack, from outboard: head, outer spacer 1.0, bearing (outer race in the knuckle, shoulder inboard), inner spacer, insert face.
See `images/pivot-stack-section-rear-door-A.png`.
M3 x 12 gives 5.1 engagement in the 6 mm insert; the tip stays 1.4 above the pilot floor.

The alternative (b) (bearing in the tab, insert in the door) is not needed for the motion.
It does not solve the assembly points below either: the inner spacer then sits between the tab and the door, with the same access problem.

## Findings for your decision

**F1 - The door cannot be placed without an end-wall notch (geometry changed, please confirm).**
A door has a cheek and a knuckle at both ends, so it cannot slide in along X; it must go in sideways.
The lip holds the tube on the outer-upper side (10-67 deg) and each end wall holds it on the inner side (40-203 deg).
Together they hold the tube over more than 180 deg, so the tube is trapped.
I added a notch in both end walls below each axis: a corridor of width 2 x lip_r_in along `assembly_dir` = 255 deg.
The tab stem, the bridge opening and the lip all allow that direction when the door is at `assembly_angle` = 10 deg.
Checked in CAD: door A moves out along the path with at least 0.40 clearance; door B the same, with door A swung open to 50 deg.
Order: door A first, swing it open, then door B.
Effect on the product side: at the four lower tube corners the cavity reaches the cheek over a few mm (the end wall no longer covers Z 80-82.5 next to the tube).
The cheek closes it; a small pocket of 2.9 mm depth is the result.

**F2 - The inner spacer must go in through the bearing seat (assembly sequence).**
After the door is placed, the gap between the tab face and the knuckle is only 0.4.
Sequence per tube end: place the door; push the inner spacer (or the shims) through the empty seat and the shoulder hole; press the bearing into the seat; outer spacer; screw.
I added a counterbore of 0.5 in the tab face (diameter spacer_od + 0.2) that centres the spacer on the insert.
The inner spacer is therefore 1.9 long (shoulder 1.0 + gap 0.4 + counterbore 0.5); with 0.5 mm shims that is 4 shims (2.0) or a 1.9 printed spacer.

**F3 - Cheek butt seam (geometry changed, routine).**
Above the hinge axis the cheeks move toward Y = 0 when the doors open; the straight seam made them collide (about 0.75 mm per cheek at 5-15 deg).
The seam edge above the axis is now an arc about the hinge axis (radius hinge_axis_y - gap/2).
The seam stays 0.5 at Z 0 to 82.55 and opens to about 2.5 at the cheek top.
That part lies outside the band end wall, so it does not open the cavity.

**F4 - Fits tested in another print orientation.**
R1-I tested vertical insert pilots and R1-C vertical clearance holes.
In Phase C these features are horizontal in the print: the four tab inserts, the two body-bracket inserts, the two arm-pin inserts, all bracket holes (since the bracket prints on its side, also the two M4 load-cell holes).
The crank inserts and the link holes are vertical, as tested.
Spec section 11 says: recheck the affected fit.
Suggestion: add two horizontal pilots and two horizontal clearance holes to the R1 print, or check them on the first Phase C print.

**F5 - Body print orientation and body-bracket bridge (fixed in the review session, 18 November 2026; Kraiwin chose this solution).**
Fault: the rear interface block rose 12 above the band top.
The export puts the highest point on the bed, so only the block touched the bed and the full band top (about 1856 mm²) hung 12 mm above it.
The earlier line "band top on the bed" was therefore wrong.
Constraint: the whole measured bucket hangs on the load cell through this block, and the block must bridge over the rear cheek.
With the band top on the bed, the bridge over the cheek could only be 4.5 high (cheek top 95 + clearance to band top 100).
Rough hand estimate for a stalled servo (30 kg·cm class, no stops yet): about 17 MPa in a 4.5 high bridge, against about 2 MPa before.
Fix: each cheek has a notch at the seam (floor at `cheek_notch_z` = v_height + 8; side edge an arc of `cheek_notch_radius` about the hinge axis).
The interface block now runs from `bridge_z0` (88.5) to the band top (100) and passes through the notch: bridge 28 x 11.5, about 3 MPa in the same estimate.
Both cheeks of the door component get the notch, so the two doors stay one part; at the front the notch stays empty.
On opening, the cheek only moves away from the bridge (rotation about the axis); measured minimum distance bridge-doors: 0.50 / 1.53 / 4.46 / 40.0 at 0 / 5 / 10 / 50 deg.
`bracket_rise` now applies to the bracket only; the bracket plate runs down to `bridge_z0`.
The door label moved 4 mm away from the notch (centre Y 40).
Cost: at the seam, over a width of about 31, the cheek overlaps the end wall by 8 instead of 15.
Product would have to climb 8 mm up the 0.5 gap between cheek and end wall; not tested.
Rejected: block below the roof only (bridge 4.5, too weak), separate block (same bridge problem), support under the band top, printing the body upright (all holes would need new fits; the axes must stay parallel to the bed).

**F6 - Bracket touches the load-cell potting (bracket revised, 20 November 2026; Kraiwin asked for a bracket-only change).**
Fault: the actual cell has a putty-like potting on the top and bottom faces at the sensing section, outside the aluminium envelope in the model.
The printed bracket appears to touch it, which gives a second load path past the sensing section.
In the model the beam underside was 1 mm above the cell (`loadcell_pad`) over the full length of the beam, including the cell centre.
Fix: cut `bracket potting relief` in the beam underside, from the end of the pad (X -115.8) to the rear end of the beam (X -140.7), Y +-8.375 (between the side members).
The beam underside there is at cell top + `loadcell_potting_height` + `loadcell_potting_clearance` (1).
Measured potting (20 November 2026): 14.9 total over the cell (`loadcell_potting_total`), 17 long (`loadcell_potting_length`); `loadcell_potting_height` = (14.9 - 12.75) / 2 = 1.075, assuming equal top and bottom.
Check with 1.075 high, 17 long potting blocks centred on the cell (X -141.3 to -124.3): 1.0 to the bracket at the top; the pad ends at X -115.8, about 8.5 before the potting.
Not changed: below the cell, the bracket servo plate and the servo ears are 2.05 below the bottom face, directly under the sensing section.
A notch in the servo plate would open the upper servo screw holes (top of hole at Z 81.3) and leaves the servo ears at 2.05, so it does not help.
With the measured potting the bottom gap to the servo plate and the servo ears is 0.98: no contact, just below the 1 clearance. If it touches at assembly, move the servo or the cell (`servo_axis_z` or `loadcell_z`); that is outside the bracket.
Bracket solid, one lump; volume 25814 -> 25366 mm³ (about 31.5 g solid PLA). Only the bracket meshes and the small-parts plate are exported again.
Print orientation of the bracket changed in the same session: -Y side on the bed instead of the beam top.
Reason: the beam top orientation was 84 high on a 28 x 54 footprint, and the main load path (pad, beam, front plate, side members) crossed the layers. On its side the part is 28 high and that load path lies in the layers.
Cost: all bracket holes print horizontal (F4), and the servo window gets a bridge of about 41.
On the small-parts plate the crank moved to (70, 175).

## Linkage (spec section 6)

One crank on the servo with two pins; link A on pin A drives door A, link B on pin B drives door B.
Both arms are identical (identical doors); the two links differ in length.

| Parameter | Value | Note |
|---|---|---|
| servo_axis_z | 65.5 | Servo axis along X on Y = 0, below the cell |
| crank_rA / crank_rB | 8.0 / 8.5 | Pin radii |
| crank_phase_B | -178.3 deg | Pin B relative to pin A |
| arm_length / arm_angle | 16.0 / 228.6 deg | Same on both doors, at both ends (identical doors) |
| link_A_length / link_B_length | 73.15 / 72.50 | Derived from the closed position |

| Door A | Door B | Crank rotation from closed | Use |
|---|---|---|---|
| 0.0 | 0.00 | 0.0 deg | Closed |
| 18.4 | 18.34 | 34.2 deg | slot_angle_A |
| 30.4 | 30.24 | 56.2 deg | slot_angle_B |
| 45.0 | 45.13 | 87.7 deg | door_open_max |
| 50.0 | 50.16 | 102.5 deg | Overtravel |

The largest door angle difference is 0.16 deg over 0-50 deg.
At the arm, the transmission angle is 140 deg closed and 82-92 deg at 45 deg; at the crank it is never below 30 deg from a dead centre.
The servo holds any intermediate angle; there is no toggle in 0-50 deg.
With 500-2500 us for 180 deg, 0-45 deg door travel is about 975 us of pulse width.
The Fusion joints drive the closed loop: driving "servo output" turns the crank, and both links and both doors follow (positive = open).
Joint values at crank 34.2 / 56.2 / 87.7 / 102.5 deg: door A 18.38 / 30.38 / 44.99 / 50.00 deg, door B 18.33 / 30.22 / 45.12 / 50.16 deg (within 0.1 deg of the kinematics).
The revolute joints use `ZAxisJointDirection` (the cylinder axis), the moving part first, no ground-to-parent on any occurrence, and hinge limits -1 deg .. `door_open_max + door_overtravel` + 1 deg so that door B cannot flip to the second four-bar branch.
"servo output" is limited to 0 .. the crank angle at door A = `door_open_max + door_overtravel` (102.489 deg); `joints.py` lets Fusion find that angle. Without this limit, dragging or Animate Joint turned the crank past closed into a non-physical pose (crank -106.6 deg: door A 9.6 deg, door B 0.5 deg).
`motion_study.py` places the parts from the kinematics and measures the loop closure on the CAD holes: 0.0000 mm at every step.

## CAD checks done

| Check | Result |
|---|---|
| Timeline health | All features healthy; `[crush-rib]` features suppressed for the flat-top placeholder (rechecked after F5) |
| Bodies | Every body is one solid lump |
| Parameter bridge test | Crush-rib result (H-CR D7.90 and H-CR D7.80) and flat-top result (H-FT D8.20): healthy; rib tips 7.80, base 8.40, 6 ribs, measured by ray; JSON restored, byte-identical |
| Parameter robustness | door_slope 50 and 40, band_height 25 and 15, cavity_length 160 and 140, package_gap 80 and 60, alone and together: all healthy, all solid; restored |
| Motion 0-50 deg (13 positions) | Door-body/bracket >= 0.40; door-door >= 0.50; links-fixed >= 5.15; link-link 1.01; link-door 0.40 (plane gap); crank-fixed >= 2.5 (unchanged after F5) |
| Tube-lip gap | 0.5 by construction (both concentric with the axis); nothing else of the body comes closer than 0.40 |
| Interference at 0, 18.4, 30.4, 45, 50 deg | Only the four heat-set inserts in their pilots (intended) |
| Door tips to packages | Package A >= 44.4 (at 25 deg); tray >= 39.6 (at 35 deg) |
| Door placement path | Both doors >= 0.40 over 0-40 mm along `assembly_dir` |
| Mass (printed parts as solid PLA) | After F5: doors 2 x 98.2, body 46.6, bracket 32.0 (31.5 after F6), crank 7.1, links 3.2 + 3.2, hardware incl. servo 72.8; total 361 g |
| Centre of mass (closed, empty) | X -37.6, Y -0.03, Z 64.7; Y is inside cg_y_tolerance (measured before F5; not rechecked) |
| Load-cell moment | 67.7 in front of the M4 screw pair; at the cell centre equal to 1 kg at 35 mm (spec estimate: 55) (measured before F5; not rechecked) |
| Print meshes (test export, not released) | Watertight; door 184 x 128 x 69, body 174 x 172 x 34, bracket 54 x 28 x 84; all fit the MK4 bed (dimensions before F5; the body is now 22.4 high) |
| Overhang > 45 deg in print orientation (after F5) | Body: bed contact 2268 mm², overhang 144 mm², only the tops of the horizontal insert pilots (F4). Door: 1970 mm² (F5 adds none: the notch is at the top of a standing wall). Bracket (on its side since 20 November 2026): height 28 instead of 84, bed contact about 1056 mm², overhang about 590 mm², mainly the servo window bridge (about 41 long) and the horizontal holes; check in the slicer |

## Values I added (status: Suggested or Provisional)

Each value is a named parameter in the design.

| Parameter | Value | Reason |
|---|---|---|
| tab_thickness / tab_width / tab_boss_od | 9 / 8 / 10 | Blind M3 insert 7 deep + floor 2; boss as R1-I |
| tab_gap | 0.4 (moving_clearance) | Axial gap cheek-tab and tab-knuckle |
| bridge_r_in / bridge_r_out | 5.4 / 8 | Door bridge around the tab boss; trimmed by the print bed plane |
| lip_thickness / lip_clear_angle | 2.4 / 10 deg | Spec: 10 deg clearance to the plate at 45 deg (5 deg at 50 deg) |
| cheek_seam_radius | hinge_axis_y - gap/2 | F3 |
| assembly_angle / assembly_dir | 10 deg / 255 deg | F1 |
| spacer_counterbore / spacer_inner_length | 0.5 / 1.9 | F2 |
| spacer_od | 4.6 | PROVISIONAL until bearing_seal_id is measured |
| arm_width / arm_boss_od | 10 / 10 | Arm-pin insert boss runs through the tab slab (14.6 deep) |
| link_thickness / link_width / link_end_od | 4 / 8 / 11 | |
| bushing_od / bushing_collar_od / pin_clearance | 5 / 7 / 0.3 | Printed bushings clamped by the M3 screw; the link turns on the bushing |
| crank_thickness / crank_od | 9 / 29 | |
| loadcell_z | band centre + 1 | 2 mm between the servo ears and the cell |
| bracket_width / bracket_rise / bracket_plate | 28 / 12 / 5 | Bracket beam top 12 above the band top; the body stays below the band top (F5) |
| loadcell_potting_total / loadcell_potting_length / loadcell_potting_clearance | 14.9 / 17 / 1 | F6; user measured; loadcell_potting_height derived 1.075 per face |
| cheek_notch_overlap / cheek_notch_clearance | 8 / 1 | F5; derived: cheek_notch_z 88, bridge_z0 88.5, cheek_notch_radius 62.7 |
| servo_ear_thickness, servo_ear_from_bottom, servo_spline_height, servo_horn_thickness, servo_horn_dia | 2.5, 21.65, 4, 2.5, 22 | PROVISIONAL; to measure |
| spout_dia / spout_clearance | 60 / 10 | PROVISIONAL placeholder |

Hardware per pin: arm A M3 x 12, arm B M3 x 16, crank pin A M3 x 16, crank pin B M3 x 12 (corrected 20 November 2026: M3 x 16 bottoms out on pin B), each with a washer (washers are allowed outside the bearing stack).
Body-bracket: 2 x M3 with inserts. Bracket-cell: 2 x M4 (availability unconfirmed). Servo: 4 x M3 with nuts.

## Remaining provisional items

- Insert type: confirm OD and length of the inserts used in R1-I (`insert_od`, `insert_length`, `pivot_screw_length` depend on it).
- Bearing land and seal diameters; spacer_od; metal shims 3 x 5 x 0.5.
- Servo ear thickness, the 21.65 reference, spline height, horn hole pattern. The printed crank (19 November 2026) has no horn holes. The new crank with four M2 inserts on r 7.5 and a centre hole is modelled (20 November 2026); exported with a guessed M2 pilot of 3.1, to check on the print. See spec section 5, "Crank-horn interface".
- Load-cell 5 / 15 / 40 pattern and arrow direction; M4 screws.
- Spout diameter and position; fixed frame.
- Masses assume solid PLA; the real infill gives less.
- The linkage is solved for door_slope 45 and the current hinge layout. After a change of door_slope, cavity_width or the stack in X, run `linkage_study.py` again and update the linkage parameters.

## Observations

- The R1-H "flat-top" teardrop has its flat below the top of the seat circle (seat_flat_width 4, seat 8.1: flat at 3.73, circle top at 4.05). The seat top is therefore the circle arc; the teardrop only adds two side wedges. Phase C uses the same construction, so the coupon result transfers.
- With 20 g product the front-seam torsion check (front_seam_max) is not modelled; it stays a physical test.

## Next steps

1. Decide on F1-F4 (F5 is decided and built). F6: at assembly, check the potting position along the cell and the 0.98 bottom gap.
2. Phase B: done (R1 applied 19 November 2026). Still to record: insert type, bearing land / seal diameters, date and spool.
3. Done (19 November 2026): `export_print_meshes.py` exported the print files. The insert length is a guess (`insert_length` 4, "m3-4.0mm-20" read as 4 long); the pilot depth 7 fits a 4 and a 6 mm insert, so the printed parts do not depend on the guess.
   Export check: every mesh is closed (the script now welds the per-face vertices of the Fusion mesh and stops on an open edge), PrusaSlicer reports manifold, and all three plates slice on the MK4 profile (0.20 STRUCTURAL, Generic PLA, 3 perimeters, no support): body 2 h 09, 41 g; door 3 h 30, 86 g; small parts 1 h 34, 24 g.
   The door has one closed internal void: the tube bore (dia 6, 150 long), as designed.
4. First print: body and one door. Check the hinge against the former H1 criteria (0-50 deg by hand after tightening, no rubbing, no play, tube-lip gap, access) before the second door.
