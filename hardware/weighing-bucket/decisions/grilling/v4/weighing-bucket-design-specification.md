# Weighing Bucket - Fusion 360 design specification

Revision 5 · 18 November 2026 · Units: mm unless stated otherwise

## 0. Revision 5 change summary

Revision 5 records the results of a second design interview on 18 November 2026.
It changes the agreed architecture.
Read this section first if you know Revision 4.

| Topic | Revision 4 | Revision 5 |
|---|---|---|
| Bucket form | Fixed tapered body; two small flat doors under a fixed 160 × 45 outlet | "Clamshell": straight body band; two flat doors form the V-shaped lower cavity |
| Hinge position | Below the outlet, near the package | At the top of the V, at the lower edge of the band (Z = 80) |
| Outlet | Fixed 45 mm wide | Variable slot; the servo angle sets the slot width per package |
| Door travel | At least 90° | 0° to 45° (45° = door vertical); a small margin above 45° if clearance allows |
| End closure | Fixed body end walls | Triangular cheeks on the doors; they slide outside the band; butt seam at the centre |
| Packages | 175 × 60 × 45 only | 175 × 60 × 45 and a tray of 105 × 165 × 30 |
| Design batch mass | 11-15 g | 11-15 g for the existing package; 20 g design mass for the tray (Suggested) |
| Taper slope | 54.3° (derived) | 45°, a Fusion parameter, to be tested |
| Bearing arrangement | Unresolved | Bearing in the door; outer race rotates; stationary M3 screw clamps the inner race |
| Bearing seat profile | Unresolved | Flat-top and flat-top with crush ribs; fallback is a separate, vertically printed bearing carrier |
| Insert pilot series | 4.40 / 4.60 / 4.80 | 3.90 / 4.00 / 4.10 / 4.20 / 4.40 |
| Printer | Deferred, MK4 likely | Prusa MK4 |
| Servo mounting | Unknown | Partly known from a reseller drawing (section 5) |

The user explicitly accepted each of these changes.
Section 13 lists the decision record.

## 1. Purpose and handoff status

Design one predominantly 3D-printed weighing bucket for fragile microgreens and vertically farmed herbs.
A load cell measures the bucket assembly.
One servo opens two doors that together form the V-shaped bottom of the bucket.
The doors discharge into a package or tray below.
The design must serve more than one package size without a separate funnel.
This document is the handoff for modelling through Fusion 360 MCP in a later session.
No CAD model, motion simulation, structural validation or physical release test has yet been completed.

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
| Batch, tray | Mass per tray unknown; design mass 20 g | Suggested (user asked for an estimate) |
| Feed | Slow continuous stream, potentially clumped; no upstream stop or holding stage in this prototype | Agreed |
| Priority | Reliability before speed; prompt closure desirable, timing unverified | Agreed |
| Power-off behaviour | Powered servo closure accepted; no guaranteed closure on power loss | Agreed |
| Overweight | Manual intervention; no excess-removal mechanism | Agreed |
| Loose volume | Approximately 13 g of tuinkers (garden cress) occupies 145 × 95 × 45 mm, approximately 620 mL, packed as loosely as possible; 13 g fits the actual package with tighter packing | User measured; other crops unresolved |
| Package A | 175 × 60 clear internal mouth, 45 deep, tapered toward the bottom, bottom dimensions unknown | Agreed |
| Package B (tray) | 105 × 165 × 30; the largest package form | Agreed (user supplied) |
| Inlet | Near-square upper opening receiving a round feed spout | Agreed |
| Feed spout | Diameter to follow bucket design; mechanically independent of weighing assembly | Agreed concept; dimensions unresolved |
| Bucket form | Straight body band; the two doors form the V-shaped lower cavity ("clamshell") | Agreed (Revision 5) |
| Doors | Two identical flat plates; hinge axes parallel to X at the top of the V; each door carries two triangular end cheeks | Agreed (Revision 5) |
| Outlet / slot | No fixed outlet; the door opening angle sets the slot width; maximum useful slot about 105 mm; full opening for complete emptying | Agreed concept; bridging untested |
| Funnel | No funnel; the software selects the opening angle per package | Agreed (Revision 5) |
| Actuation | One external servo, crank and two connecting links, at one end | Agreed concept; linkage geometry unresolved |
| Opening | 0° to 45° door rotation; the linkage must hold intermediate angles, not only the end positions | Agreed (Revision 5) |
| Closure | Simple meeting line at the V seam and at the cheek seams; no gasket or overlapping lip | Agreed |
| Bearings | Four total, two per door, removable M3 pivots | Agreed |
| Bearing arrangement | Bearing seated in the door; outer race rotates with the door; stationary M3 screw clamps the inner race into an insert in the body | Agreed (see section 6 for a feasibility flag) |
| Weighed assembly | Body, doors, linkage, servo and rear bracket all on measured side | Agreed |
| Load-cell mounting | One rear bracket; servo near support; fixed frame outside weighed assembly | Agreed |
| Manufacture | PLA, minimize supports and part count; body separate from flat-printed doors | Agreed |
| Printer | Prusa MK4 | Agreed (Revision 5) |
| Nozzle | 0.4 mm | Agreed |
| Test pieces | Printed identification and tested dimension on every piece; matching IDs on assembly pieces | Agreed |
| Prototype scope | Food-contact qualification and washing requirements deferred | Agreed |

