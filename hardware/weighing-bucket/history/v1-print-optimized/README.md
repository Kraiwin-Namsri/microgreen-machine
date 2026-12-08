# Print-optimized opposed-shell weighing bucket

Design date: 4 November 2026.
Native Fusion document: **Weighing Bucket 410ml - Print Optimized**, in the **Biomimicry** project.
This version replaces the previous seven-part export set.
Keep the two export sets separate.

## Delivered files

- `weighing-bucket-print-optimized.f3d`: native parametric assembly, including editable hardware adapters.
- `exports/`: 15 checked STL parts, in millimetres and already placed in their print orientations.
- `parameters.csv`: all user parameters and their comments.
- `assembly-0.png`, `assembly-30.png`, `assembly-65.png`: closed, intermediate, and open views.
- `validation.json`, `mesh-validation.json`, `torque-sizing.json`: calculation and inspection results.

The assembly has 21 named components and 22 native joints.
Each printed component is one solid body.
Sketch points are dimensioned and fully constrained.
The native hinge limits use `openAngle` and `-openAngle` expressions.
Geometry, capacity, joint locations, and opening limits remain editable in Fusion.

## Mechanical arrangement

Each moving shell has a sloped bottom, two side cheeks, and a low outer upstand.
The front cheek and external crank now detach from each main shell.
Two shared bolts on each side attach both pieces to captive nuts in the main shell.
The fixed funnel, front bearing plate, rear bearing bridge, and guide cover also separate for printing.
A hex key connects the separate servo drive shaft to the left crank.
A short retaining screw holds this key axially.
The key faces carry the drive torque.
The closed bottoms form a 25-degree V.
The meeting line is the lowest part of the product space.
The left shell has a shallow underlap.
The right shell has an underside rebate.
The underlap covers the seam with clearance and has no hook or latch.

The product-facing seam edges have a 0.6 mm radius.
The underlap nose has a 0.4 mm radius.
The cheek leading edges have a 0.8 mm radius and a 2 mm gap.
The cheeks run outside the fixed walls.
The low upstands have 1.5 mm clearance below the fixed walls.
These features avoid sharp opposing edges and a close shearing fit.
Actual stems can bend or bridge these gaps, so closing tests with microgreens remain necessary.

One servo drives the left shell through a replaceable horn coupling.
Two equal rigid rods and a guided slider synchronize the right shell.
All moving links remain outside the product space.
Fixed pads stop the external cranks in the closed position.
The servo must close against these stops without sustained stall torque.

The bucket frame, shells, linkage, servo, and loaded adapter all sit on the loaded end of the cell.
The opposite end connects through its adapter to the fixed base.
Bolt that base to an elevated rigid frame.
Keep the discharge space below the bucket clear.
No support, cable, or tight wire may bypass the sensing beam.

## Main parameters

| Parameter | Initial value | Meaning |
| --- | --- | --- |
| `capacityMl` | 410 | Usable volume, including the closed shells |
| `headroom` | 0.20 | Additional volume divided by usable volume |
| `closedSlope` | 25 deg | Closed bottom slope below horizontal |
| `seamOverlap` | 1.2 mm | Underlap beyond the opposite panel edge |
| `seamClearance` | 0.5 mm | Minimum vertical gap below the opposite rebate |
| `seam` | 0.4 mm | Gap between main bottom-panel edges |
| `openAngle` | `90 deg-closedSlope` | Native hinge travel limit; initially 65 deg |
| `cheekClearance` | 1.6 mm | Cheek offset beyond the fixed wall at its lower datum |
| `cheekGap` | 2 mm | Gap between cheek leading edges |
| `upperWallClearance` | 1.5 mm | Clearance above the low moving upstands |
| `opening` | 100 mm | Square fixed-wall discharge opening |
| `wall` | 2.4 mm | Wall and cheek thickness |
| `doorT` | 3 mm | Bottom thickness normal to its slope |
| `pinBore` | 3.2 mm | Nominal bore for 3 mm metal pins |
| `crankR` | 20 mm | External crank radius |
| `rodL` | 65 mm | Equal rod centre distances |

Use Fusion's user-parameter table to edit these values.
Drive **Left door hinge - DRIVE** to inspect the motion.
Its range follows `openAngle` automatically.
The right shell follows through the physical joint loop.

