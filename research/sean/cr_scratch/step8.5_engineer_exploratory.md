# Step 8.5 exploratory build: base and stand package (The Engineer, 2026-12-07)

## Corrections to the brief

1. **Carrier is not a solid.** The brief's 8.5 list includes "carrier (stock cut and slice arithmetic)". It is delivered as arithmetic and a write-back of `carrier.length`, with no STEP file. The suite has no carrier row.
2. **"8.6 tests stay red on stubs (unchanged count)".** The 8.6 rows are red because their modules and probe entries are missing (`build_parts/ring.py` and others). No stub files exist. The count of failing 8.6 tests is unchanged: before and after, the same 101 failures that are not 8.5 parts. See section 4.
3. **The W6 rollup cannot pass at 8.5.** `test_W6_moving_mass_rollup_within_W` reads `build_parts/ring.py` (8.6) before it reads any 8.5 mass. It stays red until 8.6. Every 8.5 part is fixed mass, outside W (section 6.3).
4. **One test for every NEW key.** `test_W10_new_keys_written_back` covers all 51 keys in one test. All 24 NEW keys for 8.5 are present. The test stays red on the 27 keys for 8.6, and its failure list names only keys for 8.6.
5. **Wedge wall.** Work order row 3 says "hollow 5 mm walls". The built wedges have leg walls 8 thick (where the bolts bear), the hypotenuse wall 5 and the web 5. The 8 mm leg wall is what lets `node_wedge_n5` reach SF 2.52, because bearing of the M6 bolts on a 5 mm wall gives SF 1.58. This is detailing; Quinn's envelope is unchanged (W3 green). Recorded for Sean.

## 1 Params write-back

Each key has a value, source and status, and is tagged "[Step 8.5 write-back, Design Note 60]". There is a backup of the earlier file in scratch, e85/params_before.yaml.

- **New sections:**
  - `layout.g_min` 10, DECLARED
  - `w.moving_mass` 63.668, DERIVED
  - `rating.sf_min` 2.0, ASSUMED
  - `stand.form`, `stand.envelope_r` 100 (D5 B), `stand.height_max` 250, `stand.print_orientation`, `stand.flange_thickness` 6, `stand.floor_thickness` 6, `stand.drain_pocket` [4, 14, 8], `stand.bolt_clear` 6.6. All ASSUMED except `bolt_clear`, which is DECLARED (ISO 273).
  - `carrier.length` 224, DERIVED (section 3.7)
- **Keys added to existing sections:**
  - `printed.envelope_max` 300, `printed.density` 1250
  - `collet.length` [96, 128], `collet.cone_length` 96, `collet.segment_count` 12 (DERIVED), `collet.print_orientation`
  - `holder.print_orientation`, `nut.print_orientation`
  - `fit.holder_receiver_gap` 0.2 (DECLARED)
  - `base.stand_node_bolts` [[-15, -25], [15, -25], [-15, 25], [15, 25]], `base.foot_gusset_wall` 5, `base.foot_gusset_sleeve` [14, 8.5, 56]
  - `loadcell.lamp_hole_d` 16
- **Changed existing key:** `icd.coaxiality_chain` [0.32, 0.20, 0.283, 0.15] became [0.27, 0.25, 0.283, 0.15]. The linear sum is unchanged at 0.953.
  - [0] 0.27: pad and stand set to the drill axis with a dial at assembly, then clamped. The 6.6 holes on M6 do not locate it.
  - [1] 0.25 = `register.g_reg`. The collet centres on the holder cone, and the holder sits in the stand register bore.
  - This trips the ICD pin in test_params_bom (section 4.3).
