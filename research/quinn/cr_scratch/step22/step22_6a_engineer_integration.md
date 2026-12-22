# Step 22.6a Engineer: QMOD assembly with gearbox R (proposal, not approved)

Target: `production/CUT JIG - QMOD - gearbox R.step`, 145,479,877 bytes, sha256 775a32dd...8d78. Source: `CUT JIG - QMOD.step`, 147,873,630 bytes, sha256 458d7746...762b (same hash as at the 22.0 intake). Production bodies: `production/gearbox_R_production.FCStd`. Tags: MEASURED (from a solid or a file), DERIVED (arithmetic on measured values), DECLARED (set in this step).

## 1. Method

1. Import: FreeCAD 1.1.4 GUI, `ImportGui.insert`, default import settings (the `Mod/Import` preference groups are empty). 54.7 s. The GUI importer gives the tree, names and colours: 14 tree nodes, 244 bodies (MEASURED). The QMOD file has 244 `MANIFOLD_SOLID_BREP` (MEASURED).
2. Swap, in the node `CUT JIG - QMOD/DRILL/PSRU UNIT` (placement z +1832.39, no rotation):
   - Removed 12 bodies: `te_sun_shaft`, `te_spider_in` (327,269.852 mm³), `te_planet_pin_in_a` to `_e`, `te_retainer_in_a` to `_e`.
   - Added 5 bodies from the production model at their global coordinates: `te_spider_in` in the tree position of the old `te_spider_in`; `te_sun_in`, `te_ptfe_sun_mid`, `te_carrier_in_low`, `te_sun_out` in the tree position of `te_sun_shaft`.
   - Colours (DECLARED, the 22.5b colours): `te_sun_in` (0.95, 0.55, 0.10), `te_sun_out` (0.95, 0.85, 0.15), `te_carrier_in_low` (0.85, 0.20, 0.55), `te_spider_in` (0.55, 0.30, 0.85), `te_ptfe_sun_mid` (0.45, 0.90, 0.45).
3. Export step for `IRIS WORKINGS` (DECLARED). The QMOD component `IRIS WORKINGS` has 103 bodies and no child component. The importer makes it a node with the label `IRIS WORKINGS103` and 103 body objects. Run 1 exported that node as it was: the STEP had a product `IRIS WORKINGS103` with 103 child products. Runs 2 and 3 export the 103 bodies as one compound body with the name `IRIS WORKINGS`: one product, 103 solids, as in the QMOD. Volume of the 103 solids 410,038.890 mm³ (MEASURED).
4. Export: `ImportGui.export` of the root node `CUT JIG - QMOD`, 18.6 s. One STEP assembly, AP214, 237 solids, 148 products, 11 `COLOUR_RGB` (MEASURED).
5. Check: fresh GUI re-import of the Target (57.2 s), then D1 to D6.

Three build runs. Run 1: swap only. Run 2: the `IRIS WORKINGS` step added. Run 3: the same build, with vertex and edge measures added to the body lists. The Target is the run 3 file; runs 2 and 3 have the same byte count.

## 2. Done tests (run 3, `production/integrate_compare_log.txt`)

| Test | Verdict | Numbers |
|---|---|---|
| D1 body count | PASS | QMOD 244, Target 237, expected 244 - 12 + 5 = 237 |
| D2 unchanged bodies | FAIL on the volume tolerance | 232 checked; 0 absent; 0 extra; 232 of 232 have the same name and tree path; 23 exceed 1e-6 relative volume, largest 3.16e-5 (`SOLID010`, 14.627 mm³ of 463,343.0); centre of mass largest 8.85e-4 mm (`te_backcap`); box largest 1.0e-7 mm; face counts equal 232 of 232 |
| D3 names | PASS | 11 removed names present 0 times; the 5 new names present 1 time each; `te_spider_in` volume 331,380.574 mm³ (the removed PLA body 327,269.852) |
| D4 new bodies against the production model | FAIL on the volume tolerance | 3 of 5 inside all tolerances; `te_sun_in` 7.09e-6 and `te_sun_out` 7.93e-6 relative volume; centre of mass largest 2.83e-5 mm; box largest 1.75e-10 mm; face counts equal 5 of 5; 5 of 5 valid, 1 solid each |
| D5 overlap | PASS | 5 new bodies against the `PSRU UNIT` bodies and `te_backcap`: 68 pairs, 0 overlaps over 0.001 mm³, largest 0.000000 mm³. 0 thread pairs: the QMOD and the Target have no screw bodies, as in the build record |
| D6 colours and names | PASS | Tree nodes 14 of 14 with the same names; 0 of 232 unchanged bodies with a colour change; 5 of 5 new bodies on their set colour; 11 distinct colours in the Target (6 from the QMOD, 5 new) |

