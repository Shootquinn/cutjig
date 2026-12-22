# Step 22.6b Systems Engineer: check of the QMOD assembly with gearbox R (proposal)

Verdict: SIGN. No FIX item. No body of the QMOD moved or changed shape; the five new bodies are the production bodies in place.

Target: `production/CUT JIG - QMOD - gearbox R.step`, 145,479,877 bytes, sha256 775a32dd...8d78. QMOD: `CUT JIG - QMOD.step`, 147,873,630 bytes, sha256 458d7746...762b. Both hashes equal the Engineer's.

Method: `production/check_assembly.py` (freecadcmd 1.1.4, `Import.insert`, no GUI) imports both STEP files and measures every body in global coordinates: volume, centre of mass, tight box (`optimalBoundingBox`, no triangulation), face, edge and vertex counts. `production/check_step_tree.py` reads the product tree, solid names and surface colours from the STEP text of both files. The Engineer used the GUI importer and `intake/tree.py`.

## Task 1. Body count, names, tree paths

| Item | QMOD | Target |
|---|---|---|
| Bodies (FreeCAD import) | 244 | 237 (244 - 12 + 5) |
| `MANIFOLD_SOLID_BREP` in the file | 244 | 237 |
| Tree nodes in the FreeCAD import | 14 | 14, same names, same placements (difference 0) |
| Repeated (path, name) keys | 0 | 0 |

In the QMOD and absent from the Target, 11 names, all in `DRILL/PSRU UNIT`: `te_sun_shaft`, `te_planet_pin_in_a` to `_e`, `te_retainer_in_a` to `_e`.

In the Target and absent from the QMOD, 4 names, all in `DRILL/PSRU UNIT`: `te_sun_in`, `te_sun_out`, `te_carrier_in_low`, `te_ptfe_sun_mid`.

`te_spider_in` is in both at the same path. QMOD body: 327,269.852 mm³, 22 faces. Target body: 331,380.574 mm³, 29 faces.

No other name or path differs. The child order of 13 of the 14 nodes is equal. In `PSRU UNIT` the 22 unchanged children keep their order; `te_sun_in`, `te_ptfe_sun_mid`, `te_carrier_in_low`, `te_sun_out` sit in the place of `te_sun_shaft`.

Result: the difference is the swap.

## Task 2. Unchanged bodies against the QMOD

232 bodies checked, each matched by tree path and name.

| Measure | Tolerance | Misses | Largest difference |
|---|---|---|---|
| Volume, brief | 1e-6 relative | 23 | 3.157e-5, `SOLID010` (ring housing), -14.627 mm³ of 463,342.996 |
| Volume, ruling | 5e-5 relative | 0 | same |
| Centre of mass | 1e-3 mm | 0 | 8.853e-4 mm, `te_backcap` |
| Box | 1e-3 mm | 0 | 1.0e-7 mm, `top_guide_c` |
| Face count, solid count | equal | 0 | |
| Edge count, vertex count | (not in the brief) | 3 | 135 against 134 edges |

The 23 bodies over 1e-6:

| Body | Relative volume difference | mm³ |
|---|---|---|
| `SOLID010` (ring housing) | 3.157e-5 | -14.627 |
| `te_planet_in_018`, `_090`, `_162`, `_234`, `_306` | 2.313e-5 | +0.518 each |
| `te_backcap` | 1.229e-5 | -22.236 |
| `SOLID004` (iris bevel) | 1.098e-5 | +6.757 |
| `te_planet_out_030`, `_150`, `_270` | 1.004e-5 | +1.039 each |
| `IRIS WORKINGS001` | 7.876e-6 | -1.536 |
| `IRIS WORKINGS` | 5.152e-6 | -0.391 |
| `IRIS WORKINGS014`, `015`, `016`, `017` | 3.773e-6 | +0.079 each |
| `SOLID007` (drill bevel) | 3.354e-6 | +5.104 |
| `te_spider_out` | 3.288e-6 | +1.693 |
| `te_barrel_collar_b` | 2.755e-6 | -0.584 |
| `foot_saddle_top_a`, `_b`, `_c` | 1.729e-6 | -1.192 each |

The list and the numbers equal the Engineer's D2 list. Sum of the 232 volumes: QMOD 41,596,381.225 mm³, Target 41,596,359.309 mm³ (-21.916 mm³, 5.3e-7).

