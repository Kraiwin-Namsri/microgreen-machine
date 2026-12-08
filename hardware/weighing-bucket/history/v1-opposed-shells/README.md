# Opposed-shell weighing bucket

Design date: 4 November 2026.
Native Fusion document: **Weighing Bucket 410ml - Opposed Shells**, in the **Biomimicry** project.
The flat-door iteration is superseded.

## Delivered files

- `weighing-bucket-opposed-shells.f3d`: native parametric assembly, including editable hardware adapters.
- `exports/`: seven checked STL parts, in millimetres.
- `parameters.csv`: all user parameters and their comments.
- `assembly-0.png`, `assembly-30.png`, `assembly-65.png`: closed, intermediate, and open views.
- `validation.json`, `mesh-validation.json`, `torque-sizing.json`: calculation and inspection results.

The assembly has 13 named components and 14 native joints.
Each printed component is one solid body.
Sketch points are dimensioned and fully constrained.
The native hinge limits use `openAngle` and `-openAngle` expressions.
Geometry, capacity, joint locations, and opening limits remain editable in Fusion.

## Mechanical arrangement

Each moving shell has a sloped bottom, two side cheeks, and a low outer upstand.
The closed bottoms form a 25-degree V.
The meeting line is the lowest part of the product space.
The left shell has a shallow underlap.
The right shell has an underside rebate.
The underlap covers the seam with clearance and has no hook or latch.

The product-facing seam edges have a 0.6 mm radius.
The underlap nose has a 0.4 mm radius.
The cheek leading edges have a 0.8 mm radius and a 2 mm gap.
The cheeks run outside the fixed walls.
The low upstands have 1.5 mm clearance below the fixed walls.
These features avoid sharp opposing edges and a close shearing fit.
Actual stems can bend or bridge these gaps, so closing tests with microgreens remain necessary.

One servo drives the left shell through a replaceable horn coupling.
Two equal rigid rods and a guided slider synchronize the right shell.
All moving links remain outside the product space.
Fixed pads stop the external cranks in the closed position.
The servo must close against these stops without sustained stall torque.

The bucket frame, shells, linkage, servo, and loaded adapter all sit on the loaded end of the cell.
The opposite end connects through its adapter to the fixed base.
Bolt that base to an elevated rigid frame.
Keep the discharge space below the bucket clear.
No support, cable, or tight wire may bypass the sensing beam.

## Main parameters

| Parameter | Initial value | Meaning |
| --- | --- | --- |
| `capacityMl` | 410 | Usable volume, including the closed shells |
| `headroom` | 0.20 | Additional volume divided by usable volume |
| `closedSlope` | 25 deg | Closed bottom slope below horizontal |
| `seamOverlap` | 1.2 mm | Underlap beyond the opposite panel edge |
| `seamClearance` | 0.5 mm | Minimum vertical gap below the opposite rebate |
| `seam` | 0.4 mm | Gap between main bottom-panel edges |
| `openAngle` | `90 deg-closedSlope` | Native hinge travel limit; initially 65 deg |
| `cheekClearance` | 1.6 mm | Cheek offset beyond the fixed wall at its lower datum |
| `cheekGap` | 2 mm | Gap between cheek leading edges |
| `upperWallClearance` | 1.5 mm | Clearance above the low moving upstands |
| `opening` | 100 mm | Square fixed-wall discharge opening |
| `wall` | 2.4 mm | Wall and cheek thickness |
| `doorT` | 3 mm | Bottom thickness normal to its slope |
| `pinBore` | 3.2 mm | Nominal bore for 3 mm metal pins |
| `crankR` | 20 mm | External crank radius |
| `rodL` | 65 mm | Equal rod centre distances |

Use Fusion's user-parameter table to edit these values.
Drive **Left door hinge - DRIVE** to inspect the motion.
Its range follows `openAngle` automatically.
The right shell follows through the physical joint loop.

