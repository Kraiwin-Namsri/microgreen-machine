# Weighing Bucket — Fusion 360 design specification

Revision 4 · 18 November 2026 · Units: mm unless stated otherwise

## 1. Purpose and handoff status

Design one predominantly 3D-printed weighing bucket for fragile microgreens and vertically farmed herbs. A load cell measures the bucket assembly; one servo opens two bottom doors to discharge into a tapered package. This document is the handoff for modelling through Fusion 360 MCP in a later session. No CAD model, motion simulation, structural validation or physical release test has yet been completed.

Status labels used below:

- **Agreed:** explicitly accepted by the user or supplied hardware information.
- **Provisional:** accepted starting geometry, subject to testing.
- **Suggested:** implementation starting point introduced in this specification, not a separately approved requirement.
- **Unresolved:** must be determined during modelling or before print release; do not silently invent a verified dimension.

The user requested a separate fit-test phase before complete bucket modelling. Execute Phase A below first, record physical results in Phase B, then finalize this specification for a separate Phase C modelling session. Do not treat untested coupon dimensions as validated production fits. The user requested this specification before modelling. Continue from these decisions rather than repeating the design interview. Routine geometric details may be developed in CAD; flag any change to the agreed architecture.

## 2. Requirements and agreed architecture

| Item | Requirement / decision | Status |
|---|---|---|
| Product | Delicate microgreens and herbs; typical stems about 30 mm | Agreed |
| Batch | Final package acceptance 11–15 g; initial target 13 g; eventual target as close to 11 g as reliable operation permits | Agreed |
| Feed | Slow continuous stream, potentially clumped; no upstream stop or holding stage in this prototype | Agreed |
| Priority | Reliability before speed; prompt closure desirable, timing unverified | Agreed |
| Power-off behaviour | Powered servo closure accepted; no guaranteed closure on power loss | Agreed |
| Overweight | Manual intervention; no excess-removal mechanism | Agreed |
| Loose volume | Approximately 13 g of tuinkers (garden cress) occupies 145 × 95 × 45 mm, approximately 620 mL; packed as loosely as the user could achieve; 13 g fits the actual package with tighter packing | User measured; other crops unresolved |
| Package mouth | 175 × 60 clear internal opening | Agreed |
| Package height | 45; tapered toward bottom, bottom dimensions unknown | Agreed |
| Inlet | Near-square upper opening receiving a round feed spout | Agreed |
| Feed spout | Diameter to follow bucket design; mechanically independent of weighing assembly | Agreed concept; dimensions unresolved |
| Outlet | Rectangular; smaller than package mouth; no separate downstream funnel initially | Agreed |
| Doors | Two downward-opening leaves; hinge axes along the outlet's long direction | Agreed |
| Actuation | One external servo, crank and two connecting links, at one end | Agreed concept; linkage geometry unresolved |
| Opening | At least 90° from closed; allow a little beyond vertical if feasible | Provisional target |
| Closure | Simple meeting line; no gasket or overlapping sealing lip initially | Agreed interpretation |
| Bearings | Four total, two per door, removable M3 pivots | Agreed |
| Weighed assembly | Body, doors, linkage, servo and rear bracket all on measured side | Agreed |
| Load-cell mounting | One rear bracket; servo near support; fixed frame outside weighed assembly | Agreed |
| Manufacture | PLA, minimize supports and part count; body separate from flat-printed doors | Agreed |
| Available printers | Prusa XL, Prusa MK4, Bambu Lab X1 Carbon; likely MK4, selection deferred | User supplied |
| Nozzle | 0.4 mm | Agreed |
| Test pieces | Printed identification and tested dimension on every piece; matching IDs on assembly pieces | Agreed |
| Prototype scope | Food-contact qualification and washing requirements deferred | Agreed |

The initial request mentioned opening to at least the package's 60 mm width. Subsequent discussion explicitly accepted a 45 mm wide outlet inside that mouth. Use **45 mm clear outlet width** as the current baseline; do not claim it provides a 60 mm discharge opening. Full emptying is an empirical acceptance criterion, not guaranteed by either width.

## 3. Coordinates and envelope

Use X along the 160 mm outlet length and both hinge axes; Y across the 45 mm outlet width; Z upward. Place the origin at the centre of the outlet, on the nominal closed-door product surface (Z = 0). Designate the negative-X end as the rear / actuator end. This coordinate choice is a suggested convention, not an additional user constraint.