## 3. Coordinates and envelope

Use X along the 160 mm cavity length and both hinge axes.
Use Y across the cavity.
Z points upward.
Place the origin at the centre of the closed V seam, on the inner (product) surface of the closed doors (Z = 0).
The negative-X end is the rear / actuator end.
This coordinate choice is a suggested convention, not an additional user constraint.

Nominal internal geometry with `door_slope` = 45°:

- Closed V seam: line at Y = 0, Z = 0, from X = −80 to X = +80.
- Hinge axes: nominally at Y = ±80, Z = 80, parallel to X. The exact axis offset from the product surface is resolved in CAD (section 6).
- Door product faces: flat planes from each hinge line down to the seam. The slant length is 80 / cos(45°) ≈ 113.1.
- Cavity length between the inner cheek faces: 160.
- Band: straight vertical walls from Z = 80 to Z = 100. Internal Y width 160.
- Band internal X length: `cavity_length − 2 × (wall_thickness + cheek_clearance)` ≈ 154.2. The band end walls stand inside the cheeks, so that each cheek can slide along the outer face of a band end wall. The resulting step at Z = 80 faces downward, so the cavity widens downward and the step does not hold product.
- Package mouths: centred below the seam. The nominal mouth plane is at Z = −`package_gap` = −50.

Door tip position for the nominal slope (hinge at Y = ±80, Z = 80; slant length 113.1):

| Door angle | Slot width at the tips | Tip Z (lowest point) | Use |
|---|---|---|---|
| 0° | 0.5 (seam gap) | 0 | Closed |
| ≈ 19° | ≈ 60 | ≈ −22 | Package A mouth width |
| ≈ 31° | ≈ 105 | ≈ −30 | Tray width |
| 45° | 160 | ≈ −33 | Full opening, door vertical |

The door tips drop up to about 33 mm when the doors open.
With `package_gap` = 50, about 17 mm remains above the package mouth.
Check this in CAD with the real door thickness, cheeks and hinge offset.
The slot width is a geometric value at the door tips only.
It does not guarantee that falling greens stay inside the package.

Ideal internal volume, before fillets or intrusions: V-section 0.5 × 160 × 80 × 160 = 1,024,000 mm³, plus band 154.2 × 160 × 20 ≈ 493,000 mm³, total **≈ 1.52 L**.
At the measured loose density of tuinkers (13 g in about 620 mL), the bucket filled to the rim holds about **32 g**.
The 20 g design mass occupies about 950 mL, about **63 %** of the volume.
This leaves room for clumps.
These figures do not establish loose capacity for other crops or release reliability.

