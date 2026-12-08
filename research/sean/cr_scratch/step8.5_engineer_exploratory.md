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

Superseded by section 9. The Old text first written here ("8.5 next") does not match the gameplan row; section 9 quotes line 181 as it stands.

## 8 Production pass (LLM-PLM 7.6 Pass 2, 2026-12-07)

Inputs: the Designer exploratory gate (research/sean/cr_scratch/step8.5_designer_exploratory_gate.md, FIX 3 items) and the orchestrator's rulings 1 to 7.

### 8.0 Corrections to the brief

1. **One more existing test is red from ruling 1.** Changing `collet.core_seat_width` from 3 to 5 trips `test_P14_key_present[collet.core_seat_width]` (tests/test_params_bom.py line 596, which pins 3 ASSUMED). Ruling 6 authorizes only the ICD re-pin and the register rows, so I did not edit this pin. **Orchestrator action:** a one-line re-pin from 3 to 5. Basis: Designer gate 3(a) and ruling 1.
2. **The pad joint has no vendor figure.** No pull-out rating exists for the PZRT 3030 roll-in M6 T-nut (part 3030S-GB6170-86) on the listing or the web (8.4).
3. **The gate's room estimates differ from the solid.** The gate gave driver room by plan estimate; the solid gives different values (8.3).
   - Acute s 30, far wall the other leg: 30 tan 60 - 8 - 8 = 35.96 (DERIVED). The gate's s√3 - 24 subtracts a third 8. That already meets the 31 needed.
   - Moved to 35 per ruling 4: 44.62 (MEASURED on the build geometry, base_print.py ROOM_LOG). Pitch 50 is kept by moving s 80 to 85.

### 8.1 Changes made

| # | Item | Change | Files |
|---|---|---|---|
| 1 | FIX 1 / ruling 1 | `collet.core_seat_width` 3 to 5 (ASSUMED, source cites gate 3(a)). `receiver.floor_hole_dia` source rewritten: ledge ID 82.0 at d 90, 1.0 radial. 7 collets rebuilt | params.yaml; output/step8/collet.step |
| 2 | FIX 2 / ruling 2 | NEW `loadcell.cable_entry` [1, 20.5, "+x wall (x 210), centred y -285, z_S 44"] ASSUMED: count 3 leads + 1 supply, pending Sean; M20 size DECLARED (EN 60423). Hole d 20.5 in the solid at (208.75, -285.0, 44.05), axis +x (MEASURED, probe). W4 entry and NEW_KEYS entry added to the suite | params.yaml; build_parts/stand.py; tests/test_step8_parts.py |
| 3 | FIX 3 / ruling 3 | R1, R2 and R3 fixed; R4 shows the gland; new R6 (8.7) | build_parts/step8_render.py |
| 4 | ruling 4 | 8 mm leg walls kept. Driver-room rule on the solid; acute holes at s 35 / 85 (was 30 / 80, pitch 50 kept); assembly order (8.3) | build_parts/base_print.py; build_parts/step8_ratings.py |
| 5 | ruling 5 | Pad T-nut: no figure found. `TNUT_PULL` set to None; the case is marked OPEN | build_parts/step8_ratings.py |
| 6 | ruling 6 | ICD re-pin and register rows (8.6) | tests/test_params_bom.py; report_assumptions.md; step83_change_list.md T-066, T-067 |
| 7 | ruling 7 | Collet / holder declared contact: W12 per collet plus a control (8.5) | tests/test_step8_parts.py; tests/probes/probe_step8_parts.py |
| 8 | production quality | Chamfers, washers, fits, torque (8.2) | build_parts/receiver.py; base_print.py |

**Test edits to tests/test_step8_parts.py** (pre-edit copy in scratch, e85/test_step8_parts_before_prod.py). None of these relaxes an existing criterion.
- New W4 hole spec on `loadcell_box` (cable entry).
- `"loadcell.cable_entry": "8.5"` added to NEW_KEYS.
- New `test_W12_collet_holder_overlap_is_a_bounded_clamp_contact` (7 ids) and `test_control_collet_contact_bounds_good_passes_planted_bad_fires`.
- `holder_contact` added to DATUMS.

