# Divider joint fit tests

Use PLA and the intended printer profile.
This folder contains two stub sizes and one collar pair for each size.
The native file `divider-joint-fit-tests.f3d` shows both assembled test joints.

For each size, print two copies of `*-ribbed-stub.stl` and one copy of each `*-collar-a.stl` and `*-collar-b.stl`.
That gives eight pieces for both sizes together.
The supplied mesh orientations put an open annular end on the bed.
The stubs are 18 mm long and reproduce the 2.2 mm wall and external retaining rib.
The collars are the same geometry as the full divider joints.

Use two M4 x 35 mm bolts, two metal nuts, and four washers per joint.
Treat the screw length as a development selection until the actual hardware stack is checked.
Put the two plain stub ends together.
Fit the collar around both ribs.
The ribs must sit inside the collar grooves.
Tighten both bolts evenly and inspect the PLA ears.
No tightening torque is specified.

Check hand assembly, rib seating, bolt access, nut engagement, and the remaining parting gap.
Check the channel for a step or gap.
Pull and twist the joint by hand and check for movement or damage.
Record the printer, filament, observed dimensions, clamp setting, and result.
Repeat after a sustained clamp test to check PLA creep.
A hand test does not establish a machine load rating.
Adjust and retest the tolerances before printing full branches.
