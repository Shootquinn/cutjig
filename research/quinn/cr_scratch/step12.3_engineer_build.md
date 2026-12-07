## Corrections to the brief

1. **Option B moves the stroke keys.** The ruling's capture_end tip z_A 359.84 assumes the run-7 datum. With the stack down 12 (option B), the tip is z_A 347.84 (z_S 407.84). `stop.height_z` = `upper.park_z` - `guide.stroke` = 947.84 - 600 = 347.84. `stop.height_range` becomes [347.84, 478.00], `stop.start_z` [822.84, 953.00], and `upper.travel_max` stays 475. Against run 7 (DERIVED): capture_end tip +175.00 relative to the base stack and +163.00 absolute z_S (407.84 against run 7's 244.84; the stack dropped 12); every other pose -12.00 z_S. The stroke is 600.00 and the capture length is 475.00 (MEASURED, rebuilt solids).
2. **b = 630.7, not a free pick from 600 to 630.** The lower block stays at the R1 600 position, which keeps the 615.6 rail limit. The second block sits on top of it, end to end, so b = 600 + 61.4 / 2 = 630.7 (DERIVED). The blocks clear the lift carriage by 35.2 (DERIVED; R1 single block: 96.6).
3. **The node blocks are not in the test's DELETE set.** They are deleted through three geometry-free design rows. Each has no z_rule and carries a `deleted` reason (role `other`). T3D-1 needs a non-empty not_modelled reason, and it has one. They are also listed under `## Deleted (Design Notes 26)` in not_modelled.md.
4. **Option B leaves `receiver_spigot` empty.** Its S4 z_rule is 0 to `base.plate_thickness`, which is zero thickness when the plate is 0. A design row puts it at z_A -12 to 0, inside the `receiver_seat` hole.
5. **The R1 overlay carried design literals in its exprs.** These were the post length 550 and the ear 15 / 50 / 189. They are now keys (`stab_bracket.*`, `guide.stab_post_length`, `guide.stab_top_length`), and `guide.stab_section_inertia` is an expression. The design rows carry no number that duplicates a params key; the R1 rows used 30.7 and 25.
6. **Option B touches more keys than the Systems Engineer's key list.** The extra keys are `jackscrew.anchor_z` with its three derived bearing and guide heights, `jackscrew.thread_start_z`, seven `loadcell.*_z`, `upper.park_z`, `stop.collar_top_z` / `_min`, `collet.core_stop_z` and `tray.z_*_jig`. None of these has a `base.`, `icd.`, `jig.` or `frame_upper.` prefix, so T12.3-1 needs no effects-table row for them. Every changed key with one of those prefixes already has its `key:` row. `frame_upper.member_length` and `stockmap.column_length` evaluate unchanged: 1923.5 and 1965.4 (DERIVED).
7. **I wrote the acceptance line in `step12.3_hanger_design.md`, as the ruling directs.** I also replaced the `## Frame-path stiffness (R1)` rows with the two-block values. The line attributes acceptance to the human's 2026-12-06 ruling, and that ruling made acceptance conditional on both paths reaching >= 0.143. Both do at nominal. The orchestrator confirms the wording.
8. **6b resume brief: the old run_all.sh did pass the report exit code.** `python ... >> log 2>&1; echo "... exit $?"` logs python's code; a KeyError gives exit 1 in a detached copy of that script (MEASURED). The "report exit 0" in the 03:28 log is consistent with the script file being edited while bash was reading it. The stage() rewrite counts failures and exits nonzero either way.

## Run

