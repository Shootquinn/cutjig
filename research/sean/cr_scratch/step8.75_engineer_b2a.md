Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "FP-1 to FP-10 green" for every part | Repo probe `tests/probes/probe_step8_fcstd.py` and `step8pd.direction_problems` read FP-10 false red on any Pad, Pocket or Hole whose sketch normal lies in the plane of the column rotation (YZ or XZ sketch under Body.Placement = azimuth). They compare the feature Shape (Body frame, no Body.Placement) with `sketch.getGlobalPlacement()` (includes Body.Placement). Exact when the Body Placement is identity or the normals are z. Result on the repo probe: 110 passed, 6 failed (FP-10 on cleat_block a/b/c and loadcell_seat a/b/c; descent_arm and descent_post pass, all normals z). Same probe with the one-line Body-frame to jig-frame fix (copy in scratch): 116 passed, 0 failed | MEASURED |
| 2 | "Use step8pd.py as it stands" | step8pd.py as it stands refused the first cleat_block Pad at build time (`direction invariant ... min -558.79`, the same defect). `step8pd_ext_b2a.install()` replaces `direction_problems` for the process with the jig-frame version; step8pd.py untouched | MEASURED |
| 3 | loadcell_seat "2 x M8 through the tube" | Only the lower clamp bolt (z_S 984.99) goes through the leg. The upper (z_S 1044.99) lies 5 mm above the leg top, in the shelf (z_S 1039.99 to 1059.99), and the primitive tool (t 29 to 51) ends 1.0 mm inside the shelf's outboard part (shelf starts at 49.5). Built as one Hole, depth 22, both circles | MEASURED |
| 4 | cleat_block "110 x 35 flat bar, 4 x M8 on one line" | Block is s 288 to 330 (42), \|t\| 30 to 62.5 (32.5), z_S 1096 to 1206 (110). Holes D9 (`descent.cleat_bolts`), s 311, z_S 1106 / 1146 / 1176 / 1196: unequal pitch 40 / 30 / 20 | MEASURED |
| 5 | "a part that cannot reach parity: stop" | All 12 instances reach parity (table). The only red is the FP-10 tooling defect of row 1 | MEASURED |
| 6 | Stable inputs | params.yaml changed twice during the run (S-4 apply): 23:11:00 (jackscrew.anchor_z 1042.94 to 1037.94, bar_length 836.72 to 841.72, carrier_bolt_z -5) and 23:12:49 (loadcell.seat_leg_z, seat_shelf_z, clamp_bolt_z read 883.94 / 953.94 / 898.94 in the slice stored by my 23:11 seat build, and 888.94 / 958.94 / 903.94 at 23:12:49). Preflight stopped descent_arm, descent_post (params slice only, no geometry change: xor 0) and loadcell_seat (5 mm, xor 0.287). Each rebuilt once with STEP8_PD_REBUILD=1 (logs logs3, logs5). Final run without REBUILD: four `OK`, every Body "match xor 0.00e+00". The four JSON records kept their start mtimes (1796842880 to 1796842881), params.yaml mtime at the end 23:12:49 | MEASURED |

Result: 12 of 12 instances at FP-1 to FP-9, FP-11, FP-12 green on the repo probe; FP-10 green on all 12 with the corrected probe, red on 6 with the repo probe (row 1).

Files written

build_parts/pd_cleat_block.py, pd_descent_arm.py, pd_descent_post.py, pd_loadcell_seat.py, step8pd_ext_b2a.py; parts_cache/step8/{cleat_block,descent_arm,descent_post,loadcell_seat}.FCStd; this report. Logs and probe files: D:/Unleashed Robotics/_scratch/cutjig/m875_w4_b2a/ (logs1 to logs6, probe_b2a.json = repo probe, probe_step8_fcstd_fixed.py and probe_b2a_fixed.json = corrected probe).

Per part

All four: one Body per instance (Label = Name = instance id), Body.Placement = column azimuth (a 150, b 30, c 270), sketches in the column frame (s, t, z), every vertex and circle centre pinned and named, no `reverse`, no fillet, zero Boolean tool shapes. Mirrored instances carry their own sketches (signs in the point lists). Mirror handedness verified by XOR 0.0 against each instance's STEP solid.

