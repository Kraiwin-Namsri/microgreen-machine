# Weighing bucket V2 bearing prototype

Prepared on 5 November 2026.
This is a staged mechanical prototype.
Print and test the small fit pieces before printing the complete assembly.
The complete mesh set is an engineering preview, not a physically validated release.

## Files

- `weighing-bucket-v2-prototype.f3d`: editable native assembly with joints, parameters, bearing envelopes, and cover screw-head envelopes.
- `fit-tests.f3d`: editable native fit-test document.
- `test-pieces/`: 14 STL files in print orientations.
- `test-parts.json`: test file names, quantities, and orientations.
- `engineering-preview/`: 34 assembly STL files, quantity one each, pending the physical gates below.
- `print-parts.json`: preview part mapping and orientations.
- `assembly-0.png`, `assembly-30.png`, `assembly-65.png`: native assembly views.
- `parameters.csv`, `validation.json`, `mesh-validation.json`, `test-mesh-validation.json`, `torque-sizing.json`, and `support-comparison.json`: checks and calculations.
- `verification/`: preserved source archive, native check scripts, raw meshes, and slicing evidence.

The original V1 document remains open with its unsaved changes preserved.
The V1 delivery files remain separate and unchanged.
The V2 and fit-test documents have local F3D archives.
They have not been saved over the V1 cloud file.

## Changes

The fixed upper walls extend by 20 mm.
`upperWallExtension` controls the extension independently of the V1 support height.
The load-cell support, cell adapters, and fixed base keep their V1 datums.
The 100 x 100 mm lower opening and product-facing moving bottom geometry remain unchanged.
The 410 ml target no longer controls the new wall extension.
The computed total product-space envelope is about 722.10 ml.
This is a geometric envelope, not a new recommended operating fill volume.

The exterior front rim has a local clearance for the guide.
The internal containment wall remains continuous.
The divider outlet and its stand are not modeled.
Its installed overlap, clearance, and spill performance remain unverified.

Eight 3 x 8 x 4 mm bearings replace the moving printed pivot surfaces.
Each shell has a bearing at each end.
Each linkage rod has a bearing at each end.
The stationary main hinge rods remain fixed in the frame.
The remaining rotating printed passages have 4.2 mm relief around those rods.
The left crank already has a larger through hex socket at that location.
The keyed drive remains intact.

Each bearing housing has a shoulder and a removable screw cover.
The nominal seat is 8.15 mm diameter with 0.2 mm axial bearing float.
This is a provisional printed slip fit.
Do not use glue or a forced press fit.
The cover and shoulder openings are 6.5 mm.
Check their contact against the exposed outer ring on the actual bearing.
The unidentified bearing's exact outer-ring land and corner radius remain unknown.

The user measured the exposed inner-ring diameter as 4 mm.
Printed collars use 3.8 mm contact tips, a 3.15 mm bore, and reinforced 6 mm bodies where clearance permits.
The narrow tips require careful printing and physical inspection.
The collars carry clamp force through the bearing inner rings.
The covers retain the outer rings independently.
The user's 9 mm OD, 4.4 mm ID washers do not touch the bearing faces in this design.
The larger printed washer faces sit outside the moving covers.

The slider stays unchanged.
A small separate slot gauge reproduces its guide-cover clearance for the joint test.

## Horn interface

The user confirmed 7 mm from the centre screw to each selected arm hole.
The hole spacing is therefore 14 mm.
The user measured 1.35 mm arm thickness, 6.85 mm hub outside diameter, and 3.75 mm hub thickness.
The plate has a flat face, 14 mm arm-hole spacing, and a 7.15 mm centre opening.
Two separate M3 positions attach the plate to the drive flange.
They do not depend on the horn hole pattern.
The servo carrier routes around the larger plate sweep.

The arm-fixing holes remain nominal 2.2 mm clearances from the existing provisional M2 interface.
The actual arm fixing type and hole diameter were not measured.
Do not force M2 screws into smaller horn holes or drill the horn to match this preview.
Verify the existing fixings with the horn test piece.
No new horn fixing type is prescribed before that check.

Install the horn and centre screw before connecting the removable plate to the drive flange.
Release the plate's two M3 fasteners for centre-screw service.
The stationary hinge rod obstructs a straight tool path through the fully assembled mechanism.
The centre opening provides access with the plate detached from the drive flange.
The hub projection direction and complete servo mounting pattern still need a physical fit check.
No servo-carrier STL is released.

## Print the fit pieces first

