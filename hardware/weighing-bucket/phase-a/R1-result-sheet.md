# Weighing Bucket - Phase A result sheet, coupon round R1

Specification: Revision 6, section 11 · Modelled: 18 November 2026 · Units: mm

## Status

The R1 coupons are printed and tested (Phase B, recorded 19 November 2026).
The selected fits are in `phase-b-results.json` and applied to the Phase C design (`phase_b_status` = `COMPLETE R1`).
The representative hinge (H1) is skipped (Revision 7); the first Phase C print takes its place.

## Files

| File | Content |
|---|---|
| `WB-phase-a-R1-coupons.f3d` | Native Fusion archive, parametric, with all named parameters |
| `build_r1_coupons.py` | Fusion API script that rebuilds the full design from an empty Part Design document |
| `phase-b-results.json` | Phase B test results; the single source of truth for the fit parameters |
| `apply_phase_b_results.py` | Fusion API script that writes the Phase B results as named parameters into the active design |
| `test_apply_phase_b_results.py` | Unit tests for the result mapping; run `python3 -m unittest test_apply_phase_b_results` |
| `print/WB-R1-H.stl`, `-V`, `-I`, `-C` | One mesh per coupon, in print orientation (Z up, bottom on the bed) |
| `print/WB-R1-H.3mf`, `-V`, `-I`, `-C` | One 3MF per coupon (mm), in print orientation |
| `print/WB-R1-all-coupons.3mf` | All four coupons as four objects in one file; they fit together on the MK4 bed (228 × 140) |

The Fusion document is saved in the Autodesk cloud as `phase-a` in project Biomimicry, folder "Weighing Bucket V3".

## Coupons

| Piece ID | Content | Footprint × height | Print |
|---|---|---|---|
| R1-H | 5 flat-top stubs H-FT D7.90-D8.30 and 3 crush-rib stubs H-CR D7.80-D8.00 | 48 × 140 × 12 | As modelled, no support |
| R1-V | 5 vertical round seats V D7.90-D8.30 | 48 × 90 × 5 | As modelled, no support |
| R1-I | 5 insert pilots I1 D3.90 … I5 D4.40 | 48 × 86 × 9 | As modelled, no support |
| R1-C | 4 M3 clearance holes C1 D3.10 … C4 D3.40 | 48 × 66 × 4.4 | As modelled, no support |

Print setup (agreed): Prusa MK4, PLA, 0.4 nozzle, 0.2 layer height, 3 perimeters, no hole compensation, one spool for all coupons.

### R1-H stub (as specified)

- Hinge-tube stub Ø 12, axis parallel to the bed, axis 6.0 above the bed, length 5.0. The tube touches the bed.
- Bearing seat 4.0 deep from the open face, shoulder 1.0 with a Ø 6 hole (the tube bore).
- Flat-top teardrop: 45° tangents from the seat circle, cut by a flat bridge 4.0 wide.
- Entry chamfer 0.4 × 45°.
- Crush-rib stubs: flat-top base Ø 8.40 with 6 ribs. Rib tips measured in CAD: 7.80 / 7.90 / 8.00.
- Thin common base plate 1.2; the plate front edge is flush with the open seat faces.

### R1-V, R1-I, R1-C

- R1-V: boss Ø 12 (wall 2.0, as in the tube), seat 4.0 deep from the top, shoulder 1.0 at the bottom with Ø 6 through-hole, chamfer 0.4.
- R1-I: blind pilot 7.0 deep, chamfer 0.5, floor 2.0 below the pilot.
- R1-C: vertical through-holes in a plate 4.0 thick.

## Values I added (status: Suggested)

The specification does not give these values.
Each one is a named Fusion parameter, so you can change it.