- Outlet internal rectangle: X = ±80, Y = ±22.5, Z = 0.
- Top of taper: 160 × 160 internal rectangle at Z = 80.
- Upper rim: same internal rectangle at Z = 100.
- Package mouth: centred below outlet at nominal Z = −50; package extends another 45 downward.
- The two X-end walls are vertical. Only the Y-side walls flare outward.
- Wall thickness, hinges, mounting bosses and linkage add to the internal envelope.
- The 7.5 mm nominal margin on each side of the outlet refers to aperture alignment only. It is not a guarantee that the falling greens remain inside the package.

The taper's lateral expansion is 57.5 per side over 80 height: approximately 54.3° above horizontal. This supports an upright printing strategy but still requires slicer inspection, especially around hinge bosses and brackets.

Ideal internal volume, before fillets or intrusions: 160 × ((45 + 160) / 2) × 80 + 160 × 160 × 20 = **1,824,000 mm³ = 1.824 L**. This is intentionally provisional and may be much larger than necessary. The package's rectangular upper bound is 175 × 60 × 45 = **472.5 mL**, with actual volume smaller due to taper. Neither figure establishes loose batch capacity or release reliability.

**Measured sample added in Revision 3:** approximately 13 g of tuinkers occupies 145 × 95 × 45 = 619,875 mm³, approximately **620 mL**. The user subsequently confirmed this was packed as loosely as possible. Treat this as an approximate loose-fill occupied envelope, not a precision bulk-density measurement. The provisional 1.824 L bucket is approximately **2.94 times** this sample volume. At the same packing density, 15 g would occupy approximately **715 mL**; this is a linear estimate, not a measured maximum for all herbs. Keep the agreed bucket dimensions unchanged for now; fit-test work is unaffected.

The loose sample volume is approximately **31% greater** than the package's 472.5 mL rectangular upper bound; its actual tapered capacity is smaller. **User confirmed that the same approximately 13 g fits the actual package with tighter packing.** The volume difference is therefore consistent with different packing conditions, rather than a demonstrated package-capacity mismatch. This confirmation does not establish that gravity discharge alone achieves the tighter packing, or that 15 g fits. No packing mechanism is added to this prototype. Preserve the simple bucket architecture and defer operational packing questions; hardware fit-test work is unaffected. The bucket should accommodate loose incoming greens, rather than being sized from the compressed package volume.

## 4. Named Fusion parameters

Use named user parameters and expressions rather than scattered numeric dimensions. Fixed hardware sizes and tunable print-fit allowances must remain separate.

| Parameter | Initial value / expression | Status / meaning |
|---|---|---|
| inlet_length | 160 mm | Provisional internal X |
| inlet_width | 160 mm | Provisional internal Y |
| outlet_length | 160 mm | Provisional internal X |
| outlet_width | 45 mm | Provisional internal Y |
| taper_height | 80 mm | Provisional |
| upper_wall_height | 20 mm | Provisional |
| body_height | taper_height + upper_wall_height | Derived |
| package_length | 175 mm | Agreed internal mouth |
| package_width | 60 mm | Agreed internal mouth |
| package_height | 45 mm | Agreed |
| package_gap | 50 mm | Provisional, adjustable |
| wall_thickness | 2.4 mm | Suggested starting value; tune to nozzle/perimeter strategy |
| door_thickness | 2.4 mm | Suggested starting value; stiffen externally if needed |
| door_centre_gap | 0.5 mm | Suggested TOTAL closed seam gap; validate leaf retention |
| moving_clearance | 0.4 mm | Suggested local separation, not a universal fit |
| door_open_angle | 95 deg | Suggested target; minimum functional target 90 deg |
| bearing_od | 8 mm | Agreed hardware |
| bearing_id | 3 mm | Agreed hardware |
| bearing_width | 4 mm | Agreed hardware |
| bearing_fit_allowance | To determine | Diametral adjustment to seat, verified with coupon |
| loadcell_length | 80 mm | User supplied |
| loadcell_width | 12.75 mm | User supplied |
| loadcell_height | 12.75 mm | User supplied |
| loadcell_fixed_pitch | 15 mm | M5 pair centre spacing |
| loadcell_measured_pitch | 15 mm | M4 pair centre spacing |
| servo_body_length | 40 mm | Published nominal envelope only |
| servo_body_width | 20.5 mm | Published nominal envelope only |
| servo_body_height | 40.5 mm | Published nominal envelope only |