- **W10 result:** all 24 NEW keys for 8.5 are present, MEASURED by the test's failure list, which names only keys for 8.6.
- **Existing keys re-derived under D5 B, held for production and not written back.** They are computed in `build_parts/step8lib.py` `derived()` as Step 7 value plus growth, where dr = (96 - 30) tan 10 = 11.638 and dL = 96 - 32 = 64 (DERIVED):

  | Item | Value |
  |---|---|
  | register bore r | 78.928 |
  | thread major / minor r | 86.428 / 83.928 |
  | holder r | 78.678 |
  | holder cone bottom r | 73.678 |
  | collet base r / top r | 75.78 / 58.85 |
  | `holder.length` | 152 |
  | register depth | 112 |
  | slit length | 89 |
  | rim | 261.55 |
  | washer r | 80.04 to 83.24 |
  | holder flange r | 83.68 |
  | holder key width | 11.56 (for G12) |

  The production pass writes these to their existing keys.

## 2 Parts built

Driver: `freecadcmd build_parts/step8_build.py` gives STEP8_BUILD_OK in 41.6 s. The probe is `tests/probes/probe_step8_parts.py` and writes `results/probes/step8_parts.json` (PROBE_OK, 26 instances, 176.8 s). Part records are in `parts_cache/step8/<part>.json`. Every instance is valid with one solid. Each STEP bbox matches the built bbox within 0.5 (MEASURED, all 26).

| Part | Module | STEP (output/step8/) | Features | Suite |
|---|---|---|---|---|
| star_member_c | star.py (new) | star_member_c.step | 30-6060, measured section, 559.96 square cut, y +164.96 to -395, z 21.05 to 81.05 | 4/4 |
| star_member_ab | star.py | star_member_ab.step | A at 150, B at 30; 377.68 long point, 30 deg mitre on C's side faces; also rewrites results/frame_profiles.json (members C_1, A/B_1, A/B_2) | 3/3 |
| node_wedge_acute (2) | base_print.py (new) | node_wedge_acute.step | hollow: leg walls 8, hypotenuse 5, mid web 5; 4 x 6.6 per leg at 30 / 80 from the corner on slot lines z 36.05 / 66.05; leg 100 | 5/5 |
| node_wedge_obtuse (2) | base_print.py | node_wedge_obtuse.step | as acute; where the void has no room, through hole plus D11 counterbore | 5/5 |
| foot_gusset (6) | base_print.py | foot_gusset.step | V plate 8, foot flange 10, ribs 5 at s 325 / 355; 2 x 8.5 through the tube side, 2 x 8.5 through the foot flange; l / r mirrored | 5/6: W4 mate column_x red until 8.6 |
| stand_node_pad | stand.py (new) | stand_node_pad.step | steel 120 x 120 x 8 on C top, 4 x 6.6 at `base.stand_node_bolts` | 4/4 |
| stand_receiver (M-1) | receiver.py (step8_stand_receiver) | stand_receiver.step | plinth r 95, flange 6, bolt cavity 8 (heads inside, r 44), floor 6, four drain pockets 14 x 8 at 0 / 90 / 180 / 270, 80 floor hole, register bore r 78.928, thread, key slot at 37 deg, rim z 261.55; built height 172.5 | 5/5 |
| collet (7) | collet_family.py (step8_collet, step8_family) | collet.step | L 96, cone 96 at 10 deg, 12 segments, slits 1.5 wide alternately top / bottom open ending in D8 relief holes, seat ledge 2.5 x 3, torque key at -53 deg (8 wide), rim size notches | 3/3 |
| holder | holder.py (step8_holder) | holder.step | L 152, cone, flange r 83.68, key 11.56 in the stand slot, collar top z_S 292.89; print placement flange down | 3/3 |
| wingnut | nut.py (step8_wingnut) | wingnut.step | span 230 (D7), wings at key + 90 / 270, tommy-bar bosses, press pads at key + 60 / 180 / 300, tab at the key, skirt, washer pocket | 4/4 |
| washer | washer.py (step8_washer) | washer.step | PTFE, r 80.04 to 83.24, key notch | 2/2 |
| loadcell_box | stand.py | loadcell_box.step | bought enclosure 80 x 30 x 50 at x 130 to 210, y -300 to -270 on the plywood (z 19.05); lid lamp hole D16 (M-6); 4 x 4.5 screw holes | 4/4 |

"Suite" counts are the 8.5-parametrised tests after the final probe (section 4.1).

**Retired (section 1.5).** Each module below now has a RETIRED header that names the part replacing it. The bodies are kept unedited because the Step 6 and Step 7 records and tests read their outputs.

