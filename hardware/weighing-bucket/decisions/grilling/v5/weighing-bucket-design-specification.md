# Weighing Bucket - Fusion 360 design specification

Revision 6 · 18 November 2026 · Units: mm unless stated otherwise

## 0. Revision 6 change summary

Revision 6 records the results of a review of Revision 5 on 18 November 2026.
It corrects one error that blocked Phase A and settles eight open points.
Read this section first if you know Revision 5.

| Topic | Revision 5 | Revision 6 |
|---|---|---|
| Door print orientation | Plate flat, product face down | Plate flat, **outer face down**; product face is the top surface. Revision 5 was wrong: the cheeks stand on the product side and cannot print into the bed |
| Hinge axis | On the product-face line at Y = ±80, Z = 80 | 3.6 mm from the product face, toward the cavity: Y = ±77.45, Z = 82.55 |
| Door top edge | Sharp edge at the band corner | Hollow hinge tube Ø 12 (bore about Ø 6) along the full door length; bearings in the tube ends |
| Door-band junction | Not defined | Hollow lip on the band and round cut-outs in the band end walls, concentric with the axis; constant gap 0.5 |
| Door stiffness | "Add an external rib if needed" | The hinge tube is the torsion tube; front seam at most 1.0 mm total with 20 g |
| R1-H coupon | "Same distance to the bed" (no value) | Short hinge-tube stubs: Ø 12, axis 6.0 above the bed, length 5.0 |
| cavity_length | 160 | 150 (7.5 mm margin per end for the tray) |
| package_gap | 50 | 70 |
| Slide angle test | Optional, related to 45° | Mandatory; criterion ≤ 60°; first measurement passed (45-59°) |
| Control logic | Not defined | Separate software specification; this document lists the inputs (section 8) |
| Load-cell orientation | Not defined | Along X, on Y = 0, behind the bucket, at band height; servo below the cell on the same bracket |

The user explicitly accepted each of these changes.
Section 13 lists the decision record.
The Revision 5 change summary is in `design-decisions/grilling/v4/weighing-bucket-design-specification.md`.

## 1. Purpose and handoff status

Design one predominantly 3D-printed weighing bucket for fragile microgreens and vertically farmed herbs.
A load cell measures the bucket assembly.
One servo opens two doors that together form the V-shaped bottom of the bucket.
Each door has a hollow hinge tube along its top edge; the bearings sit in the ends of that tube.
The doors discharge into a package or tray below.
The design must serve more than one package size without a separate funnel.
This document is the handoff for modelling through Fusion 360 MCP in a later session.
No CAD model, motion simulation, structural validation or physical release test has yet been completed.
One physical test has been done: a first slide-angle measurement (section 8).

Status labels used below:

- **Agreed:** explicitly accepted by the user or supplied hardware information.
- **Provisional:** accepted starting geometry, subject to testing.
- **Suggested:** implementation starting point introduced in this specification, not a separately approved requirement.
- **Unresolved:** must be determined during modelling or before print release; do not silently invent a verified dimension.

The user requested a separate fit-test phase before complete bucket modelling.
Execute Phase A (section 11) first, record physical results in Phase B, then finalize this specification for a separate Phase C modelling session.
Do not treat untested coupon dimensions as validated production fits.
Continue from these decisions rather than repeating the design interview.
Routine geometric details may be developed in CAD.
Flag any change to the agreed architecture.

## 2. Requirements and agreed architecture

| Item | Requirement / decision | Status |
|---|---|---|
| Product | Delicate microgreens and herbs; typical stems about 30 mm | Agreed |
| Batch, existing package | Final package acceptance 11-15 g; initial target 13 g; eventual target as close to 11 g as reliable operation permits | Agreed |
| Batch, tray | Mass per tray unknown; design mass 20 g | Suggested |
| Feed | Slow continuous stream, potentially clumped; no upstream stop or holding stage in this prototype | Agreed |
| Priority | Reliability before speed; prompt closure desirable, timing unverified | Agreed |
| Power-off behaviour | Powered servo closure accepted; no guaranteed closure on power loss | Agreed |
| Overweight | Manual intervention; no excess-removal mechanism | Agreed |
| Loose volume | Approximately 13 g of tuinkers (garden cress) occupies 145 × 95 × 45 mm, approximately 620 mL, packed as loosely as possible; 13 g fits the actual package with tighter packing | User measured; other crops unresolved |
| Slide angle | Tuinkers (3 g tuft) on printed PLA slid at 45, 55, 53, 55, 49 and 59°; mean 53°, maximum 59° | User measured; first measurement |
| Package A | 175 × 60 clear internal mouth, 45 deep, tapered toward the bottom, bottom dimensions unknown | Agreed |
| Package B (tray) | 105 × 165 × 30; the largest package form | Agreed |
| Inlet | Near-square upper opening receiving a round feed spout | Agreed |
| Feed spout | Diameter to follow bucket design; mechanically independent of weighing assembly | Agreed concept; dimensions unresolved |
| Bucket form | Straight body band; the two doors form the V-shaped lower cavity ("clamshell") | Agreed |
| Doors | Two identical flat plates; hinge axes parallel to X near the top of the V; each door carries two triangular end cheeks and a hollow hinge tube along its top edge | Agreed (tube: Suggested dimensions) |
| Door print orientation | Plate flat on the bed, **outer face down**; cheeks and hinge tube point upward; product face is the top surface | Agreed (Revision 6) |
| Door-band junction | Concentric with the hinge axis: band lip and end-wall cut-outs around the tube with a constant gap | Agreed principle; dimensions Suggested |
| Outlet / slot | No fixed outlet; the door opening angle sets the slot width; maximum useful slot about 105 mm; full opening for complete emptying | Agreed concept; bridging untested |
| Funnel | No funnel; the software selects the opening angle per package | Agreed |
| Actuation | One external servo, crank and two connecting links, at one end | Agreed concept; linkage geometry unresolved |
| Opening | 0° to 45° door rotation; the linkage must hold intermediate angles, not only the end positions | Agreed |
| Closure | Simple meeting line at the V seam and at the cheek seams; no gasket or overlapping lip | Agreed |
| Front seam | At most 1.0 mm total at the front end of the V seam with 20 g product, door driven at the rear only | Agreed (Revision 6) |
| Bearings | Four total, two per door, in the ends of the hinge tubes; removable M3 pivots | Agreed |
| Bearing arrangement | Bearing seated in the door; outer race rotates with the door; stationary M3 screw clamps the inner race into an insert in the body | Agreed (see section 6 for a feasibility flag) |
| Weighed assembly | Body, doors, linkage, servo and rear bracket all on measured side | Agreed |
| Load-cell mounting | Cell along X, on Y = 0, behind the rear end, at band height; one rear bracket on the free end; servo below the cell on the same bracket; fixed frame outside weighed assembly | Agreed (Revision 6) |
| Centre of mass | Empty measured hardware within ±10 mm of Y = 0 | Suggested |
| Manufacture | PLA, minimize supports and part count; body separate from flat-printed doors | Agreed |
| Printer | Prusa MK4 | Agreed |
| Nozzle | 0.4 mm | Agreed |
| Test pieces | Printed identification and tested dimension on every piece; matching IDs on assembly pieces | Agreed |
| Prototype scope | Food-contact qualification and washing requirements deferred | Agreed |
| Control logic | Separate software specification, written later; section 8 lists its inputs | Agreed (Revision 6) |

