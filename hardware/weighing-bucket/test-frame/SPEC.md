# Weighing Bucket - test frame specification

Revision 2 · 25 November 2026 · Units: mm unless stated otherwise

## 1. Purpose and status

This document specifies a test frame for one weighing bucket.
The frame holds the bucket by the fixed M5 end of the load cell and holds one package below the bucket.
It is a test bench, not the machine frame.
The bucket itself is specified in `../weighing-bucket-design-specification.md` (Revision 7 with "Bracket revision 2"); this document does not change the bucket.
This document is the handoff for a Fusion 360 MCP modelling session.
No frame part is modelled, cut or printed yet.

The design interview of 20 November 2026 produced the decisions in section 12.
Revision 2 (25 November 2026) records the answer to Q21: the back wall is 70 higher and has two M5 holes for a later spout arm.
The review page with drawings to scale is [`../decisions/testframe-concepten.md`](../decisions/testframe-concepten.md).
The drawings on that page use the Phase C geometry with a schematic bracket and servo; they are not CAD.

Status labels are the same as in the bucket specification:

- **Agreed:** explicitly accepted by the user.
- **Provisional:** accepted starting value, subject to testing.
- **Suggested:** starting point introduced in this specification, accepted as part of the summary of 20 November 2026; check in CAD.
- **Unresolved:** must be determined before release; do not invent a verified dimension.

Guiding principle (Agreed): keep the frame as simple as possible.
Do not add mechanisms, adjustments or parts that the tests below do not need.

## 2. Tests the frame must support

| Test group | Tests (bucket specification, section 8) | Status |
|---|---|---|
| Weighing | Known masses, repeatability, drift, servo and cable influence, corner test | Agreed |
| Mechanism | Full travel 0-45° (up to 50°), intermediate angles, front seam with 20 g, cycling | Agreed |
| Discharge into a package | Slot discharge, product release, package capture, for package A and the tray | Agreed |
| Feed with the spout | Not supported now. Only the two M5 holes for a later spout arm (Q21) | Agreed |

## 3. Requirements and agreed architecture

| Item | Requirement / decision | Status |
|---|---|---|
| Role | Separate test bench for one bucket. The printed M5 block is a separate part with a fixed interface, so that it can be used again in a later machine frame | Agreed |
| Construction | Plate frame: base plate, back wall and two side walls. The front (+X) is open. The side walls are low at the front, so the doors and the seam stay visible | Agreed |
| Material, laser parts | Plywood (multiplex), 6 mm, for every laser part | Agreed |
| Material, printed parts | PLA for the M5 block, risers and cable clip; TPU for the feet | Agreed |
| Laser cutter | FLUX HEXA, bed 730 × 410 | Agreed |
| Printer | Prusa MK4, 0.4 nozzle, same print setup as the bucket (bucket specification, section 11) | Agreed |
| Joints | Tab-and-slot, glued | Agreed |
| Slot fit | From a kerf coupon cut from the same sheet before the frame (section 7) | Agreed |
| Load-cell mount | Printed M5 block on the back wall, below the fixed M5 end of the cell; M5 through-bolts with nuts | Agreed |
| Package holding | No platform and no rails. Each package stands on its own printed riser on the base plate. The riser has two side rims and a rear stop and is open at the front. The user pushes the package in until it touches the rear stop | Agreed |
| Package gap | No adjustment in the frame. One riser per package per gap. A different gap is a different riser | Agreed |
| Riser location | Two printed pins under each riser go into two holes in the base plate | Agreed |
| Overload stop | None. Support the bucket by hand when you tighten screws on the weighed assembly | Agreed |
| Clearance | Nothing of the frame comes within `frame_clearance` of the weighed assembly, or within `door_tip_clearance` of the doors over 0-50°. The load cell is the only connection | Agreed |
| Electronics | Boards stay beside the frame; no electronics plate | Agreed |
| Servo cable | Relaxed loop from the bracket to a printed cable clip at the fixed M5 end | Agreed |
| Feet | Four printed TPU feet; no levelling feet. Check level on the band top of the bucket; use a shim if necessary | Agreed |
| Identification | Engraved ID on every laser part and every printed part, as for the bucket | Suggested |
| Spout mount | No spout arm now. The back wall is 70 higher than in Revision 1 and has two M5 holes near the top, at Y = ±25, for a spout arm that is designed later. The spout must stay mechanically separate from the weighed assembly | Agreed (Q21, 25 November 2026) |

## 4. Coordinates and interfaces to the bucket

Use the bucket coordinate system (bucket specification, section 3).
Origin at the centre of the closed V seam, on the product face (Z = 0).
X along the cavity; the negative-X end is the rear (actuator, load-cell) end.
Z points upward.

