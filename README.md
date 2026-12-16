# Microgreens Portioning and Packaging Robot for Vertical Farms

A modular machine that portions loose microgreens from a harvest crate into retail trays of 11-15 g, without gripping the product.

![System overview](docs/assets/system-overview.png)
*Schematic overview (generated illustration).*

## The problem

Vertical farms automate almost every step from seed to harvest.
Portioning microgreens into trays is often still done by hand.
Hand-packed trays vary in weight and need rework.

![Microgreens clumping in a harvest crate](docs/assets/crate-clump-still.jpg)

## How it works

1. **Crate on a load cell** - the operator places a full crate in the machine.
2. **Suction trunk on an XYZ gantry** - low, continuous suction lifts the product layer by layer, inspired by the elephant trunk.
3. **Da Vinci branching** - a printed Y-channel splits the flow 1 -> 2 -> 4 with constant free cross-section, following Leonardo da Vinci's rule for tree branching.
4. **Weighing buckets** - four 3D-printed buckets on load cells collect the product; a servo opens two doors when the target weight is reached.
5. **Spout adapter** - an exchangeable adapter guides the portion into the tray.

## Status

| Module | Status |
| --- | --- |
| Weighing bucket | V2 printed and fit-tested; test frame specified |
| Da Vinci branching | Y-branch v3 verified in CAD; angle variants printed |
| Phase 2 assembly (4 buckets + divider) | Development model, not validated |
| Suction trunk and gantry | Concept and test plan |

## Repository layout

- `docs/` - requirements, design specifications, decisions, research, test plans, figures and the parts list (`docs/bom.md`).
  The design history, research and meeting notes come from the team's Notion workspace and shared drive and are in Dutch.
- `hardware/` - Fusion 360 sources (`.f3d`), specifications and verification data per module:
  - `hardware/weighing-bucket/` - weighing bucket: specification (`SPEC.md`), test frame, phase A and C work, design decisions, V2, the V2 round-heads release and earlier generations.
  - `hardware/divider/` - Da Vinci Y-branch and its tests.
  - `hardware/phase2-assembly/` - assembly with four buckets and the segmented divider.
  - `hardware/fusion-models.md` - the shared Fusion models, exported as `.f3d` and `.step`.
- `docs/presentations/` - proposal, stand-up and midterm presentations (PDF), and the poster text.
- `docs/planning/` - project planning. The planning in the midterm presentation (`docs/presentations/midterm-presentation.pdf`) is the current, leading version.
- `docs/meetings/` - meeting notes (team member names left out).

CAD sources are stored with Git LFS. Run `git lfs install` before cloning.
Only editable sources (`.f3d`, and `.step` where available) are kept in the repository; print meshes (`.stl`, `.3mf`) and G-code are generated from them and are not included.

## Context

This project started in the Minor Biomimicry (Science, Technology and Innovation) at the University of Amsterdam, 2026-2027, together with the vertical farm Growy.

## Team

UvA minor Biomimicry, group 1 (Tree-Trunk):

- Veerle Langeveld
- Amora van Deursen
- Kars Koopmanschap
- Kraiwin Namsri

## License

- Hardware designs: CERN-OHL-P-2.0
- Scripts: MIT
- Documentation and images: CC BY 4.0

See `LICENSE` and the `LICENSES/` folder.