## 3. Coordinates and envelope

Use X along the 150 mm cavity length and both hinge axes.
Use Y across the cavity.
Z points upward.
Place the origin at the centre of the closed V seam, on the inner (product) surface of the closed doors (Z = 0).
The negative-X end is the rear / actuator end.
This coordinate choice is a suggested convention, not an additional user constraint.

Nominal internal geometry with `door_slope` = 45°:

- Closed V seam: line at Y = 0, Z = 0, from X = −75 to X = +75.
- Product-face lines meet the band side walls at Y = ±80, Z = 80.
- Hinge axes: Y = ±77.45, Z = 82.55, parallel to X. This is 3.6 mm from the product-face line, toward the cavity (section 6).
- Door product faces: flat planes from the hinge tube down to the seam. The slant length from the band corner to the seam is 80 / cos(45°) ≈ 113.1.
- Hinge tubes: Ø 12 around each axis, along the full door length between the cheeks. Each tube protrudes up to about 9 mm into the cavity at the top of the V.
- Cavity length between the inner cheek faces: 150.
- Band: straight vertical walls from Z = 80 to Z = 100. Internal Y width 160.
- Band internal X length: `cavity_length − 2 × (wall_thickness + cheek_clearance)` = 144.2. The band end walls stand inside the cheeks, so that each cheek can slide along the outer face of a band end wall. The resulting step at Z = 80 faces downward, so the cavity widens downward and the step does not hold product.
- Package mouths: centred below the seam. The nominal mouth plane is at Z = −`package_gap` = −70.

Door tip position, calculated about the offset axis (Y = ±77.45, Z = 82.55):

| Door angle | Slot width at the tips | Tip Z (lowest point) | Clearance to the mouth at Z = −70 | Use |
|---|---|---|---|---|
| 0° | 0.5 (seam gap) | 0 | 70 | Closed |
| ≈ 18.4° | 60 | ≈ −20 | ≈ 50 | Package A mouth width |
| ≈ 30.4° | 105 | ≈ −28 | ≈ 42 | Tray width |
| 45° | ≈ 162 | ≈ −31 | ≈ 39 | Full opening, door plate vertical |

The slot width is a geometric value at the door tips only.
It does not guarantee that falling greens stay inside the package.
Loose product can heap above the package mouth (about 25 mm on average for 20 g in the tray, estimated from the loose density).
With `package_gap` = 70 the door tips stay clear of such a heap.
The user chose not to run a heap test now; revisit `package_gap` if the tips touch the heap in the product trial.

Ideal internal volume: V-section 0.5 × 160 × 80 × 150 = 960,000 mm³, plus band 144.2 × 160 × 20 ≈ 461,000 mm³, minus about 25,000 mm³ for the two hinge tubes, total **≈ 1.40 L**.
At the measured loose density of tuinkers (13 g in about 620 mL), the bucket filled to the rim holds about **29 g**.
The 20 g design mass occupies about 950 mL, about **68 %** of the volume.
These figures do not establish loose capacity for other crops or release reliability.

Package volumes for reference: package A rectangular upper bound 175 × 60 × 45 = **472.5 mL** (actual volume smaller due to taper); tray 105 × 165 × 30 = **519.75 mL**.
The tray length (165) is 15 mm longer than the cavity (150): 7.5 mm alignment margin per end.
The user confirmed that 13 g fits package A with tighter packing than the loose sample.
That confirmation does not establish that gravity discharge alone achieves that packing, or that 15 g or 20 g fit.
No packing mechanism is added to this prototype.

## 4. Named Fusion parameters

Use named user parameters and expressions rather than scattered numeric dimensions.
Fixed hardware sizes and tunable print-fit allowances must remain separate.