The frame takes its interface geometry from the bucket model through Fusion Derive (section 9).
Do not type these values into the frame model; they are listed here for orientation only (Phase C, 20 November 2026):

| Item | Value | Source parameter |
|---|---|---|
| Load cell, axis | Along X, on Y = 0 | Bucket specification, section 5 |
| Load cell, free (M4) end | X = -93.8 | `loadcell_x_free` |
| Load cell, fixed (M5) end | X = -173.8 | `loadcell_x_free + loadcell_length` |
| Fixed M5 holes | X = -168.8 and -153.8 (5 from the end, pitch 15), vertical, tapped through | `loadcell_end_offset`, `loadcell_fixed_pitch` |
| Load cell, centre height | Z = 92.0; bottom face Z = 85.6 | `loadcell_z`, `loadcell_height` |
| Potting at the sensing section | 1.075 per face, 17 long, centred on the cell (X -142.3 to -125.3); position along the cell not yet checked | `loadcell_potting_*` |
| Package mouth | Z = -`package_gap` = -70 | `package_gap` |
| Lowest door tip | Z ≈ -31 at 45° | Bucket specification, section 3 |

**Mandatory rule:** nothing of the frame may touch the cell between the fixed-end mounting pad and the free end.
The M5 block touches only the fixed end, under the two M5 holes.

## 5. Named parameters

Use named user parameters and expressions.
Keep fit values separate from nominal dimensions.

| Parameter | Initial value / expression | Status / meaning |
|---|---|---|
| sheet_t | 6 mm | Agreed; nominal plywood thickness. Measure the actual sheet with a caliper and record it |
| sheet_t_measured | To measure | Unresolved; caliper value of the actual sheet, at several points |
| slot_width | From the kerf coupon | Unresolved; DXF slot width that gives a good glued fit |
| tab_length | 20 mm | Suggested; length of each tab along the edge |
| tab_pitch | 60 mm | Suggested; maximum distance between tab centres |
| pin_hole_dia | From the kerf coupon | Unresolved; DXF hole diameter for the riser pins |
| sheet_max_x / sheet_max_y | 730 / 410 mm | Agreed; FLUX HEXA bed |
| sheet_margin | 5 mm | Suggested; every laser part must fit inside the bed minus this margin |
| frame_clearance | 5 mm | Agreed; minimum distance between any frame part and the weighed assembly |
| door_tip_clearance | 10 mm | Agreed; minimum distance between any frame part and the doors, over 0-50° |
| door_check_max | 50 deg | Agreed; upper end of the clearance check |
| base_top_z | -135 mm | Suggested; top face of the base plate. Package A stands without a riser at gap 90 |
| back_wall_gap | 16 mm | Suggested; X distance from the fixed end of the cell to the front face of the back wall |
| back_wall_x | -(loadcell_x_free + loadcell_length + back_wall_gap) | Derived; front face of the back wall, about -189.8 |
| back_wall_top_z | 185 mm | Agreed (Q21); top edge of the back wall. 70 higher than `side_wall_rear_top_z`, for the spout arm. Back wall about 222 × 320, fits the bed |
| side_wall_rear_top_z | 115 mm | Suggested; top edge of the side walls at the rear, where they join the back wall |
| spout_hole_dia | 5.5 mm | Suggested; M5 clearance hole for the spout arm |
| spout_hole_y | 25 mm | Agreed (Q21); the two spout holes are at Y = ±`spout_hole_y` |
| spout_hole_z | back_wall_top_z - 17 | Suggested; hole centre height, about Z = 168 |
| side_wall_inner_y | 105 mm | Suggested; inner face of each side wall, at Y = ±105. Check against the doors at 50° with `door_tip_clearance` |
| side_wall_front_z | -60 mm | Suggested; top edge of the low front part of the side walls |
| base_front_x | 100 mm | Suggested; front edge of the base plate and of the side walls |
| m5_block_margin | 5 mm | Suggested; distance from the inner M5 hole centre to the front face of the M5 block. Keeps 6.5 to the potting |
| m5_block_front_x | -(loadcell_x_free + loadcell_length - loadcell_end_offset - loadcell_fixed_pitch - m5_block_margin) | Derived; front face of the M5 block (about -148.8) |
| m5_pad_height | 1 mm | Suggested; raised pad under the fixed end, so that the rest of the block stays clear of the cell |
| m5_engagement_min | 7.5 mm | Suggested; minimum thread length of each M5 screw in the cell (1.5 × d) |
| riser_floor_z_A | -package_gap - package_A_height | Derived; floor of the package A riser (-115 at gap 70) |
| riser_floor_z_B | -package_gap - package_B_height | Derived; floor of the tray riser (-100 at gap 70) |
| riser_h_A / riser_h_B | riser_floor_z - base_top_z | Derived; 20 / 35 at gap 70 |
| pkg_A_bottom_length / width | 158.5 / 45.7 mm | Agreed; measured by the user |
| pkg_B_bottom_length / width | 160 / 102.5 mm | Agreed; measured by the user |
| riser_clearance | 0.5 mm | Suggested; per side, between the package bottom and the rims and the rear stop |
| riser_rim_height | 8 mm | Suggested; rim height above the riser floor |
| riser_rim_wall | 3 mm | Suggested; rim wall thickness |
| riser_pin_dia | 6 mm | Suggested; printed pin diameter |
| riser_pin_length | 5 mm | Suggested; less than `sheet_t` |
| foot_size | 20 × 20 × 5 mm | Suggested; TPU foot |