`screw_support_a`, `_b`, `_c FOR 6000-2RS BEARING`: 135 edges in the Target, 134 in the QMOD; 75 vertices in both; faces, volume, centre of mass and box inside tolerance.

Result: 232 of 232 inside the ruling tolerances. 23 are outside the 1e-6 volume number of the brief.

## Task 3. New bodies against the production model

Global coordinates, Target re-import against `gearbox_R_production.FCStd`. All five are at `DRILL/PSRU UNIT`, one copy each, valid, one solid.

| Body | Volume Target, mm³ | Volume production, mm³ | Relative | Centre of mass difference, mm | Box difference, mm | z range | Faces | Edges | Vertices |
|---|---|---|---|---|---|---|---|---|---|
| `te_sun_in` | 219,664.642 | 219,663.085 | 7.088e-6 | 2.07e-5 | 1.7e-10 | 1776.190 to 1817.690 | 1944 / 1944 | 4365 / 4365 | 2428 / 2428 |
| `te_sun_out` | 55,892.939 | 55,892.496 | 7.928e-6 | 4.44e-5 | 4.5e-13 | 1727.590 to 1774.990 | 1571 / 1571 | 3468 / 3468 | 1905 / 1905 |
| `te_carrier_in_low` | 215,384.585 | 215,384.548 | 1.699e-7 | 1.16e-5 | 1.8e-12 | 1767.290 to 1808.690 | 386 / 386 | 1062 / 1062 | 697 / 697 |
| `te_spider_in` | 331,380.574 | 331,380.574 | 4.4e-11 | 8.8e-9 | 4.7e-13 | 1806.190 to 1818.190 | 29 / 29 | 57 / 57 | 36 / 36 |
| `te_ptfe_sun_mid` | 2,827.433 | 2,827.433 | 0 | 0 | 0 | 1774.990 to 1775.990 | 3 / 3 | 3 / 3 | 2 / 2 |

Result: 5 of 5 inside the ruling tolerances. `te_sun_in` and `te_sun_out` are outside the 1e-6 volume number of the brief (the two helical bodies).

## Task 4. `test_gearbox_R.py` on the Target bodies

Input: 42 Target bodies under the 42 labels of the production model, global coordinates (42 of 42 labels found in the Target; `INNER BARREL` is the whole barrel). Reference: the QMOD top-end extract. Log `production/test_gearbox_R_run3.log`: 9 tests run, 7 PASS, 2 FAIL, 366.2 s.

| Test | Run 3 | Numbers |
|---|---|---|
| T1 kinematics | PASS | rod to inner barrel 16.00; teeth 60/20/100 and 20/40/100; output sun driven by the input carrier; 9 connection rows |
| T2 fixed parts | FAIL | 4 of 17 identical at the test tolerance (0.01 mm³ or 1e-7 relative); 13 over it, largest 22.236 mm³ (`te_backcap`, 1.23e-5); box difference 0.00000 mm on all 17 |
| T3 no dowel pins | PASS | `te_planet_pin_in` 0, `te_retainer_in` 0, separate D16 cylinders 0 |
| T4 M6 pattern | PASS | posts D16.00 at r 80.000, 5 of 5; tapped M6 5 of 5 (minor D 4.933); spider holes D6.20, 5 of 5; control OK |
| T5 hex backlash | PASS | bore 40.600 A/F, boss 40.000 A/F, 0.300 per flat, engaged over 6.70 |
| T6 running fits | PASS | planet bore on post 0.150 radial x5; float under the input sun 0.200; plate gap 1.000; head sweep overlap 0.000 mm³, clearance 1.250 |
| T7 overlap | PASS | 163 neighbour pairs, 0 overlaps (run 2: 70 pairs; the test counted 18 bodies as new) |
| T8 envelope and validity | PASS | 42 solids, each one valid closed shell; new parts inside 360 |
| T9 sun split | FAIL | `te_sun_in`: volume above the split +1.557 mm³ against the QMOD, 4 of 20 face groups over the area tolerance. `te_sun_out`: +0.405 mm³, 4 of 23 face groups. Teeth 60 and 20, tip and root radii equal to run 2 |

T2 and T9 fail on volume and area numbers at tolerances of 1e-7 and 1e-6 relative. The 13 bodies of T2 are 13 of the 23 bodies of task 2, with the same mm³. They are inside the ruling tolerance (5e-5).