Add parameters for actual hinge-axis offsets, door span, crank radii, link lengths, servo shaft position, mounting-hole coordinates, insert pilot diameters/depths, bearing shoulders, and load-cell spacers as these are resolved. Do not populate unknown hardware positions with unexplained guesses. Optional placeholder geometry must be visibly labelled PROVISIONAL.

Actual door width is not simply outlet_width / 2: hinge offsets, seating, centre gap and edge clearances affect it. Derive it from the closed-door layout sketch.

## 5. Hardware interfaces

### Load cell

User supplied: 1 kg capacity; body 80 × 12.75 × 12.75; fixed end has M5 holes at 15 spacing; measured end has M4 holes at 15 spacing.

Scope ends at the fixed M5 load-cell interface; designing the surrounding frame or its bracket is deferred. The fixed M5 end attaches to the external frame. The measured M4 end carries the bucket bracket. Threaded inserts in printed parts do not change the existing load-cell thread sizes. Verify hole direction, end offsets, thread depth and bolt engagement before final drilling features or fastener selection. The supplied pitch alone does not locate the holes on the 80 mm body.

Use raised mounting pads / spacers as required to clear the sensing portion. Nothing may bridge fixed and moving ends. The feed spout, package and surrounding structure must not touch the weighed assembly during measurement. Route the servo cable with a relaxed loop and strain relief so cable force does not dominate the signal.

Account for the mass of all measured-side parts plus product. A 1 kg rated cell does not establish measurement resolution, permitted bending moment, dynamic overload margin or eccentric-load performance. These remain to be checked; no gram-level accuracy is promised by this specification.

### Servo

User owns TIANKONGRC / Tiankonrc TD-8130MG, nominal 30 kg·cm class, 180° model. Published nominal body envelope is 40 × 20.5 × 40.5 and mass 56 g. These are preliminary envelope values, not a verified mounting drawing. The manufacturer lists a supplied plastic horn set.

Use a supplied horn as the spline interface; attach the printed crank to it. Do not design an assumed printed spline. Mounting-ear span/thickness, hole centres, shaft centre, output height and horn hole pattern remain unresolved. Research a dimensioned drawing first; request a physical measurement only where reliable documentation is unavailable. Body dimensions alone cannot locate the screw holes.

Keep the servo mount adjustable or replaceable where practical. Do not rely on the marketed stall torque as continuous usable torque. Final control endpoints must prevent driving against stops.

### Bearings, screws and inserts

| Hardware | User inventory / dimension | Intended use |
|---|---|---|
| Bearings | 3 ID × 8 OD × 4 wide; four available | Two per door |
| M3 round-head screws | Various lengths, exact inventory unspecified | Door pivots, linkage and stationary attachments where appropriate |
| M3 inserts | 5 OD × 6 long | Primary printed stationary joints |
| M4 inserts | 6 OD × 8 long | Optional bracket joints |
| M5 inserts | 7 OD × 9.5 long | Optional frame-side printed joints |

Insert outer dimensions are not pilot-hole dimensions. Size pilot holes to the insert type and a PLA coupon. Provide installation access, adequate surrounding material and depth beyond the insert; do not place inserts in thin walls without bosses. M4/M5 screw availability is unconfirmed even though inserts are available.

Bearing design must identify which race is fixed and which rotates. Seat/retain the outer race without pinching seals; support the inner race on the pivot with suitable spacers. Screw tightening must not squeeze the moving printed leaf or bind the bearing. A screw head or washer must contact the intended race only. Check whether actual M3 screws provide a usable smooth journal; do not assume fully threaded hardware is a precision shaft. Preserve access for removing each door.

## 6. Mechanical layout and motion requirements

Body: one upright-printed open-ended shell with a straight upper band, tapered lower section, and external mounting features. Prefer integrated bosses over separate brackets when they print cleanly and remain serviceable. Add small internal corner radii where useful, without reducing the specified clear outlet unnoticed.

Doors: integrate each leaf, its hinge features and operating arm into one print where practical; reuse the same part twice if compatible with the linkage. Two independent leaves meeting along Y = 0, with hinge axes parallel to X near opposite long edges. Product faces should remain smooth. Put any ribs, lever arms and stops outside the product cavity. Flat printing remains the goal; check whether integrated hinge features compromise that orientation.

Transmission: one servo on the rear measured-side bracket drives both doors through a crank and two links. This is an architecture choice, not solved kinematics. Construct the planar layout first, with the servo output axis parallel to X if that suits the linkage. Resolve link planes and offsets to avoid crossing collisions. Determine pin positions, crank radius, link lengths and door-arm angles by motion analysis.