The package dimensions and `package_gap` come from the bucket design through Derive (`package_A_*`, `package_B_*`, `package_gap`).
The package heights (45 and 30) are outside dimensions of the packages; the riser holds the bottom.

## 6. Parts

### Laser parts (6 mm plywood, glued tab-and-slot)

| ID | Part | Function and main features |
|---|---|---|
| TF-BASE | Base plate | Carries everything. Slots for the back wall and the side walls. Two pin holes per riser. Foot positions engraved. Top face at `base_top_z` |
| TF-BACK | Back wall | Stands on the base plate behind the cell, front face at `back_wall_x`, top at `back_wall_top_z`. Holes for the M5 block bolts, the cable clip screws and the two spout-arm holes (`spout_hole_dia` at Y = ±`spout_hole_y`, Z = `spout_hole_z`). Above `side_wall_rear_top_z` the wall stands free. Tabs into the base plate; slots for the side walls |
| TF-SIDE-L / TF-SIDE-R | Side walls | At Y = ±`side_wall_inner_y`. Top at `side_wall_rear_top_z` at the rear, where they join the back wall; a sloped edge down to `side_wall_front_z` at the front. Tabs into the base plate and the back wall. Mirror parts |

The side walls make the frame a stiff U together with the back wall and the base plate.
They carry no other load.
The sloped edge must keep `frame_clearance` from the bracket, the servo and the body, and `door_tip_clearance` from the doors.

Engrave each part with its ID, `sheet_t` and the date, on a face that is visible after assembly and is not a glue face.

### Printed parts

| ID | Part | Material | Function and main features |
|---|---|---|---|
| TF-M5BLOCK | Load-cell mount | PLA | Bolted to the front face of the back wall with 2 × M5 through-bolts and nuts (or M5 inserts in the block). Raised pad (`m5_pad_height`) under the fixed end of the cell only, from the cell end to `m5_block_front_x`. Two vertical M5 clearance holes with counterbores from below for the screws into the cell. Must clear the potting and the sensing section with at least `frame_clearance`. Load path in the print layers, as for the bracket |
| TF-RISER-A-G70 | Riser, package A, gap 70 | PLA | Floor at `riser_floor_z_A`. Two side rims and a rear stop around the measured bottom with `riser_clearance`; open at the front. Two pins into the base plate. Hollow with a few perimeters. Engraved "A G70" |
| TF-RISER-B-G70 | Riser, tray, gap 70 | PLA | As above, floor at `riser_floor_z_B`, around the tray bottom. Engraved "TRAY G70" |
| TF-CLIP | Cable clip | PLA | On the back wall, near the fixed M5 end. Holds the servo cable and the load-cell cable so that the servo cable keeps a relaxed loop up to the bracket. Fixed with M3 screws and nuts through the back wall |
| TF-FOOT (4×) | Foot | TPU | Under the four corners of the base plate. Glued or pressed into an engraved pocket |

A riser for another gap is a new print with the same construction and a new ID (for example `TF-RISER-A-G90`).
The frame does not change for another gap, as long as the riser height is at least 0 (package A up to gap 90).

### Hardware

| Hardware | Use |
|---|---|
| M5 screws, 2× | Cell fixed end to TF-M5BLOCK, from below. Length: block thickness under the counterbore + `m5_engagement_min`; the tip must stay below the top face of the cell. Confirm in CAD |
| M5 bolts and nuts (or M5 inserts), 2× | TF-M5BLOCK to TF-BACK |
| M3 screws and nuts, 2× | TF-CLIP to TF-BACK |
| M5 bolts and nuts, 2× (later) | Spout arm to TF-BACK; not part of this build |
| Wood glue | All tab-and-slot joints |

