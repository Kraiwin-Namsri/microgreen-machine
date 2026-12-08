# Phase 2 mechanical development assembly

Prepared on 5 November 2026.
This is a development model for review and physical fit tests.
It is not a manufacturing release or an operationally validated machine.

## Open the model

Open `phase2-machine-segmented.f3d` in Fusion for the current development assembly.
`phase2-machine-development.f3d` is the preserved first checkpoint.
The current file adds segmented divider parts and repairs the mast lock plate screw edge margin.
`assembly-segmented-isometric.png` and `assembly-segmented-front.png` show the current layout.
The earlier assembly images show the first checkpoint.
`lower-y.f3d` and `upper-y.f3d` are independent native stage derivatives.
`frame-cut-list.json` records the extrusion members.

The assembly has four bucket V2 stations in one straight row.
Each station has a fixed-side bucket attachment, a screw-lock carriage, a separate discharge spout, and a front-loading tray cradle.
The divider has one upper Y and two lower Ys.
Two removable adapters connect the tilted upper outlets to the vertical lower inlets.
External split clamps retain these interfaces.

## Sources and update method

The bucket source is `../weighing-bucket-v2/weighing-bucket-v2-prototype.f3d`.
Its current report lists 64 components and 65 joints.
The original bucket files and their cloud versions were not overwritten.

The divider source is the user's `Vertakking` version 7 in the Biomimicry Fusion project.
The source has a 20-degree angle, 15 mm outlet ID, and 1.2 mm wall thickness.
`verification/vertakking-v7-source.f3d` preserves that source.
The stage derivatives change named parameters and retain its internal construction.
The development defaults use 80 mm lower outlet ID and 2.2 mm walls.
The upper outlet ID and lower inlet ID are both approximately 113.137 mm.
The upper inlet ID is 160 mm.
These channel dimensions are provisional engineering choices.
They are not measured flow requirements.

This local assembly uses independent snapshots rather than live cloud links.
Some fixtures and located sections are native base-feature solids derived from reusable source geometry.
The editable source sketches and generation scripts remain in the package.
Changing a layout datum alone does not rebuild every located fixture or adapter.
Update the stage source, regenerate the affected components, and repeat the fit checks after a geometry change.
Do not use the historical build scripts as a one-command production pipeline.
They include the investigation and repair steps from this development session.

## Layout and interfaces

| Reference | Development value |
| --- | ---: |
| Station X positions | -363.55, -158.33, 158.33, 363.55 mm |
| Bucket discharge datum above table | 250 mm |
| Bucket rim above table | 301.48 mm |
| Tray base above table | 50 mm |
| Tray rim above table | 96 mm |
| Spout outlet above table | 104 mm |
| Divider outlet centre overlap | 20 mm |
| Lower Y angle from vertical | 20 degrees |
| Upper Y angle from vertical | 35 degrees |
| Lower outlet leg | 300 mm |
| Upper outlet leg | 400 mm |
| Lower inlet height | 595.39 mm |
| Upper inlet height | 1058.30 mm |
| Frame outside width and depth | 1000 x 400 mm |
| Mast height | 1120 mm |

The mast lock plates extend beyond the frame width.
The overall envelope is approximately 1030 x 400 x 1120 mm.

Only the fixed bucket base attaches to the carriage.
The carriage uses four 5.5 mm holes for M5 screws and metal BSB slot-8 nuts.
Four 4.5 mm holes match the existing fixed bucket base at X = +/-24 mm and Y = 122 and 153 mm.
The station uprights mount between the two horizontal rails.
The side-support tabs use M4 fasteners at Y = 160 mm.

The spout has two integral 3.8 mm locating pins and 4.2 mm mating holes.
One M4 screw at the front right retains the spout outside the product path.
The spout discharges through an opening of approximately 46.6 x 108.6 mm.
The nominal vertical gap to the tray rim is 8 mm.

Each tray enters from the front with its short end first.
Its long dimension runs front to back.
The tray reference uses a 175 x 60 mm top opening, 190 x 75 mm rim, 160 x 47 mm base, 46 mm height, and 0.4 mm thickness.
The taper and square corners are approximations.
The holder clearance is separate from these tray dimensions.

Fixed cable anchors are behind the buckets.
Cable types, bend radii, connector sizes, and slack loops remain physical integration checks.
Do not let a tight cable bridge the load cell.

## Frame and fasteners

