Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "chamfer 4.15 to 10.5 by size" | The params rule alone gives c_rule 10.5 (d 90) down to 4.153 (d 105). With the DN 63 (p) 2.0 floor, six of seven sizes are cut back: c 9.603, 8.353, 7.103, 5.853, 4.603, 3.353 (d 92.5 to 105) with top wall exactly 2.000. Only d 90 keeps its rule chamfer (10.5, top wall 2.353) | MEASURED, DERIVED |
| 2 | "the 2.5 clamp in step8_collet" | `c = max(0.5, min(c, 2.5))` and the straight chamfer without lip. Both removed; c now from `step8_dims` (rule, then floor); lip arc R 1.0 added to the revolve | MEASURED |
| 3 | "top wall floor 2.0" as a params value | No params key exists and params.yaml is frozen. `TOP_WALL_FLOOR = 2.0` is a constant in collet_family.py (DN 63 (p)). Candidate key: `collet.top_wall_floor` | DECLARED |
| 4 | "rerun the print plan for the collets only if the script takes a part list" | build_parts/print_plan.py has no part list: freecadcmd measures every STEP in output/step8 and writes results/step8_print_geom.json, then the python pass writes results/step8_print_time.json. Neither file is in my set. Not run. New collet volumes below | MEASURED |
| 5 | "regenerate through the existing builder" | `STEP8_PARTS=collet freecadcmd build_parts/step8_build.py` (19.1 s, STEP8_BUILD_OK, fresh STEP and JSON). Bboxes unchanged (-78.601, -78.601, 109.05, 78.601, 78.601, 221.05) | MEASURED |
| 6 | "Hole feature in the tree" | Relief holes are Pockets of a named circle (`rh_d`, `rh_x`, `rh_y`) with PolarPattern; the cylinders are radial, and a Pocket cuts the same prism a Hole would | DERIVED |
| 7 | JSON mtimes unchanged | collet.json changed (mine). column.json and rail.json also changed during the run (other batches' agents, not mine) | MEASURED |

TDD: tests/test_collet_rule.py

Rule coded in the test from params and step8lib.derived (not from collet_family): wall = r_ctop - r_bore; c_rule = band_lo (2.5) inside (2.5, 3.5) else min(wall - 1.2, 10.5); c = min(c_rule, wall - 2.0); lip R 1.0.
Geometry is measured from output/step8/collet.step by one freecadcmd run per session (radial intervals at three mid-slit azimuths 30, 150, 270, median): top-face inner and outer radius, bore radius at mid height, inner radius at z_e - 0.3, z_e, z_e + 0.3.
Rows: CR-1 chamfer width, CR-2 top wall (>= 2.0, exactly 2.0 where reduced), CR-3 lip deviation at the corner height (0.0761 against 0 for a sharp corner), CR-4 bore radius, CR-5 record keys (chamfer_c, top_wall, lip_radius) and the rule range, 5 controls (correct measurement passes; the 2.5 clamp fires CR-1; sharp corner fires CR-3; thin top wall and an unreduced chamfer fire CR-2).
Labels follow conftest: geometry rows discriminator + green_at_8, controls invariant + green_at_4.
Red (old STEP and JSON): `28 failed, 13 passed` (CR-1, CR-2, CR-3, CR-5 per size; CR-4 and the controls pass). Log _scratch/cutjig/m875_w6_b6/red.log.
Green (regenerated STEP and JSON): `41 passed in 126 s`.

Regeneration (collet_family.py)

New: `TOP_WALL_FLOOR`, `step8_dims(p, d)` (radii, c_rule, c, lip tangent length), `step8_lip_points`, `step8_revolve` (profile with the lip arc, tangent to bore and 45 deg chamfer), record keys chamfer_c, chamfer_rule, top_wall, lip_radius, chamfer_edge_z. `step8_collet` calls them. The Step 5 `dims` and `build_collet` are unchanged.

| Instance | c rule | c built | top wall | chamfer edge z | volume before | volume after (JSON) |
|---|---|---|---|---|---|---|
| collet_090p0 | 10.500 | 10.500 | 2.353 | 210.55 | 876343.612 | 861783.165 |
| collet_092p5 | 10.403 | 9.603 | 2.000 | 211.447 | 838258.997 | 826029.991 |
| collet_095p0 | 9.153 | 8.353 | 2.000 | 212.697 | 799119.865 | 789946.954 |
| collet_097p5 | 7.903 | 7.103 | 2.000 | 213.947 | 758928.290 | 752454.236 |
| collet_100p0 | 6.653 | 5.853 | 2.000 | 215.197 | 717680.129 | 713531.612 |
| collet_102p5 | 5.403 | 4.603 | 2.000 | 216.447 | 675377.402 | 673151.228 |
| collet_105p0 | 4.153 | 3.353 | 2.000 | 217.697 | 632020.105 | 631275.584 |

Seven-size solid volume 5297.7 cm3 before, 5248.2 cm3 after (-49.6 cm3). Print plan rerun left to the orchestrator (print_plan.py measures all of output/step8). All instances valid, one solid.

collet (7 instances): PartDesign

Features per Body (11): Revolution Collet; Pad Key; Pocket SlitTop; PolarPattern SlitsTop; Pocket SlitBottom; PolarPattern SlitsBottom; Pocket ReliefTop; PolarPattern ReliefsTop; Pocket ReliefBottom; PolarPattern ReliefsBottom; Pocket RimNotches. Tip = RimNotches (RimNotches001 ... RimNotches006 on the later Bodies). Body.Placement identity (jig frame), Body Label = Name = instance id.

Sketches (7 per Body, DoF 0, every vertex pinned and named):
- ColletProfile (XZ): 8 vertices `p0_r`..`p7_z` (ledge, foot, cone top, chamfer top, lip start `p4`, lip end `p5`, seat, seat inner); the edge p4 to p5 is the lip arc with named `lip_r` (1.0). The chamfer is the line p3 to p4, the cone the line p1 to p2. Edit handles: `p3_r` and `p4_*` set the chamfer, `lip_r` the lip.
- KeyProfile (XY at the foot, spin = key az - 90): rectangle `k0..k3_r`, `_w`. Pad 6.0.
- SlitTopProfile, SlitBottomProfile (radial frame at azimuth 15 and 45, at r_base + 1): rectangles `s<i>_z`, `s<i>_t`, width 1.5 (slit_width_seed). Pocket length r_base + 1 - (r_bore - 5 - 1). PolarPattern 6 x 360.
- ReliefTopProfile, ReliefBottomProfile (radial frame, r_base + 2): circle `rh_d` 8.0, `rh_x` (the slit-end height z), `rh_y` 0. PolarPattern 6 x 360.
- RimNotchProfile (XY at top + 1): one 6 wide rectangle per notch, `n<k>_<i>_x` and `_y` (family index 1 to 7 rectangles at key az 37 + 60, 90, 120, 180, 210, 240, 300). Pocket 4.

Parity (probe D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b6/probe_b6.json; STEP is the re-imported output/step8/collet.step; FCStd volume against JSON volume_mm3)

| Instance | JSON vol | FCStd vol | delta | max bbox delta mm | XOR ratio | COM delta vs STEP | bbox min delta | valid / solids |
|---|---|---|---|---|---|---|---|---|
| collet_090p0 | 861783.165 | 861783.253 | +0.088 (1.0e-7) | <= 5e-4 | 0.0 | < 1e-3 | < 1e-3 | True / 1 |
| collet_092p5 | 826029.991 | 826030.138 | +0.147 (1.8e-7) | <= 5e-4 | 0.0 | < 1e-3 | < 1e-3 | True / 1 |
| collet_095p0 | 789946.954 | 789947.100 | +0.146 (1.8e-7) | <= 5e-4 | 0.0 | < 1e-3 | < 1e-3 | True / 1 |
| collet_097p5 | 752454.236 | 752454.499 | +0.263 (3.5e-7) | <= 5e-4 | 0.0 | < 1e-3 | < 1e-3 | True / 1 |
| collet_100p0 | 713531.612 | 713532.369 | +0.757 (1.1e-6) | <= 5e-4 | 0.0 | < 1e-3 | < 1e-3 | True / 1 |
| collet_102p5 | 673151.228 | 673151.994 | +0.766 (1.1e-6) | <= 5e-4 | 0.0 | < 1e-3 | < 1e-3 | True / 1 |
| collet_105p0 | 631275.584 | 631276.541 | +0.957 (1.5e-6) | <= 5e-4 | 0.0 | < 1e-3 | < 1e-3 | True / 1 |

The FCStd volume sits 0.2 to 1.1 mm3 above the primitive volume and 0.29 to 1.36 mm3 above the STEP re-import (the lip arc and the relief cylinders integrate slightly differently); all deltas are below 2e-6 of the volume.
Parity pytest: `STEP8_FCSTD_PROBE=<probe_b6.json> pytest tests/test_step8_fcstd_parity.py -k collet` = `65 passed, 2433 deselected` (FP-1, FP-2, FP-3 to FP-7, FP-9 to FP-12 for 7 instances). Probe: `STEP8_FCSTD_PROBE_OK 34 parts, 32 FCStd found 509 s` (whole-repo probe including other batches' FCStds).
FP-10: every Pad and Pocket Reversed False, Midplane False, half_space_ok and dv_sign_ok True (all 7 Bodies). FP-11: DoF 0 on 49 of 49 sketches. FP-12: Revolution Collet ReferenceAxis V_Axis after save and reload.

Boolean tool shapes

None. Every feature is a sketch feature: arc lip in the revolve profile, key as Pad, slits, relief holes and notches as Pockets, repeated 6 times by PolarPattern.

Build times and sizes

| Step | Time |
|---|---|
| step8_build.py STEP8_PARTS=collet (regenerate STEP and JSON) | 19.1 s |
| pd_collet.py, 7 Bodies, one freecadcmd (dry, scratch dir) | 221.4 s |
| step8_pd_build.py STEP8_PD_PARTS=collet (repo) | 234.0 s wall, STEP8_PD_BUILD_OK, fresh FCStd |
| test_collet_rule.py | 126 s (one freecadcmd STEP probe, about 110 s of it) |

parts_cache/step8/collet.FCStd 9067.0 KB (7 Bodies, about 1.3 MB each; the 20 MB junction rule is not reached). Build time is the 11-feature recompute chain per Body (slits, reliefs and their polar patterns) times seven Bodies. Preflight on an FCStd present: not exercised (no earlier collet FCStd).

Helper candidates for step8pd

- `step8pd_ext_b6.outline_arc(pb, sk, pts, arc_i, mid, prefix, axes, radius_name)`: closed outline with one circular arc edge, end points pinned and named, named Radius, DoF 0. Any revolution profile with a fillet (holder, jackscrew thread run-out, bracket fillets) can use it.
- `step8pd_ext_b6.rect_at(pb, sk, az, r0, r1, hw, prefix)`: rotated rectangle, several in one sketch.
- Existing `step8pd_ext_b5a.radial_frame` and `sketch_at` carried the radial pockets unchanged.

What the primitive built that a sketch could not express

Nothing. The only approximation: the lip arc is tangent to bore and chamfer by construction of its pinned end points (computed tangent points) and the named `lip_r`; there is no Tangent constraint, so editing `p4` or `p5` alone breaks tangency (edit c through `p3_r` and `p4_r`, `p4_z`, `p5_z` together, or rebuild from the script).

Problems found outside the file set

- Print plan (results/step8_print_geom.json, step8_print_time.json) holds the old collet volumes (before-column above); it needs `freecadcmd build_parts/print_plan.py` then `python build_parts/print_plan.py`.
- tests/test_step8_parts.py rows that read the collet STEP (W12 collet/holder contact datum, envelope) use probe files from the pre-regeneration STEP; rerun the 8.5 part probe.
- Preexisting: rim notch azimuths are `key_az + offset` (37 + 60 = 97) while the step8 slit azimuths are absolute 15 + 30 k, so a notch sits 8 deg from the slit at 105, not 15 deg as the params text says; unchanged by this batch.
- column.json and rail.json mtimes changed during the run (other batches).

Files written

build_parts/collet_family.py, output/step8/collet.step, parts_cache/step8/collet.json, parts_cache/step8/collet.FCStd, build_parts/pd_collet.py, build_parts/step8pd_ext_b6.py, tests/test_collet_rule.py, this report. Logs and probe: D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b6/.