| Parameter | Initial value / expression | Status / meaning |
|---|---|---|
| cavity_length | 150 mm | Provisional; internal X between cheek faces |
| cavity_width | 160 mm | Provisional; internal Y at the band |
| door_slope | 45 deg | Provisional; angle of each door face above horizontal; first slide test supports 45° |
| v_height | (cavity_width / 2) * tan(door_slope) | Derived; 80 at 45° |
| door_slant | (cavity_width / 2) / cos(door_slope) | Derived; 113.1 at 45° |
| band_height | 20 mm | Provisional |
| body_height | v_height + band_height | Derived |
| band_inner_length | cavity_length - 2 * (wall_thickness + cheek_clearance) | Derived; 144.2 nominal |
| wall_thickness | 2.4 mm | Suggested; tune to perimeter strategy |
| door_thickness | 2.4 mm | Suggested |
| cheek_thickness | 2.4 mm | Suggested |
| cheek_overlap | 15 mm | Suggested; height the cheek extends above Z = 80 along the band |
| cheek_clearance | 0.5 mm | Suggested; sliding gap between cheek and band end wall |
| door_centre_gap | 0.5 mm | Suggested TOTAL closed gap at the V seam and at the cheek butt seam |
| front_seam_max | 1.0 mm | Agreed; maximum total V-seam gap at the front end with 20 g |
| knuckle_axis_height | 6.0 mm | Agreed test value; axis height above the bed in the door print (bearing radius 4.0 + 2.0 floor) |
| hinge_axis_offset | knuckle_axis_height - door_thickness | Derived; 3.6; axis distance from the product-face plane, toward the cavity |
| hinge_tube_od | 12 mm | Suggested; equals 2 × knuckle_axis_height, so the tube touches the bed |
| hinge_tube_bore | 6 mm | Suggested; hollow core between the bearing seats |
| hinge_gap | 0.5 mm | Suggested; constant radial gap between the tube and the band lip / end-wall cut-out |
| knuckle_length | 5.0 mm | Agreed test value; bearing width 4.0 + shoulder 1.0 |
| bearing_shoulder | 1.0 mm | Agreed test value; axial retention on one side of the outer race |
| seat_chamfer | 0.4 mm × 45° | Agreed test value; entry chamfer of the bearing seat |
| moving_clearance | 0.4 mm | Suggested local separation, not a universal fit |
| door_open_max | 45 deg | Agreed nominal full opening; up to about 50 deg if clearance allows |
| slot_angle_A | about 18.4 deg | Derived starting value for package A; set in software |
| slot_angle_B | about 30.4 deg | Derived starting value for the tray; set in software |
| package_A_length / width / height | 175 / 60 / 45 mm | Agreed |
| package_B_length / width / height | 165 / 105 / 30 mm | Agreed |
| package_gap | 70 mm | Provisional; from the closed seam (Z = 0) to the package mouth |
| design_mass_B | 20 g | Suggested |
| slide_angle_max | 60 deg | Agreed acceptance criterion for the slide test |
| cg_y_tolerance | 10 mm | Suggested; empty measured hardware centre of mass from Y = 0 |
| bearing_od / bearing_id / bearing_width | 8 / 3 / 4 mm | Agreed hardware |
| bearing_seat_dia | To select in Phase B | Nominal CAD seat diameter, chosen from the coupon |
| bearing_seat_profile | flat-top or crush-rib | To select in Phase B |
| insert_pilot_dia | To select in Phase B | From the series 3.90-4.40 |
| insert_pilot_depth | 7 mm | Suggested for a 6 mm long insert |
| m3_clearance_dia | To select in Phase B | From the series 3.10-3.40 |
| loadcell_length / width / height | 80 / 12.75 / 12.75 mm | User supplied |
| loadcell_fixed_pitch / measured_pitch | 15 / 15 mm | User supplied |
| loadcell_end_offset | 5 mm | Typical value from supplier drawings; verify on the actual cell |
| servo_body_length / width / height | 40 / 20 / 40.45 mm | Reseller drawing (section 5) |
| servo_ear_span | 54.44 mm | Reseller drawing |
| servo_hole_pitch_length / width | 48.6 / 9.8 mm | Reseller drawing |
| servo_shaft_to_far_hole | 34.45 mm | Reseller drawing |
| servo_ear_thickness | To measure | Unresolved |

Add parameters for crank radii, link lengths, servo shaft position, mounting-hole coordinates, inner-race spacers and load-cell spacers as these are resolved.
Do not populate unknown hardware positions with unexplained guesses.
Label optional placeholder geometry visibly as PROVISIONAL.

## 5. Hardware interfaces

### Load cell

User supplied: 1 kg capacity; body 80 × 12.75 × 12.75; fixed end has M5 holes at 15 spacing; measured end has M4 holes at 15 spacing.

Three supplier drawings for this cell format (TAL220, Adafruit 4540, AMOWELL AM31A) agree on these typical values:

- 5 mm from each body end to the first hole centre; 15 mm pitch; 40 mm between the two inner holes.
- Holes tapped through the full 12.7 mm, in the faces that take the load.
- Twin-bore sensing section at the centre, inside the 40 mm span, bored through the side faces.
- The M5 end is the cable end and attaches to the fixed frame.
- An arrow on the side gives the load direction on the M4 (free) end.

These are typical values, not measurements of the user's cell.
Measure the 5 / 15 / 40 pattern and the arrow direction on the actual cell before final mounting features.

Orientation (agreed): the long axis of the cell lies along X, on Y = 0, behind the rear (−X) end of the bucket, at band height.
The fixed M5 end points away from the bucket.
The free M4 end carries the rear bracket.
The servo hangs below the cell on the same bracket, so all moving parts stay on the measured side.
Reason: a twin-bore bar cell tolerates a load in line with its long axis, even at a distance, but not a load beside the axis (torsion).
With the cell along Y or beside the bucket, the centre of mass would sit about 100 mm beside the cell axis.

Centre of mass: keep the empty measured hardware within `cg_y_tolerance` (±10 mm) of Y = 0.
A small static offset is a constant error that calibration removes; it does not need to be zero.
The varying part is where the product lands in each cycle; the corner test in section 8 measures that error.

Scope ends at the fixed M5 load-cell interface.
Designing the surrounding frame or its bracket is deferred.
Threaded inserts in printed parts do not change the existing load-cell thread sizes.

Use raised mounting pads / spacers as required to clear the sensing portion.
Nothing may bridge fixed and moving ends.
The feed spout, package and surrounding structure must not touch the weighed assembly during measurement.
Route the servo cable with a relaxed loop and strain relief so cable force does not dominate the signal.