### D2 and D4, the 25 volume misses

- Each of the 25 misses is on the volume number alone. Centre of mass, box and face count are inside tolerance on all 25.
- Bodies: `foot_saddle_top_a`, `_b`, `_c` (1.73e-6); `SOLID004` iris bevel (1.10e-5); 6 `IRIS WORKINGS` bodies (3.77e-6 to 7.88e-6); `te_backcap` (1.23e-5); `te_barrel_collar_b` (2.76e-6); `SOLID007` drill bevel (3.35e-6); `te_spider_out` (3.29e-6); `te_planet_in` x5 (2.31e-5); `te_planet_out` x3 (1.00e-5); `SOLID010` ring housing (3.16e-5); `te_sun_in`, `te_sun_out`.
- Vertex count and summed 3D edge length for the same 25 bodies: counts equal 25 of 25; edge length sum differs by 3.96e-13 relative at most; vertex coordinate sums differ by 1.63e-8 mm at most (MEASURED).
- Control (`production/integrate_volume_control_log.txt`): one body written to STEP and read back, no other change.

| Body | Volume, mm³ | After trip 1 | After trip 2, relative to trip 1 | Edge length sum, 3 readings |
|---|---|---|---|---|
| `SOLID010` (QMOD) | 463,342.996 | 463,328.369 (3.16e-5) | 7.99e-10 | 47,282.202494 x3 |
| `te_planet_in_018` (QMOD) | 22,390.972 | 22,391.490 (2.31e-5) | 3.12e-11 | 5,892.344849, 5,892.344850 x2 |
| `te_carrier_out_top` (QMOD) | 115,674.261 | 115,674.261 (1.01e-15) | 0 | 2,271.690298 x3 |
| `te_sun_out` (production) | 55,892.496 | 55,892.939 (7.93e-6) | 6.61e-7 | 9,805.076682 x3 |
| `te_sun_in` (production) | 219,663.085 | 219,664.642 (7.09e-6) | 6.89e-15 | 12,437.866704 x3 |

- The control gives the D2 and D4 numbers for the same bodies: 3.16e-5, 2.31e-5, 7.93e-6, 7.09e-6. The volume number of a helical or threaded body moves by that amount on the first STEP write and read of the same geometry. The edges do not move. A plain body (`te_carrier_out_top`) does not move.
- The 1e-6 volume tolerance is smaller than the kernel repeats on these bodies. At 5e-5 relative, D2 is 232 of 232 and D4 is 5 of 5.
- Three unchanged bodies have one more edge after the round trip (134 to 135): `screw_support_a`, `_b`, `_c FOR 6000-2RS BEARING`. Faces 61 of 61, vertices 75 of 75, edge length sum 1.21e-10 relative, volume inside 1e-6.

### D4 body table (Target re-import, global coordinates)

| Body | Volume, mm³ | Production volume | z range | Faces |
|---|---|---|---|---|
| `te_sun_in` | 219,664.642 | 219,663.085 | 1776.190 to 1817.690 | 1944 |
| `te_sun_out` | 55,892.939 | 55,892.496 | 1727.590 to 1774.990 | 1571 |
| `te_carrier_in_low` | 215,384.585 | 215,384.548 | 1767.290 to 1808.690 | 386 |
| `te_spider_in` | 331,380.574 | 331,380.574 | 1806.190 to 1818.190 | 29 |
| `te_ptfe_sun_mid` | 2,827.433 | 2,827.433 | 1774.990 to 1775.990 | 3 |

`te_sun_out` z min reads 1727.590 here and 1727.26 in the build record. This record uses the tight box (`optimalBoundingBox`); the build record number is the loose box on helical faces.

### D6, items lost in the round trip

1. Fusion body names. The QMOD has 244 named solids (`Body1` x140, `Body2` to `Body99`, `Stabilizer Ring 20 mm Marine Plywood`). The FreeCAD importer does not keep them. The Target has 237 solids with empty names.
2. Fusion appearance names (`Steel - Satin`, `Aluminum - Satin`, `Acetal Resin (White)`, `Pine`). The RGB values stay.
3. Three empty components: `te_planet_pin_out_a`, `_b`, `_c`. They are products with no solid in the QMOD. The importer does not read them and the STEP writer does not write an empty node (tested).

## 3. Tree differences a Fusion user will see

Product tree of each file, from the STEP text (`intake/tree.py`): QMOD 147 products, Target 148 (`production/integrate_target_tree.txt`).