T9 face groups (`production/check_sun_faces.py`, `check_sun_faces_log.txt`), Target against the production model:

| Body | Group | Faces | Area difference |
|---|---|---|---|
| `te_sun_in` | tooth flanks at each end, 2 groups | 300 / 300 each | -0.0196 mm² of 1813.147 (1.08e-5) |
| `te_sun_in` | tooth end chamfer cones, 2 groups | 60 / 60 each | +0.0574 mm² of 64.881 (8.85e-4) |
| `te_sun_out` | tooth flanks at each end, 2 groups | 140 / 140 each | -0.0189 mm² of 243.794 (7.75e-5) |
| `te_sun_out` | tooth end chamfer cones, 2 groups | 20 / 20 each | +0.0409 mm² of 19.873 (2.06e-3) |

- Chamfer cones: cone angle, radius, apex and axis differ by 0 between the Target and the production model. The edge length of each face differs by 6.9e-10 mm (`te_sun_in`) and 9.3e-10 mm (`te_sun_out`) at most.
- Whole body: summed edge length differs by 2.1e-13 and 4.0e-13 relative. Vertex coordinates are equal to 1e-4 mm, 2428 of 2428 and 1905 of 1905.
- The surfaces and their edges are the same. The kernel returns a different area and volume number for these faces after the STEP write and read.

## Task 5. Colours and assembly tree as Fusion will read them

Source: the STEP text of both files (`production/check_step_tree_log.txt`).

Top-level nodes under `CUT JIG - QMOD`, same five names in the same order:

| Node | QMOD | Target |
|---|---|---|
| `LINEAR MOTION SYSTEM` | 29 components, 1 loose body | 30 components, 0 loose bodies |
| `SLED` | 10, 1 | 11, 0 |
| `CHRISTMAS TREE STAND` | 14, 1 | 15, 0 |
| `FRAME` | 16, 1 | 17, 0 |
| `DRILL` | 8, 0 | 8, 0 |

Products: QMOD 147, Target 148 (147 - 11 removed - 3 empty + 4 new + 11 `SOLID`). Component paths common to both files: 133. Of these, 121 have the same solid count and colour, 11 are the parents of the loose bodies, 1 is `te_spider_in`.

The Engineer's four statements:

1. Eleven loose bodies are one-body components `SOLID` to `SOLID010`. CONFIRMED. The 11 parents are `LINEAR MOTION SYSTEM`, `SLED`, `CHRISTMAS TREE STAND`, `FRAME`, `IRIS BEVEL GEAR`, `OUTER BARREL`, `te_barrel_collar_a`, `DRILL BEVEL GEAR`, `MOTOR BOX`, `PSRU UNIT`, `te_thrust_washer_out_lo_a`. Each has 1 loose solid in the QMOD and 0 in the Target. Each `SOLID` component is the last child of its parent and has the colour of the QMOD loose body. Geometry and position are inside tolerance (task 2).
2. The empty components `te_planet_pin_out_a`, `_b`, `_c` are absent. CONFIRMED. They are the only QMOD products with no solid and no child.
3. Body names and appearance names are lost, RGB kept. CONFIRMED, with two corrections.
   - Body names: the QMOD has 244 named solids, 104 distinct names (`Body1` x140). The Target has 237 solids with an empty name.
   - Correction: the QMOD has 6 appearance names. The Engineer lists 4. The other two are `PA 12 - Nylon - PA 603-CF (with EOS P 3D Printers)` (4 solids, RGB 0.247) and `PA 12 - PA 2200 - 120 µm - Balance (with EOS 3D printers)` (2 solids, RGB 0.965, 0.965, 0.953).
   - Correction: the Target has 11 surface colours, written as 10 `COLOUR_RGB` and 1 `DRAUGHTING_PRE_DEFINED_COLOUR('black')`. The eleventh `COLOUR_RGB` (0.098 grey) is an edge colour: the FreeCAD writer puts one `CURVE_STYLE`, width 0.1, on each of the 237 solids. The QMOD has no `CURVE_STYLE`.
   - RGB of the 6 QMOD colours: largest difference 3.1e-8 (single-precision numbers in the Target).