Capacity changes move the fixed support height with the bucket bridge.
The load-cell and servo patterns are separate parameters.
These patterns are provisional and do not establish a hardware fit.
The `opening` parameter is intended to stay at 100 mm for this version.
Changes outside the inspected combinations need fresh volume, interference, discharge, and torque checks.

## Capacity verification

The lower-shell product space holds **159.5634 ml**.
This includes the space above the underlap and the rounded product-facing seam edges.
Thin assembly gaps beneath the rebate and outside the defined product boundary are excluded from usable capacity.
The model is intended for microgreens and is not a liquid-tight vessel.

The native CAD volume witnesses give:

| Result | Value |
| --- | --- |
| Usable volume | 410.0000 ml |
| Total volume with headroom | 492.0000 ml |
| Fill height above fixed-wall datum | 24.0200 mm |
| Top height above fixed-wall datum | 31.4780 mm |
| Lowest main seam surface | About 26.3 mm below the datum |

The volume witnesses have no solid intrusion from the assembly.
The lower-volume expression agrees with the rounded native CAD witness.
No internal fillets are omitted from this calculation.

The model recomputed at 300, 410, and 600 ml with healthy features and one solid body per component.
Closed geometry also passed checks at slopes of 20 and 30 degrees, overlaps of 0.8 and 1.8 mm, and seam clearance of 0.7 mm.
Those variant checks do not replace a full motion check after a new parameter combination.

## Motion and discharge checks

The full assembly had no solid interference in 93 inspected poses.
The checks used 0.1-degree steps over the first 3 degrees and 1-degree steps through the rest of the 65-degree stroke.
This includes overlap disengagement and the side cheeks.
The right shell followed the left by the same angle in the opposite direction.
The linkage has no toggle in this range.
Its minimum calculated transmission angle is 55.3 degrees.

A 100 x 100 mm vertical prism, extending 100 mm below the datum, had no shell interference at 60 through 65 degrees.
The prism still intersected both shells at 59 degrees.
The 65-degree default gives clearance beyond the first clear inspected pose.
At 65 degrees the bottom panels are vertical, with their product faces about 5.5 mm outside the discharge prism.
This proves geometric clearance, not complete emptying of real microgreens.

Compared with the superseded flat-door linkage:

| Measure | Flat doors | Opposed shells | Reduction |
| --- | --- | --- | --- |
| Shell/door rotation | 90 deg | 65 deg | 27.8% |
| Servo shaft rotation | 90 deg | 65 deg | 27.8% |
| Slider travel | 42.2006 mm | 28.3459 mm | 32.8% |

## Preliminary servo choice

The revised calculated peak torque is **0.05472 N m**.
The three-times sizing target is **0.16415 N m**, or **1.674 kgf cm**.
The peak occurs near the closed position.

The calculation uses fully solid PLA geometry at 1.24 g/cm3, the shell centres of mass, the rods, the slider, 15 g of product, and moving pivot hardware.
It allows 0.005 N m friction at each main hinge, 0.001 N m at each rod pivot, 0.5 N slider breakaway force, and 0.002 N m for motion effects.
These are stated allowances, not measured friction or dynamic tests.

The **TowerPro SG90 Digital** is the preliminary choice.
Its published 1.8 kgf cm at 4.8 V gives 3.23 times the calculated peak.
The 5 g SG51R, at its lower published 0.6 kgf cm rating, does not meet the three-times target.
The SG90 is the smallest of these two checked candidates that meets the target.
The available TD-8130MG remains an alternative, but its larger body needs a different adapter.

Measure the selected servo, horn, output-axis location, mounting ears, and cable exit before completing the adapters.
Recheck the choice if measured friction exceeds the allowances.
Do not operate the servo continuously at its stall rating.

## Short hardware list