Account for the mass of all measured-side parts plus product.
Estimated measured mass: about 400 g (body, two doors of about 90 g each including the hinge tubes, servo 56 g, linkage, bracket, hardware).
The centre of mass sits about 100-130 mm in front of the free end of the cell.
That bending moment is comparable to 1 kg at about 55 mm; check it against the overload specification of the cell.
A mechanical overload stop is a cheap safeguard during assembly.
A 1 kg rated cell does not establish measurement resolution, permitted bending moment, dynamic overload margin or eccentric-load performance.
These remain to be checked.
This specification promises no gram-level accuracy.

### Servo

User owns TIANKONGRC / Tiankonrc TD-8130MG, nominal 30 kg·cm class, 180° model.
The user saved a reseller datasheet (EtechRobot ETR 255) at `Datasheets/TD-8130MG-Servo-Motor-30Kg-Datasheet.pdf`.
Its dimensioned drawing gives:

| Dimension | Value | Note |
|---|---|---|
| Body | 40.0 × 20 × 40.45 | Side view gives 40.45 height |
| Span over the ears | 54.44 | |
| Hole centres along the length | 48.6 | |
| Hole centres across the width | 9.8 | |
| Shaft centre to the far hole centre | 34.45 | Shaft is about 9.9 from the near body end |
| 21.65 | Side view; probably from the bottom to the ear | Reference unclear |
| Spline | 25T, diameter 5.9 | Spec table |
| Mass | 56 g ± 5 % | Spec table |
| Pulse range | 500-2500 µs for 180° ± 3° | Spec table |

The photo on the datasheet shows a "360°" label, while the table says 180°.
The drawing is from a reseller, not from the manufacturer.
Measure the ear thickness, the reference of the 21.65 dimension, the spline height and the supplied horn hole pattern with a caliper before final mount design.

Use a supplied horn as the spline interface; attach the printed crank to it.
Do not design an assumed printed spline.
Keep the servo mount adjustable or replaceable where practical.
Do not rely on the marketed stall torque as continuous usable torque.
Final control endpoints must prevent driving against stops.
The required door torque is low: an estimated 0.3-0.4 kg·cm per door from door and product mass.
The linkage still needs its own check for leverage over the full range.

### Bearings, screws and inserts

| Hardware | User inventory / dimension | Intended use |
|---|---|---|
| Bearings | 3 ID × 8 OD × 4 wide; four available | Two per door, in the hinge-tube ends |
| M3 screws | Socket head, head height 3, head diameter 5 (user measured); fully threaded; lengths 6, 8, 10, 12, 16, 18, 20, 25, 30, 35, 40 | Door pivots, linkage and stationary attachments |
| M3 nuts | Available | Optional |
| M3 washers | OD 8.75, thickness 0.91 | **Not usable in the bearing stack**: larger than the bearing, they would contact the outer race and seals |
| M3 inserts | Heat-set, 5 OD × 6 long; installed by hand with a soldering iron | Primary printed stationary joints |
| M4 inserts | 6 OD × 8 long | Optional bracket joints |
| M5 inserts | 7 OD × 9.5 long | Optional frame-side printed joints |
| Inner-race spacers | Printed PLA for the coupon; metal shims 3 × 5 × 0.5 to order for the final build | PLA creeps under permanent clamp load |

The insert brand is not known.
Manufacturer pilot guidance for 5 mm OD M3 heat-set inserts is commonly near 4.0 mm; the coupon series is centred there (section 11).
Provide installation access, adequate surrounding material and depth beyond the insert.
Do not place inserts in thin walls without bosses.
For hand installation, add a short entry chamfer and consider a small printed guide to keep the insert straight.
M4/M5 screw availability is unconfirmed.

Bearing stack principle (agreed): the bearing outer race sits in the end of the door's hinge tube and rotates with it.
The inner race is clamped between two spacers on a stationary M3 screw.
The screw threads into an insert in a fixed body feature.
Nothing rotates on the screw, so the fully threaded screw is acceptable as a locating pin and does not act as a journal.
The screw head and spacers must contact the inner race only, never the outer race or the seals.
Measure the inner race land diameter and the seal inner diameter on the actual bearing; the spacer OD must stay below the seal inner diameter.
A typical stack is head → spacer → inner race → spacer → insert face; an M3 × 12 is a likely length, to confirm in CAD.
Screw tightening must clamp only this stationary stack, never the moving door.
Preserve access for removing each door.

## 6. Mechanical layout and motion requirements

Body: one printed part.
It is the straight band, plus integral features: the hollow lips around the hinge tubes, the round cut-outs in the band end walls, the hinge bosses for the four pivots, the rear load-cell bracket interface and the servo mount if integrated.
The band has no taper.
Below the band the body has no product-contact surface.
Prefer integrated bosses over separate brackets when they print cleanly and remain serviceable.

Doors: two identical parts.
Each door is a flat plate with two triangular cheeks, one at each X end, and a hollow hinge tube along its top edge.
The plate forms one side of the V.
The cheeks close the triangular ends of the cavity.
Each cheek extends `cheek_overlap` above Z = 80 and slides along the outer face of a band end wall with `cheek_clearance`.
Because the doors rotate about X, each cheek moves in its own plane, so the sliding gap stays constant.
The two cheeks at one end meet at Y = 0 in a butt seam with `door_centre_gap`.
They do not overlap each other; an overlap would shear stems like scissors, and it would make the doors mirror parts.
The operating arm, stops and any ribs are outside the product cavity.
Product faces remain smooth.

Door print orientation (corrected in Revision 6): print each door with the plate flat on the bed and the **outer face down**.
The cheeks stand on the product side of the plate, so they print upward as vertical walls without support (about 70 mm high).
The hinge tube lies on the bed along the top edge of the plate; its outer surface touches the bed.
The product face becomes the top surface of the print.
Revision 5 said "product face down"; that is not possible, because the cheeks would have to go into the bed.
The door plate (about 150 × 113) with cheeks fits the MK4 bed (250 × 210); confirm the footprint including the tube ends.

Hinge geometry:

- The bearing seat is a horizontal hole in the print. Its axis must be at least the bearing radius plus a floor above the bed: 4.0 + 2.0 = `knuckle_axis_height` = 6.0. The product face is at 2.4 above the bed, so the axis lies `hinge_axis_offset` = 3.6 from the product-face plane, toward the cavity.
- An axis at that position moves a plain door top edge by about 2.5 mm up and 1 mm out over 45°. Revision 6 therefore makes the top edge a hollow tube concentric with the axis (`hinge_tube_od` 12, `hinge_tube_bore` about 6). The tube rotates in place.
- The band side wall ends in a hollow lip that wraps the outer side of the tube with `hinge_gap` 0.5. The band end walls get round cut-outs around the tube ends with the same gap. The gap stays constant over the full travel, so no closing line forms at the door top edge.
- The lip must not reach the plate in any position: the plate leaves the tube on its lower side and swings 45° outward. Keep at least 10° of angular clearance between the end of the lip and the plate at `door_open_max`.
- Product slides from the band face over the convex tube onto the plate. The tube costs about 2 % of the cavity volume.
- The bearings sit in the ends of the tube, with `bearing_shoulder` on one side of the outer race. The tube wall around the bearing is 2.0.
- **Feasibility flag (bearing arrangement):** the agreed arrangement puts the bearing in the door and the insert in a fixed body feature inboard of the bearing, with the screw head outboard. With cheeks that slide outside the band, the region inboard of each tube end is occupied by the cheek and the band end wall. A probable solution is a fixed body tab that comes down outside the cheek, between the cheek and the tube end. The tube end then connects to the cheek around that tab across the full 0-45° travel. If CAD shows that this is not clean, the alternative is the bearing in the body tab and the insert in the door (Revision 5 interview option "(b)"). Do not change the arrangement silently: present the CAD finding to the user.

Transmission: one servo on the rear measured-side bracket drives both doors through a crank and two links.
The servo sits below the load cell (section 5).
This is an architecture choice, not solved kinematics.
Each door rotates 0-45°, and the hinge axes are about 155 apart.
Construct the planar layout first, with the servo output axis parallel to X if that suits the linkage.
Resolve link planes and offsets to avoid crossing collisions.
Determine pin positions, crank radius, link lengths and door-arm angles by motion analysis.

Requirements: both doors close together, reach `door_open_max`, hold any intermediate angle commanded by software, clear the package at the lowest tip position, and avoid binding, unintended toggles or severe loss of leverage across the full range.
Equal door angles must not be imposed as a fictitious motion constraint that masks an impossible physical linkage.
The slot is symmetric only if both doors reach the same angle; check the angle difference along the travel.
If this mechanism cannot satisfy the travel and packaging constraints, present a specific alternative rather than silently changing the design.

Door stiffness: the servo drives each door at the rear end only.
Door weight and product load act along the full length, so the front end twists open relative to the rear.
A rough estimate for a plain 2.4 mm plate (solid PLA, G ≈ 1.2 GPa, door 80 g) gives about 0.45 mm per door at the tip, so a front seam of about 1.4 mm total.
The hollow hinge tube is a closed section and is the torsion tube; the estimate with the tube is about 0.7 mm total.
Requirement: the front seam is at most `front_seam_max` (1.0 mm total) with 20 g product.
Add an external rib only if the measurement fails.
Print the tube with enough perimeters to make it effectively solid-walled.
PLA creep under a constant load can increase the gap over time; check it in the cycling test.

External stops are accepted to establish the closed position.
**They do not by themselves hold the doors shut against gravity.**
Door weight and product load tend to open the doors.
The linkage / actuator must maintain closure.
Do not claim a passive lock or power-off closure unless one is deliberately designed and verified.
Adjust linkage length or provide a practical indexed adjustment so the two doors can meet without one forcing the other.

## 7. Suggested Fusion component tree and modelling sequence

| Component | Function |
|---|---|
| Reference_PackageA / Reference_PackageB | Non-printing mouth rectangles and conservative envelopes |
| Reference_FeedSpout | Non-printing round spout placeholder with explicit clearance |
| Reference_FixedFrame | Grounded interface placeholder |
| LoadCell | Hardware envelope with fixed/measured ends labelled |
| BucketBody | Printed band with lips, end-wall cut-outs and integral features |
| RearBracket | Printed measured-side support, including the servo mount below the cell |
| Door_A / Door_B | Two instances of one printed door with cheeks, hinge tube and lever features |
| Servo / ServoHorn | Hardware references |
| ServoCrank | Printed adapter if required by supplied horn |
| Link_A / Link_B | Printed links |
| Bearing_01…04 / fasteners / spacers | Simplified hardware for clearance checks |

This suggests approximately seven primary printed pieces (body, bracket, two doors, crank, two links), not a guaranteed final count.
Integrate the crank function into the supplied horn where possible.
Add small spacers or retainers only where necessary.

1. Inspect available Fusion MCP capabilities and the active document. Create a new parametric design; do not overwrite unrelated work.
2. Establish units, named parameters, origin convention and reference geometry.
3. Create fully constrained layout sketches: the end-view V with the offset hinge axes and tubes, the slot positions for both packages, the band with its lips, the package envelopes and the rear support with the load cell along X.
4. Build the band with predictable wall thickness, the hollow lips and the end-wall cut-outs. Check the actual volume and the external envelope.
5. Build one door from the hinge layout: plate, cheeks, hinge tube, seam gap and cheek clearance. Check that it prints outer face down without support. Insert it twice.
6. Resolve the hinge stack and the feasibility flag in section 6.
7. Solve the linkage in a layout sketch / mechanism study before detailing printed arms and bosses.
8. Create revolute joints for both doors and the servo/horn, and pin joints for links. Ground the fixed frame. Represent load-cell compliance as rigid for geometric layout only; this is not a structural model.
9. Add bearing seats, shoulders, retaining features and fastener access. Add the load-cell and servo mounts using verified dimensions or labelled provisional references.
10. Drive the actual linkage through its full travel and inspect intermediate configurations, not just endpoints. Check package, body, lip, cheek, bearing, screw-head, link and frame collisions at 0°, slot_angle_A, slot_angle_B and door_open_max. Check the tube-lip gap over the full travel.
11. Add fillets, local reinforcement and print accommodations after motion is sound. Recheck clearances. Check the centre of mass against `cg_y_tolerance`.
12. Save the native editable design with named features/components. Produce assembly views, motion evidence, a hardware list and oriented print meshes when ready. Clearly distinguish modelled, checked and unverified items.