| Module | Replaced by |
|---|---|
| `base.py` | star, wedges, gussets, pad, stand |
| `frame.py` | star_member_c and star_member_ab |
| `frame_profiles.py` | `star.write_frame_profiles` |
| `bracket.py` | node wedges and foot_gusset |
| `foot.py` | foot_gusset flange |
| `stop.py` | no 8.5 part; upper-assembly interface item, keys stay |

In `assemble_lib.py` the header marks the FIXED base, frame, bracket and tnut instances RETIRED. Holder, collet, nut and washer there remain the Step 7 builds.

**New tools.**
- `build_parts/step8lib.py`: shared library and exporter. It bakes any shape location into the geometry before the STEP export.
- `build_parts/step8_build.py`: build driver.
- `build_parts/step8_ratings.py`: ratings.
- `build_parts/step8_render.py`: section renders.
- `tests/probes/probe_step8_parts.py`: suite probe.

## 3 Ratings (results/step8_ratings.json)

N5 = `stop.rated_load` 1852.90 N (DECLARED); SF required = `rating.sf_min` 2.0 (ASSUMED).

| Rating | Capacity (N) | SF | Governing element | Status |
|---|---|---|---|---|
| stand_path_n5 | 7000.7 | 3.78 | collet seat ledge shear at d 90: 700.1 mm2 at 0.5 x `printed.yield_z`. Other elements: collet base on the floor 196034, plinth wall at the drain pockets 388295, pad on the C top wall 580800 (ASSUMED 6063-T5 110 MPa) | pass, DERIVED |
| node_wedge_n5 | 4670.7 | 2.52 | N5 / 3 = 617.63 N per foot on a 260 lever gives 160.6 N m at the node face. The 8 leg bolts act as a group (J 9200 mm2); worst bolt 856.9 N; bearing 17.85 MPa on M6 x 8 wall against `printed.yield_xy` 45 | pass, DERIVED |
| core_axial_n5 | 3313.8 | **1.79** | K-max core (d 90, worst case) on the 3 wide seat ledge: 331.4 mm2, 5.59 MPa at N5. Core compressive strength ASSUMED 10 MPa (no value on file); SF 2 needs 11.18 MPa | **FAIL** (W9 red) |
| pad_joint_lateral (case) | T-nut pull-out 2000 (ASSUMED) | **1.96** | 100 N at the top of the 1000 mm core: 102.25 N m at the pad top. The pad tips on C's top-wall edge x ±30 with bolts at x ±15 (levers 45 / 15), giving 1022.5 N worst-bolt tension. Prying not counted | **marginal**; not a W9 row |

### 3.1 Collet length cases on the B collet (L 96) against the 32 collet

Values are DERIVED.

- **N5 axial:** carried by the seat ledge (core_axial_n5 and stand_path_n5). Grip friction is not credited.
- **10 N m torque, d 90, mu 0.25:**
  - grip pressure 0.0327 MPa at L 96 against 0.0982 at L 32
  - collet torque key: 124.4 N, 7.15 MPa bearing, SF 6.29 on `yield_xy`
- **100 N lateral at the core top (z_S 1111.55; collet top z_S 205.05):**
  - moment 90.65 N m
  - couple over 2/3 L: 1416.4 N at L 96 against 4249.2 N at L 32
  - contact on a band L/3 x d: 0.49 MPa against 4.43 MPa
  - The 96 collet cuts the grip couple to 1/3.

### 3.2 G11 washer seat (MEASURED, probe datums)

- The washer top sits on the nut pocket ceiling with gap 0.000.
- Washer outer r 83.24 is inside the holder flange seat edge r 83.68, so seat_overlap is -0.44: no overhang, W1 green.
- G11 is closed at nominal. The stack has zero float, so the production pass needs a tolerance on `nut.washer_pocket_depth`.

### 3.3 G12 holder to receiver gap

0.220 MEASURED against `fit.holder_receiver_gap` 0.2 DECLARED. The holder key is 11.56 in a 12.0 slot. W1 green; closed.

