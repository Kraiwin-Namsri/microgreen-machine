# Start-printing batch, 5 November 2026

Print one of each STL in this package.
These are prototype parts.
This is not a release of the complete bearing assembly.

## Funnel

`01_01_Bucket_and_weighed_frame.stl` is the taller V2 funnel.
Keep its supplied orientation, with the wide top rim on the bed.
Use your printer and filament profile.
The V2 bearing and clamp revisions will retain this funnel mounting interface.
Inspect the support preview around the mounting features.

## Replacement for failed fit-test part 11

The original `11_joint_collar_in.stl` broke during support removal.
Do not print it again for this test.
Print one `11A_joint_collar_neck.stl` and one `11B_joint_collar_boss.stl` instead.
Their combined length is still 5 mm.
These are test replacements, not two additional spacers.
Do not fit the original 11 as well.

Keep the supplied orientations.
Print both replacement pieces with supports OFF and brim OFF.
Use 0.2 mm layers and the same material as the other fit pieces.
The small neck is a thin tube, 3 mm long.
The boss is 2 mm long, with its broad 6 mm face on the bed and its narrow tip pointing upward.
Both pieces have healthy native features, valid solid meshes, and support-free toolpaths in the reference PrusaSlicer check.
This does not prove their physical strength.
Print them separately from the funnel, or use separate object settings for supports and brim.
Let the bed cool before gently releasing the small pieces.
Do not pull them off by the narrow tip.

For a later joint check, assemble the slider block 09, then 11A, then 11B.
The broad face of 11B touches 11A.
Its narrow tip contacts the inner ring of the bearing in arm 05.
The other joint pieces and the 28 mm nominal head-to-nut clamp stack remain unchanged.
The gauge 10 passes around 11A.
Do not use glue between 11A and 11B.

## Reuse V1 parts

The guide cover, slider, and fixed support base retain their V1 geometry.
Reuse those existing parts if they are undamaged and dimensionally suitable.
There is no need to reprint them solely for the wall extension.

## Remaining decisions

The current bearing covers require flush countersunk M3 screw heads.
The user does not have those screws.
The remaining bearing parts are held until the available M3 head dimensions are accounted for.
The complete V2 model remains a preview.
The SG90 torque margin and tight-nut free rotation remain unverified physically.
No additional seat or horn fit trials are requested before this print batch.