cleat_block (SIDE_ARM a +1, b -1, c +1). Tree: Block (Pad 42), TonguePocket (Pocket 44), BoltHoles (Hole D9 through), KeeperClearance (Hole D6.6, depth 76.08 to the pocket mid-height, ends in the pocket void), KeeperTap (Hole D5.0, depth 18 from the pocket floor).
- BlockProfile (YZ plane, offset n = s 288): p0..p3 `_t`, `_z`; rectangle \|t\| 30 to 62.5, z 1096 to 1206.
- TonguePocketProfile (YZ, n = s 331): q0..q3 `_t`, `_z`; \|t\| 45 to 63.5, z 1115.33 to 1135.53 (1 mm overshoot outboard and 1 mm each end in s, as the primitive tool).
- BoltCentres (XZ, n = -t of the tool start): b0..b3 `_d`, `_x` (s 311), `_y` (z).
- KeeperClearanceCentre (XY at the block top 1206): k_d, k_x (s 297), k_y (t). KeeperTapCentre (XY at the pocket floor): k_d 5.0, k_x, k_y.

descent_arm. Tree: Plate (Pad 20), Holes (Hole D6.6 through from the plate top).
- PlateOutline (XY at the plate bottom): 10 vertices p0..p9 `_s`, `_t` (union of bar, tie, tongue).
- HoleCentres (XY at the plate top): kp (keeper, s 297), pj0, pj1 (post joint bolts), each `_d`, `_x`, `_y`. One Hole feature (keeper and joint hole diameters are both 6.6; the script asserts it).

descent_post. Tree: Post (Pad 96.86), JointTaps (Hole D5.0, depth 14, drilled up from the bottom face), PadTaps (Hole D5.0, depth 12, from the top).
- PostOutline: p0..p3 `_s`, `_t`. JointTapCentres: j0, j1 `_d`, `_x`, `_y` with y = -t (sketch turned over, normal -z; Label2 says so). PadTapCentres: u0, u1.

loadcell_seat (SIDE_SEAT a +1, b -1, c -1; cell_shift 41 each). Tree: Seat (Pad 32 along s), ClampBolts (Hole D6.8, depth 22), CellBolts (Hole D6.6 through from the shelf top).
- LProfile (YZ, n = s 288): p0..p5 `_t`, `_z`; leg \|t\| 30 to 50, z 969.99 to 1039.99, shelf to \|t\| 105, z 1039.99 to 1059.99 (leg, shelf_a and shelf_b of the primitive share one s range, so one Pad).
- ClampBoltCentres (XZ): c0, c1 `_d` 6.8, `_x` 311, `_y` z. CellBoltCentres (XY at the shelf top): e0, e1 at s 308 and 295, \|t\| 88.

Parity (repo probe for instance data, corrected probe for FP-10; volume vs JSON record, centre of mass and bbox minimum vs the STEP solid of the same instance)

| Instance | JSON volume mm3 | FCStd volume mm3 | Volume delta | Max bbox delta mm | XOR ratio | COM delta mm | bbox-min delta mm | Sketch DoF | Valid, solids, Tip |
|---|---|---|---|---|---|---|---|---|---|
| cleat_block_a | 124271.834 | 124271.834 | 0.00000 % | 0.0004 | 0.00e+00 | 3.6e-11 | 5.8e-11 | 0 x5 | True, 1, KeeperTap |
| cleat_block_b | 124271.834 | 124271.834 | 0.00000 % | 0.0004 | 0.00e+00 | 8.3e-12 | 1.1e-11 | 0 x5 | True, 1, KeeperTap001 |
| cleat_block_c | 124271.834 | 124271.834 | 0.00000 % | 0.0000 | 0.00e+00 | 3.1e-12 | 1.6e-12 | 0 x5 | True, 1, KeeperTap002 |
| descent_arm_a | 145792.083 | 145792.083 | 0.00000 % | 0.0004 | 0.00e+00 | 7.2e-11 | 5.3e-11 | 0 x2 | True, 1, Holes |
| descent_arm_b | 145792.083 | 145792.083 | 0.00000 % | 0.0004 | 0.00e+00 | 8.8e-12 | 1.1e-11 | 0 x2 | True, 1, Holes001 |
| descent_arm_c | 145792.083 | 145792.083 | 0.00000 % | 0.0000 | 0.00e+00 | 6.7e-13 | 6.4e-14 | 0 x2 | True, 1, Holes002 |
| descent_post_a | 57094.876 | 57094.876 | 0.00000 % | 0.0004 | 0.00e+00 | 5.1e-11 | 1.5e-11 | 0 x3 | True, 1, PadTaps |
| descent_post_b | 57094.876 | 57094.876 | 0.00000 % | 0.0004 | 0.00e+00 | 2.4e-12 | 2.6e-13 | 0 x3 | True, 1, PadTaps001 |
| descent_post_c | 57094.876 | 57094.876 | 0.00000 % | 0.0000 | 0.00e+00 | 2.5e-12 | 4.3e-14 | 0 x3 | True, 1, PadTaps002 |
| loadcell_seat_a | 89942.533 | 89942.533 | 0.00000 % | 0.0003 | 0.00e+00 | 4.9e-11 | 9.4e-12 | 0 x3 | True, 1, CellBolts |
| loadcell_seat_b | 89942.533 | 89942.533 | 0.00000 % | 0.0003 | 0.00e+00 | 6.4e-12 | 1.9e-11 | 0 x3 | True, 1, CellBolts001 |
| loadcell_seat_c | 89942.533 | 89942.533 | 0.00000 % | 0.0000 | 0.00e+00 | 1.2e-12 | 6.8e-13 | 0 x3 | True, 1, CellBolts002 |