1. `PSRU UNIT`: `te_sun_shaft`, `te_planet_pin_in_a` to `_e`, `te_retainer_in_a` to `_e` are absent. `te_sun_in`, `te_ptfe_sun_mid`, `te_carrier_in_low`, `te_sun_out` are present. `te_spider_in` is the new body. This is the swap.
2. `PSRU UNIT`: the empty components `te_planet_pin_out_a`, `_b`, `_c` are absent.
3. Eleven bodies that are loose in a component with child components are now one-body child components with the names `SOLID` to `SOLID010`. Position and geometry are the same.

| New component | In | Body |
|---|---|---|
| `SOLID` | `LINEAR MOTION SYSTEM` | 43,834.7 mm³ |
| `SOLID001` | `SLED` | 2,604,963.1 mm³ |
| `SOLID002` | `CHRISTMAS TREE STAND` | 1,213,191.4 mm³ |
| `SOLID003` | `FRAME` | 871,962.9 mm³ |
| `SOLID004` | `IRIS BEVEL GEAR` | iris bevel |
| `SOLID005` | `te_barrel_collar_a` | 210,081.7 mm³ |
| `SOLID006` | `OUTER BARREL` | 1,175,396.4 mm³ |
| `SOLID007` | `DRILL BEVEL GEAR` | drill bevel |
| `SOLID008` | `MOTOR BOX` | 541,053.1 mm³ |
| `SOLID009` | `te_thrust_washer_out_lo_a` | 2,447.3 mm³ |
| `SOLID010` | `PSRU UNIT` | ring housing |

4. Bodies have no names in the file. Fusion gives each one its default body name.
5. Appearances come in as plain colours.
6. `te_thrust_washer_out_lo_a` is a component with 15 washer components and one loose body, as in the QMOD. No body was added.
7. No joints, sketches or timeline: the same as any STEP of the QMOD.

Top-level nodes are the same five in both files: `LINEAR MOTION SYSTEM`, `SLED`, `CHRISTMAS TREE STAND`, `FRAME`, `DRILL`.

## 4. Half section

`production/qmod_gearbox_R_half_section.png`, 3000 x 2000, 124,152 bytes. Target re-import, 38 bodies of the `DRILL` group in the window z 1690 to 1905, plane x = -0.29, view from +x, colours as re-imported. `SOLID004` is cut at x = -2.00 (OCCT returns no solid at -0.29). The axial M6 tie thread in `te_sun_out` shows as a plain D6.6 bore, as in the 22.5b image.

## 5. Problems

1. D2 and D4 fail as written. Cause: the 1e-6 volume tolerance against a STEP round trip of helical and threaded bodies (section 2 control). No body moved, and no face or edge length changed.
2. The Target tree is not the QMOD tree in three ways that the FreeCAD route cannot remove: 11 loose bodies become `SOLID` components, 3 empty components are absent, body and appearance names are lost. A text splice of the 5 new bodies into the QMOD STEP file would keep the QMOD tree and names. It was not done: the brief sets the FreeCAD import and export.
3. The Target was not opened in Fusion.

## 6. Files (`production/`)

| File | Content |
|---|---|
| `CUT JIG - QMOD - gearbox R.step` | Target, 145,479,877 bytes, gitignored |
| `integrate_build.FCMacro`, `integrate_build_log.txt` | Import, swap, export. Logs of runs 1 and 2: `integrate_build_run1_log.txt`, `_run2_log.txt` |
| `integrate_check.FCMacro`, `integrate_check_log.txt` | Re-import, D5 pairs, half section. Runs 1 and 2: `integrate_check_run1_log.txt`, `_run2_log.txt` |
| `integrate_lib.py` | Tree walk and body measures for both macros |
| `integrate_compare.py`, `integrate_compare_log.txt` | D1 to D6 |
| `integrate_qmod_bodies.json`, `integrate_target_bodies.json`, `integrate_d5.json` | Body lists (QMOD import, Target re-import, production bodies), D5 result |
| `integrate_volume_control.py`, `integrate_volume_control_log.txt` | Volume control |
| `integrate_target_tree.txt`, `integrate_target_tree_run1.txt` | Product tree of the Target, runs 3 and 1 |
| `qmod_gearbox_R_half_section.png` | Half section |

## 7. Sentinel lines

- `SENTINEL integrate_build OK, 138.5 s`
- `EXPORT CUT JIG - QMOD - gearbox R.step 145479877 bytes, 18.6 s`
- `D5 PASS | 5 new bodies, 68 neighbour pairs, 0 overlaps over 0.001 mm3, 0 thread pairs (no screw bodies) | 58.6 s`
- `SENTINEL integrate_check OK, 247.2 s`
- `SENTINEL integrate_compare: 4 PASS of 6, FAIL ['D2', 'D4']`
- `SENTINEL integrate_volume_control DONE`

SIGNED, The Engineer, 2026-12-22.