Package volumes for reference: package A rectangular upper bound 175 × 60 × 45 = **472.5 mL** (actual volume smaller due to taper); tray 105 × 165 × 30 = **519.75 mL**.
The tray length (165) is 5 mm longer than the cavity (160): about 2.5 mm alignment margin per end.
The user confirmed that 13 g fits package A with tighter packing than the loose sample.
That confirmation does not establish that gravity discharge alone achieves that packing, or that 15 g or 20 g fit.
No packing mechanism is added to this prototype.

## 4. Named Fusion parameters

Use named user parameters and expressions rather than scattered numeric dimensions.
Fixed hardware sizes and tunable print-fit allowances must remain separate.

| Parameter | Initial value / expression | Status / meaning |
|---|---|---|
| cavity_length | 160 mm | Provisional; internal X between cheek faces |
| cavity_width | 160 mm | Provisional; internal Y at the hinge line and in the band |
| door_slope | 45 deg | Provisional; angle of each door face above horizontal; the user requires this as a parameter for testing |
| v_height | (cavity_width / 2) * tan(door_slope) | Derived; 80 at 45° |
| door_slant | (cavity_width / 2) / cos(door_slope) | Derived; 113.1 at 45° |
| band_height | 20 mm | Provisional |
| body_height | v_height + band_height | Derived |
| band_inner_length | cavity_length - 2 * (wall_thickness + cheek_clearance) | Derived; 154.2 nominal |
| wall_thickness | 2.4 mm | Suggested; tune to perimeter strategy |
| door_thickness | 2.4 mm | Suggested; stiffen externally if needed |
| cheek_thickness | 2.4 mm | Suggested |
| cheek_overlap | 15 mm | Suggested; height the cheek extends above Z = 80 along the band |
| cheek_clearance | 0.5 mm | Suggested; sliding gap between cheek and band end wall |
| door_centre_gap | 0.5 mm | Suggested TOTAL closed gap at the V seam and at the cheek butt seam |
| moving_clearance | 0.4 mm | Suggested local separation, not a universal fit |
| door_open_max | 45 deg | Agreed nominal full opening; up to about 50 deg if clearance allows |
| slot_angle_A | about 19 deg | Derived starting value for package A; set in software |
| slot_angle_B | about 31 deg | Derived starting value for the tray; set in software |
| package_A_length / width / height | 175 / 60 / 45 mm | Agreed |
| package_B_length / width / height | 165 / 105 / 30 mm | Agreed |
| package_gap | 50 mm | Provisional; from the closed seam (Z = 0) to the package mouth |
| design_mass_B | 20 g | Suggested |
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

Add parameters for the exact hinge-axis offset, crank radii, link lengths, servo shaft position, mounting-hole coordinates, bearing shoulders and load-cell spacers as these are resolved.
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

Scope ends at the fixed M5 load-cell interface.
Designing the surrounding frame or its bracket is deferred.
The measured M4 end carries the bucket bracket.
Threaded inserts in printed parts do not change the existing load-cell thread sizes.

Use raised mounting pads / spacers as required to clear the sensing portion.
Nothing may bridge fixed and moving ends.
The feed spout, package and surrounding structure must not touch the weighed assembly during measurement.
Route the servo cable with a relaxed loop and strain relief so cable force does not dominate the signal.

Account for the mass of all measured-side parts plus product.
Each door with cheeks is estimated at about 80 g of PLA; this is an estimate, not a CAD mass.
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
| Bearings | 3 ID × 8 OD × 4 wide; four available | Two per door |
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

Bearing stack principle (agreed): the bearing outer race sits in the door and rotates with it.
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
It is the straight band, plus integral features: hinge bosses for the four pivots, the rear load-cell bracket interface and the servo mount if integrated.
The band has no taper.
Below Z = 80 the body has no product-contact surface.
Prefer integrated bosses over separate brackets when they print cleanly and remain serviceable.