## 8. Validation before print release and operation

| Check | Acceptance / evidence |
|---|---|
| Parameter robustness | Changing door_slope, band_height, cavity_length and package_gap updates intended features without broken references |
| Slide angle | **Mandatory before Phase C.** Tilt a printed PLA plate (top surface) with representative greens; they slide clean at ≤ `slide_angle_max` (60°). First measurement passed: 45, 55, 53, 55, 49, 59° with a 3 g tuft of tuinkers. Repeat with other crops and with damp or clumped product when available |
| Mechanism | Both doors reach door_open_max and hold intermediate angles with feasible link geometry; no binding or collisions throughout travel |
| Hinge junction | Tube-lip gap stays at hinge_gap over the full travel; no rubbing |
| Closure | Both doors align at the V seam and cheek seams; linkage holds closed; stops define position without servo overdrive |
| Door torsion | Front seam ≤ front_seam_max (1.0 mm total) with 20 g product, rear driven |
| Hardware fit | Verified mounting holes, screw engagement and horn connection; bearing/insert fit coupon passes |
| Print preparation | Each part fits the MK4 including brim; doors print outer face down without support; slicer review confirms boss quality |
| Load path | Only the load cell supports the measured assembly; adequate sensing-section clearance |
| Mass and mounting | Measured assembly mass plus batch checked against capacity; centre of mass within cg_y_tolerance; bending moment checked against the overload specification |
| Weighing | Test with known small masses; record repeatability, drift and servo/cable influence |
| Corner test | Place a known mass at several positions in the bucket (front, rear, both sides, centre); record the difference between positions |
| Slot discharge | Per package: test the slot angle; inspect bridging over the slot, residue and stem trapping at the seams |
| Product release | Trial 11 g and 15 g batches in package A and a representative batch in the tray; record the actual tray mass |
| Package capture | Confirm discharge lands inside each package at the chosen gap and slot angle; check that the door tips stay clear of the heap; adjust angle or gap if necessary |
| Cycling | Repeat opening/closing; inspect screws, inserts, PLA deformation, spacer creep, front-seam creep and bearing retention |

These operational tests are deferred and do not block the fit-test phase.
Qualitative release target: no manual shaking and no visible retained clump.
No numeric cycle-time, allowable residual mass or weighing-error requirement was agreed.
Product that falls during closing lands in the closing V seam; this is the main stem-trapping location.
Record measured results and obtain performance targets before declaring production readiness.
A CAD capacity estimate cannot replace the product trial.

### Input for the software specification

The control logic is out of scope for this document (decision Q22).
A separate software specification follows later.
It must address these effects of the continuous feed:

- **Impact:** falling product adds a force to the reading. At a constant feed rate this is a near-constant offset that calibration can remove.
- **Fall-through:** while the doors are open, product falls through unweighed. The overweight is about feed rate × (open time + close time).
- **Tare:** the bucket is never empty after a cycle, so a per-cycle zero is not possible. A tare at start-up with an empty bucket is one option.

A simple trigger rule to evaluate there: open when the reading ≥ target − feed rate × cycle time, with the feed rate taken from the slope of the signal.
The software specification sets the required cycle time and closing speed; Phase C must then confirm that the linkage meets them.
Opening angles per package (slot_angle_A, slot_angle_B) and any agitation of the doors against bridging also belong there.

## 9. Open items

**Proceed immediately:** Phase A fit-test modelling only, in a new session with Fusion 360 MCP.
Full bucket modelling follows recorded fit results and the Phase B specification update.

**Measure before final mounts (user, caliper):** servo ear thickness, the 21.65 reference, spline height and horn hole pattern; load-cell 5 / 15 / 40 pattern and arrow direction; bearing inner race land diameter and seal inner diameter.

**Order:** metal inner-race shims, about 3 × 5 × 0.5 (OD below the measured seal inner diameter).

**Resolve in CAD:** the bearing-arrangement feasibility flag at the tube ends (section 6); lip and end-wall cut-out geometry around the tube; working crank/link geometry for 0-45° with intermediate holding; cheek overlap and butt seam detail; spout diameter/insertion clearance; full assembly mass and centre of mass; load-cell bending moment.

**Resolve experimentally:** slide angle for other crops and damp product; slot bridging per package; actual mass per tray; heap height versus package_gap; volume variation across crops and packing conditions; reliable release; product retention at the seams; front-seam gap under load; weighing repeatability and corner test; print fits; duty-cycle behaviour.

**Write later:** the software specification (section 8).

Machine-frame design is outside scope.

## 10. Sources

Design decisions and hardware dimensions originate from the user's design interviews on 17-18 November 2026.

