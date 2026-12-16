# Segmented divider development print set

Prepared on 5 November 2026.
Use this set for development and fit tests.
Physical fit, strength, creep, and product flow remain unvalidated.

## Native models

`lower-y-segmented.f3d` and `upper-y-segmented.f3d` retain the original editable Y history as hidden reference geometry.
The visible print components are independent native solid snapshots.
The preferred machine assembly is `../phase2-machine-segmented.f3d`.
The original unsplit stage files remain available as source derivatives.
A parameter change in a source Y does not rebuild the split parts automatically.
Regenerate the split parts and repeat the checks after each source change.

Each Y has one centre, two branch extensions, and four collar halves.
The machine uses two lower Ys and one upper Y.
There are 14 mesh definitions and 21 installed print pieces.
The lower extensions are 130 mm long.
The upper extensions are 220 mm long.
Both split planes lie in circular, straight channel sections.
The exact solid partition check found no missing source material before adding the external ribs.
The ribs and collars do not change the nominal internal channels.

## Print orientations

Use the files in `oriented/`.
Files outside that folder retain assembly coordinates.
Use PLA and the actual printer and filament profile.
The numerical checks used a 0.4 mm nozzle, 0.2 mm layers, four perimeters, 20% infill, automatic supports at 45 degrees, and a 5 mm brim.
Those settings are a comparison profile, not a released machine profile.

| Part | Quantity | Checked envelope | Orientation |
| --- | ---: | --- | --- |
| Lower centre | 2 | 250 x 210 x 220 mm, MK4 family | Inlet up, supports enabled |
| Lower extension, each side | 2 each | 250 x 210 x 220 mm | Branch axis vertical |
| Lower collar half, each file | 2 each | 250 x 210 x 220 mm | Branch axis vertical |
| Upper centre | 1 | 360 x 360 x 360 mm, Prusa XL | Inlet up, supports enabled |
| Upper extension, each side | 1 each | 256 x 256 x 256 mm, X1 Carbon | Branch axis vertical |
| Upper collar half, each file | 1 each | 250 x 210 x 220 mm | Branch axis vertical |

The upper centre is approximately 302.8 x 164.4 x 226.4 mm.
All 14 meshes are connected, closed solids and sliced successfully.
For the installed quantities, the comparison profile estimates approximately 102.6 cm3 of support in 1784.9 cm3 of total extrusion, or 5.7%.
These figures cover the divider parts only.
The centre sections need accessible internal support removal.
Check every channel for remaining support before assembly.
Do not run the generic QA G-code on a printer.

## Joint construction

The channel ends meet at a nominal butt face.
Each mating part has a 2 mm radial rib with a 2 mm axial width.
Each rib lies 8 to 10 mm from the butt face.
The split collar captures both ribs in internal grooves.
The nominal bore and groove radial clearances are 0.25 mm.
Each groove has 0.3 mm clearance at each axial end of its rib.
The two collar halves have a nominal 1.2 mm parting gap.
The nominal collar length is 36 mm.

Each joint uses two M4 through bolts, two metal nuts, and four washers.
M4 x 35 mm is the development selection for the 26 mm ear span.
Confirm the actual washer stack, nut engagement, and tool access on the coupons.
Six machine joints require 12 bolts, 12 nuts, and 24 washers.
The hardware is not included in the mesh count.
No tightening torque or load rating is released.

Test `../fit-tests/divider-joints/` first.
Reject a joint if its ribs cannot seat, the bore crushes before retention, the ears crack, or the channel has an unacceptable step or gap.
The collar must capture both ribs without adhesive or a screw entering the channel.
A physical fit test must set the final tolerances and clamp force.
