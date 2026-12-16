# Phase 2 integration fit tests

Print these parts in PLA with the actual printer and filament profile.
The supplied STL orientations put their intended print faces on the bed.
Start with a 0.4 mm nozzle, 0.2 mm layers, four perimeters, and 20% infill.
Review small pin features, clamp ears, and local supports in the slicer.

The files are fit-test parts, not permission to print the complete machine.
Complete the separate bucket V2 bearing and horn tests first.

## Small coupons

- `01_stage_tube_coupon.stl` represents the 117.537 mm outside diameter and 113.137 mm bore at the interstage tube interface.
- `02_stage_socket_coupon.stl` represents the 118.037 mm slip bore, 124.137 mm outside diameter, and 2 mm compression slit.
- `03_bucket_overlap_tube.stl` represents an 80 mm bore and 84.4 mm outside diameter at a final divider outlet.

Try the stage tube in the socket by hand.
It must enter and leave without forcing, splitting, or large radial rocking.
Fit one matching pair of split clamps over the socket.
Use M4 through bolts and nuts that fully engage without contacting adjacent parts.
M4 x 40 mm is a starting length for the approximately 28 mm ear stack, subject to the actual washers and nut.
Do not use excessive screw force to compensate for an incorrect printed bore.
Check retention again after the PLA has remained clamped for several hours and the next day.
No clamp tightening torque or load rating has been established.

Hold the bucket overlap tube at the modeled 20-degree angle.
Check the complete outlet edge inside the actual bucket opening at the modeled 20 mm vertical centre overlap.
Confirm clearance around the opening and through the nearby mechanism.
Do not let the tube carry load on the bucket.

## Full-size interface parts

Print one tray cradle and try the actual cardboard tray.
Insert and remove it from the front, short end first.
Check the rim, taper, corner shape, and rear stop.
The nominal model does not include measured cardboard corner radii or manufacturing tolerances.

Print one spout support ring and one discharge spout.
Both locating pins must enter together without forcing or rocking.
Fit the front right retaining screw outside the product path.
Check seating, removal, and tool access with the actual bucket installed.
Do not remove material from the weighed bucket to make this fixed spout fit.

Print one carriage plate and test it on the actual BSB 30-series slot-8 profiles and metal M5 nuts.
Check screw engagement and clearance to the slot bottom before tightening.
Verify that the plate slides during setup and stays fixed after locking.
Check the four existing bucket-base holes separately from the provisional load-cell interfaces.

Stop the full build if a fit fails.
Record the actual printer, PLA, fit, and any measured offset before changing the corresponding source geometry.