- Servo body dimensions and mass: [TIANKONGRC TD-8130MG manufacturer product page](https://www.tiankongrc.com/sale-51834826-tiankongrc-td-8130mg-4-8v-8-4v-180-degrees-30kg-digital-metal-gear-waterpoof-servo-motor-for-rc-mode.html), checked 17-18 November 2026.
- Servo mounting drawing: EtechRobot ETR 255 reseller datasheet, saved by the user at `Datasheets/TD-8130MG-Servo-Motor-30Kg-Datasheet.pdf`. Two manufacturer datasheets hosted by TinyTronics could not be downloaded.
- Load-cell typical pattern: [TAL220 drawing (SparkFun)](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/TAL220M4M5Update.pdf), [Adafruit 4540 datasheet](https://cdn-shop.adafruit.com/product-files/4540/Datasheet.pdf), AMOWELL AM31A drawing (ksensors.co.kr).
- Slide angle: user measurement, 18 November 2026.

No mounting dimensions have been inferred from photographs.
The torsion, volume, heap and mass figures in this document are estimates by calculation, not measurements.

## 11. Staged fit-test plan

### Phase A - Model and print labelled test pieces

Purpose: select printed fits and prove the local hinge assembly before building the complete bucket.
These tests do not validate product flow, weighing accuracy, whole-door stiffness or servo linkage kinematics.

Print setup (agreed): Prusa MK4, PLA, 0.4 mm nozzle, 0.2 mm layer height, 3 perimeters, no hole compensation in the slicer, one filament spool for all coupons and production parts.
Record brand and colour of the spool.
Transfer successful dimensions only to equivalent print conditions.
Dimensions below are **suggested nominal CAD test values**, not claims about achieved printed size or proven fits.

Representative orientation: the door prints with the plate flat on the bed, outer face down.
The bearing seat sits in the end of the hinge tube, and the hinge axis is parallel to the bed.
The bearing seat is therefore a **horizontal hole**.
Bank R1-H reproduces that orientation.
"R1" is the first coupon round; "H" means horizontal seats.
Each R1-H test seat is a short stub of the hinge tube: outer diameter `hinge_tube_od` 12, axis at `knuckle_axis_height` 6.0 above the bed, length `knuckle_length` 5.0 with `bearing_shoulder` 1.0 on one side, entry chamfer `seat_chamfer` 0.4 × 45°, no support.
Join the stubs of one bank with a thin common base plate; place each label on the base next to its stub.
Bank R1-V uses vertical seats; it supplies the fit for the fallback (a separate, vertically printed bearing carrier) and a reference.

| Test | Variants / pieces | Printed label example | What to observe | Selection criterion |
|---|---|---|---|---|
| Bearing seat, R1-H, flat-top | Tube stubs with seat diameters 7.90, 8.00, 8.10, 8.20, 8.30; teardrop top with a flat bridge about 4 wide | H-FT D7.90 … H-FT D8.30 | Installation effort, rocking, damage, removal, quality of the bridge | Firm seating without cracking or distorting the bearing; no perceptible rocking; bearing remains free |
| Bearing seat, R1-H, crush ribs | Tube stubs, flat-top base diameter 8.40 with 6 narrow ribs; rib tip diameters 7.80, 7.90, 8.00 | H-CR D7.80 … H-CR D8.00 | As above; rib deformation | As above |
| Bearing seat, R1-V | Round seats 7.90, 8.00, 8.10, 8.20, 8.30 | V D7.90 … V D8.30 | As above | As above |
| M3 insert pilot | Pilot diameters 3.90, 4.00, 4.10, 4.20, 4.40; blind depth 7; entry chamfer; boss | I1 D3.90 … I5 D4.40 | Hand installation with a soldering iron, alignment, boss splitting/bulging, insert rotation or lifting | Straight, flush installation; no cracking; insert stays fixed when the M3 joint is tightened and loosened |
| M3 screw clearance | Through-holes 3.10, 3.20, 3.30, 3.40 | C1 D3.10 … C4 D3.40 | Passage of the actual screw and play | Smallest hole that gives free passage without threading the screw into PLA |
| Representative hinge | One short tube section with two bearings, actual M3 pivots, printed inner-race spacers, a stationary insert joint and a short piece of band lip; made after seat/pilot selection | H1-FIX, H1-MOV, H1-SP1 etc. | Movement before/after tightening, axial/radial play, tube-lip gap, fastener access, removal and reassembly | Moves smoothly through at least 0-50° under hand actuation after fastening; no rubbing/binding, loose hardware or obvious unwanted play |

Use designed axial retention (the shoulder on one side of the outer race), not an excessive press fit.
If all variants of a test fail, extend the series around the observed result rather than selecting a poor fit.
A second coupon iteration is allowed.

The screw-clearance test concerns printed clearance holes.
It does not change the bearing's 3 mm metal bore.

**Print order:** first one combined coupon (or one coupon per bank) with labelled bearing-seat, insert-pilot and screw-clearance regions.
Then a representative hinge using the selected fits.
This avoids embedding an untested seat in the hinge print.

**Bearing and pivot detail:** model both bearings of one shortened hinge, not the complete door.
Show the screw, inner-race contact surfaces, outer-race seat and axial clearance in a section view.
Spacers and head must clear the rotating outer race and the seals.
Joint tightening clamps the stationary stack, not the moving door.
Coupon success must carry forward to the same stack in the final design.
The final position of the body tab is still open (section 6 feasibility flag); the coupon tests the local stack, which stays the same in both arrangements.

**Labels:** every independently handled piece must have an integral printed ID.
Every candidate feature must show its nominal CAD dimension beside it.
Use readable text on a non-mating face, with no lettering in bearing seats, insert pilots or sliding/contact surfaces.
Suggested initial text height 4 mm and relief/depth 0.4 mm, reviewed in the slicer.
Include revision and orientation code on each coupon (R1-H / R1-V).
Do not identify variants solely by colour, print-bed position or an external paper key.
Small spacers may use an attached labelled breakaway tab if direct text cannot fit.

### Phase B - Record results and update this specification

| Item | Record after printing |
|---|---|
| Print setup | Printer, nozzle 0.4 mm, PLA brand/colour, layer height, wall settings, compensation, orientation |
| Bearing choice | Bank, profile, variant ID, nominal CAD seat diameter, insertion/removal observations, rocking and rotation |
| Insert choice | Variant ID, pilot diameter/depth, installation method, flushness and resistance to ordinary screw assembly |
| Screw clearance | Selected ID/diameter and actual screw used |
| Hinge stack | Race arrangement, screw lengths, spacers, measured bearing land and seal diameters |
| Hinge result | Movement after tightening, play, rubbing, tube-lip gap and assembly access; pass/revise |
| Slide angle | Further measurements with other crops or damp product, if available |
| Spec update | Adopted parameters, failed variants, remaining unknowns and date |

After results, replace provisional fit parameters with selected values and document the exact pivot stack.
If the final model changes a tested local interface or print orientation, recheck the affected fit rather than silently inheriting its result.

### Phase C - Complete bucket model in a separate session

Proceed with the modelling sequence in section 7 only after Phase B.
Keep the Revision 6 architecture: continuous feed, no holding stage, clamshell V-doors with cheeks and hollow hinge tubes, doors printed outer face down, no funnel, one servo below the load cell, cell along X behind the bucket, and no surrounding frame design.
Final round-spout diameter and whether its outlet sits above or inside the band remain unresolved; reserve the central opening and maintain non-contact clearance.

### Restart prompt - fit-test modelling session

> Use the attached Weighing Bucket specification, Revision 6, to execute Phase A only through Fusion 360 MCP. Create editable, parametrically dimensioned fit-test parts for my 3 × 8 × 4 mm bearings, M3 heat-set inserts (5 mm OD × 6 mm long, installed by hand) and M3 socket head screws. Print setup: Prusa MK4, PLA, 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, no hole compensation. Build bank R1-H as short hinge-tube stubs (Ø 12, axis 6.0 above the bed, length 5.0 with a 1.0 shoulder, 0.4 entry chamfer; flat-top and crush-rib variants), bank R1-V (vertical round seats), the insert pilot series 3.90-4.40 and the M3 clearance series, as specified in section 11. Every test feature and every separate piece must have an integral readable label. Save native CAD and printable meshes plus a short result sheet. Do not build the complete bucket yet. The representative hinge follows selection of coupon fits; if results are not yet available, leave it parametric and clearly pending rather than treating a fit as validated. Keep hardware geometry and unknown dimensions explicit.

### Restart prompt - full bucket modelling after fit results

> Use the revised specification with completed Phase B results to build the complete parametric Fusion assembly through MCP. Reuse the validated local fits, orientation and pivot stack. Build the Revision 6 clamshell architecture: straight band with hollow lips and end-wall cut-outs, two identical flat V-doors with cheeks and a hollow hinge tube, doors printed outer face down, door_slope and cavity_length as parameters, no funnel. Resolve the feasibility flag at the tube ends in section 6 and report it before changing the bearing arrangement. Solve the real two-link servo mechanism for 0-45° with intermediate holding, check full motion, the tube-lip gap and clearances at the package slot angles, place the load cell along X behind the bucket with the servo below it, and verify hardware mounting details before print release. Do not invent verified dimensions. Save native CAD and report remaining provisional items. Machine-frame design, control software, a holding stage and detailed stream testing are outside this version's scope.

## 12. Visual decision records

The design interviews used interactive review pages.
They contain the drawings behind the decisions:

- `.lavish/scharnier-keuzes.html` (Revision 5): bearing arrangement (written for the Revision 4 geometry) and bearing-seat print practice.
- `.lavish/vorm-keuze.html` (Revision 5): body versus door taper, V-doors, slope, cheeks, design mass and the summary.
- `.lavish/open-punten-rev5.html` (Revision 6): print orientation, hinge tube, R1-H stubs, heap versus package gap, tray margin, slide angle, torsion and load-cell orientation.

The drawings use estimated dimensions; they are not CAD.

## 13. Decision record

### Revision 5 interview (18 November 2026)

| Ref | Question | Decision |
|---|---|---|
| Q1 | Which race rotates? | Bearing in the door; outer race rotates; stationary screw (see the feasibility flag in section 6) |
| Q2 | Bearing seat print practice | Flat door with integral knuckle; flat-top and crush-rib seats in R1-H; fallback is a separate vertical bearing carrier |
| Q3 | Coupon banks | Both R1-H and R1-V |
| Q4 | Screw and washer inventory | See section 5; washers unusable in the bearing stack |
| Q5 | Insert type | Heat-set, installed by hand with a soldering iron |
| Q6 | Printer | Prusa MK4 with the settings in section 11 |
| Q7 | Workflow | Write Revision 5 first; Phase A with Fusion MCP in a new session |
| Q8 | Package range | Largest form is the 105 × 165 × 30 tray; maximum slot about 105 |
| Q9 | Funnel | No funnel; software selects the opening angle |
| Q10 | Architecture | C1 clamshell with flat V-doors, replacing the tapered body |
| Q11 | Door slope | 45°, as a Fusion parameter, to be tested |
| Q12 | Tray mass | Unknown; the user asked for an estimate |
| Q13 | End closure | Cheeks on the doors, sliding outside the band; butt seam between the cheeks; identical doors |
| Q14 | Insert pilot series | 3.90 / 4.00 / 4.10 / 4.20 / 4.40 |
| Q15 | Inner-race spacers | Printed for the coupon; metal shims for the final build |
| Q16 | Design mass | 20 g for the tray, status Suggested |

### Revision 6 review (18 November 2026)

| Ref | Question | Decision |
|---|---|---|
| Q17 | Door print orientation (error in Revision 5) | Outer face on the bed; integral knuckle kept; door-band junction concentric with the axis |
| Q17b | Form of the concentric junction | Hollow hinge tube Ø 12 (bore about Ø 6) along the top edge; bearings in the tube ends; hollow band lip and end-wall cut-outs; gap 0.5; dimensions Suggested |
| Q18 | R1-H seat geometry | Tube stubs: Ø 12, axis 6.0 above the bed, length 5.0 with shoulder 1.0, chamfer 0.4 |
| Q19 | Heap versus door tips | package_gap 70, Provisional; no heap test now |
| Q20 | Tray margin in X | cavity_length 150 (7.5 mm per end) |
| Q21 | Slide angle test | Mandatory before Phase C; criterion ≤ 60°; first measurement 45-59° passed; door_slope stays 45° |
| Q22 | Weighing with continuous feed | Separate software specification later; this document lists the inputs |
| Q23 | Door torsion | Front seam ≤ 1.0 mm total with 20 g; the hinge tube is the torsion tube; external rib only if the measurement fails |
| Q24 | Load-cell orientation | Along X on Y = 0 behind the bucket at band height; servo below the cell on the same bracket; centre of mass within ±10 mm of Y = 0 (Suggested); corner test during weighing |