Every Pad, Pocket, Hole: Reversed False, Midplane False, half_space_ok and dv_sign_ok True (corrected probe). The 0.0004 mm bbox delta is the STEP-record rounding of the JSON bbox (3 decimals); the exact bbox minimum against the STEP solid is below 1e-10 mm.

pytest, venv, env STEP8_FCSTD_PROBE set, `-k "cleat_block or descent_arm or descent_post or loadcell_seat"`:
- repo probe (probe_b2a.json): `6 failed, 110 passed` (6 x FP-10, row 1).
- corrected probe (probe_b2a_fixed.json): `116 passed, 2379 deselected`.

Boolean tool shapes: none. Everything the primitives built is a sketch feature: Pad, Pocket, Hole. Nothing the sketch could not express.

Build times and sizes (freecadcmd per part script; run-all of the four, 4 jobs, 15.5 s wall)

| Part | Alone, first build | In run-all, with matching preflight | FCStd KB |
|---|---|---|---|
| cleat_block | 3.5 s | 10.5 s | 107.3 |
| descent_arm | 2.3 s (logs1: 6.3 s wall incl. launch) | 6.2 s | 49.9 |
| descent_post | 1.9 s | 7.2 s | 58.5 |
| loadcell_seat | 2.1 s | 6.6 s | 61.5 |

Total 277.2 KB. Probe over the repo: `STEP8_FCSTD_PROBE_OK 34 parts, 19 FCStd found 85.7 s` (corrected copy: 20 found, 135.4 s; another batch added a file in between).

Helper candidates for step8pd (all in build_parts/step8pd_ext_b2a.py)

1. `direction_problems_global(f)` and the probe's `feature_rec` need the Body.Placement applied to the feature Shape (or compare in the Body frame with `sketch.Placement`). One line in the probe, two in step8pd: `c.transformShape(body.Placement.toMatrix())` after `_baked`, for `f.Shape` and `f.BaseFeature.Shape`. Affects every later batch with a column-frame YZ or XZ sketch under an azimuth Body (column, rail, anchor, carrier, guide).
2. `off_flip_x(u, v, n)`: AttachmentOffset turning an XY sketch over about the sketch x axis (normal -z, y = -t), used for the 2 x D5.0 joint taps drilled up from the post bottom. Hole and Pocket cut toward -normal, so an upward drill needs it.
3. Pattern note: YZ plane sketch = (t, z) with normal +s; XZ plane sketch = (s, z) with normal -t, so `AttachmentOffset` n = -t. A Hole starting at the primitive tool start (29 or 63.5, mirrored) reproduces the tool exactly.

Problems found outside the file set

- tests/probes/probe_step8_fcstd.py `feature_rec` (and step8pd.direction_problems): row 1. Owner decision needed before FP-10 can read green for B2a and later batches on the repo probe.
- params.yaml moved under the build twice (row 6); the slice key list of the four parts includes `jackscrew.anchor_z`, `jackscrew.bar_length`, `loadcell.carrier_bolt_z` because `lift_stack.dims()` reads them; the part geometry does not depend on them, but any S-4 change to those keys stops the next rebuild at preflight (params slice only). Rebuild with STEP8_PD_REBUILD=1 after the S-4 apply closes, or rerun the batch.
- The four JSON records and output/step8 STEP files are the 14:01 pre-S-4 versions. They match the FCStds at current params (XOR 0). If the S-4 apply regenerates them, rerun the parity.

Run-all command

```
cd "D:/Unleashed Robotics/cutjig"
TMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" TEMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" PYTHONDONTWRITEBYTECODE=1 \
STEP8_PD_LOG_DIR="D:/Unleashed Robotics/_scratch/cutjig/m875_w4_b2a/logs6" STEP8_PD_PARTS="cleat_block,descent_arm,descent_post,loadcell_seat" \
"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" -I build_parts/step8_pd_build.py
```
Result: four `OK`, `STEP8_PD_BUILD_OK`.