| Quantity | Hardware | Notes |
| --- | --- | --- |
| 1 | Selected 1 kg beam load cell | Supplied 75/80 mm version and M4/M5 pattern must be measured |
| 1 | SG90 Digital servo, preliminary | Actual mount, horn, and shaft fit remain unverified |
| 2 | 3 mm metal hinge rods | About 135 mm long; cut to the assembled bearing span |
| 2 | M3 hinge-pin retaining screws | Tap the rear 2.5 mm pilots; select length to contact each rod |
| 3 | Smooth 3 mm link pivots with positive retention | Two outer stacks about 9 mm; centre stack about 22 mm |
| 6 | Thin pivot washers | Verify free rotation and axial clearance |
| 6 | M3 adapter fasteners with washers and nuts | Two each at loaded adapter, fixed base adapter, and servo carrier |
| 4 | Load-cell fasteners | Thread, length, head size, and engagement depend on delivered cell |
| 2 | Servo-ear fixings | Depend on the selected servo |
| 2 plus servo screw | M2 flange interface and horn hardware | Actual horn attachment remains provisional |
| 4 | Fixed-base anchors | Match the external support frame |

Use smooth pin surfaces in the moving bores.
Do not clamp a printed pivot stack until it binds.
The centre pivot has a rear travel slot for its head or retainer.
Check the actual head, nut, washer, and retainer envelopes before assembly.
The native model includes screw-head recesses at both cell adapters.
Install the cell screws before attaching the adjoining bridge or base.

## Print and fit notes

All seven exported meshes are watertight, have consistent winding, and contain one connected solid.
Their units are millimetres.
The largest bounding box is 139 x 179 x 69.4 mm.
Each part fits the nominal build space of the X1 Carbon, Prusa XL, and Prusa MK4.
The meshes preserve assembly coordinates; move each part to the build plate in the slicer.

| Part | Starting orientation | Support and fit checks |
| --- | --- | --- |
| Bucket/frame | Fixed walls upright | Support external bearing bridges, stops, and cantilevers; keep the inner faces clean |
| Left and right shells | Sloped outer bottom face toward the bed | Rotate the panel flat; support the hinge barrel, crank, and local overhangs; protect seam faces |
| Two rods | Broad face flat | Bores vertical; check smooth pin fit |
| Slider | Guide-shoe rear face toward bed | Support the overhanging bridge as needed; keep sliding faces clean |
| Fixed base | Broad lower face flat | Check anchor access |

Start with a 0.2 mm layer height and a 0.4 mm nozzle.
Use at least four perimeters around the pivots and local solid material around fasteners.
Print a small bore/slider fit sample before the complete assembly.
Ream the 3.2 mm bores as needed for the actual pins.
Remove support marks and burrs from the seam, cheeks, pivot bores, and guide faces.
Inspect the sliced layers before printing.
No slicer-specific support layout or physical print has been validated in this session.

No STL is released for the load-cell adapters, servo adapter, horn coupling, cell envelope, or servo envelope.
Their editable native components remain in the assembly.
Measure the real hardware before producing those adapters.

## Load-cell checks still needed

The fully solid printed mass on the weighed side is about 171 g.
With a 9 g servo, 40 g hardware allowance, and 15 g product, the estimated vertical load is about 235 g.
Taring does not remove this dead mass from the cell's mechanical load.

The current layout also gives about 0.196 N m moment about the provisional loaded-end centre and 0.011 N m torsion about the beam axis.
The supplier's nominal 1 kg rating does not verify these eccentric loads or weighing accuracy.
Confirm mounting direction, allowable moment, hole pitch, thread depth, cable exit, and sensing clearance for the delivered cell.
The centre sensing span has no rigid support contact in the model.

Bench tests must establish pivot friction, stem trapping, complete discharge, servo temperature and reliability, weighing stability, and overload behaviour.
The geometric checks do not establish those physical results.

## Sources

- [TinyTronics selected 1 kg cell](https://www.tinytronics.nl/nl/sensoren/gewicht-druk-kracht/load-cellen/load-cell-1kg).
- [TowerPro SG90 Digital specifications](https://towerpro.com.tw/product/sg90-7/).
- [TowerPro SG51R specifications](https://towerpro.com.tw/product/sg51r/).

The supplier pages were checked on 4 November 2026.