4. `IRIS WORKINGS` is one compound of 103 bodies. CORRECTED in one detail. In both files `IRIS WORKINGS` is one product with 103 solids. The QMOD lists them in an `ADVANCED_BREP_SHAPE_REPRESENTATION`; the Target lists them as 103 `MANIFOLD_SOLID_BREP` items in a `SHAPE_REPRESENTATION`. FreeCAD reads the Target node as 103 separate bodies with the QMOD names and order (`IRIS WORKINGS` to `IRIS WORKINGS102`), 103 of 103 inside tolerance.

Solids per surface colour:

| Colour (QMOD appearance) | RGB | QMOD | Target |
|---|---|---|---|
| Steel - Satin | 0.627, 0.627, 0.627 | 223 | 211 (the 12 removed bodies were this colour) |
| Aluminum - Satin | 0.961, 0.961, 0.965 | 11 | 11 |
| PA 12 Nylon PA 603-CF | 0.247, 0.247, 0.247 | 4 | 4 |
| Acetal Resin (White) | 0.973, 0.969, 0.929 | 3 | 3 |
| PA 12 PA 2200 | 0.965, 0.965, 0.953 | 2 | 2 |
| Pine | 0, 0, 0 | 1 | 1 (`SLED/SOLID001`) |
| `te_sun_in` | 0.95, 0.55, 0.10 | | 1 |
| `te_sun_out` | 0.95, 0.85, 0.15 | | 1 |
| `te_carrier_in_low` | 0.85, 0.20, 0.55 | | 1 |
| `te_spider_in` | 0.55, 0.30, 0.85 | | 1 |
| `te_ptfe_sun_mid` | 0.45, 0.90, 0.45 | | 1 |

Every solid in each file has one `STYLED_ITEM` (244 of 244, 237 of 237). The 5 new bodies have the 22.5b colours. No unchanged component has a colour change.

Other text differences: the Target component instance names are numbers (`'83'`) with the product name in the second field; the QMOD has `IRIS WORKINGS:1`. Product ids in the QMOD are Fusion time stamps; in the Target the id equals the name.

## Findings

No FIX item.

Facts for Quinn (none changes geometry or position):

1. Eleven loose bodies are now one-body components `SOLID` to `SOLID010`, last in their parent.
2. The empty components `te_planet_pin_out_a`, `_b`, `_c` are absent.
3. Body names and the 6 appearance names are absent. RGB values are kept. Each solid also has a 0.098 grey edge style.
4. `IRIS WORKINGS` is one component with 103 bodies in both files. The Target lists the bodies in a `SHAPE_REPRESENTATION`.
5. The component order in `PSRU UNIT` is the QMOD order with the four new components in the place of `te_sun_shaft`.

Corrections to the 22.6a record: 6 appearance names (4 listed); the 11 `COLOUR_RGB` are 10 surface colours and 1 edge colour, and black is a predefined colour; `IRIS WORKINGS` reads back as 103 bodies.

Problems:

1. `test_gearbox_R.py` reports T2 and T9 FAIL on any model read back from STEP. Its tolerances (1e-7 volume, 1e-6 area) are below the kernel repeat on helical bodies.
2. The Target was not opened in Fusion. Items 1, 3 and 4 are read from the STEP text.

## Files (`production/`)

| File | Content |
|---|---|
| `check_assembly.py`, `check_assembly_log.txt` | Tasks 1, 2, 3; gearbox extract for task 4 |
| `check_qmod_bodies.json`, `check_target_bodies.json` | Body lists of both imports |
| `check_step_tree.py`, `check_step_tree_log.txt` | Task 5, STEP text |
| `test_gearbox_R_run3.log` | Task 4 |
| `check_sun_faces.py`, `check_sun_faces_log.txt` | T9 face groups of the two suns |
| `C:\Users\Quinn Morley\AppData\Local\Temp\qmod22\check_gearbox_from_target.FCStd` | 42 Target bodies, production labels, global coordinates (task 4 input) |

## Sentinel lines

- `SENTINEL_DONE check_assembly, 220.3 s`
- `SENTINEL_DONE check_step_tree, 1.9 s`
- `SENTINEL_DONE test_gearbox_R: 9 tests run of 9, 7 PASS, 2 FAIL, 366.2 s`
- `SENTINEL_DONE check_sun_faces, 24.9 s`

SIGNED, The Systems Engineer, 2026-12-22.