### 3.4 N6, removing the 500 mm core

- Parked tip z_S 1028.89 minus the 403.89 stub top leaves 625.0 clear, against 500. Margin 125.0 (DERIVED, Quinn poses).
- With the stub out, 736.0 clear over the collar top z_S 292.89.
- Collar top against the limit `stop.height_z - g_stop` (z_S 378.89): margin 86.0, MEASURED.

### 3.5 Coaxiality

[0] 0.27 and [1] 0.25 are written back (section 1). MEASURED axis_r is 0.000 for the pad, the stand and the wingnut, inside `base.stand_node_tol`.

### 3.6 R2 items

- **R2-13:** closed for the stand path and the wedges (SF 3.78, 2.52). **Remains:** the pad joint lateral case at SF 1.96 on an ASSUMED T-nut pull-out. It closes if the T-nut supplier's pull-out rating is at least 2045 N, or if the pad uses slide-in T-nuts or bolts at x ±25 (rejected: C's slot lines are at x ±15).
- **R2-18a:** collet torque key to stand at 7.15 MPa, SF 6.29. Closed.
- **R2-18b:** the nut press pads meet the washer with a 1.305 mm3 overlap (class P press, MEASURED). Pads at key + 60 / 180 / 300 are present. Closed at the exploratory level. **Remains:** the pad interference value has to be set against the PTFE creep allowance at production.

### 3.7 Carrier slice arithmetic

Values are DERIVED.

- The 96 collet raises the clamp stack by 64.
- Least core cut on the stop: 253.71 becomes 317.71.
- The carrier at 160 + 64 = 224 keeps the 100 mm core exposure at 149.41, against `core.min_exposed` 143.12.
- Least core on the carrier stays 93.71.
- Written back as `carrier.length` 224.

## 4 Suite runs

pytest is `"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" -m pytest -p no:cacheprovider`. Logs are in `_scratch/cutjig/open4/e85/`.

### 4.1 tests/test_step8_parts.py

- **Totals:** 170 collected. Before: 151 failed, 19 passed. After: 101 failed, 69 passed (MEASURED). 50 tests turned green, every one of them an 8.5 part or an 8.5 rating. None turned red.
- **8.5 by part (pass / collected):**

  | Part | Pass / collected |
  |---|---|
  | star_member_c | 4/4 |
  | star_member_ab | 3/3 |
  | node_wedge_acute | 5/5 |
  | node_wedge_obtuse | 5/5 |
  | foot_gusset | 5/6 |
  | stand_node_pad | 4/4 |
  | stand_receiver | 5/5 |
  | collet | 3/3 |
  | holder | 3/3 |
  | wingnut | 4/4 |
  | washer | 2/2 |
  | loadcell_box | 4/4 |
  | W9 stand_path_n5 | 1/1 |
  | W9 node_wedge_n5 | 1/1 |
  | W9 core_axial_n5 | 0/1 |

  Total 50/52.
- **The two 8.5 reds:**
  - `test_W4_hole_callouts[foot_gusset-0]`: the mate is `column_<x>`, which is 8.6.
  - `test_W9[core_axial_n5]`: a design issue (section 3).
- **Global tests:** W7 naming, the Z tests and all 16 control tests pass. W6 (needs ring.py), W8 (liftmotor keys 8.6), W10 (27 keys 8.6) and W11 a/b/c (8.6) are red. All of these were red before.
- **8.6 rows:** same failing set before and after (diff empty).
- **Test edits:** none to tests/test_step8_parts.py.

### 4.2 Collected ids

`--collect-only tests` gives 833 before and 833 after. The sorted id lists are identical (diff empty, MEASURED). The 663 existing ids are unchanged.

### 4.3 Tests on what changed

The changed items are params keys, `icd.coaxiality_chain`, `results/frame_profiles.json` and the retired module headers. The tests run before and after are test_params_bom, test_step7_fix_controls and test_assembly.

Results (MEASURED):

