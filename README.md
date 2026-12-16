# Microgreens Portioning and Packaging Robot for Vertical Farms

A modular machine that portions loose microgreens from a harvest crate into retail trays of 11-15 g, without gripping the product.

![System overview](docs/assets/system-overview.png)
*Schematic overview (generated illustration).*

## The problem

Vertical farms automate almost every step from seed to harvest.
Portioning microgreens into trays is often still done by hand.
Hand-packed trays vary in weight and need rework.

![Microgreens clumping in a harvest crate](docs/assets/crate-clump-still.jpg)

[Watch the full clip (7 s, no sound)](docs/assets/crate-clump.mp4).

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

- `design/` - the mock report (the leading design document) and the team's design choices; see `design/README.md`.
- `docs/` - requirements, design specifications, decisions, research, test plans, figures and the parts list (`docs/bom.md`).
  The design history, research and meeting notes come from the team's Notion workspace and shared drive and are in Dutch.
- `hardware/` - Fusion 360 sources (`.f3d`), specifications and verification data per module:
  - `hardware/weighing-bucket/` - weighing bucket: specification (`SPEC.md`), test frame, phase A and C work, design decisions, V2, the V2 round-heads release and earlier generations.
  - `hardware/divider/` - Da Vinci Y-branch and its tests.
  - `hardware/phase2-assembly/` - assembly with four buckets and the segmented divider.
  - `hardware/fusion-models.md` - the shared Fusion models, exported as `.f3d` and `.step`.
- `docs/proposal/project-proposal.md` - the project proposal (16 October 2026), without the personal learning objectives and the cover image.
- `docs/presentations/` - proposal, stand-up and midterm presentations (PDF), and the poster text.
- `docs/planning/` - project planning. The planning in the midterm presentation (`docs/presentations/midterm-presentation.pdf`) is the current, leading version.
- `docs/meetings/` - meeting notes (team member names left out).

CAD sources are stored with Git LFS. Run `git lfs install` before cloning.

Models that do not have a `.step` export yet (only the `.f3d`; the STEP files will be exported from Fusion later):

- Divider: `hardware/divider/y-branch-v3/` (current and previous version) and `hardware/divider/print-test/`.
- Weighing bucket: `v2-round-heads`, `v2` (prototype, fit tests, collar revision A), the `phase-a` R1 coupons, the `phase-c` assembly, `history/v1-opposed-shells` (and the flat-door iteration) and the `history/v1-print-optimized` source files.
- Phase 2 assembly: the development and segmented assemblies, the upper and lower Y, the segmented divider print parts, the divider joint fit tests and the integration fit coupons.

The four shared team models in `hardware/fusion-models.md` do have a `.step`.
The Growy tray model is missing: it lives in a different Fusion hub and is not included.
Only editable sources (`.f3d`, and `.step` where available) are kept in the repository; print meshes (`.stl`, `.3mf`) and G-code are generated from them and are not included.

## How to navigate this repo

The quickest way to find your way around is to let your own AI assistant (for example Claude, ChatGPT or GitHub Copilot) search the repository and answer your questions.
Give it access to the repository (clone it, or open it in a tool that can read GitHub repositories) and ask, for example:

- "Which version of the weighing bucket is current, and which files describe it?"
- "Why did the team choose the Da Vinci branching instead of the cyclone with Murray branching?"
- "Which parts and CAD files do I need to build the weighing-bucket test frame?"

Most design history, research and meeting notes are in Dutch; you can ask the assistant to answer in English.

## Design decisions

The team's mock report is the leading document for the whole design, and the repository follows it.
It is written in Word and will be added later as a PDF export, `design/mock-report.pdf`.
Every team member can record their own design choices, also without AI or git, with a short template in `design/decisions/`.
See `design/README.md` for how this works.

## Context

This project started in the Minor Biomimicry (Science, Technology and Innovation) at the University of Amsterdam, 2026-2027, together with the vertical farm Growy.

## Team

UvA minor Biomimicry, group 1 (Tree-Trunk):

- Veerle Langeveld
- Amora van Deursen
- Kars Koopmanschap
- Kraiwin Namsri

## Before this repository becomes public

Before this repository becomes public: ask Growy (Laura) and the team members for approval.
The repository contains Growy's figures, requirements and tray dimensions, and the names of the team members.

## License

- Hardware designs: CERN-OHL-P-2.0
- Scripts: MIT
- Documentation and images: CC BY 4.0

See `LICENSE` and the `LICENSES/` folder.