| Parameter | Value | Reason |
|---|---|---|
| `insert_boss_od` | 10 | Wall 2.5 around the 5 mm insert, so the boss does not split |
| `insert_floor` | 2.0 | Material below the blind pilot |
| `insert_chamfer` | 0.5 | Short entry chamfer for hand installation |
| `cr_rib_width` | 0.8 | Narrow rib, about two extrusion widths |
| `cr_rib_embed` | 0.5 | Modelling only: rib root inside the seat wall |
| `clear_plate_thickness` | 4.0 | With an M3 × 10, R1-C clamps on R1-I for the insert tighten/loosen check (4 + 6 = 10) |
| `coupon_base_thickness` | 1.2 | Thin common base plate |
| Label text | Arial Bold, 4 mm (header 6 mm), raised 0.4 on the plate top | Readable at 0.4 nozzle; no text on mating faces |

## Design notes

- The crush ribs start 0.4 inside the seat, behind the entry chamfer, so the chamfer stays clean. The ribs end at the shoulder.
- The 6 ribs sit at 30°, 90°, 150°, 210°, 270° and 330° from the top. The two upper ribs stand on the 45° teardrop walls; their tips face downward. Inspect these two ribs for sag in the print.
- The entry chamfer of R1-H is a 45° tapered cut, not a chamfer feature. A chamfer feature lost its edge references when `seat_flat_width` changed.
- Labels are sketch text. They do not follow the parameters. If you change a test value, also edit the label text.
- Use R1-C as the clamped part for the insert check: M3 × 10 through R1-C into an installed insert in R1-I.

## CAD checks done

| Check | Result |
|---|---|
| Timeline health | All features healthy |
| Bodies | 4 solid bodies, one lump each |
| Seat, pilot and hole diameters | Measured on the B-rep; equal to the nominal values |
| Crush-rib tip diameters | 6 ribs per stub; 7.80 / 7.90 / 8.00 |
| Parameter robustness | Changed 10 parameters one at a time and together (seat and rib diameters, flat width, chamfer, axis height, bore, insert and hole diameters); all features recompute healthy; values restored |
| Meshes | STL in mm, closed (0 non-manifold edges), sizes as in the table above |

## Phase B - record after printing

Fill in this table after the print and the tests.
Selection criteria are in section 11 of the specification.

| Item | Record |
|---|---|
| PLA brand / colour | Not recorded |
| Print date, slicer, slicer profile | Not recorded; setup as agreed (MK4, 0.4, 0.2, 3 perimeters, no hole compensation) |
| R1-H flat-top: chosen ID, observations | **H-FT D8.20**: firm by thumb, no rocking, rotates freely, removal with effort. D7.90 / D8.00 do not go in; D8.10 needs much force; D8.30 falls in |
| R1-H crush-rib: chosen ID, observations, sag of the two upper ribs | Not chosen. D7.80 does not go in; D7.90 needs much force; D8.00 is firm but the bearing rotates **rough**: the ribs distort the outer race. Rib sag not recorded |
| R1-V: chosen ID, observations | **V D8.10**: firm by thumb, no rocking, rotates freely, removal with effort. D7.90 / D8.00 do not go in; D8.20 / D8.30 fall in and rock |
| Insert pilot: chosen ID, flushness, torque check with R1-C | **I1 D3.90**. I1-I4: straight, flush, boss intact, hold 3 times tighten/loosen; I5 tilts. Tested with the inserts on hand ("m3-4.0mm-20"); their OD and length are **not confirmed** against 5 × 6 |
| M3 clearance: chosen ID, screw used | **C3 D3.30**, M3 × 10 DIN 912. C1 only by turning; C2 free with little play; C4 much play. The tester preferred C3 over C2 (the smallest free hole) for assembly play |
| Bearing inner race land diameter / seal inner diameter (caliper) | Not measured |
| Failed variants and next series, if needed | No second series needed. Tester note: the vertically printed seats have a slightly rougher finish, which affects the fit a little |

## Phase B parameter bridge (built 18 November 2026)

The Phase B results flow into a Fusion design through named user parameters.
Later geometry (H1 hinge, Phase C) must refer only to these parameters, never to a coupon value.

### How to use

1. Fill in `phase-b-results.json` after the tests.
2. Open the target Fusion design (H1 or Phase C) and make it active.
3. Run `apply_phase_b_results.py` through Fusion MCP or as a Fusion script.
4. Read the output: it lists each added or changed parameter and each warning.