- **Totals:** before, 24 existing failures. After, 28 failed and 345 passed (970.6 s).
- **Newly green (1):** `test_P5_frame_profile_bbox_and_length`. `star.write_frame_profiles` rebuilt `results/frame_profiles.json` from `frame.members`.
- **Newly red (5), all from the params write-back:**
  1. `test_P10_icd_frozen_keys_exist_with_source_and_status`: `icd.coaxiality_chain` [0.27, 0.25, 0.283, 0.15] against the Step 8.3 pin [0.32, 0.20, 0.283, 0.15]. The write-back is the one the work order assigns (T-004, R2-16h) and sits under N9. The pin in test_params_bom.py needs a re-pin, which is outside my edit scope. Orchestrator action.
  2. to 5. `test_P7_every_assumed_or_declared_listed`, `test_P7_control_missing_row_fires`, `test_P7_control_wrong_label_fires`, `test_P10_height_soft_recorded_reported_untested`: these share one cause. 22 new ASSUMED or DECLARED keys have no row in `report_assumptions.md`, and the counts line is stale.
     - The missing keys: `collet.length`, `.print_orientation`, `.cone_length`; `fit.holder_receiver_gap`; `holder.print_orientation`; `nut.print_orientation`; `base.stand_node_bolts`, `.foot_gusset_wall`, `.foot_gusset_sleeve`; `loadcell.lamp_hole_d`; `printed.envelope_max`, `.density`; `layout.g_min`; `rating.sf_min`; `stand.form`, `.envelope_r`, `.height_max`, `.print_orientation`, `.flange_thickness`, `.floor_thickness`, `.drain_pocket`, `.bolt_clear`.
     - `report_assumptions.md` is outside my edit scope. Orchestrator action: add the 22 register rows, with the labels in params, and update the counts line. That turns all four green.
- **No other existing test changed state.** The retired module headers broke nothing.

## 5 Renders (docs/renders/step8.5/)

Each PNG is cut from the STEP files and labelled with its view direction and up axis, in the jig frame z_S.

| File | Content | View / up |
|---|---|---|
| `R1_stand_bolting_section.png` | stand, pad and member C through the drill axis and bolt (15, 25), azimuth 59.04. M6 head in the plinth cavity at r 29.15 + 5.00 = 34.15, inside the floor hole r 40.0; hex-key path straight down through the floor hole with collet, holder and nut out; roll-in T-nut in C's top slot | normal of the plane at azimuth 149.04 / +Z (core upright) |
| `R2_stand_collet_stack_section.png` | stand, collet 100, holder, washer, wingnut and a stand-in d 100 core, through the axis at the key azimuth 37. Collet sense: wide at the floor, narrow at the top, holder pulls down. Holder key in the stand slot; collar limit line z_S 378.89 | normal at azimuth 127 / +Z |
| `R3_collet_section.png` | collet_100p0 through two segment centres (azimuth 30): cone 96 at 10 deg, base r 75.78, top r 58.85, bore r 51, seat ledge 2.5 x 3, slit ends noted | normal at azimuth 120 / +Z (large end down) |
| `R4_loadcell_box.png` | plan: C, gusset c pair, foot_plate_c and floor_pad_c (Quinn boxes), box 25.0 from foot_plate_c. Section y -285: box walls 2.5, lid lamp hole D16, plywood top 19.05 | plan -Z, up +Y; section +Y, up +Z |
| `R5_node_wedge.png` | plan at z_S 66.05 (upper slot line): four wedges, C, A and B; section x -34 through the acute wedge C-leg wall: 4 x 6.6 at 30 / 80, slot lines z_S 36.05 / 66.05 | plan -Z, up +Y; section -X, up +Z |

## 6 Findings for production

### 6.1 Interference

Built pairs that touch were checked by common volume (MEASURED, e85/ovl.py):
- All star, wedge, pad and stand joints: 0.000 mm3.
- Collet to stand: 0.000 mm3.
- **Collet to holder: 17093 to 17147 mm3**, all seven sizes. This is the free (unclamped) collet cone against the holder at the K d+1 clamp position, which is the 0.5 radial closure drawn as overlap.
  - Production pass: model the collet closed at the start pose, or test the pair as a declared clamp contact.
  - It is not a clash.