Doors: two identical parts.
Each door is a flat plate with two triangular cheeks, one at each X end.
The plate forms one side of the V.
The cheeks close the triangular ends of the cavity.
Each cheek extends `cheek_overlap` above Z = 80 and slides along the outer face of a band end wall with `cheek_clearance`.
Because the doors rotate about X, each cheek moves in its own plane, so the sliding gap stays constant.
The two cheeks at one end meet at Y = 0 in a butt seam with `door_centre_gap`.
They do not overlap each other; an overlap would shear stems like scissors, and it would make the doors mirror parts.
The bearing knuckle, operating arm, stops and any ribs are outside the product cavity.
Product faces remain smooth.
Print each door with the plate flat on the bed and the product face down; the cheeks then print as vertical walls without support.
The door plate (about 160 × 113) with cheeks fits the MK4 bed (250 × 210); confirm the height including the knuckle.

Hinge geometry (resolve in CAD):

- Ideally the hinge axis lies at the line where the door product face meets the band side wall (Y = ±80, Z = 80). Then the door top edge does not move relative to the band, and no closing line forms there. If the axis must move outward or upward, check the new closing line between the door top edge and the band for stem trapping.
- **Feasibility flag (bearing arrangement):** the agreed arrangement puts the bearing in the door and the insert in a fixed body feature inboard of the bearing, with the screw head outboard. With cheeks that slide outside the band, the region inboard of the door knuckle is occupied by the cheek and the band end wall. A probable solution is a fixed body tab that comes down outside the cheek, between the cheek and the door knuckle. The knuckle then connects to the cheek around that tab across the full 0-45° travel. If CAD shows that this is not clean, the alternative is the bearing in the body tab and the insert in the door knuckle (Revision 5 interview option "(b)"). Do not change the arrangement silently: present the CAD finding to the user.

Transmission: one servo on the rear measured-side bracket drives both doors through a crank and two links.
This is an architecture choice, not solved kinematics.
Each door rotates 0-45°, and the hinge axes are about 160 apart.
Construct the planar layout first, with the servo output axis parallel to X if that suits the linkage.
Resolve link planes and offsets to avoid crossing collisions.
Determine pin positions, crank radius, link lengths and door-arm angles by motion analysis.

Requirements: both doors close together, reach `door_open_max`, hold any intermediate angle commanded by software, clear the package at the lowest tip position, and avoid binding, unintended toggles or severe loss of leverage across the full range.
Equal door angles must not be imposed as a fictitious motion constraint that masks an impossible physical linkage.
The slot is symmetric only if both doors reach the same angle; check the angle difference along the travel.
If this mechanism cannot satisfy the travel and packaging constraints, present a specific alternative rather than silently changing the design.

Door stiffness: the servo drives each door at the rear end only.
The front end of each door must not lag behind, because that opens the seam at the front.
The cheeks stiffen the door in torsion; verify this, and add an external rib if needed.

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
| BucketBody | Printed band and integral features |
| RearBracket | Printed measured-side support, potentially including servo mount |
| Door_A / Door_B | Two instances of one printed door with cheeks and lever features |
| Servo / ServoHorn | Hardware references |
| ServoCrank | Printed adapter if required by supplied horn |
| Link_A / Link_B | Printed links |
| Bearing_01…04 / fasteners / spacers | Simplified hardware for clearance checks |

This suggests approximately seven primary printed pieces (body, bracket, two doors, crank, two links), not a guaranteed final count.
Integrate the crank function into the supplied horn where possible.
Add small spacers or retainers only where necessary.

