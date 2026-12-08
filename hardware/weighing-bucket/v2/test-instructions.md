# V2 fit-test pack

Print these 14 small pieces before the complete bucket assembly.
The package contains editable native tests and STL files in print orientations.
It has no machine G-code.
The full V2 assembly remains a preview until physical fit, free rotation with the nut seated, and actuator margin pass.

The actual bearing envelope is user stated as 3 x 8 x 4 mm.
The user measured its exposed inner-ring diameter as 4 mm.
The contact tips are 3.8 mm OD with a 3.15 mm bore.
The shoulder and cover openings are 6.5 mm and must clear the actual bearing shield while retaining the outer ring.
Printed spacers can compress or creep.
The user's 9 mm OD, 4.4 mm ID metal washers do not contact the bearing rings in this design.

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