Requirements: both doors close together, open at least 90°, clear the outlet and package, and avoid binding, unintended toggles or severe loss of leverage across the full range. Equal door angles must not be imposed as a fictitious motion constraint that masks an impossible physical linkage. If this mechanism cannot satisfy the travel and packaging constraints, present a specific alternative rather than silently changing the design.

External stops are accepted to establish the closed position. **They do not by themselves hold downward-opening doors shut against gravity.** The linkage / actuator must maintain closure. Do not claim a passive lock or power-off closure unless one is deliberately designed and verified. Adjust linkage length or provide a practical indexed adjustment so the two doors can meet without one forcing the other.

The original ~30 mm door-sweep estimate preceded the 45 mm outlet choice. The nominal half-span is now 22.5 mm, but actual sweep includes hinge offsets, leaf thickness, ribs and lever arms. Validate the whole swept volume; retain package_gap as an independent parameter.

## 7. Suggested Fusion component tree and modelling sequence

| Component | Function |
|---|---|
| Reference_Package | Non-printing mouth rectangle and conservative package envelope |
| Reference_FeedSpout | Non-printing round spout placeholder with explicit clearance |
| Reference_FixedFrame | Grounded interface placeholder |
| LoadCell | Hardware envelope with fixed/measured ends labelled |
| BucketBody | Printed shell and integral features |
| RearBracket | Printed measured-side support, potentially including servo mount |
| Door_Left / Door_Right | Printed leaves and their lever features |
| Servo / ServoHorn | Hardware references |
| ServoCrank | Printed adapter if required by supplied horn |
| Link_Left / Link_Right | Printed links |
| Bearing_01…04 / fasteners | Simplified hardware for clearance checks |

This suggests approximately seven primary printed pieces (body, bracket, two doors, crank, two links), not a guaranteed final count. Integrate the crank function into the supplied horn where possible; add small spacers or retainers only where necessary. Minimize parts without sacrificing removable doors or bearing freedom.

1. Inspect available Fusion MCP capabilities and the active document. Create a new parametric design; do not overwrite unrelated work.
2. Establish units, named parameters, origin convention and reference geometry.
3. Create fully constrained layout sketches for inlet/outlet, taper, hinges, package and rear support.
4. Build the body with predictable wall thickness and open ends. Check actual volume and external envelope.
5. Build closed doors from the hinge layout, preserving seam and peripheral clearances.
6. Solve the linkage in a layout sketch / mechanism study before detailing printed arms and bosses.
7. Create revolute joints for both doors and the servo/horn, and pin joints for links. Ground the fixed frame. Represent load-cell compliance as rigid for geometric layout only; this is not a structural model.
8. Add bearing seats, shoulders, retaining features and fastener access. Add the load-cell and servo mounts using verified dimensions or labelled provisional references.
9. Drive the actual linkage through its full travel and inspect intermediate configurations, not just endpoints. Check package, body, bearing, screw-head, link and frame collisions.
10. Add fillets, local reinforcement and print accommodations after motion is sound. Recheck clearances.
11. Save the native editable design with named features/components. Produce assembly views, motion evidence, a hardware list and oriented print meshes when ready. Clearly distinguish modelled, checked and unverified items.

## 8. Validation before print release and operation

| Check | Acceptance / evidence |
|---|---|
| Parameter robustness | Changing body height and package gap updates intended features without broken references |
| Mechanism | Both doors reach at least 90° with feasible link geometry; no binding or collisions throughout travel |
| Closure | Both leaves align; linkage holds closed; stops define position without servo overdrive |
| Hardware fit | Verified mounting holes, screw engagement and horn connection; bearing/insert fit coupon passes |
| Print preparation | Each part fits the chosen printer including brim; slicer review confirms support demand and boss quality |
| Load path | Only the load cell supports the measured assembly; adequate sensing-section clearance |
| Mass and mounting | Measured assembly mass plus batch checked against capacity; eccentric and dynamic loads reviewed |
| Weighing | Test with known small masses after settling; record repeatability, drift and servo/cable influence |
| Product release | Trial 11 g and 15 g batches with representative greens; inspect bridging, residue and stem trapping |
| Package capture | Confirm discharge lands inside actual tapered package at chosen gap; adjust alignment/gap if necessary |
| Cycling | Repeat opening/closing; inspect screws, inserts, PLA deformation and bearing retention |