Capacity changes move the fixed support height with the bucket bridge.
The load-cell and servo patterns are separate parameters.
These patterns are provisional and do not establish a hardware fit.
The `opening` parameter is intended to stay at 100 mm for this version.
Changes outside the inspected combinations need fresh volume, interference, discharge, and torque checks.

## Capacity verification

The lower-shell product space holds **159.5634 ml**.
This includes the space above the underlap and the rounded product-facing seam edges.
Thin assembly gaps beneath the rebate and outside the defined product boundary are excluded from usable capacity.
The model is intended for microgreens and is not a liquid-tight vessel.

The native CAD volume witnesses give:

| Result | Value |
| --- | --- |
| Usable volume | 410.0000 ml |
| Total volume with headroom | 492.0000 ml |
| Fill height above fixed-wall datum | 24.0200 mm |
| Top height above fixed-wall datum | 31.4780 mm |
| Lowest main seam surface | About 26.3 mm below the datum |

The volume witnesses have no solid intrusion from the assembly.
The lower-volume expression agrees with the rounded native CAD witness.
No internal fillets are omitted from this calculation.

The model recomputed at 300, 410, and 600 ml with healthy features and one solid body per component.
Closed geometry also passed checks at slopes of 20 and 30 degrees, overlaps of 0.8 and 1.8 mm, and seam clearance of 0.7 mm.
Those variant checks do not replace a full motion check after a new parameter combination.

## Motion and discharge checks

The full assembly had no solid interference in 93 inspected poses.
The checks used 0.1-degree steps over the first 3 degrees and 1-degree steps through the rest of the 65-degree stroke.
This includes overlap disengagement and the side cheeks.
The right shell followed the left by the same angle in the opposite direction.
The linkage has no toggle in this range.
Its minimum calculated transmission angle is 55.3 degrees.

A 100 x 100 mm vertical prism, extending 100 mm below the datum, had no shell interference at 60 through 65 degrees.
The prism still intersected both shells at 59 degrees.
The 65-degree default gives clearance beyond the first clear inspected pose.
At 65 degrees the bottom panels are vertical, with their product faces about 5.5 mm outside the discharge prism.
This proves geometric clearance, not complete emptying of real microgreens.

Compared with the superseded flat-door linkage:

| Measure | Flat doors | Opposed shells | Reduction |
| --- | --- | --- | --- |
| Shell/door rotation | 90 deg | 65 deg | 27.8% |
| Servo shaft rotation | 90 deg | 65 deg | 27.8% |
| Slider travel | 42.2006 mm | 28.3459 mm | 32.8% |

## Preliminary servo choice

The revised calculated peak torque is **0.05719 N m**.
The three-times sizing target is **0.17157 N m**, or **1.750 kgf cm**.
The peak occurs near the closed position.

The calculation uses fully solid PLA geometry at 1.24 g/cm3, the shell centres of mass, the rods, the slider, 15 g of product, and moving pivot hardware and 14 g for the new moving clamps and key retainer.
It allows 0.005 N m friction at each main hinge, 0.001 N m at each rod pivot, 0.5 N slider breakaway force, and 0.002 N m for motion effects.
These are stated allowances, not measured friction or dynamic tests.

The **TowerPro SG90 Digital** is the preliminary choice.
Its published 1.8 kgf cm at 4.8 V gives 3.09 times the calculated peak.
The 5 g SG51R, at its lower published 0.6 kgf cm rating, does not meet the three-times target.
The SG90 is the smallest of these two checked candidates that meets the target.
Its margin above the three-times sizing target is small.
Measure the assembled breakaway force before committing to this servo.
The available TD-8130MG remains an alternative, but its larger body needs a different adapter.

Measure the selected servo, horn, output-axis location, mounting ears, and cable exit before completing the adapters.
Recheck the choice if measured friction exceeds the allowances.
Do not operate the servo continuously at its stall rating.

## Short hardware list