The user has M5 and M3 screws of several lengths, M5 nuts and M5 inserts.

## 7. Kerf coupon (first laser job)

Purpose: find the DXF slot width and the pin-hole diameter that fit the actual sheet with the actual laser settings.
Plywood is often not exactly 6.0 thick.
Cut the coupon from the same sheet and with the same laser settings as the frame.

1. Measure the sheet with a caliper at several points; record `sheet_t_measured`.
2. Cut one coupon plate with a row of slots, `tab_length` long, with widths `sheet_t_measured` - 0.2 to + 0.2 in steps of 0.1 (five slots).
3. On the same plate, cut a row of round holes for the riser pins: 5.9 to 6.3 in steps of 0.1.
4. Cut one tab piece from the same sheet with a tab of `sheet_t` × `tab_length`.
5. Engrave the DXF width next to each slot and hole.
6. Test each slot with the tab piece. Select the slot that gives a firm push fit that still leaves room for glue. Test each hole with a printed pin.
7. Record the selected values as `slot_width` and `pin_hole_dia` and in section 11.

Do not cut the frame before `slot_width` exists.

## 8. Clearance and load path

The load cell must carry the full weighed assembly: body, doors, linkage, servo, bracket, hardware and product.
If any frame part touches the weighed assembly, part of the weight goes through the frame and the reading is wrong.
The difference also changes from cycle to cycle, so calibration cannot remove it.

Rules:

- Every frame part stays at least `frame_clearance` (5) away from the weighed assembly.
- Every frame part stays at least `door_tip_clearance` (10) away from the doors at every angle from 0 to `door_check_max` (50°).
- The load cell has no clearance zone: its fixed end sits on TF-M5BLOCK, its free end carries the bracket. Nothing touches the cell between the pad of TF-M5BLOCK and the free end.
- The servo cable is the only other connection. It must hang in a relaxed loop.
- The package and the riser stay below the door tips with the clearance that `package_gap` gives (about 39 at 45° and gap 70).

Check these rules in CAD with a script, in the same way as `phase-c/motion_study.py`: drive the doors through 0-50° and report the minimum distance between every frame body and every weighed body.

## 9. Fusion model

1. Create a new design `WB-test-frame` in the project Biomimicry, folder "Weighing Bucket V3". Do not change the Phase C design.
2. Derive the Phase C design into it (Fusion Derive): the weighed components (BucketBody, both doors, RearBracket, ServoCrank, Link_A, Link_B, Servo, ServoHorn, PivotHardware), LoadCell and the package references; and the parameters `loadcell_x_free`, `loadcell_length`, `loadcell_z`, `loadcell_height`, `loadcell_end_offset`, `loadcell_fixed_pitch`, `loadcell_potting_*`, `package_gap`, `package_A_*`, `package_B_*` and `door_open_max`. The Phase C design is in Fusion.
3. If Derive does not carry the parameters through the MCP, use a linked component for the geometry and create the parameters by hand in one group, each with the comment "from phase-c, <date>". Report this to the user.
4. Do not use the Phase C component `Reference_FixedFrame`; TF-M5BLOCK replaces it.
5. Create the parameters of section 5. Every frame dimension refers to them.
6. Build the laser parts as flat bodies of thickness `sheet_t`, with tabs and slots from `slot_width`, `tab_length` and `tab_pitch`. Build the printed parts.
7. Write the build as a script, `test-frame/build_test_frame.py`, in the style of `phase-c/build_phase_c.py`.
8. Write the clearance check of section 8 as `test-frame/clearance_check.py`.
9. Export the laser parts as DXF (one file per part, outer contour and holes on a cut layer, IDs and labels on an engrave layer) to `test-frame/laser/`. Nest them for the 730 × 410 bed. Export the printed parts as STL and 3MF, in print orientation, to `test-frame/print/`.
10. Block the DXF export while `slot_width` or `pin_hole_dia` has no coupon result, in the same way as `export_print_meshes.py` blocks unreleased fits.

Report every place where a Suggested value in section 5 had to change, and why.

## 10. Validation