### 8.2 Production detail per part

**Access side and mating side.** Every 8.5 bolt has its head on the access side:
- M6 ISO 4762 8.8 through 6.6 clearance (ISO 273 medium, DECLARED) into bought PZRT roll-in M6 T-nuts (`hardware.tnut_sku`, DECLARED) in the member slots.
- M8 through-bolts in the gussets: 8.5 holes, spacer sleeves `base.foot_gusset_sleeve`, nuts under the foot plate.
- Load-cell box: 4.5 holes with wood screws into 3.0 pilots match-drilled in the plywood (Design Note 55 (10)).
- No 8.5 part needs a tapped or insert hole in a printed body. The mating thread is always a bought nut or T-nut.

**Fits and tolerances.**

| Interface | Nominal | Fit / tolerance | Status |
|---|---|---|---|
| Holder in the stand register bore | radial 0.25 (`register.g_reg`) | clearance; holder key 11.56 in a 12.0 slot, 0.22 per side; MEASURED gap 0.220 | DECLARED / MEASURED |
| Collet torque key in the stand slot | 8.0 in 8.4 | clearance 0.2 per side | DERIVED |
| Wingnut on the stand thread | radial 0.35 (`fit.c_r`) | MEASURED 0.35; thread drawn as its major and minor cylinders (helical form held: 8.8 item 1) | ASSUMED |
| Washer in the nut pocket (G11) | gap 0.000 at nominal (MEASURED) | pocket depth `nut.washer_pocket_depth` 0.8 +0.20 / +0.10 at print (washer 1.3 cut PTFE, -0.05 / -0.15). The stack never binds | ASSUMED (drawing tolerance; `nut.washer_pocket_depth` key unchanged) |
| Press pads on the washer (R2-18b) | 1.305 mm3 overlap (MEASURED) | class P; PTFE creep allowance held to Sean's PTFE grade (8.8 item 3) | ASSUMED |
| M6 clearance holes, printed | 6.6 | +0.2 / 0 as printed, drilled 6.6 if undersize | DECLARED (ISO 273) |
| Pad and stand to the drill axis | chain [0] 0.27 | dialled at assembly, then clamped | ASSUMED |
| Gland hole | 20.5 | +0.3 / 0 | DECLARED size |

**Stand flange bolting.**
- M6 x 25 ISO 4762 8.8 on an ISO 7093-1 large washer (OD 18, 1.6) per head.
- The washer edge sits at r 29.15 + 9.00 = 38.15, inside the 80 floor hole (r 40.0) and the cavity (r 44). Adjacent bolts at 30 x pitch clear each other's washers.
- Head top z_S 102.65 sits under the cavity roof at 103.05: gap 0.40 (DERIVED).
- Torque 1.5 N m (ASSUMED, K 0.2). This gives 1250 N per bolt (DERIVED). Bearing on the printed flange is 5.68 MPa on 220.2 mm2, against `printed.yield_z` 20: SF 3.5, kept low for creep. The flange load runs along printer Z, so yield_z governs.
- **Rejected alternative:** an ISO 7089 washer (OD 12) at 2 N m bears 21.1 MPa on 78.9 mm2, over `yield_z`.
- Pad holding force by friction: 4 x 1250 x 0.2 = 1000 N lateral (mu 0.2 ASSUMED).

**Chamfers.**
- stand_receiver: 0.5 x 45 on the bed-face outer edge (first-layer flare); 1.0 on the plinth top edge.
- Node wedges: 0.5 x 45 on the bed-face outer edges (printed side face down, `base.node_bracket_print_orientation`).
- Existing chamfers stay: register lead-in `receiver.register_chamfer`, thread lead-in `thread.lead_in_length`, collet bore entry chamfer.

### 8.3 Node wedges: driver room per hole (MEASURED on the build geometry)

