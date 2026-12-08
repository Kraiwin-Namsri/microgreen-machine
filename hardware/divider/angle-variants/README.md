# Y-branch print variants

All files use millimetres.
The outlet inner radius is 7.5 mm in every file.
Theta is the angle of each branch from the inlet axis.
The full angle between the two outlets is twice theta.

| Theta | Wall | Overall height | File |
| --- | --- | --- | --- |
| 5 deg | 0.4 mm | 108.42 mm | Microgreens_Y_theta_05_wall_0p4.3mf |
| 15 deg | 1.2 mm | 44.45 mm | Microgreens_Y_theta_15.3mf |
| 25 deg | 1.2 mm | 36.87 mm | Microgreens_Y_theta_25.3mf |
| 35 deg | 1.2 mm | 35.56 mm | Microgreens_Y_theta_35.3mf |
| 45 deg | 1.2 mm | 33.37 mm | Microgreens_Y_theta_45.3mf |

The 5-degree version uses the approved 0.4 mm wall and a 0.5 mm fillet radius.
The other versions use a 1.2 mm wall and a 1.5 mm fillet radius.
The shallow-angle models are taller because the outlet length increases to keep both outlets separate.
The files contain model geometry without slicer settings.

Every version passed the CAD feature-health, port, symmetry, normal wall-offset and sketch-constraint checks.
All five meshes are closed, consistently oriented and have no non-manifold edges in the edge-incidence check.
The mesh volumes differ by less than 2% from the CAD material volume for the thin-wall 5-degree version and less than 0.5% for the other versions.
The 45-degree model has a maximum sampled normal mismatch of 0.0114 degrees on blend-corner edges about 0.024 mm long.
The corresponding edge-length-times-angle residual is less than 0.00001 mm.
The original Fusion document was restored to its initial theta value of 20 degrees.