| Quantity | Hardware | Notes |
| --- | --- | --- |
| 1 | Selected 1 kg beam load cell | Supplied 75/80 mm version and M4/M5 pattern must be measured |
| 1 | SG90 Digital servo, preliminary | Actual mount, horn, and shaft fit remain unverified |
| 2 | 3 mm metal hinge rods | About 135 mm long; cut to the assembled bearing span |
| 2 | M3 hinge-pin retaining screws | Tap the rear 2.5 mm pilots; select length to contact each rod |
| 3 | Smooth 3 mm link pivots with positive retention | Two outer stacks about 9 mm; centre stack about 22 mm |
| 6 | Thin pivot washers | Verify free rotation and axial clearance |
| 6 | M3 adapter fasteners with washers and nuts | Two each at loaded adapter, fixed base adapter, and servo carrier |
| 4 | Load-cell fasteners | Thread, length, head size, and engagement depend on delivered cell |
| 2 | Servo-ear fixings | Depend on the selected servo |
| 2 plus servo screw | M2 flange interface and horn hardware | Actual horn attachment remains provisional |
| 4 | Fixed-base anchors | Match the external support frame |

Use smooth pin surfaces in the moving bores.
Do not clamp a printed pivot stack until it binds.
The centre pivot has a rear travel slot for its head or retainer.
Check the actual head, nut, washer, and retainer envelopes before assembly.
The native model includes screw-head recesses at both cell adapters.
Install the cell screws before attaching the adjoining bridge or base.

## Print quantities and orientations

Print **one of each of the 15 STL files in `exports/`**.
The left and right rods are separate files; print one of each.
The F3D file is the editable assembly, not another print part.
Do not also print the old seven-part set.

All 15 meshes are watertight, have consistent winding, and contain one connected solid.
The files use millimetres.
They are already rotated and placed on the build plate.
Keep that orientation when importing them into the slicer.
All parts fit the nominal build space of the X1 Carbon, Prusa XL, and Prusa MK4.

| File | Quantity | Print face and purpose |
| --- | --- | --- |
| `01_funnel.stl` | 1 | Wide top rim on bed; tapered walls rise from it |
| `02_front_frame.stl` | 1 | Flat mating face on bed |
| `03_guide_cover.stl` | 1 | Broad flat face on bed |
| `04_rear_frame.stl` | 1 | Flat bearing face on bed |
| `05_left_shell.stl` | 1 | Rear cheek on bed; hinge bore vertical |
| `06_left_front_cheek.stl` | 1 | Broad cheek face on bed |
| `07_left_crank.stl` | 1 | Flat crank face on bed; spacers rise vertically |
| `08_right_shell.stl` | 1 | Rear cheek on bed; hinge bore vertical |
| `09_right_front_cheek.stl` | 1 | Broad cheek face on bed |
| `10_right_crank.stl` | 1 | Flat crank face on bed; spacers rise vertically |
| `11_left_rod.stl` | 1 | Broad face on bed; bores vertical |
| `12_right_rod.stl` | 1 | Broad face on bed; bores vertical |
| `13_slider.stl` | 1 | Broad shoe face on bed |
| `14_keyed_drive.stl` | 1 | Flange face on bed; key points upward |
| `15_fixed_base.stl` | 1 | Broad lower face on bed |

The two main shells are 110.4 mm tall in their print orientation.
Use a 5 mm brim on these parts and keep bed adhesion reliable.
Start with PLA, a 0.4 mm nozzle, 0.2 mm layers, four perimeters, and 20% gyroid infill.
Use local solid material around fasteners and pivots.
Inspect the sliced layers and keep bridges over the nut seats short and clean.
Use supports where the preview requires them, especially at the two shell nut seats.
Remove all support from nut slots before inserting hardware.
Avoid support scars on the seam, cheek leading edges, and sliding faces.

The checked PrusaSlicer 2.9.1 profile uses snug supports at a 45-degree threshold.
With the same profile, support extrusion fell from **46.94 cm3 to 3.04 cm3**, a **93.5% reduction**.
The baseline used the best of the inspected orientations for each old part.
The new count is 15 printed pieces instead of seven.
The split adds fasteners and assembly steps but greatly reduces support removal.
These are slicer results, not a physical print test.
The QA profile is included in `verification/slice-qa.ini` as a reference only.
Use the correct printer and filament profiles for actual printing.
No machine G-code is supplied.