Background run: PID 1507269 (Git Bash, `research/quinn/cr_scratch/step12.3_build/run_all.sh`), launched 2026-12-06 02:56:07. Log: `research/quinn/cr_scratch/step12.3_build/run_all.log`; per-build logs `research/quinn/sketch3d/out/build.log` and `out/fc_stage.log`. Expected finish was about 03:04. Actual: `RUN_ALL COMPLETE` at 03:00:23. Main build `SKETCH3D BUILD COMPLETE (164.3s)`. Five controls exit 0. out/solids_*.json and out/controls/*/ mtimes are 02:58 to 03:00 (MEASURED).

Smoke test before launch: capture_end only, stages solids and clash, 46.7 s. 191 solids, 0 build errors, 67 finding rows. That is run 7's 69 less the two base_plate pairs. T3D-3 at capture_end: 0 failures (MEASURED).

## Two-block stiffness (gate item 3)

| Path | k (N/um) | Band | Worst pose | Drift at 100 N (um) | Requirement | Tag |
|---|---|---|---|---|---|---|
| stabilizer-to-frame | 0.1520 | 0.085 to 0.223 | top_stop | 658 (450 to 1177) | 0.143 | DERIVED |
| ring-to-frame | 0.3686 | 0.289 to 0.376 | top_stop | 271 (266 to 346) | 0.143 | DERIVED |

Both paths pass at nominal, so the build ran in full. The stabilizer path has 6.3 % margin, and its low band (0.085) fails. Per bracket (N/mm, DERIVED):

| Term | Value | Share of compliance |
|---|---|---|
| Pitch, two blocks: (2 k_theta + k_radial p^2 / 2) / b^2 | 1350.0 | 10.5 % |
| Joints, post-top and top-plate (2) | 377.1 | 37.6 % |
| Post bending, L 580.7 | 638.8 | 22.2 % |
| Top member bending | 979.7 | 14.5 % |
| Plate on block (one block credited) | 1030.7 | 13.7 % |

The bracket total is 141.6 (71.0 to 253.9). The R1 single block gave 98.6. The frame-equivalent stiffness at the stabilizer is 534.9, against R1's 558.9, because the block pair sits 30.7 higher. The overlay expressions recompute the FE values within 0.03 %. The cheapest raise if the low band matters is the joints: 37.6 % of the bracket compliance sits in two bolted SHS joints at ASSUMED 3e8 N mm/rad. A gusseted or longer bolt pattern there is the first lever (not done). Source: `step12.3_build/make_layer.py`, `make_layer.json`, `make_layer.log` (last line `SENTINEL make_layer.py done`).

Acceptance line written (under `## Requirement and acceptance`):
`ACCEPTED (human, 2026-12-06): ring-to-frame 0.3686 N/um, stabilizer-to-frame 0.1520 N/um, drift 658 um at the roller plane; requirement 0.143 N/um (...)`

## What was built

| Item | Result | Tag |
|---|---|---|
| Overlay `research/quinn/sketch3d/proposed_overlay_12.3.yaml` | 81 leaves, all changed against params + proposed. Every expr re-evaluates (T12.3-3 green). There are no stale downstream keys. `stabilizer.stiffness_min` 0.143. `hanger.residual_stiffness_min` NO ROLE. | MEASURED (suite) |
| Design `research/quinn/sketch3d/design_12.3.yaml` | 32 rows: 3 rails (850), 3 two-block stab_carriage, 12 bracket (plate, top, post, ear), 6 descent re-ties (Sean-owned), 3 links (M8 at r 150, 90 / 210 / 330), 3 node-block deletions, receiver_seat, receiver_spigot. receiver_seat: option B, seat_id `receiver_seat`. | DECLARED |
| receiver_seat | 6061 plate between the base-frame supports, x ±82, y ±110, z_A -12 to 0, with a D160.4 hole. receiver_shoulder / receiver_seat C ok at every pose. | MEASURED |
| Deleted | base_plate, gear_guard_1 to _3 (Design Notes 26), six hanger struts (R1), node_block_30 / 150 / 270. No solids. Rows sit under `## Deleted (Design Notes 26)` in not_modelled.md. | MEASURED |
| Ids, solids | 237 unique ids (218 + 19 new), 62 not modelled, 191 solids at load (run 7: 185) | MEASURED |
| Heights | Tie underside 2035.40 z_S, frame top 2085.40 z_S. Rail z_S 1045.04 to 1895.04. Stabilizer carriage bottom at capture_end 1065.64. Spare below 15.6. Geometric stroke limit 615.6 (descent_arm_*). | MEASURED / DERIVED |
| Hung mass | Brackets 15.42 kg, six stabilizer blocks 1.20, links 0.74 (L5 form). Stabilizer hung 20.12 kg, 65.8 N per rod (stabilizer.mass 3.501: node blocks 0.57 and cheeks 0.30 out; revised at 6b, was 20.69 kg / 67.7 N). Ninth HGH15CA block to buy. | DERIVED |

Code changes: `s3d_plan.py` covers DELETE, the overlay layer (`params13`), the design merge (`apply_design`, superseded rows, design-governed pairs in `views`), design revision labels, deleted-row reasons, and the manifest `overlay_12_3` / `design_12_3` entries. `build_sketch3d.py` writes the manifest fields. `s3d_report.py` writes the Owner on every finding note, the `## Changes from run 7` table, the Deleted section, `placeholders.md`, and the 12.3 inputs in the manifest table. `s3d_render.py` adds a design-row colour, the frame-top slot line and the close-up view. `s3d_fc.py` is unchanged.

## Clash results

| Item | Value | Tag |
|---|---|---|
| Findings (distinct) | geometry 6 (G1 to G6, as run 7); build_artefact 61 (run 7: 63, the two base_plate pairs gone) | MEASURED |
| Changes from run 7 | 199 removed, 0 changed, 71 added. Every row has a Note with an Owner. | MEASURED |
| New findings from 12.3 parts | 0 | MEASURED |
| rail_* / ring G 10 at 6.18 | Run-7 B60 to B62, unchanged. Stand-in: the ring is a depth-only cylinder. | MEASURED |

Least clearances of the new and changed parts, over all five poses (MEASURED; g_min 10 unless stated):

| Part | Least | To | Pose | Class |
|---|---|---|---|---|
| descent_arm_* | 10.00 | rail_* (designed gap) | load, top_stop | F |
| stab_ear_* / link_* | 11.00 | each other | top_stop | G 10 ok |
| descent_stop_post_* | 12.77 | stab_ear_* | load | F |
| stab_plate_* | 13.00 | rail_* | load | G 10 ok |
| stab_post_* | 14.04 | descent_arm_* | capture_end | G 10 ok |
| stab_carriage_* | 4.30 | frame_upper_* (block over the face, as carriage_*) | all | G 4.3 ok |
| receiver_seat | 0.20 | receiver_spigot, receiver (hole) | all | G 0.1 ok |

## Renders

`research/quinn/sketch3d/`: iso_load, iso_start, iso_capture_end, iso_park, iso_top_stop, section_screw_c, closeup_stab_bracket_a_load (.png). Mesh-to-solid bbox difference is at most 0.100 (MEASURED). Meshes are in `research/quinn/cr_scratch/step12.3_build/mesh/`. In the close-up, the stab_carriage_a label sits behind the stab_plate_a label; the Designer gate judges legibility.

## Suite

`python -m pytest research/quinn/sketch3d/test_sketch3d.py`: **48 passed in 5.23 s** (MEASURED).

Ten controls fire:
- Five build controls: keys_read, drop_row, shift_band, move_part, push_c. All five were rebuilt on the new baseline.
- Five in-test controls: restore_base_plate, restore_gear_guard, overlay_stale, drop_placeholder, carriage_off_rail.

No test defects found. The test file is unedited.

## Problems

1. The stabilizer-to-frame low band (0.085) is below 0.143. Nominal passes by 6.3 %. The joint stiffness is ASSUMED, and it carries 37.6 % of the compliance.
2. The receiver_seat member form (plate on two angles in the support slots) is my pick under option B. The angles are not modelled (placeholders.md). Sean draws the seat.
3. Ring-to-frame (0.3686) is set by the frame (94 %). It passes 0.143 but sits below the retired 0.300 split.
4. The descent rows, rail cut and stabilizer-ring holes are changed in the 12.3 design layer only. Sean owns them (placeholders.md).

## Files

- `research/quinn/sketch3d/`: proposed_overlay_12.3.yaml, design_12.3.yaml, s3d_plan.py, build_sketch3d.py, s3d_report.py, s3d_render.py, clash_report.md, not_modelled.md, placeholders.md, the PNGs, out/ (rebuilt), out_run7/ (run-7 copy plus clash_report_run7.md and not_modelled_run7.md)
- `research/quinn/cr_scratch/step12.3_hanger_design.md`: stiffness table, two-block note, acceptance line
- `research/quinn/cr_scratch/step12.3_build/`: make_layer.py / .json / .log, probe_drop.py, keyscan.py, run_all.sh / .log, mesh/

## Revision pass (6b)

Run: `step12.3_build/run_all.sh`, launched 2026-12-06 03:24:36 (PID 1516499). Main build exit 0 at 03:27:08; five controls exit 0; renders exit 0; RUN_ALL COMPLETE 03:28:47 (MEASURED, run_all.log section `==== sub-step 6b ====`). `s3d_report.py` crashed at 03:28:37: KeyError `receiver_seat_angle_px` (ENV had no rows for the F3 envelopes). The log line read "report exit 0". Resumed after the reboot at 15:54; no build input (design_12.3.yaml, proposed_overlay_12.3.yaml, s3d_plan.py, s3d_fc.py, make_layer.py; latest 03:20:47) changed after the 03:24 launch, so out/ and mesh/ stand. Resume: `run_all.sh report_render` at 15:57, report exit 0, render exit 0, `RUN_ALL COMPLETE FAIL=0` (MEASURED, section `==== sub-step 6b resume ====`).

### Cross-review edits applied

| Item | Edit | Where | Tag |
|---|---|---|---|
| L5 | Rod top end M8 tapped blind into the ring underside (helical-coil insert), lock nut under the ring, nothing above the ring top; spherical washer pair, nut and jam nut under the stabilizer only | overlay `link.form` and link source; design_12.3.yaml link_90 / _210 / _330 `shape` (3 rows); placeholders.md `ring` row | DECLARED |
| L7 | Ear root M6 pattern inside r 104 to 160; corner (s 90, t 40) trimmed to r >= 100; 529 mm2 overhang | placeholders.md `stab_ear_*` row | DECLARED |
| L8 | Blades in t-z planes, free along s; blade height not in the ear z_rule (post 580.7 assumes zero) | placeholders.md `stab_ear_*` row | DECLARED |
| L9 | L40 x 40 x 4 cleats on the +-s post faces, none on the inboard t 125 face (10.04 to descent_arm) | placeholders.md `stab_post_*` row | DERIVED (10.04) |
| L10 | Arm text 955.04 to 975.04 z_A (3 rows; 0 rows left with 965.64 to 985.64); hanger_design sections 2 and 3 each open with a "Superseded by sub-step 4 (L10)" line | design_12.3.yaml; step12.3_hanger_design.md lines 40, 58 | MEASURED (grep) |
| T1 | gear_guard row moved under `## Not drawn (hazards)` | placeholders.md, s3d_report.py NOT_DRAWN | DECLARED |
| T1, T4 | Test-plan controls (node-block deletion, carriage N volume) | Amendment R2, commit 3fea0dc | DECLARED |
| T2 | `stabilizer.mass` 3.501 (4.371 - 0.57 - 0.30); hung 20.12 kg, 65.8 N per rod | overlay; this file `## What was built` hung-mass row | DERIVED |
| T5 | Rod face text "rod nut under the stabilizer" / "rod at the ring underside (tapped, L5)" (3 rows; 0 old-text rows left); ring link holes on placeholders.md `ring` row | design_12.3.yaml; placeholders.md | MEASURED (grep) |
| T6 | Nesting tag skips 12.3 design outers (`STANDIN_EXEMPT_REVISION`); ROW_OMITS applies only inside the pocket zone (r 100 to `stabilizer.pocket_r_out`, within `pocket_half_width` of a roller angle) | s3d_plan.py lines 50 to 58; s3d_fc.py tag function | DECLARED |
| T7 | receiver_spigot keys: receiver_seat.thickness, receiver_seat.spigot_hole_dia | design_12.3.yaml receiver_spigot row | MEASURED (grep) |
| T8 | SHS 50 x 50 x 3 drawn full-fill; cleats and M6 sets not drawn | placeholders.md `stab_post_*` row | DECLARED |

### Visual gate F1 to F8

| Item | Change | Where | Tag |
|---|---|---|---|
| F1 | 12.3 rows split into three colour keys: rails (fixed, teal, alpha 1.0), fixed design rows (purple, 0.7), moving design rows (magenta, 0.4); three legend rows | s3d_render.py `COL`, `ALPHA`, `LEGEND`, `key()` | DECLARED |
| F2 | Markers with r < 250 and z_S < 400 take leaders to a stacked column at (-380, -460, 260 + 120 k), labels boxed; G1, G3 to G6 now clear the seat footprint | s3d_render.py `iso()` | DECLARED |
| F3 | Two seat angles 30 x 30 x 3 built as ASSUMED envelopes receiver_seat_angle_px / _nx (x +-52 to +-82, z_S 18 to 48), red in iso; dashed outline and callout in the x = 0 section (behind the cut); ENV rows and placeholders rows | s3d_plan.py `seat_angles()`; overlay `receiver_seat.angle_leg` / `angle_thickness`; s3d_render.py `section_panel()`; s3d_report.py ENV, PLACE | MEASURED (bbox, solids_load.json) |
| F4 | stab_carriage_a drawn as two outlined blocks split at guide.carriage_length; post at alpha 0.3 with rail_a visible through it; labels in a side column with leaders | s3d_render.py `closeup()` | DECLARED |
| F5 | L40 cleats (foot L and joint strap) and two 0.5 x 20 flexure blades drawn red as ASSUMED envelopes in the close-up only, labelled; link_210 in its legend colour, no facet lines | s3d_render.py `envelopes()`, `closeup()` | DECLARED |
| F6 | New PNG `closeup_stab_bracket_a_tz.png`: column-a t-z elevation at load and capture_end, clash-table distances per pair at the closest-point midpoint. Resume fixes: legend moved off the title, distance table moved below the axes, part labels through `place_labels`, marker labels stacked | s3d_render.py `elevation()` | DECLARED |
| F7 | Second section plane s = frame_upper.radius (274) at theta 270 through rail_c and bracket c, at load and capture_end; 52 receiver_seat labelled; labels on the largest cut piece with greedy non-overlap placement (47/1, 34/6, 9/58 apart). Resume fix: seat-angle callout moved inside the panel (it ran off the bottom edge into the next panel) | s3d_plan.py `SECTION_PLANES`; s3d_fc.py section export; s3d_render.py `place_labels()`, `section()` | DECLARED |
| F8 | Corrections item 1: +175.00 relative to the base stack, +163.00 absolute z_S (407.84 against 244.84) | this file, Corrections 1 | DERIVED |

Elevation distances (MEASURED, clash_*.json): rail_a / stab_plate_a 13.00 (G, g_min 10), roller_carrier_a / stab_ear_a 12.00 (G 10), link_210 / stab_ear_a 11.00 (G 10), descent_stop_post / stab_ear_a 12.77 at load, descent_arm / stab_post_a 14.04 at capture_end (G 10), descent_arm / rail_a 10.00 at capture_end (F).

### Report

`s3d_report.py`: ENV rows for receiver_seat_angle_px / _nx (keys receiver_seat.angle_leg, angle_thickness, size_y, thickness, frame.support_x, profile.width). `ENV_OWNED` keeps the "other developer" owner on iris_envelope and spider_joint_envelope only; seat-angle pairs read "Owner: Quinn (12.3 design; ASSUMED seat-angle envelope)". clash_report.md, not_modelled.md, placeholders.md (25 rows) regenerated 15:54 and 15:57, exit 0. Geometry findings G1 to G6 unchanged; counts build_artefact 38 C / 10 G / 13 F, geometry 5 C / 1 G (MEASURED).

Seat angles (MEASURED, clash_load.json, all poses): base_frame, receiver_seat, receiver and receiver_spigot each touch both angles, F, d 0.00, V 0.0, verdict ok. The horizontal leg (x 52 to 82, z_S 45 to 48) runs under the D160.4 hole (r 80.2) for |y| < 61.1, so the spigot bottom face (z_S 48, r 80) bears on it for |y| < 60.8 (DERIVED, sqrt(80^2 - 52^2)). Owner: Quinn (12.3 design); see Problems below.

### run_all.sh

Each stage runs through `stage()`, which logs the python exit code captured straight after the call and counts failures; the last line is `RUN_ALL COMPLETE FAIL=<n>` and the script exits 1 when n > 0. Mode `report_render` skips the builds. Negative control: a stage raising KeyError logged "report exit 1", `RUN_ALL COMPLETE FAIL=1`, script exit 1 (MEASURED, scratch copy). The 03:28 "report exit 0" after a traceback is not reproduced by the old script in isolation (python exit 1 reaches `$?`); bash reads the script while it runs, and the file was edited during the 03:24 run. Header now says not to edit it during a run.

### L5 end-stack clearance (nut_clear.py)

`step12.3_build/nut_clear.py` under freecadcmd against out/jig3d_<pose>.FCStd. Envelopes (ASSUMED, catalogue class): top lock nut cylinder r 7.5 x 8 under the ring underside; bottom stack (DIN 6319 pair D17, nut, jam nut, 2 pitches) r 8.5 x 21.5 under the stabilizer underside (stabilizer thickness from the built solid, 20.0). Touched faces (ring / stabilizer_ring) and the link itself excluded. Least distance to any other solid (MEASURED, nut_clear.json / .log, sentinel `SENTINEL nut_clear.py done`):

| Stack | load | start | capture_end | park | top_stop | Nearest |
|---|---|---|---|---|---|---|
| top lock nut, link_90 / _210 / _330 | 24.442 | 24.442 | 24.442 | 24.442 | 24.442 | pinion_c / _a / _b |
| bottom stack, link_210 / _330 | 21.030 | 21.030 | 21.030 | 21.030 | 21.030 | stab_ear_a / stab_ear_c |
| bottom stack, link_90 | 52.600 | 52.600 | 52.600 | 52.600 | 52.600 | drill_head |

No overlap at any pose; every value > g_min 10. freecadcmd exits 0 on a script exception; the script writes `SENTINEL nut_clear.py FAIL` with the traceback in that case.

### Suite

- `research/quinn/sketch3d/test_sketch3d.py`: 52 passed (MEASURED).
- Full pytest (`python -m pytest -q`, repo root): 670 passed, 54 failed in 415 s (MEASURED). 50 are the known Step 7 MISSING/ABSENT set (tests/test_assembly.py 19, tests/test_exports.py 31); test_P10_working_stroke_per_core_class and test_common_guard_shifted_partner are known. Three more: test_T7_holding_torque_prediction_record (ABSENT FEATURE common.holding_torque, Step 7 class), test_P22_live_files_have_no_banned_language and test_P22_control_planted_iso_string_fires (56 hits of LANG_BANNED in docs/sketches/, mostly "finger" in "fingerprint"; files last changed in 7cc1821, 2026-12-05). None of the 54 reads a file changed in 6b.

### Problems

1. Seat-angle horizontal legs sit under the spigot hole edge (above). Contact is face-to-face at d 0.00 with no volume, so the build passes it. It needs a ruling on whether the spigot bottom may bear on the angles, or whether the leg moves outboard (horizontal leg on the support side of the vertical leg). Owner: Quinn (12.3 design). This is not a clash; nothing below the seat needs the hole.
2. `freecadcmd <script>` exits 0 when the script raises. The build reads `fc_stage_done.json` and is not affected; ad-hoc freecadcmd scripts need their own sentinel.

## Visual gate r2 fixes

Source: step12.3_visual_gate_r2.md (PASS WITH FIXES), X1 to X4. No rebuild; `run_all.sh report_render` at 17:44, `RUN_ALL COMPLETE FAIL=0`. DOCX rebuilt and rendered to PDF with LibreOffice: 19 pages. Suite: 52 pass.

| Fix | What changed | Where | Tag |
|---|---|---|---|
| X1 | Figures 1 and 2 split to one iso per row at full width (Figures 1a, 1b, 2a to 2c). Figure 5 split: 5a x = 0 pair (section_screw_c_x0.png), 5b s = 274 pair (section_screw_c_s_c.png), each with a DOCX key table (Tables 5a, 5b) from out/section_keys.json; numbers as section_screw_c.png (asserted). Type sizes raised for print scale in the isos (legend 11, G labels 12, legends moved below the model), close-up (labels 12, figure 11 x 14, legend below), elevation (labels 10, figure 10 x 13) and section pairs (labels 10). Elevation distance list moved out of the image to out/tz_distances.json and DOCX Table 4. Key and distance tables held on one page (keepNext rows). section_screw_c_crop.png no longer used. | s3d_render.py `section_pair`, `iso`, `closeup`, `elevation`; make_docx.js `KeyTable`, `T(..., keep)` | MEASURED (values unchanged) |
| X2 | Plan view of the receiver seat, plan_receiver_seat.png, DOCX Figure 6 in Section 4. Dimensions from a new freecadcmd probe, s3d_seat_plan.py, reading out/jig3d_load.FCStd (opened, not saved) to out/seat_plan.json: seat hole 72-gon inradius 80.2 (D160.4), circumradius 80.28; spigot bottom r 80.0 at z_S 48; horizontal leg x 52 to 82, z_S 45 to 48; vertical leg x 79 to 82 (z_S 18 to 48); spigot-bottom / leg overlap |y| < 60.79, 2363.23 mm2 per angle (hatched); leg under the hole |y| < 61.13. Checks: mesh-vs-solids 0.020, seat_plan.json-vs-solids_load.json 0.000. New run_all.sh stage `seat_plan` (JSON presence is the check, problem 2 above). | s3d_seat_plan.py; s3d_render.py `seat_plan`; run_all.sh; make_docx.js Section 4 | MEASURED (angles ASSUMED envelopes) |
| X3 | Close-up: flexure blades gold (#f2c200), cleats and straps red, both in the legend. Low anchors spread (cleat on the +s post face, ear arm low on the -s side, descent_stop_post up its shaft); label slots ordered by a crossing count, 2 crossings in screen order, 0 after. Ring and stabilizer-ring facet lines off. Long labels shortened. | s3d_render.py `closeup`, `untangle`, `BLADE_COL` | DECLARED |
| X4 | Elevation: pair (11) descent_arm / rail_a box offset down-left over frame_upper_a, clear of the stab_plate_a and descent_stop_post labels. | s3d_render.py `elevation` | DECLARED |

Also: x = 0 panels carry the screw c axis label low on its line (clear of labels 27, 26) and the receiver-seat-angle callout right-aligned inside the panel.

Not done: the elevation load panel still has the (6) leader crossing the end of the descent_stop_post label; the iso screw c label sits next to the G2 box at load, start, park and top_stop (both legible).