1. Inspect available Fusion MCP capabilities and the active document. Create a new parametric design; do not overwrite unrelated work.
2. Establish units, named parameters, origin convention and reference geometry.
3. Create fully constrained layout sketches: the end-view V with hinge axes, the slot positions for both packages, the band, the package envelopes and the rear support.
4. Build the band with predictable wall thickness and open ends. Check the actual volume and the external envelope.
5. Build one door from the hinge layout: plate, cheeks, seam gap and cheek clearance. Insert it twice.
6. Resolve the hinge stack and the feasibility flag in section 6.
7. Solve the linkage in a layout sketch / mechanism study before detailing printed arms and bosses.
8. Create revolute joints for both doors and the servo/horn, and pin joints for links. Ground the fixed frame. Represent load-cell compliance as rigid for geometric layout only; this is not a structural model.
9. Add bearing seats, shoulders, retaining features and fastener access. Add the load-cell and servo mounts using verified dimensions or labelled provisional references.
10. Drive the actual linkage through its full travel and inspect intermediate configurations, not just endpoints. Check package, body, cheek, bearing, screw-head, link and frame collisions at 0°, slot_angle_A, slot_angle_B and door_open_max.
11. Add fillets, local reinforcement and print accommodations after motion is sound. Recheck clearances.
12. Save the native editable design with named features/components. Produce assembly views, motion evidence, a hardware list and oriented print meshes when ready. Clearly distinguish modelled, checked and unverified items.

## 8. Validation before print release and operation

| Check | Acceptance / evidence |
|---|---|
| Parameter robustness | Changing door_slope, band_height and package_gap updates intended features without broken references |
| Slide angle | Before Phase C if possible: tilt a printed PLA plate with representative greens and record the angle at which they slide; confirm or change door_slope |
| Mechanism | Both doors reach door_open_max and hold intermediate angles with feasible link geometry; no binding or collisions throughout travel |
| Closure | Both doors align at the V seam and cheek seams; linkage holds closed; stops define position without servo overdrive |
| Door torsion | Front seam gap stays within door_centre_gap plus a tolerance when the rear is driven |
| Hardware fit | Verified mounting holes, screw engagement and horn connection; bearing/insert fit coupon passes |
| Print preparation | Each part fits the MK4 including brim; slicer review confirms support demand and boss quality |
| Load path | Only the load cell supports the measured assembly; adequate sensing-section clearance |
| Mass and mounting | Measured assembly mass plus batch checked against capacity; eccentric and dynamic loads reviewed |
| Weighing | Test with known small masses after settling; record repeatability, drift and servo/cable influence |
| Slot discharge | Per package: test the slot angle; inspect bridging over the slot, residue and stem trapping at the seams |
| Product release | Trial 11 g and 15 g batches in package A and a representative batch in the tray; record the actual tray mass |
| Package capture | Confirm discharge lands inside each package at the chosen gap and slot angle; adjust angle or gap if necessary |
| Cycling | Repeat opening/closing; inspect screws, inserts, PLA deformation, spacer creep and bearing retention |

These operational tests are deferred and do not block the fit-test phase.
Qualitative release target: no manual shaking and no visible retained clump.
No numeric cycle-time, allowable residual mass or weighing-error requirement was agreed.
Continuous feed can add unweighed material while the doors are open.
Product that falls during closing lands in the closing V seam; this is the main stem-trapping location.
Rapid closure is an unverified mitigation, not a guarantee of package mass.
Record measured results and obtain performance targets before declaring production readiness.
A CAD capacity estimate cannot replace the product trial.

## 9. Open items

**Proceed immediately:** Phase A fit-test modelling only, in a new session with Fusion 360 MCP.
Full bucket modelling follows recorded fit results and the Phase B specification update.

**Measure before final mounts (user, caliper):** servo ear thickness, the 21.65 reference, spline height and horn hole pattern; load-cell 5 / 15 / 40 pattern and arrow direction; bearing inner race land diameter and seal inner diameter.

**Order:** metal inner-race shims, about 3 × 5 × 0.5 (OD below the measured seal inner diameter).

