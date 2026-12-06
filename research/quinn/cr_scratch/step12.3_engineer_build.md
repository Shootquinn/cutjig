## Corrections to the brief

1. **Option B moves the stroke keys.** The ruling's capture_end tip z_A 359.84 assumes the run-7 datum. With the stack down 12 (option B), the tip is z_A 347.84 (z_S 407.84). `stop.height_z` = `upper.park_z` - `guide.stroke` = 947.84 - 600 = 347.84. `stop.height_range` becomes [347.84, 478.00], `stop.start_z` [822.84, 953.00], and `upper.travel_max` stays 475. Against run 7 (DERIVED): capture_end +175.00 and every other pose -12.00 in z_S. The stroke is 600.00 and the capture length is 475.00 (MEASURED, rebuilt solids).
2. **b = 630.7, not a free pick from 600 to 630.** The lower block stays at the R1 600 position, which keeps the 615.6 rail limit. The second block sits on top of it, end to end, so b = 600 + 61.4 / 2 = 630.7 (DERIVED). The blocks clear the lift carriage by 35.2 (DERIVED; R1 single block: 96.6).
3. **The node blocks are not in the test's DELETE set.** They are deleted through three geometry-free design rows. Each has no z_rule and carries a `deleted` reason (role `other`). T3D-1 needs a non-empty not_modelled reason, and it has one. They are also listed under `## Deleted (Design Notes 26)` in not_modelled.md.
4. **Option B leaves `receiver_spigot` empty.** Its S4 z_rule is 0 to `base.plate_thickness`, which is zero thickness when the plate is 0. A design row puts it at z_A -12 to 0, inside the `receiver_seat` hole.
5. **The R1 overlay carried design literals in its exprs.** These were the post length 550 and the ear 15 / 50 / 189. They are now keys (`stab_bracket.*`, `guide.stab_post_length`, `guide.stab_top_length`), and `guide.stab_section_inertia` is an expression. The design rows carry no number that duplicates a params key; the R1 rows used 30.7 and 25.
6. **Option B touches more keys than the Systems Engineer's key list.** The extra keys are `jackscrew.anchor_z` with its three derived bearing and guide heights, `jackscrew.thread_start_z`, seven `loadcell.*_z`, `upper.park_z`, `stop.collar_top_z` / `_min`, `collet.core_stop_z` and `tray.z_*_jig`. None of these has a `base.`, `icd.`, `jig.` or `frame_upper.` prefix, so T12.3-1 needs no effects-table row for them. Every changed key with one of those prefixes already has its `key:` row. `frame_upper.member_length` and `stockmap.column_length` evaluate unchanged: 1923.5 and 1965.4 (DERIVED).
7. **I wrote the acceptance line in `step12.3_hanger_design.md`, as the ruling directs.** I also replaced the `## Frame-path stiffness (R1)` rows with the two-block values. The line attributes acceptance to the human's 2026-12-06 ruling, and that ruling made acceptance conditional on both paths reaching >= 0.143. Both do at nominal. The orchestrator confirms the wording.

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
| Hung mass | Brackets 15.42 kg, six stabilizer blocks 1.20, links 0.76. Stabilizer hung 20.69 kg, 67.7 N per rod. Ninth HGH15CA block to buy. | DERIVED |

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