| Wedge | Hole s from the corner | Far wall | Room (mm) | Treatment |
|---|---|---|---|---|
| acute | 35 (was 30) | other leg (blocked by its member) | 44.62 | head and 5 mm L-key in the void (needs >= 31) |
| acute | 85 (was 80) | hypotenuse | 12.98 | D11 counterbore from the outside of the hypotenuse |
| obtuse | 30 | hypotenuse | 27.41 | D11 counterbore from outside |
| obtuse | 80 | hypotenuse | -1.45 (no void) | D11 counterbore from outside |

- The rule is in base_print.py: room >= `KEY_ROOM` 31 (head 6 + L-key short arm 25, ASSUMED ISO 2936 class); else counterbore from outside where the far wall is the hypotenuse; else the build raises an error.
- The table is the same for both slot rows and both legs, and is recorded in parts_cache/step8/node_wedge_*.json `driver_room`.
- W4 pitch 50 holds and W4 / W1 / W3 stay green.
- node_wedge_n5 with the new hole group: J 9943 mm2, capacity 4782.1 N, **SF 2.58** (was 2.52).

**Assembly order (base and stand).**
1. Star on blocks, upside down or with the bottom open. Roll the PZRT T-nuts into the C, A and B side slots and fit the four wedges.
2. Drive the acute-wedge in-void bolts (s 35):
   - lower row (z_S 36.05) through the open wedge bottom, **before the plywood goes on**;
   - upper row (z_S 66.05) through the open top.
   - No in-void head lies under the pad footprint (x ±60, y ±60): the s 35 holes sit at (-34.0, 86.96) and (-58.31, 72.93) for wedge a, mirrored for b (MEASURED, part record). So the pad order puts no limit on them. Any bolt whose head would sit under the pad footprint is driven before the pad goes on; in this build there are none.
3. The counterbored holes (acute s 85, obtuse s 30 / 80) are driven from outside the hypotenuse at any stage.
4. Plywood match-drilled through the assembled base (Design Note 55 (10)) and fitted.
5. Pad on C, stand on the pad: 4 x M6 x 22 (fix pass, section 10.1) with ISO 7093-1 washers through the floor hole (R1), dialled to the drill axis (chain [0] 0.27), 1.5 N m.
6. Collet, holder, washer, wingnut.
7. Load-cell box: screw the box down to the plywood (4 wood screws from inside) **before fitting the M20 gland**. The x 200 floor screws sit under the gland lock nut (screw heads to z_S 25.5, lock nut z_S 30.2 to 57.9), so the nut blocks the driver once the gland is in (render fix, section 12).

### 8.4 Pad T-nut pull-out (ruling 5)