| Check | Acceptance / evidence |
|---|---|
| Laser fit | Every laser part fits the bed minus `sheet_margin`; DXF reviewed in the laser software |
| Kerf coupon | `slot_width` and `pin_hole_dia` selected and recorded (section 7) |
| Clearance in CAD | `clearance_check.py`: every frame body at least `frame_clearance` from the weighed bodies and at least `door_tip_clearance` from the doors over 0-50° |
| Potting | TF-M5BLOCK clears the potting and the sensing section; check the actual potting position on the cell at assembly |
| Squareness | After gluing, back wall square to the base plate (try square); side walls square |
| Level | Band top of the bucket level in X and Y; shim under a foot if necessary |
| Touch test | With the bucket mounted, press lightly on each frame part and on the table. The reading must not change. Then run a finger around the weighed assembly to find any contact |
| Cable | Move the servo cable loop by hand. Record the change in the reading |
| Package position | Both packages sit centred under the seam in X and Y when pushed against the rear stop; measure the offset |
| Package gap | Mouth at Z = -`package_gap` within 1 mm; measure from the closed seam |

## 11. Open items

**Measure (user):** `sheet_t_measured`; the potting position along the actual cell.

**Kerf coupon:** `slot_width`, `pin_hole_dia`.

**Resolve in CAD:** the exact shape of the sloped edge of the side walls; M5 screw lengths; the TF-M5BLOCK thickness and bolt pattern; the cable-clip position; the foot positions.

**Later:** the spout arm and the spout holder (Q21; the two holes exist); risers for other gaps; any change after the touch test.

**Out of scope:** the machine frame, the spout arm and the spout holder, an electronics mount, an overload stop.

## 12. Decision record (interview of 20 November 2026)

| Ref | Question | Decision |
|---|---|---|
| TQ1 | Which tests must the frame support? | Weighing, mechanism and discharge into a package; hold both packages. Spout: see TQ21 |
| TQ2 | Does a frame or M5 mount exist? | No. Make it from laser-cut plywood and printed parts |
| TQ3 | Test bench or first step to the machine? | Test bench; the M5 block is a separate, reusable part |
| TQ4 | Construction principle | Plate frame (base plate, back wall, two side walls), chosen after drawings of three concepts |
| TQ5 | Laser and material | FLUX HEXA (730 × 410); plywood; thickness as a parameter |
| TQ6 | M5 hardware | M5 screws of several lengths, nuts and inserts available; through-bolts for the M5 block |
| TQ7 | Output | A separate specification in a subdirectory |
| TQ9 | Sheet thickness per part | 6 mm for every laser part |
| TQ10 | Joints | Tab-and-slot, glued |
| TQ11 | Bottom of the packages | Measured: tray 160 × 102.5, package A 158.5 × 45.7 |
| TQ12 | Package gap adjustment | No adjustment in the frame; one fixed riser per package per gap; base plate low enough for gap 90 |
| TQ13 | Package exchange | As simple as possible: push the package in from the front onto the riser |
| TQ14 | Overload stop | None. A fixed printed stop cannot work (the cell deflects only a few tenths of a mm at full load); an adjusting screw was offered and rejected |
| TQ15 | Clearance | 5 mm from the weighed assembly, 10 mm from the doors over 0-50°; checked by script |
| TQ16 | Electronics | Boards beside the frame; cable clip at the fixed end |
| TQ17 | Feet | Four TPU feet, no levelling |
| TQ18 | Fusion | Derive from the Phase C design (it is in Fusion) |
| TQ19 | Directory | `test-frame/` with this file, `laser/` and `print/` |
| TQ20 | Slot fit | Kerf coupon first |
| TQ21 | Spout mount | Back wall 70 higher, two M5 holes near the top at Y = ±25; the spout arm is designed later (answer of 25 November 2026; replaces "nothing now") |
| TQ22 | Risers | Printed PLA, hollow, two pins into the base plate |

TQ8 was a fact (the laser cutter model) and is recorded in TQ5.

## 13. Restart prompt - test frame modelling session

> Use `test-frame/test-frame-specification.md` (Revision 2) to model the test frame for one weighing bucket in Fusion 360 through MCP. Create a new design `WB-test-frame`; do not change the Phase C design. Derive the weighed Phase C components, the load cell, the package references and the listed parameters (section 9). Build the frame parametrically from section 5: a glued tab-and-slot plate frame of 6 mm plywood (base plate, back wall with two M5 holes for a later spout arm, two side walls, open front), a printed M5 block under the fixed end of the load cell, two printed risers (package A and tray, gap 70) with rims, a rear stop and locating pins, a printed cable clip and four TPU feet. Keep the frame at least 5 mm from the weighed assembly and 10 mm from the doors over 0-50°, and nothing may touch the load cell except the M5 pad; write `clearance_check.py` and report the minimum distances. Keep it simple: no overload stop, no spout arm, no electronics plate, no height adjustment. `slot_width` and `pin_hole_dia` come from the kerf coupon; until then, export the coupon DXF only. Save native CAD, a build script, DXF per laser part and oriented print meshes, and report every Suggested value that changed.