Use the supplied STL orientations.
Start with PLA, a 0.4 mm nozzle, 0.2 mm layers, four perimeters, and 20% infill.
Use the actual printer and filament profiles.
The included slicing profile is a QA reference, not machine G-code for printing.
Inspect the narrow collar lips in the slicer before printing.
Keep support and brim residue off all ring-contact faces.

| Files | Print quantity | Purpose |
| --- | --- | --- |
| 01, 02, 03 | One each | 8.05, 8.15, and 8.25 mm seat coupons |
| 04 | One | Common removable seat cover, used on one coupon at a time |
| 05 through 13 | One each | Complete two-bearing centre linkage joint and guide-slot gauge |
| 14 | One | Horn hole alignment, flat seating, hub, and screw-access test |

The covers use flush M3 countersunk screws.
Raised screw heads do not fit the shell support recesses.
The countersinks have a 6.4 mm entry and a 90-degree cone.
They are designed around a head no larger than 6 mm, with the modeled head recessed 0.2 mm.
Check the actual head profile in the common cover coupon.
A head that projects beyond the cover face fails this test.
Do not compensate with a loose cover screw.
Use M3 cover screws with suitable engagement in the printed 2.5 mm pilots.
About 6 mm length is a starting point; verify engagement and projection on the coupons.
Form or tap the printed threads without forcing the pilot or splitting the housing.

### Seat test

Try one bearing in each seat coupon.
Record which seat permits insertion and removal by hand without loose radial rocking.
Fit the common cover with its screws seated.
Confirm that the bearing remains free and can still be removed after the cover comes off.
Confirm that the shoulder and cover touch the outer ring and clear the shield and inner ring.
If the cover contacts a shield, change `bearingRelief` after measuring the actual outer-ring land.
Do not proceed to the full print set until the seat and ring contact pass.

### Complete linkage joint test

This test uses two bearings, the two short arms, two covers, the slider block, three collars, and the guide-slot gauge.
It reproduces the wider centre stack rather than only the simpler outer pivot.

Use a smooth 3 mm bolt shank across both bearing bores.
The far bearing ends 23 mm from the underside of the bolt head.
The nut face starts 28 mm from that head datum.
A partly threaded M3 x 45 bolt can be suitable if its measured smooth shank reaches at least 23 mm and its thread begins before the nut face.
Do not infer its shank length from the package label.
A fully threaded bolt is not a validated bearing journal.
Do not file or ream the metal bearing bore to accept a bolt.
Use the existing smooth pivot only if its journal and positive retention meet the complete new stack.

Assemble this clamp path from the bolt head toward the nut:

1. Slider block, 4 mm thick.
2. Inboard collar, 5 mm total length.
3. Near bearing inner ring, 4 mm wide, inside the near arm.
4. Middle collar, 6 mm long.
5. Far bearing inner ring, 4 mm wide, inside the far arm.
6. Outboard collar, 3 mm long, plus its integral 2 mm printed washer.
7. M3 retaining nut.

Seat each bearing against its arm shoulder and fasten its cover independently.
The guide-slot gauge lies between the slider block and the near arm.
Its rear face is 0.3 mm from the slider face.
Its front face is 0.5 mm from the near arm.
The narrow neck of the inboard collar passes through its 4.2 mm slot.
The gauge is a clearance witness, not part of the nut clamp path.

Seat the retaining nut firmly against the complete clamp stack.
Do not leave it loose to set pivot friction.
Both arms must turn freely relative to the clamped inner-ring stack.
The arms and covers must clear the collars, printed washer, guide gauge, screw heads, and each other.
Check the collar contact on the inner rings with magnification if needed.
Stop if a collar touches a shield, buckles, cracks, or becomes rough when the nut seats.
Repeat rotation after the joint has remained clamped for several hours and again the next day.
Printed spacers can compress and creep.
This test does not establish a safe tightening torque or make the collars equivalent to metal spacers.

For the assembly's two outer pivots, the analogous head-to-nut stack is 14.7 mm.
The bearing ends 10.3 mm from the bolt head.
A partly threaded M3 x 30 bolt is suitable only if its measured journal and thread positions meet that stack.
Check excess thread projection before assembly.

### Horn test

Fit the actual horn to file 14.
Confirm that both selected arm holes align together.
Confirm that the arms seat flat and that the 6.85 mm hub clears the centre opening.
Check the 3.75 mm hub thickness in the intended orientation.
Confirm centre-screw insertion and tool access with the plate detached.
Check the actual arm fasteners and the two independent M3 attachment positions.
The short cross arms, fixing heads, and nuts must not hold the main arms above the flat face.
Report any rocking, contact, hole offset, or insufficient screw clearance before the complete print set.