- Sources searched 2026-12-07:
  - the PZRT listing (desertcart mirror: https://www.desertcart.sn/products/77886299). It gives the part number 3030S-GB6170-86, carbon steel, nickel-plated, for the 8 mm slot, and no load rating.
  - web search on "PZRT 3030 roll-in spring M6 T nut pull-out" and on the part number. The results are 80/20 pages (e.g. https://8020.net/13092.html family; https://8020.net/40-3914.html) and RS PRO M6 T-nuts (https://uk.rs-online.com/web/p/connecting-components/1809116). None is the PZRT part, and none gives a PZRT figure.
- **No figure found. Status OPEN:** "pull test or vendor figure, needs >= 2045 N" (DERIVED: 2.0 x 1022.5 N worst-bolt tension under the 100 N lateral case). Recorded in results/step8_ratings.json `_cases_8_5.pad_joint_lateral.status`. No value is assumed.
- The 1.5 N m stand clamp torque (8.2) is not the pull-out case.
- For Sean: one pull test of a PZRT nut in a 30-6060 offcut with an M6, recorded MEASURED, closes R2-13's remaining item.

### 8.5 Collet / holder declared clamp contact (ruling 7)

The probe measures datum `holder_contact` per collet (MEASURED). W12 holds each collet to three bounds from params (`collet_contact_bounds`):

| Bound | Limit | Measured, all 7 collets |
|---|---|---|
| Overlap z inside the cone band | z_S 109.05 to 205.05 | z_S 118.14 to 205.05 |
| Max radial depth | at most the K d+1 closure 0.50 + 0.05 = 0.55 | 0.500 |
| Holder bottom above the floor | > 0 | 9.089 |

- Overlap volume: 17093 to 17147 mm3.
- The control test plants three bad records (overlap below the band, depth 0.9, gap 0) plus an absent datum; each one fires.
- No blanket exemption: any overlap outside these bounds fails W12.

### 8.6 Ratings (results/step8_ratings.json; N5 1852.90 N, sf_min 2.0)

| Rating | Capacity (N) | SF | Status |
|---|---|---|---|
| stand_path_n5 | 7000.7 | 3.78 | pass; governed by collet ledge shear (seat height 2.5, unchanged) |
| node_wedge_n5 | 4782.1 | 2.58 | pass (hole group with acute s 35 / 85) |
| core_axial_n5 | 8411.7 | **4.54** | pass (was 1.79). Bearing annulus 841.2 mm2, land 3.25 on the governing core d 88.5 in the d 90 collet. 2.20 MPa at N5. **SF 2 holds for any core compressive strength >= 4.41 MPa.** The core strength stays off file; the 10 MPa in the capacity figure is a working value |
| pad_joint_lateral (case) | needs >= 2045 | n/a | **OPEN** (8.4) |

Collet length cases, G11, G12 and N6 are unchanged (sections 3.1 to 3.4).

### 8.7 Renders (docs/renders/step8.5/, re-rendered)

- **R1:** stand flange bolting.
  - Tool path drawn to the rim at z_S 261.55, annotated "5 mm hex driver (bit on an extension), reach >= 165 below the rim". The head top at z_S 102.65 is 158.9 below the rim (DERIVED).
  - M6 x 25 8.8 on an ISO 7093-1 washer, 1.5 N m.
  - Plinth layers labelled with z: flange 6, bolt cavity 8, upper floor 6 with D80 hole.
  - Title and callouts unclipped.
- **R2:** callouts corrected to "wingnut drives the holder down through the washer and the holder flange" and "the holder cone closes it". Holder bottom 9.09 above the floor is labelled.
- **R3:** text inside the frame; ledge now 2.5 x 5.0. A second panel shows the outer face unrolled over 0 to 120 deg: slits, D8 relief holes, a rim notch, and the slit-end lines z_S 116.05 / 198.05 with the 3.0 ligament below each hole.
- **R4:** box plan cut at the gland height z_S 44.05; M20 gland and both gussets c labelled. The section at y -285 cuts the gland hole.
- **R5:** wedges with the s 35 / 85 acute holes and the D11 counterbores in the plan section.
- **R6 (new):** stand plan section at z_S 99.05 (bolt cavity). Shows the four drain pockets, the 4 bolt heads on D18 washers, and the floor hole outline (gate 4.1 item 5).

### 8.8 Held for Sean or 8.6

1. **Helical stand thread.** The thread is still modelled as its major and minor cylinders. The fit is stated as `fit.c_r` 0.35 radial (MEASURED). Helical modelling and the print test of the thread pair stay with the production print trial.
2. **Re-derived existing keys under D5 B** (section 1 table) are not written to their keys. They feed the Step 7 builds and tests (holder.length, thread.*, receiver.*). Writing them is a Step 7 record change outside this pass. Proposed for the 8.6 combined cross-review.
3. **Press-pad interference against PTFE creep** (R2-18b): needs Sean's PTFE grade.
4. **Lamp body depth** inside the 45 internal box height: needs the lamp part number (M-6).
5. **foot_gusset W4:** waits on the 8.6 column holes.
6. **Cable count for the gland:** 3 + 1 ASSUMED, pending Sean.

### 8.9 Suite runs

pytest is `"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" -m pytest -p no:cacheprovider`. Logs are in `_scratch/cutjig/open4/e85/`.

- **tests/test_step8_parts.py:**
  - 179 collected, 79 passed, 100 failed (MEASURED).
  - **8.5: 59 / 60.** The 52 exploratory ids plus W4 loadcell_box-1 plus W12 x 7. Only red: `test_W4_hole_callouts[foot_gusset-0]` (mate column_x, 8.6).
  - New control passes. All 17 controls, W7 and Z pass.
  - Against the exploratory run: newly green `W9[core_axial_n5]`, `W4[loadcell_box-1]`, W12 x 7 and the control; nothing newly red.
  - **8.6 count unchanged:** the same failing set, plus W6 / W8 / W10 / W11, which wait on 8.6.
- **Collect:** 842 ids. Against the 833 before 8.5: 0 removed, 9 added (W12 x 7, W4 loadcell_box-1, the W12 control). The 663 existing ids are unchanged.
- **Ruling 6 tests, red then green:**
  - Red before the edits: `test_P10_icd_frozen_keys_exist_with_source_and_status`, `test_P7_every_assumed_or_declared_listed`, `test_P7_control_missing_row_fires`, `test_P7_control_wrong_label_fires`, `test_P10_height_soft_recorded_reported_untested`, all 5 failed (log e85/redfirst_prod.txt).
  - Green after the re-pin and the register regeneration (`bom_tools.gen_assumptions_md`, only report_assumptions.md written; 23 rows added; counts DECLARED 97, ASSUMED 323, VERIFIED 38, DERIVED 180, total 638): all 5 passed (e85/green_prod.txt).
- **Existing suites on what changed** (test_params_bom, test_step7_fix_controls, test_assembly): 24 failed, 349 passed (977.5 s).
  - Against the pre-8.5 baseline (24 failures): newly green `test_P5_frame_profile_bbox_and_length`; newly red `test_P14_key_present[collet.core_seat_width]` (8.0 item 1, awaiting the re-pin authorization).
  - All other existing failures are the same pre-existing set (before_fail_existing.txt).

## 9 Gameplan lines to change

1. Steps table, row 8.5, status cell (line 181).

Old:
```
| 8.4 suite green; section renders | Not started |
```
New:
```
| 8.4 suite green; section renders | Production pass built (research/sean/cr_scratch/step8.5_engineer_exploratory.md section 8): 8.5 tests 59/60 (foot_gusset W4 waits on the 8.6 column); ratings stand 3.78, wedges 2.58, core axial 4.54 (holds SF 2 down to 4.41 MPa core strength); pad T-nut pull-out OPEN (pull test or vendor figure, needs >= 2045 N); renders R1 to R6 in docs/renders/step8.5/; awaiting the Designer production gate and Sean's M2 |
```

## 10 Fix pass (Designer production gate FIX, four items, 2026-12-07)

### 10.1 Item 1, bolt lengths: lengths set; the engagement rule fails at both lengths (ruling needed)

New params keys, ASSUMED, each with its source:
- `stand.bolt_length` 22: M6 x 22 ISO 4762 8.8 for the 4 stand flange bolts.
- `base.node_wedge_bolt_length` 16: M6 x 16 ISO 4762 8.8 in all 32 wedge holes.

The R1 callout reads M6 x 22.

Engagement check. The T-nut thread runs from 2.2575 to 8.2575 below the slot face, using the `tnut.body` proxy height 6.0 (ASSUMED) seated under the 2.2575 neck. The slot floor is 9.165 below the face.

| Joint | Tip below the C / A face | Engaged thread | Full nut | Clearance to slot floor | Strip capacity, pi x 6 x L_e x 0.6 x 240 |
|---|---|---|---|---|---|
| stand, M6 x 22 (washer 1.6 + flange 6 + pad 8) | 6.40 | 4.14 | 6.0 (short 1.86) | 2.77 | 11.2 kN against the 1250 N clamp |
| wedge, M6 x 16 (leg wall 8) | 8.00 | 5.74 | 6.0 (short 0.26) | 1.17 | 15.6 kN against the worst bolt of node_wedge_n5 |

- Full engagement without bottoming needs the tip between 8.26 and 9.17 below the face. That window is 0.91 wide, which is less than the length tolerance of a standard bolt, so no standard length meets both conditions on the proxy nut.
- Both joints carry their loads by a wide strength margin.
- The ruling's rule (engagement at least the nut thickness) is not met at x 22 or at x 16. **For the coordinator to rule:** accept the strength basis, or take the PZRT nut's real thread length (the 6.0 is a proxy) from the pull test already OPEN in 8.4.

### 10.2 Item 2, helical threads: closed

- Both threads are cut with the Step 7 generator `cadlib.thread_ridge_stud`, with no new generator. The stand gets an external groove from z_run to rim + P. The wingnut gets an internal stud, phased so z_lo = z_run + P/2 (mod P).
- `fit.c_r` stays 0.35. The wingnut bore becomes `nut_r_crest` = r_min + c_r (new step8lib derived keys `nut_r_crest` and `rim_z`).
- Rebuilt to output/step8 and re-probed (PROBE_OK, 26 instances). Both solids valid.
- Wingnut to stand_receiver minimum distance 0.1061 at every pose, with no overlap. Crest-to-root radial 0.35.
- G11 washer `nut_seat_gap` 0.0. G12 holder `receiver_gap` 0.22. W12 7 / 7 green.
- Stand-path rating unchanged at 7000.7 N, SF 3.78. The thread sits above the N5 path (pad, flange bolts, flange).

### 10.3 Item 3, load-cell box: closed

- `loadcell.box` [80, 50, 40], following the proposed layer's index order (length, height, depth): 80 x 40 in plan, 50 tall.
- `loadcell.box_xy` [130, 210, -300, -260]. The back edge stays at y -300.
- Both keys are written into params.yaml as ASSUMED. They previously came from the proposed layer.
- The `cable_entry` place text now reads y -280.

| Item | Value |
|---|---|
| Inner depth for the M20 gland lock nut (about 27.7 across corners) | 35.0 (was 25.0) |
| Gland centre | x 210 wall, y -280, z_S 44.05; lock nut z_S 30.2 to 57.9 |
| Lamp hole | box centre (170, -280), D16 |
| Screw holes | x 140 / 200, y -292.5 / -267.5. Heads (about 4 high) reach z_S 25.5, under the lock nut bottom at 30.2 |
| Clearance to foot_plate_c | 27.73 in 3D (25.0 in plan, x 130 against 105) |
| Clearance to foot_gusset_r_c | 54.63, unchanged |

- W1, W2, W3 and both W4 ids for loadcell_box are green.
- `loadcell_box` is a Sean placeholder in Quinn's layout (s3d_report.py SEAN_PLACE). No Quinn-fixed item is touched.
- s1_mass_report.py and checks_s2.py S2-10 also read these keys, with the same index use. Not run here.

### 10.4 Item 4, records and labels: closed

base_print.py:
- The far-wall length along the ray is now thickness / sin θ, where θ is the angle between the ray and the far edge.
- Rooms (DERIVED; each record carries `room_status` DERIVED and the hole `xy`):

| Wedge | Hole s from the corner | Room (mm) | Was |
|---|---|---|---|
| acute | 35 | 36.62 | 44.62 |
| acute | 85 | 7.98 | 12.98 |
| obtuse | 30 | 26.64 | 27.41 |
| obtuse | 80 | -2.23 | -1.45 |

- Every hole keeps its treatment: acute s 35 is in the void (36.62 >= 31); the rest take a D11 counterbore through the hypotenuse.
- Section 8.3 is superseded by these values.

R1:
- The cavity-roof gap callout is removed.
- New callout: "heads and washers inside r 29.15 + 9.00 = 38.15, under the open D80 floor hole (r 40.0); tip 6.40 below the C top face".
- The bolt is drawn at the param length.

R5:
- The plan marks every hole at the upper slot line: green circle for a head in the void, red square for a D11 counterbore through the hypotenuse, each with leg, s and room.
- The title names M6 x 16.

R4:
- The gland arrow now points at the box centre y.

### 10.5 Ratings and suites

- **Ratings:** unchanged (stand_path 7000.7 / 3.78, node_wedge 4782.1 / 2.58, core_axial 8411.7 / 4.54). Pad T-nut pull-out is still OPEN (needs at least 2045 N).
- **Renders:** re-rendered R1 to R6 (RENDER_OK). Content changed in R1, R4 and R5.
- **Register:** report_assumptions.md regenerated by `bom_tools.gen_assumptions_md`. Counts: DECLARED 97, ASSUMED 327, VERIFIED 38, DERIVED 180, total 642 (4 rows added).
- **tests/test_step8_parts.py:**
  - 179 collected, 79 passed, 100 failed.
  - The failing set is identical to the production pass.
  - **8.5: 59 / 60.** The only red is `W4[foot_gusset-0]`, which waits on the 8.6 column.
- **Collect:** 842 ids, identical to the production pass. Against the 833 before 8.5: 0 removed, 9 added.
- **Existing suites** (test_params_bom, test_step7_fix_controls, test_assembly): 23 failed, 350 passed.
  - P14 is green after the T-068 re-pin. P5 is still newly green.
  - Nothing is newly red against the pre-8.5 baseline.
- Logs are in `_scratch/cutjig/open4/e85/`: s8_fix.txt, existing_fix.txt, probe_fix.log, render_fix.log.

## 11 Gameplan lines to change (supersedes section 9)

1. Steps table, row 8.5, status cell (line 181).

Old:
```
| 8.4 suite green; section renders | Not started |
```
New:
```
| 8.4 suite green; section renders | Production and fix passes built (research/sean/cr_scratch/step8.5_engineer_exploratory.md sections 8, 10): 8.5 tests 59/60 (foot_gusset W4 waits on the 8.6 column); helical stand and wingnut threads; load-cell box 80 x 40 x 50; ratings stand 3.78, wedges 2.58, core axial 4.54; open: bolt thread engagement at M6 x 22 / x 16 (4.14 / 5.74 against the 6.0 proxy nut) and pad T-nut pull-out (needs >= 2045 N); renders R1 to R6 in docs/renders/step8.5/; awaiting the Designer re-gate and Sean's M2 |
```

## 12 Render fix (Designer re-check, Orchestrator ruling, final loop)

The threaded stand_receiver dropped out of R1 and R2. No geometry changed in this fix.

**Cause.**
- `Shape.slice` returned open wires on the stand's helical thread faces, and the face build raised "Wire is not closed".
- The old `section()` caught that exception and fell back to plotting the open wires as lines, which drew nothing visible.
- The run still printed RENDER_OK (e85/render_fix.log).

**Fix, build_parts/step8_render.py `section()`.**
- The cut is now `Shape.section` with a plane face sized to the part, and the edges are sorted into wires with `Part.sortEdges`.
- On the threaded stand this gives 3 closed wires at the R1 plane. The threaded solid is sectioned as built, so no thread-free proxy is used.
- Any failure raises a RuntimeError naming the part and the view. That covers a section error, an empty section, an open wire, and a face build with no faces. A global `VIEW` is set at the head of each view R1 to R6.
- The line-plot fallback is removed.
- A failed run prints RENDER_FAIL and exits with code 1. RENDER_OK prints only after all six views render.
- The first strict run caught one more defect: the washer was empty in R2 because the plane face was too small to reach z_S 278. The plane now spans the part diagonal plus the distance from the view origin.

**Re-render.** R1 to R6, RENDER_OK, exit 0, with no "Wire is not closed" in e85/render_fix2.log.
- **R1:** the threaded stand is drawn. The bolt heads and washers sit in the bolt cavity, and the dashed driver lines run up through the open D80 floor hole to the rim at z_S 261.55.
- **R2:** stand, collet, holder, washer and wingnut are drawn, with the stand and wingnut threads meshed. The holder key sits in the stand key slot at 37 deg; the stand wall is thinner on that side.

**Assembly order.** Section 8.3:
- Step 5 now reads M6 x 22.
- New step 7: screw the load-cell box down before fitting the M20 gland. The x 200 floor screws sit under the gland lock nut (screw heads to z_S 25.5, nut z_S 30.2 to 57.9).