These operational tests are deferred and do not block the fit-test phase. Qualitative release target: no manual shaking and no visible retained clump. No numeric cycle-time, allowable residual mass or weighing-error requirement was agreed. Continuous feed can add unweighed material while doors are open; rapid closure is an unverified mitigation, not a guarantee of package mass. Record measured results and obtain those performance targets before declaring production readiness. A CAD capacity estimate cannot replace the product trial.

## 9. Open items for the modelling session

**Proceed immediately:** Phase A fit-test modelling only. Full bucket modelling follows recorded fit results and the Phase B specification update.

**Resolve before final mounts:** servo dimensioned mounting/horn drawing; load-cell hole end offsets, orientation and depth; available M4/M5 screws and exact M3 lengths. Machine-frame design is outside scope.

**Resolve in CAD:** working crank/link geometry, bearing race/axle stack, wall reinforcement, support-free hinge feature geometry, insert pilots, spout diameter/insertion clearance and full assembly mass.

**Resolve experimentally:** volume variation across crops and packing conditions, packing during discharge and package fit at 15 g, reliable release, product retention at seam, actual weighing repeatability, print fits and duty-cycle behaviour.

## 10. Source and restart prompt

Design decisions and hardware dimensions originate from the user's design interview on 17–18 November 2026. Manufacturer servo body dimensions and mass were checked on that date at:

[TIANKONGRC TD-8130MG manufacturer product page](https://www.tiankongrc.com/sale-51834826-tiankongrc-td-8130mg-4-8v-8-4v-180-degrees-30kg-digital-metal-gear-waterpoof-servo-motor-for-rc-mode.html)

A separately located PDF could not be retrieved reliably; it is not treated as a verified mounting drawing. No supplier mounting-hole dimensions have been inferred from photographs.

## 11. Staged fit-test plan

### Phase A — Model and print labelled test pieces

Purpose: select printed fits and prove the local hinge assembly before building the complete bucket. These tests do not validate product flow, weighing accuracy, whole-door stiffness or servo linkage kinematics.

Use PLA and a 0.4 mm nozzle. Printer is not locked; Prusa MK4 is likely. Record the actual printer, filament, layer height, perimeter settings, orientation and any hole compensation. Transfer successful dimensions only to equivalent print conditions. Dimensions below are **suggested nominal CAD test values**, not claims about achieved printed size or proven fits.

| Test | Variants / pieces | Printed label example | What to observe | Selection criterion |
|---|---|---|---|---|
| Bearing seat | Nominal seat diameters 7.90, 8.00, 8.10, 8.20, 8.30 mm for actual 8 mm OD bearing; same seat depth and surrounding geometry | B1 D7.90 through B5 D8.30 | Installation effort, rocking, damage and removal; retain axial access for removal | Firm seating without cracking or distorting bearing; no perceptible rocking; bearing remains free. Use designed axial retention rather than excessive press fit |
| M3 insert pilot | Nominal pilot diameters 4.40, 4.60, 4.80 mm for actual insert of 5 mm OD × 6 mm length; suggested blind depth 7 mm, consistent entry chamfer and boss | I1 D4.40 through I3 D4.80 | Installation, alignment, boss splitting/bulging, insert rotation or lifting during ordinary assembly | Straight, flush installation; no cracking; insert stays fixed when intended M3 joint is tightened and loosened |
| M3 screw clearance | Through-hole diameters 3.10, 3.20, 3.30, 3.40 mm | C1 D3.10 through C4 D3.40 | Passage of actual screw and unnecessary play | Smallest hole allowing intended free passage without threading the screw through PLA |
| Representative hinge | One short moving hinge with two bearings, actual M3 pivots, intended race spacers/retention and stationary insert joint; made after seat/pilot selection | H1-FIX, H1-MOV, H1-SP1 etc.; selected seat diameter also on bearing carrier | Movement before/after tightening, axial/radial play, fastener access, removal and reassembly | Moves smoothly through at least 0–95° under hand actuation after fastening; no rubbing/binding, loose hardware or obvious unwanted play |

The pilot series is exploratory. Inspect the actual insert geometry and installation type before committing coupon CAD; use manufacturer pilot guidance if available. Do not assume outer diameter alone determines the correct pilot. The installation method must suit the actual insert. If all variants fail, extend the series around the observed result rather than selecting a poor fit.

The screw-clearance test concerns printed clearance holes. It does not change the bearing's 3 mm metal bore or prove that a threaded screw is a suitable bearing journal. Check the actual screw-to-bearing fit separately.

**Print order:** one combined coupon with labelled bearing-seat, insert-pilot and screw-clearance regions first; then a representative hinge using the selected fits. This avoids embedding an untested seat in the hinge print. A second coupon iteration is allowed if none of the initial values pass.

**Representativeness:** establish the intended bearing carrier, race arrangement and print orientation before modelling the coupon. The coupon must reproduce the functional seat's axis relative to print layers, local wall thickness, entry chamfer and support conditions. A vertical coupon hole does not validate a horizontal final hole. If final seat orientation is still unresolved, include separately labelled horizontal and vertical seat banks, or resolve orientation before printing. Document which was used.

**Bearing and pivot detail:** model both bearings of one shortened hinge, not the complete 160 mm door. Show the screw, inner-race contact surfaces, outer-race seat and axial clearance in a section view. Any head/washer/spacer must clear the rotating outer race and seals. Check available hardware before inventing a spacer that cannot contact the intended race. Joint tightening should clamp the intended stationary stack rather than the moving leaf. Coupon success must carry forward to the same stack in the final design.

**Labels:** every independently handled piece must have an integral printed ID. Every candidate feature must show its nominal CAD dimension beside it. Use readable text on a non-mating face, with no lettering in bearing seats, insert pilots or sliding/contact surfaces. Suggested initial text height 4 mm and relief/depth 0.4 mm, reviewed in the slicer for the 0.4 mm nozzle. Include revision and orientation code on each coupon (for example R1-H / R1-V). Do not identify variants solely by colour, print-bed position or an external paper key. Small spacers may use an attached labelled breakaway tab if direct text cannot fit; keep the mapping in the assembly sheet.

### Phase B — Record results and update this specification

Use the following compact result record. No detailed stream or product testing is required at this phase.

| Item | Record after printing |
|---|---|
| Print setup | Printer, nozzle 0.4 mm, PLA identification, layer height, wall settings, compensation, orientation |
| Bearing choice | Variant ID, nominal CAD seat diameter, insertion/removal observations, rocking and rotation |
| Insert choice | Variant ID, pilot diameter/depth, installation method, flushness and resistance to ordinary screw assembly |
| Screw clearance | Selected ID/diameter and actual screw used |
| Hinge stack | Race arrangement, screw lengths, spacers/retainers and component revision |
| Hinge result | Movement after tightening, play, rubbing and assembly access; pass/revise |
| Spec update | Adopted parameters, failed variants, remaining unknowns and date |

After results, replace provisional fit parameters with selected values and document the exact pivot stack. Finalize the handoff for complete bucket modelling, while leaving unverified servo/load-cell mounting details and linkage kinematics explicitly assigned to that modelling work. If the final model changes a tested local interface or print orientation, recheck the affected fit rather than silently inheriting its result.

### Phase C — Complete bucket model in a separate session

Proceed with the modelling sequence in section 7 only after Phase B. Keep the initial simple architecture: continuous feed, no holding stage, one servo, two doors, rear mechanism permitted to protrude, and no surrounding frame design. Final round-spout diameter and whether its outlet sits above or inside the rim remain unresolved; reserve the central opening and maintain non-contact clearance. These do not block Phase A.

### Restart prompt — fit-test modelling session

> Use the attached Weighing Bucket specification, Revision 4, to execute Phase A only through Fusion 360 MCP. Create editable, parametrically dimensioned fit-test parts for my 3 × 8 × 4 mm bearings, M3 inserts (5 mm OD × 6 mm long), and M3 round-head screws. Use PLA and a 0.4 mm nozzle; printer selection is pending, likely Prusa MK4. Every test feature and every separate piece must have an integral readable label. First establish a plausible bearing/pivot stack and representative print orientations, then make the labelled coupon variants specified in section 11. Save native CAD and printable meshes plus a short result sheet. Do not build the complete bucket yet. The representative hinge follows selection of coupon fits; if results are not yet available, leave it parametric and clearly pending rather than treating a fit as validated. Keep hardware geometry and unknown dimensions explicit.

### Restart prompt — full bucket modelling after fit results

> Use the revised specification with completed Phase B results to build the complete parametric Fusion assembly through MCP. Reuse the validated local fits, orientation and pivot stack. Preserve the agreed bucket geometry and simple continuous-feed architecture. Solve the real two-link servo mechanism, check full motion and clearances, and verify hardware mounting details before print release. Do not invent verified dimensions. Save native CAD and report remaining provisional items. Machine-frame design, a holding stage and detailed stream testing are outside this version's scope.