- Wingnut to washer: 1.305 mm3, the R2-18b press pads (intended).

### 6.2 Clearances

Probe min_dist, MEASURED. Quinn ids are measured to box distance, a lower bound.

- **Stand area:** holder to receiver 0.22; wingnut to receiver thread 0.35; wingnut to holder 0.5 (`nut.lift_play`); stand to members and wedges 8.0.
- **Load-cell box:** to foot_plate_c 25.0 in plan (27.73 in 3D), to gusset r_c 54.63, to gusset l_c 161.51, to member C 100.0.
- **Base:** gusset c to member C 10.17; gusset to rail_low_c 22.5.
- **W2:** every 8.5 part clears `layout.g_min` 10 except at declared mates.

### 6.3 Mass

Probe, printed density 1250, steel 7850, Al 2700, PTFE 2200. Densities other than printed are ASSUMED.

| Group | Mass (kg) |
|---|---|
| star | 3.167 |
| wedges | 0.639 |
| gussets | 1.059 |
| pad | 0.896 |
| stand | 1.135 |
| holder | 1.660 |
| wingnut | 0.425 |
| washer | 0.005 |
| load-cell box | 0.250 (`loadcell.box_mass`) |
| collets, 7 | 5.155 (0.603 to 0.864 each) |

- All 26 instances: 14.389 kg.
- Installed set with one collet (the heaviest, d 90): 10.099 kg.
- **All of it is fixed mass outside W.** No 8.5 part rides the lift.
- W stays 63.67 kg. W6 cannot run until 8.6.

### 6.4 Design issues

1. **core_axial_n5 fails (SF 1.79) on an ASSUMED core strength.**
   - Option A: Sean supplies the core's compressive strength. It must be at least 11.18 MPa.
   - Option B: `collet.core_seat_width` 3 becomes 5. Capacity 8411.7 N, SF 4.54 at the same 10 MPa. The bore stays open (ledge inner r = d/2 - 4).
   - Pick: B. It is one number in a printed part and does not depend on an unknown.
2. **Pad joint lateral, SF 1.96 (ASSUMED T-nut).** Specify T-nuts with a rated pull-out of at least 2045 N, or close it on the supplier's value.
3. **G11 zero-float stack.** Washer top equals the pocket ceiling. Set a 0.1 to 0.2 pocket depth allowance at production.
4. **STEP export dropped shape locations.** A pure transform of an uncut extrusion (member C) exported at the origin. This was caught when the render showed C on end. Fixed in `step8lib.export_part` (bakes the location) and `star.placed_profile`. The suite would not have seen it, because the probe bbox for C matched its own wrong import. Production keeps the bbox cross-check (built record against the STEP re-import).
5. **Collet slits leave 7 mm ligaments** (top-open slits end at z_S 116.05 on the 109.05 floor top). Check the ligament against the print layer count and the clamp closure at production.
6. **Wedge leg wall 8 against the work order's 5** (Correction 5). Inform Quinn; the envelope is unchanged.
7. **The existing keys re-derived under D5 B** (section 1) are computed in code. Write them to params at production so `holder.length`, `thread.*` and `receiver.*` read the built values.

### 6.5 Quinn-fixed items

No part changes a Quinn-fixed item. All 8.5 parts sit in Quinn's envelopes (W1 and W3 green). The ICD chain re-split of [0] and [1] keeps the 0.953 sum. That re-split is the change the work order assigns to 8.5 (T-004) and sits under N9 (ICD authority, open).

## 7 Gameplan lines to change

1. Steps table, row 8.5 status.

Old:
```
8.5 next
```
New:
```
8.5 exploratory pass built (research/sean/cr_scratch/step8.5_engineer_exploratory.md): 12 parts, 26 instances, 8.5 tests 50/52 (W4 foot_gusset mate column_x waits on 8.6; W9 core_axial_n5 SF 1.79 fails on an ASSUMED core strength, fix: collet.core_seat_width 5 or Sean's core strength >= 11.18 MPa); renders docs/renders/step8.5/ R1 to R5; awaiting Sean's review before the production pass
```
