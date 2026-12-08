# Weighing bucket V2 - round M3 heads

Prepared on 5 November 2026.
This complete export is a mechanical prototype for the next assembly.
It uses the reported fit results and your measured M3 heads: 5 mm diameter and 3 mm height.
The full assembly has not yet been tested with tightened fasteners.

## Open in PrusaSlicer

1. Open `weighing-bucket-v2-COMPLETE-40-parts.3mf` for all 40 named printed parts.
2. Keep the objects separate and keep their scale at 100% in millimetres.
3. Select your actual printer and PLA profiles.
4. Choose 0.20 mm layers, the Arachne perimeter generator, four perimeters, and 20% infill.
5. Print one of each required object.

The complete collection spreads the parts over a large virtual area.
It is an inventory, not one printable bed.
Move parts to separate beds before slicing.
For less manual arrangement, use `plates/plate-01.3mf` through `plate-03.3mf` instead.
Those three files contain all 37 main parts exactly once and fit a 250 x 210 mm bed.
The three optional mounting parts are in `OPTIONAL-3-mounting-parts.3mf` and `STL-optional-hardware-fit/`.
Their load-cell and servo mounting patterns remain unverified against your hardware.
Print them only if you need those provisional mounts.
Do not print both the complete collection and the plate files.
They contain the same main parts.

The 3MF files contain geometry, names, print orientations, and object settings.
They do not contain your printer preset, filament preset, or machine G-code.
Use your own presets and inspect the sliced preview.
The individual STL files are a fallback if a slicer does not retain the object settings.

## Support settings

All collars, files 24 through 36, must have supports OFF and brim width 0.
The 3MF files include these object settings.
Keep their supplied print orientation.
The wide face is on the bed where the shape has a wide face.
Both halves of the middle collar print separately without a trapped underside.
The centre neck, file 32, is a straight small tube.

Other objects have supports enabled and a 5 mm brim in their 3MF object settings.
Automatic support generation must also be enabled in your print profile.
The tall shells need the supplied orientation and a brim.
Remove support carefully from their bearing seats and screw features.

PrusaSlicer reports low bed adhesion for file 32 because its contact area is small.
Use a clean plate and a slow first layer, about 15 mm/s.
Inspect its first layer before leaving the printer.
Do not add supports to this tube.
If it comes loose, stop that object and print it again separately.
Check the narrow ring-contact tips in the sliced preview.
Do not allow support or brim residue on the bearing-contact surfaces.

## Changes from the earlier V2 export

The nominal bearing seat remains 8.15 mm, as in fit piece 02.
Your reported 02 fit is retained without changing the nominal seat from the unexpected 01/03 fit order.
The cover thickness is now 3.6 mm.
Each cover has a 5.4 mm cylindrical recess for a 5 x 3 mm M3 head.
The modeled head sits 0.2 mm below the outer face.
Countersunk screws are no longer required at these covers or the two drive-plate positions.

The bearing locations, shoulders, collars, and nearby clearances changed together to accommodate the thicker covers.
The centre inboard collar is now a separate 3 mm neck and 2 mm boss.
The centre middle collar is now two 3 mm halves.
There is no glue joint.
These pieces become one clamped stack during assembly.
The horn coupling plate is now 3.8 mm thick with recessed round heads.
Print the new plate, file 37.
The old horn test piece is only a fit reference.

Use this export as one matching revision.
Do not mix its shells, covers, cheeks, drive plate, or collars with the old V2 preview.
The new export numbers identify full assembly parts, not the earlier test pieces.
For example, new file 11 is a synchronising rod; old test piece 11 was the failed collar.
`parts-list.csv` maps every new file to its component and quantity.

## Minimum assembly notes

Use eight 3 x 8 x 4 mm bearings.
Fit each bearing against its housing shoulder, then fit its removable cover.
The cover and shoulder retain the outer ring.
The collar tips contact only the inner ring.
The nominal collar tip is 3.8 mm diameter around a 3.15 mm bore, based on your measured 4 mm exposed inner ring.
Actual ring contact, shield clearance, and rotation with seated nuts remain unverified.