The frame uses the approved Bendur BSB 30-series, slot-8 family.
The cross-section comes from the supplier's STEP model.
The catalogue gives a second moment of area of 2.80 cm4 and a mass of 0.90 kg/m.
See the [profile catalogue](https://www.bendur.com/nl/aluminium-profile-slot-8-30x30-bsb-bt0101010800000.html).

The cut list contains about 10.03 m of profile.
Its catalogue mass is about 9.03 kg before brackets and fasteners.
The first beam screening calculation estimates 0.265 mm midspan deflection under an assumed 100 N shared station load.
That calculation assumes two simply supported rails and equal load sharing.
It does not establish joint stiffness, tipping resistance, local screw strength, or PLA creep performance.
The calculation and assumptions are in `verification/frame-screening.json`.

Use matching [BSB slot-8 corner connector kits](https://www.bendur.com/nl/aluminium-corner-connector-bsb-slot-8-30x30-bp0209030208000.html) at the fixed profile joints.
The supplier lists M6 x 14 screws and matching nuts in that kit.
`frame-bracket-plan.json` and `frame-bracket-plan.csv` map 24 provisional bracket locations.
The kit planning count is 24 kits, with 48 included M6 x 14 screws and 48 included M6 slot nuts.
The current native assembly contains a hidden group of numbered bracket clearance boxes.
The assumed 30 x 30 x 28 mm boxes clear the existing machine geometry.
The supplier page does not provide dimensional CAD for this bracket.
Exact bracket geometry, fastener access, joint stiffness, and the full fixture fastener schedule remain unverified.
The native model does not contain verified supplier bracket solids or every screw and washer.

Use matching [BSB slot-8 metal nuts](https://www.bendur.com/nl/hammer-nut-bsb-slot-8-1-5-cp0201000108003.html) for the carriage and divider locks.
M5 is the selected thread for these locks.
Check screw engagement and slot-bottom clearance on the actual nut and profile.
Do not select screw length from the nominal profile size alone.
M4 screws and nuts join the station parts.
Printed pilot holes require a physical thread and clamp test.
No fastener tightening torque is released.
No order was placed.

## Print and fit sequence

Use PLA for all custom printed parts.
`engineering-preview/` contains individual component meshes in model coordinates.
These files are not a complete print release.
`print-review/` contains the same fixture meshes in checked print orientations.
All 35 fixture meshes are closed, connected solids and sliced successfully in a 250 x 210 x 220 mm QA envelope.
The four current mast lock plates are 70 mm wide.
Their crossbar screw centres are 10 mm from the inner edge, with a 7.25 mm nominal hole-to-edge ligament.
The earlier checkpoint placed those screw centres on the plate edge.
Use the current meshes for these plates.
The installed quantities total 44 fixture pieces.
The current fixture support and extrusion totals are recorded in `verification/status.json`.
These figures exclude the divider Ys and the original bucket print sets.
The generic QA G-code is not printer-ready output.
Use `fit-tests/README.md` for the first physical checks.

First complete the original V2 bearing, collar, and horn fit tests.
Then test the station mounting interfaces, the tray cradle with the actual cardboard tray, the spout locating pins, and the removable divider sockets.
Use the actual printer and filament profiles.
The numerical holder fit does not replace this physical check.

The Ys now have printable centre sections, branch extensions, and external rib-retaining split collars.
`divider-print/README.md` gives the quantities, checked printer assignments, joint dimensions, and limitations.
The upper centre uses the Prusa XL envelope.
The upper extensions use the X1 Carbon envelope in the supplied upright orientation.
The other divider parts fit the checked MK4 envelope.
The 14 divider mesh definitions represent 21 installed pieces.
All divider meshes are connected, closed solids and sliced successfully.
The comparison profile estimates 5.7% support extrusion for the complete divider set.
The two centre orientations were compared before selecting inlet-up printing.
Test `fit-tests/divider-joints/` before printing the full divider.
The complete machine remains a development model with unresolved motion and physical validation.

## Verification limits

The first-checkpoint closed-position solid check found no unintended interference among 330 active bodies.
It tested 90 overlapping bounding-box candidates with solid intersections.
It excluded the bucket internal pairs covered by the separate V2 report.
The segmented assembly replaces three unsplit Y bodies with 21 print pieces.
The added divider parts passed 54 candidate solid intersections against each other and the 327 retained active bodies.
No unintended interference was found.
The exact pre-rib partition check found no missing source material.
The native feature diagnostic scan reported no errors.
The subsequent four lock plate replacements passed four candidate intersections and have no new feature diagnostics.
The current assembly therefore has 348 active physical bodies, excluding the hidden bracket study and archived sources.
See `verification/segmented-integration.json` and `verification/mast-plate-edge-fix.json`.
All four 80 mm outlet centres match the station datums within a 0.02 mm CAD check tolerance.
The upper adapter profile planes match both upper Y outlet planes.
The nominal bucket-rim clearance is approximately 2.3 mm at the current geometry.
The verification records distinguish solid checks, static assembly fit checks, slicing checks, and physical validation.
Read the final status in `verification/status.json`.

Fusion crashed twice during attempts to evaluate the assembled bucket motion.
The local checkpoint was saved before those attempts.
Motion verification of this machine assembly remains incomplete.
The original V2 report's 93-pose check does not prove clearance against every new Phase 2 part.
Do not run the failed motion scripts against an important unsaved document.

The SG90 comparison still misses the original three-times torque target.
Its reported ratio is 2.86 times the calculated peak.
The actual load-cell mounting pattern, moment limits, actuator mounting, and assembled friction remain provisional.
Four buckets require 32 bearings.
The earlier inventory record of 22 bearings leaves a shortage of 10 if that count is still current.

No microgreen flow test, weighing test, tray-fill test, or physical frame test was performed.
CAD area ratios do not prove equal distribution or reliable flow.
Keep the bucket height fixed when developing the divider.
Reposition and lock the divider, carriages, and affected supports before repeating clearance checks.
The useful adjustment range remains provisional.
Check comfortable manual feeding reach on the intended table before cutting the frame.
The inlet is approximately 1058 mm above the table in this first layout.
Six nominal tray positions from the seated position to 300 mm forward were clear in the solid check.
A straight 5 mm diameter, 180 mm long driver shaft also cleared the spout retaining screw path.
Real tray corner shape, tool handles, cables, fastener heads, and physical deflection still require checks.