## Assembly preview

The preview has 34 STL pieces, quantity one each.
Do not combine them with V1 components.
Do not print the whole preview before the fit gates pass.
The F3D assembly and hardware envelopes are not additional print parts.

Use the V1 assembly sequence, with the revised bearings, covers, collars, and joint clamp stacks described above.
Use the existing smooth main rods if their length and retained engagement fit the new supports.
The modeled support span is 130 mm before end projection.
Do not shorten existing rods until the physical support and drive assembly has been measured.
The rear radial M3 screws retain those rods.
Do not use them to set bearing friction.
The main hinge collars locate the inner rings against the fixed end supports.

The M3 hardware changes include 16 flush cover screws, two drive-plate attachment bolts and nuts, and suitable retained M3 linkage pivots.
Existing frame, crank, and key-retention hardware remains required.
No metal spacers or adhesive bearing retention are added.
Load-cell and servo mounting hardware remain provisional as in V1.
No load-cell adapter or servo carrier STL is released.

## Verification and limits

The native feature check is healthy, with no unconstrained sketch points.
The motion check covers 93 poses, including 0.1-degree steps over the first 3 degrees.
The right shell follows the left in the opposite direction.
The 100 x 100 mm discharge prism is clear from 60 through 65 degrees.
The shells still intersect that prism at 59 degrees.
The checked wall extensions are 15, 20, and 25 mm at the closed pose.
The default is 20 mm.
Those variants keep the same cell and fixed-base bounds.
They do not establish a full-motion result at every possible parameter combination.

The checks use solid geometry and the modeled hardware envelopes.
They do not prove printing tolerance, ring contact, actual screw fit, bearing quality, compression, creep, microgreen discharge, or weighing accuracy.
Cover screw threads are represented by the printed pilots, not modeled helical thread interference.
The actual horn, servo fixings, and all unspecified fastener heads remain physical fit checks.

The final numerical results are:

| Check | V2 result |
| --- | --- |
| Native components | 64, including 8 bearing envelopes and 16 cover-head envelopes |
| Assembly preview meshes | 34 valid solids |
| Fit-test meshes | 14 valid solids |
| Required servo travel | 65 degrees |
| Slider travel | 28.3459 mm |
| Peak calculated drive torque | 0.06162 N m |
| Three-times torque target | 0.18485 N m |
| SG90 ratio to calculated peak | 2.86 times |
| Fully solid printed mass on weighed side | 249.8 g |
| Total estimated weighed load | 363.8 g, including 90 g hardware allowance, 9 g servo, and 15 g product |
| Estimated loaded-end moment | 0.297 N m |
| Estimated beam-axis torsion | 0.014 N m |
| QA support extrusion | 6.31 cm3, compared with 3.04 cm3 for V1 |

The torque calculation uses transformed native centres of mass at the checked motion poses.
It uses numerical potential-energy differences plus explicit hardware, product, friction, and dynamic allowances.
Each bearing is provisionally assigned 1.5 g until weighed.
The calculation retains 0.005 N m per main hinge, 0.001 N m per rod pivot, and 0.5 N slider breakaway force.
The dynamic allowance is 0.002 N m.
These friction values are allowances, not bearing measurements.
The fully solid mass is a conservative print-material estimate, not a weighed assembly result.
All 34 preview parts slice with the QA profile and fit within 140 x 125 x 115 mm individually.
The support increase is recorded rather than hidden by the V1 comparison.
The tall shell parts still need a brim and careful support removal from their bearing and nut features.

The provisional SG90 comparison fails the three-times sizing target with the retained V1 friction allowances and updated moving mass.
Do not reduce those allowances merely because bearings are present.
Measure assembled breakaway force after the physical joint tests.
If the measured result still misses the target, discuss the smallest actuator or hardware change before adding it to the design.

The load cell remains a provisional 1 kg envelope.
The added printed and hardware mass increases its dead load and eccentric moment.
Taring does not remove those mechanical loads.
The actual cell mounting pattern, moment limits, torsion limits, and weighing stability still need verification.
Electronics, firmware, controls, the divider stand, spout, and tray holder remain outside this revision.

## Sources

[NHBB bearing mounting guidance](https://www.nhbb.com/knowledge-center/engineering-reference/miniature-instrument-bearings/recommended-fits) supports correct ring contact and suitable fits.
It does not establish dimensions for the unidentified bearing.
[TowerPro SG90 Digital](https://towerpro.com.tw/product/sg90-7/) publishes the 1.8 kgf cm stall rating used in the provisional comparison.
Both sources were checked on 5 November 2026.