The covers need 16 M3 screws with heads no larger than 5 mm diameter and 3 mm height.
Choose shank length for the local housing and verify engagement without bottoming out or projecting into moving parts.
A 4 mm shank is a starting point for the main hinge covers; the thicker link housings can accept longer engagement.
Do not force a screw into a printed pilot or tighten against a bottomed screw.
The head measurement alone does not establish screw length.

The centre linkage clamp stack, from bolt head to nut, is:

1. Slider block, 4 mm.
2. Centre neck, file 32, 3 mm.
3. Centre inboard boss, file 33, 2 mm.
4. Near bearing inner ring, 4 mm.
5. Middle near half, file 34, 3 mm.
6. Middle far half, file 35, 3 mm.
7. Far bearing inner ring, 4 mm.
8. Centre outboard collar and integral washer, file 36, 6.8 mm.
9. Retaining nut.

The centre head-to-nut stack is 29.8 mm.
The smooth journal must cover both bearing bores through at least 23 mm from the underside of the head.
An M3 x 45 partly threaded bolt is suitable only if its measured journal and thread positions fit that stack.
The two outer linkage stacks are 16.5 mm each.
Their smooth journals must reach at least 10.3 mm from the head.
An M3 x 30 partly threaded bolt is suitable only if its journal and thread positions fit.
Do not use threaded bearing journals as a substitute for a smooth journal.
Do not leave a retaining nut loose to adjust pivot friction.
Printed collars can compress and creep; no tightening torque has been validated.

An undamaged old test piece 12 can replace both middle halves together if it fits the same 6 mm gap.
Do not add it to the two new halves.
Do not reuse the broken old test piece 11.

The horn plate retains 14 mm between the two selected arm holes and a 7.15 mm centre clearance for your 6.85 mm hub.
Your horn fit report was flat seating, no rocking, acceptable size, and some hub clearance.
The horn arm holes remain nominal 2.2 mm clearances from the existing M2 interface.
The actual arm fastener type remains unverified.
The two independent M3 fasteners connect the plate to the keyed drive flange.
Install the servo horn and its centre screw before connecting the removable plate to that flange.
Detach the plate for centre-screw access.

## Checks and remaining limits

The native model has 76 components, including hardware envelopes.
Only 40 are printed parts: 37 main parts and 3 optional mounting parts.
All exported meshes are single connected, closed solids with consistent winding.
All 40 parts slice individually with the QA profile.
All 13 collars slice with zero support and zero brim.
The native motion check covers 93 positions from 0 to 65 degrees with no solid collisions.
The 100 x 100 mm discharge prism is clear from 60 through 65 degrees.
The 20 mm upper-wall extension gives about 722.10 ml of geometric product space.
This is not a recommended operating fill volume.
The load-cell support and fixed-base datums remain unchanged.

The checks include the new round screw heads and modeled linkage and plate nuts.
They do not establish printed fit, bearing ring contact, collar strength, creep, actual screw engagement, discharge performance, or weighing accuracy.
The servo and load-cell envelopes and mounting patterns remain provisional.
The divider stand, electronics, controls, and firmware are outside this export.

The calculated peak drive torque is 0.06249 N m with the retained friction allowances.
The SG90 comparison gives 2.82 times the calculated peak, below the three-times sizing target.
This remains unresolved until assembled breakaway torque is measured or the actuator choice changes.
The estimated weighed load is 373.7 g using fully solid printed mass and hardware allowances.
The load cell's actual moment and torsion limits remain unknown.

## Included evidence

The native editable assembly is `weighing-bucket-v2-round-heads.f3d`.
The three assembly images show 0, 30, and 65 degrees.
The JSON and CSV files record parameters, physical feedback, part mappings, mesh checks, motion checks, slicing checks, and torque estimates.
The native archive includes hardware envelopes for reference; do not print those envelopes.
The earlier V1 and V2 files remain separate.
The new document has not been saved over the original cloud model.