The script validates the whole file first.
If one value is wrong, it writes nothing and prints the error.
It is idempotent: a second run with the same file changes nothing.

### Fields in `phase-b-results.json`

| Field | Give | Example |
|---|---|---|
| `bearing_seat_h.variant` | The R1-H variant ID from the label | `H-FT D8.10`, `H-CR D7.90` |
| `bearing_seat_v.variant` | The R1-V variant ID | `V D8.00` |
| `insert_pilot.variant` | The insert ID, short or long | `I3` or `I3 D4.10` |
| `m3_clearance.variant`, `.screw` | The clearance ID and the screw used | `C2`, `M3 x 10 DIN 912` |
| `measured.*_mm` | Caliper values in mm | `4.6` |
| `dia_mm` | Only for a new variant from a second round, with a new ID | `H-FT D8.15` with `8.15` |
| `bearing_seat_h.base_dia_mm` | Only for a new crush-rib variant; default 8.40 | `8.5` |
| `date`, `print.pla_brand`, `print.pla_colour` | The test date and the spool | |

The script accepts small typing differences: lower case, extra spaces, a decimal comma and `D8.1` for `D8.10`.
It rejects a `dia_mm` that contradicts an R1 ID, an ID from the wrong bank and a value outside a plausible range.

### Parameters written

| Parameter | Type | Value |
|---|---|---|
| `bearing_seat_variant` | Text | Variant ID, or `PENDING` |
| `bearing_seat_profile` | Text | `flat-top` or `crush-rib` |
| `bearing_seat_dia` | Length | Flat-top: seat diameter. Crush-rib: rib tip diameter |
| `bearing_seat_base_dia` | Length | Crush-rib: base diameter under the ribs (8.40). Flat-top: expression `bearing_seat_dia` |
| `bearing_seat_v_dia` | Length | Seat diameter for a vertical bearing carrier |
| `insert_pilot_dia` | Length | Pilot diameter |
| `m3_clearance_dia` | Length | Clearance hole diameter |
| `bearing_race_land_dia`, `bearing_seal_id` | Length | Created only when measured |
| `phase_b_status` | Text | `PENDING`, `PARTIAL R1 - pending: ...` or `COMPLETE R1 <date>` |

Geometry can always use `bearing_seat_base_dia` for the bore and `bearing_seat_dia` for the rib tips.
Name every crush-rib feature with `[crush-rib]` in the timeline. The script suppresses those features for a flat-top seat and unsuppresses them for a crush-rib seat.
The script also warns when the measured seal inner diameter is not above the 5 mm OD of the metal shims.
For a flat-top seat the two are equal, so the ribs have zero height.

Until a result exists, a fit parameter gets the R1 series centre with the comment "PENDING Phase B, not validated": seat 8.10, vertical seat 8.10, pilot 4.10, clearance 3.25.
A measured parameter that later disappears from the JSON stays in the design; the script reports it as `kept`.

### Verification

- 24 unit tests pass for the mapping and the validation. The tests clear the recorded values of the live JSON, so they do not depend on the actual results.
- The `[crush-rib]` suppression was tested in a temporary Fusion design: suppressed for flat-top, unsuppressed for crush-rib.
- Tested in a temporary Fusion design (closed without saving): empty template, complete crush-rib result, change to flat-top, rejected file and return to the template.
- A sketch circle with diameter `bearing_seat_base_dia` followed every change (8.10, 8.40, 8.20).
- The Fusion document `phase-a` is not changed.

## Next steps

Revision 7 of the specification skips the representative hinge H1 and allows Phase C to start before the results.

1. Print the four coupons (one plate with the 3MF is possible).
2. Run the tests and fill in the Phase B table and `phase-b-results.json`.
3. Phase C (new session): build the full bucket on the parameter bridge, with PENDING fits until step 2 is done.
4. Run `apply_phase_b_results.py` in the Phase C design, check timeline health, then export the print meshes.
5. Print the body and one door first and check the hinge against the former H1 criteria.