Print a small bore, key, nut-slot, and slider fit sample before the complete set.
Ream the nominal 3.2 mm bores as needed for smooth 3 mm metal pins.
Remove burrs from the seam, cheeks, and guide faces.
The hex key has 0.2 mm clearance across flats.
Check the actual fit before tightening its retaining screw.

No STL is released for the load-cell adapters, servo adapter, horn coupling, cell envelope, or servo envelope.
Their editable native components remain in the assembly.
Measure the real hardware before producing those adapters.

## Added fasteners for the print split

These are additional to the hardware list above.
Check the actual bolt heads and nuts before final assembly.

| Quantity | Hardware | Use |
| --- | --- | --- |
| 4 | M3 x 16 bolts and M3 nuts | Front/rear plates to funnel corner bosses |
| 2 | M3 x 18 bolts and M3 nuts | Guide cover to front frame |
| 2 | M3 x 25 bolts and M3 nuts | Left crank and removable front cheek |
| 2 | M3 x 35 bolts and M3 nuts | Right crank and removable front cheek |
| 1 | M3 x 3 grub screw | Left hex drive retention; keep flush inside hub |

This adds 11 screws and 10 nuts.
Use standard M3 nuts with approximately 5.5 mm across flats.
The shell nut insertion slots are 5.7 mm wide.
The solid front shoulders retain the nuts under bolt tension.
Do not substitute a long projecting grub screw at the drive hub.
It can strike the closed stop during rotation.

## Assembly sequence

1. Measure the actual load cell and servo.
Update their separate adapter parameters before printing the adapters.
Install the cell screws before attaching the adjoining bridge or base.
2. Bolt the front plate and rear bearing bridge to the funnel with the four corner fasteners.
Fit the cell and its adapters without contacting the sensing span.
3. Insert the four shell nuts through the underside slots.
Attach each front cheek and crank with the two shared bolts on that side.
Use the shorter spacers and bolts on the left.
Tighten lightly and check that the printed shoulders seat correctly.
4. Install the two smooth metal hinge rods through the bearing plates and shells.
Cut them to the assembled bearing span, about 135 mm.
Tap the rear retaining pilots and secure the rods.
5. Fit the flat slider, both synchronizing rods, and three smooth metal pivots.
The centre pivot needs a smooth 3 mm bearing section over its approximately 22 mm stack.
A threaded M3 bolt section is not an equivalent bearing pin.
Install the guide cover with the two M3 x 18 bolts.
Use washers and positive pivot retention without clamping moving joints.
6. Fit the keyed drive into the left crank and align its retaining dimple.
Tap the radial pilot for the M3 x 3 grub screw.
Keep the screw fully inside the hub envelope.
Fit the measured horn coupling and servo adapter.
7. Move the shells through the complete stroke by hand.
Check nut retention, pin retention, guide movement, and stop contact.
Remove all remaining support and burrs.
Set servo endpoints after this check.
The servo must not hold sustained stall torque against the closed stops.
8. Run bench tests with discarded microgreens.
Check stem trapping, discharge, pivot friction, servo temperature, and weighing stability.

## Load-cell checks still needed

The fully solid printed mass on the weighed side is about 204 g.
With a 9 g servo, 65 g hardware allowance, and 15 g product, the estimated vertical load is about 293 g.
Taring does not remove this dead mass from the cell's mechanical load.

The current layout also gives about 0.239 N m moment about the provisional loaded-end centre and 0.012 N m torsion about the beam axis.
The supplier's nominal 1 kg rating does not verify these eccentric loads or weighing accuracy.
Confirm mounting direction, allowable moment, hole pitch, thread depth, cable exit, and sensing clearance for the delivered cell.
The centre sensing span has no rigid support contact in the model.

Bench tests must establish pivot friction, stem trapping, complete discharge, servo temperature and reliability, weighing stability, and overload behaviour.
The geometric checks do not establish those physical results.

## Sources

- [TinyTronics selected 1 kg cell](https://www.tinytronics.nl/nl/sensoren/gewicht-druk-kracht/load-cellen/load-cell-1kg).
- [TowerPro SG90 Digital specifications](https://towerpro.com.tw/product/sg90-7/).
- [TowerPro SG51R specifications](https://towerpro.com.tw/product/sg51r/).

The supplier pages were checked on 4 November 2026.
