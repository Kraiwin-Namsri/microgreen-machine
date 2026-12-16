# Y-branch angle variants

The team printed five versions of the Y-branch, each with a different branch angle.
The print files of these five variants are not part of this repository.
Every variant comes from the parametric base model in [`../y-branch-v3/`](../y-branch-v3/) ([`Microgreens_Y_01.f3d`](../y-branch-v3/Microgreens_Y_01.f3d)).
Each variant differs only in a few parameter values, so you can make any of them yourself.
`verification.json` contains the checked angles and the measured results of the five variants.

All values use millimetres.
Theta is the angle of each branch from the inlet axis.
The full angle between the two outlets is twice theta.

## Make a variant

1. Open the base model in Fusion: [`../y-branch-v3/Microgreens_Y_01.f3d`](../y-branch-v3/Microgreens_Y_01.f3d).
   The `.f3d` files are stored with Git LFS, so run `git lfs install` before cloning.
   The variants use the compact print size (outlet inner radius 7.5 mm).
   That size is already set in [`../print-test/Microgreens_Y_print_test.f3d`](../print-test/Microgreens_Y_print_test.f3d), the scaled-down copy of the same parametric model.
   If you start from `Microgreens_Y_01.f3d`, first set `r_end = 7.5 mm`, `wall = 1.2 mm` and `r_blend = 1.5 mm`.
2. Open **Modify > Change Parameters**.
3. Set the user parameter `theta` to the branch angle you want, for example `25 deg`.
4. For the 5-degree variant, also set `wall = 0.4 mm` and `r_blend = 0.5 mm`.
   The other variants keep `wall = 1.2 mm` and `r_blend = 1.5 mm`.
5. Let the timeline recompute and check that every timeline item is healthy.
   The outlet length follows automatically through `l_out = max(l_out_base; l_out_min)`, so the two outlets stay separate at small angles.
6. Export the body as a 3MF file in millimetres (**File > 3D Print** or **File > Export**) and slice it with your own printer settings.
7. Set the parameters back to their original values before you save the base model.

Parameter combinations outside the tested range are not validated.
See [`../y-branch-v3/verificatie.md`](../y-branch-v3/verificatie.md) and [`../print-test/verificatie.md`](../print-test/verificatie.md) for the tested values.

## The five variants

| Theta | Wall | Fillet radius (`r_blend`) | Overall height |
| --- | --- | --- | --- |
| 5 deg | 0.4 mm | 0.5 mm | 108.42 mm |
| 15 deg | 1.2 mm | 1.5 mm | 44.45 mm |
| 25 deg | 1.2 mm | 1.5 mm | 36.87 mm |
| 35 deg | 1.2 mm | 1.5 mm | 35.56 mm |
| 45 deg | 1.2 mm | 1.5 mm | 33.37 mm |

The outlet inner radius is 7.5 mm in every variant.
The 15-degree variant is the same geometry as the [print test](../print-test/).
The shallow-angle models are taller because the outlet length increases to keep both outlets separate.

## Verification

`verification.json` records, per variant, the angle, wall, port positions and radii, CAD volume, overall size and the mesh checks of the original print files.
Every variant passed the CAD feature-health, port, symmetry, normal wall-offset and sketch-constraint checks.
All five meshes were closed, consistently oriented and had no non-manifold edges in the edge-incidence check.
The mesh volumes differed by less than 2% from the CAD material volume for the thin-wall 5-degree variant and less than 0.5% for the other variants.
The 45-degree model has a maximum sampled normal mismatch of 0.0114 degrees on blend-corner edges about 0.024 mm long.
The corresponding edge-length-times-angle residual is less than 0.00001 mm.
The `file` entries in `verification.json` name the original print files; those files are not in this repository.
After the checks, the Fusion document was restored to theta = 20 deg (`restored_theta`).