**Resolve in CAD:** hinge axis offset and the bearing-arrangement feasibility flag (section 6); working crank/link geometry for 0-45° with intermediate holding; cheek overlap and butt seam detail; door torsion; tip drop versus package gap; insert pilots; spout diameter/insertion clearance; full assembly mass.

**Resolve experimentally:** slide angle of greens on PLA (door_slope); slot bridging per package; actual mass per tray; volume variation across crops and packing conditions; reliable release; product retention at the seams; weighing repeatability; print fits; duty-cycle behaviour.

Machine-frame design is outside scope.

## 10. Sources

Design decisions and hardware dimensions originate from the user's design interviews on 17-18 November 2026.

- Servo body dimensions and mass: [TIANKONGRC TD-8130MG manufacturer product page](https://www.tiankongrc.com/sale-51834826-tiankongrc-td-8130mg-4-8v-8-4v-180-degrees-30kg-digital-metal-gear-waterpoof-servo-motor-for-rc-mode.html), checked 17-18 November 2026.
- Servo mounting drawing: EtechRobot ETR 255 reseller datasheet, saved by the user at `Datasheets/TD-8130MG-Servo-Motor-30Kg-Datasheet.pdf`. Two manufacturer datasheets hosted by TinyTronics could not be downloaded.
- Load-cell typical pattern: [TAL220 drawing (SparkFun)](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/TAL220M4M5Update.pdf), [Adafruit 4540 datasheet](https://cdn-shop.adafruit.com/product-files/4540/Datasheet.pdf), AMOWELL AM31A drawing (ksensors.co.kr).

No mounting dimensions have been inferred from photographs.

## 11. Staged fit-test plan

### Phase A - Model and print labelled test pieces

Purpose: select printed fits and prove the local hinge assembly before building the complete bucket.
These tests do not validate product flow, weighing accuracy, whole-door stiffness or servo linkage kinematics.

Print setup (agreed): Prusa MK4, PLA, 0.4 mm nozzle, 0.2 mm layer height, 3 perimeters, no hole compensation in the slicer, one filament spool for all coupons and production parts.
Record brand and colour of the spool.
Transfer successful dimensions only to equivalent print conditions.
Dimensions below are **suggested nominal CAD test values**, not claims about achieved printed size or proven fits.

Representative orientation: the door prints with the plate flat on the bed.
The bearing seat sits in the door knuckle, and the hinge axis is parallel to the bed.
The bearing seat is therefore a **horizontal hole**.
Bank R1-H reproduces that orientation: the same knuckle wall thickness, the same distance to the bed, the same entry chamfer, no support.
Bank R1-V uses vertical seats; it supplies the fit for the fallback (a separate, vertically printed bearing carrier) and a reference.

| Test | Variants / pieces | Printed label example | What to observe | Selection criterion |
|---|---|---|---|---|
| Bearing seat, R1-H, flat-top | Seat diameters 7.90, 8.00, 8.10, 8.20, 8.30; teardrop top with a flat bridge about 4 wide | H-FT D7.90 … H-FT D8.30 | Installation effort, rocking, damage, removal, quality of the bridge | Firm seating without cracking or distorting the bearing; no perceptible rocking; bearing remains free |
| Bearing seat, R1-H, crush ribs | Flat-top base diameter 8.40 with 6 narrow ribs; rib tip diameters 7.80, 7.90, 8.00 | H-CR D7.80 … H-CR D8.00 | As above; rib deformation | As above |
| Bearing seat, R1-V | Round seats 7.90, 8.00, 8.10, 8.20, 8.30 | V D7.90 … V D8.30 | As above | As above |
| M3 insert pilot | Pilot diameters 3.90, 4.00, 4.10, 4.20, 4.40; blind depth 7; entry chamfer; boss | I1 D3.90 … I5 D4.40 | Hand installation with a soldering iron, alignment, boss splitting/bulging, insert rotation or lifting | Straight, flush installation; no cracking; insert stays fixed when the M3 joint is tightened and loosened |
| M3 screw clearance | Through-holes 3.10, 3.20, 3.30, 3.40 | C1 D3.10 … C4 D3.40 | Passage of the actual screw and play | Smallest hole that gives free passage without threading the screw into PLA |
| Representative hinge | One short hinge with two bearings, actual M3 pivots, printed inner-race spacers and a stationary insert joint; made after seat/pilot selection | H1-FIX, H1-MOV, H1-SP1 etc. | Movement before/after tightening, axial/radial play, fastener access, removal and reassembly | Moves smoothly through at least 0-50° under hand actuation after fastening; no rubbing/binding, loose hardware or obvious unwanted play |

Use designed axial retention (a shoulder on one side of the outer race), not an excessive press fit.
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
The final hinge position in the C1 layout is still open (section 6 feasibility flag); the coupon tests the local stack, which stays the same in both arrangements.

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
| Hinge result | Movement after tightening, play, rubbing and assembly access; pass/revise |
| Slide angle (optional) | Angle at which representative greens slide on printed PLA |
| Spec update | Adopted parameters, failed variants, remaining unknowns and date |

After results, replace provisional fit parameters with selected values and document the exact pivot stack.
If the final model changes a tested local interface or print orientation, recheck the affected fit rather than silently inheriting its result.

### Phase C - Complete bucket model in a separate session

Proceed with the modelling sequence in section 7 only after Phase B.
Keep the Revision 5 architecture: continuous feed, no holding stage, clamshell V-doors with cheeks, no funnel, one servo, rear mechanism permitted to protrude, and no surrounding frame design.
Final round-spout diameter and whether its outlet sits above or inside the band remain unresolved; reserve the central opening and maintain non-contact clearance.

### Restart prompt - fit-test modelling session

> Use the attached Weighing Bucket specification, Revision 5, to execute Phase A only through Fusion 360 MCP. Create editable, parametrically dimensioned fit-test parts for my 3 × 8 × 4 mm bearings, M3 heat-set inserts (5 mm OD × 6 mm long, installed by hand) and M3 socket head screws. Print setup: Prusa MK4, PLA, 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, no hole compensation. Build bank R1-H (horizontal seats: flat-top and crush-rib variants) and bank R1-V (vertical round seats), the insert pilot series 3.90-4.40 and the M3 clearance series, as specified in section 11. Every test feature and every separate piece must have an integral readable label. Save native CAD and printable meshes plus a short result sheet. Do not build the complete bucket yet. The representative hinge follows selection of coupon fits; if results are not yet available, leave it parametric and clearly pending rather than treating a fit as validated. Keep hardware geometry and unknown dimensions explicit.

### Restart prompt - full bucket modelling after fit results

> Use the revised specification with completed Phase B results to build the complete parametric Fusion assembly through MCP. Reuse the validated local fits, orientation and pivot stack. Build the Revision 5 clamshell architecture: straight band, two identical flat V-doors with cheeks, door_slope as a parameter, no funnel. Resolve the hinge-position feasibility flag in section 6 and report it before changing the bearing arrangement. Solve the real two-link servo mechanism for 0-45° with intermediate holding, check full motion and clearances at the package slot angles, and verify hardware mounting details before print release. Do not invent verified dimensions. Save native CAD and report remaining provisional items. Machine-frame design, a holding stage and detailed stream testing are outside this version's scope.

## 12. Visual decision records

The Revision 5 interview used two interactive review pages.
They contain the drawings behind the decisions in this revision:

- `.lavish/scharnier-keuzes.html`: bearing arrangement (written for the Revision 4 geometry) and bearing-seat print practice.
- `.lavish/vorm-keuze.html`: body versus door taper, V-doors, slope, cheeks, design mass and the summary.

The drawings use estimated dimensions; they are not CAD.

## 13. Decision record, Revision 5 interview (18 November 2026)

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
