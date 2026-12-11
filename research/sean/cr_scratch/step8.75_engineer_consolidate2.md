Corrections to the brief

- Instance count is 271, not 265 or 266 (DERIVED: 265 + the 6 carrier shoulder-screw head proxies added for K-10; 96 physical, 76 fixed heads + 96 moving heads = 172 proxies, 3 motor_keepout). Parity test now reads 2546 tests (MEASURED).
- Print hours: 296.9 h, margin 3.1 h, one collet size 242.0 h, holder 17.40, tower 41.7, stand receiver 25.4 (MEASURED, print_list.md and step8_print_time.json agree). The brief's 297.0 / 242.1 are stale.
- T-nuts: 104 = 36 saddle + 42 plywood + 4 stand + 16 bracket + 6 tower skirt (DERIVED). Stand bolts 4 everywhere (DECLARED, DN 63 (v) 4). M6 x 22 qty 40, fender washers 82 (DERIVED).
- R-17: moment 103.05 N m = 100 N x 1030.5 mm (DERIVED); levers 45 and 15 mm; worst bolt 1030.5 N; pull-out 2045 N (ASSUMED); SF 1.984 (DERIVED). Accepted floor 1.88 under DN 63 (w) (DECLARED). The old text (97.8 N m, 1087 N, SF 1.88) is retired.
- Washer/wingnut 1.327 mm3 is below the designed pad overlap: `nut.pad_overlap_min` 2.0 / max 2.45 (designed 2.40) is not reached. The pad is a flat-faced box on a round rim (sagitta 0.145 against the 0.1 interference in the wingnut.json record). No test reads `nut.pad_overlap_*` (MEASURED). Allowed at 1.327 with the cause cited; see Questions.
- The electrics free area on the plywood is far larger than the brief's 215 x 80 (MEASURED, below).
- Process slip: I ran two read-only git commands (`git check-ignore`, `git ls-files`) although the task forbids git. Nothing was changed; disclosed here.
- Not fixed by me: 5 reds in tests/test_params_bom.py (see Full-suite result).

Item, change, evidence

1. Tests and probes
- C-11 park_offset: `tests/test_step8_assembly_fcstd.py` c11() adds `park_offset` for role alternate and cross-checks it against link_placement_start minus source_placement. 4 controls: `test_ctrl_alternate_on_park_row_passes_C11`, `..._bbox_left_at_the_seat_fires_C11`, `..._park_offset_not_the_placement_fires_C11`, `test_ctrl_plain_row_with_a_bbox_shift_still_fires_C11`. Result: assembly_overlap plus assembly_fcstd 1703 passed.
- W9b stand_bolt_tipping: `tests/test_step8_parts.py` recomputes the tipping case from params; SF under 1.88 fires even with the exception present (`test_control_W9b_stand_sf_under_the_accepted_1_88_fires_with_the_exception_present`); record fields fire; outside set is now 8.
- overlap_rules: `head_tower_X_3` -> frame_upper_X placeholder in (43.507 mm3, Quinn's frame_upper is a layout box); `head_stand_4..7` out. New: `head_carrier_X_0` -> carrier_screw_X (Quinn draws the c-column screw head).
- Overlap and sweep probes skip jig_assembly.step in the glob.
- Named pairs, +-0.5 % band (EXPLAINED in `tests/probes/assembly_overlap_rules.py`): collet_100p0/holder 20754.178; liftmotor_a/b/c with motor_keepout_a/b/c 84261.563 each; washer/wingnut 1.327. Citations are in the Allow-list section.
- 265 vs 266: docstring in test_step8_assembly_overlap.py changed; plan rows moved to 271 (the real count after item 2).
2. Carrier head proxies: `build_parts/step8_heads.py` adds `head_carrier_{x}_{j}` (j = -1, +1), ISO 7379 5x20 head (8.0 x 3.5), seated on stabilizer_ring and roller_carrier_x (and carrier_screw_c for the one Quinn draws). K-10 shoulder regex is `^head_(?:nutscrew|carrier)_[abc]_\d+$`, 15 on both sides. Assembly rebuilt: 271 of 271 links.
3. Floating heads (MEASURED): 12 bottom-bracket heads sit 3.0 mm above the face on a 3 mm washer plate (`bottom_bracket.washer_plate` [3,40,40]; BOM has 6 plates, 3 top and 3 bottom); 9 nut-screw heads sit 3.0 mm under the flange underside z_S 1732.39, where Quinn draws nut_a/nut_housing_a 30 tall against `jackscrew.nut_length` 35 (Quinn's envelope, nothing missing). Top-bracket heads 2 and 3 float 3.0 on the same plate (regex widened from [01] to [0-3]). Tower rod nuts 2.0 above the pocket floor, 0.81 from the wall (M8 washer, bought). Result: no BOM row needed, no question for Sean. New test `test_M8b_every_head_seats_or_names_its_gap[grp]` with a known-bad control; a head with kind `open` fails.
4. Release: regenerated on the final state (GEN_OK hands 114.2 h, last hand day 23). K-10, K-18, K-19, O-10, O-29, T-14 and O-08 green. T-14 now lets a negated "no outside machining" through (control: a positive statement and a negation on another line still fire). O-08 tests azimuths 210, 250 and 330 deg and "rest" (controls: one-per-column, wrong azimuths fire); the carrier shoulder row text now says 6 heads counted. O-10 accepts wood screws with counts and the imperative "Screw the ...".
5. Plan: print hours, T-nuts, 271 instances, R-17, Appendix B Q7 key and Pinned rows updated; statuses for G-08, G-33, C-11, C-16, K-18, K-19, T-14, O-08, O-10, O-29, R-17 match the run; `tests/plan_lint.py` rows 154 problems 0. `tests/test_plan_keys.py::block_length` now also reads the generated "3 x 470 mm" cell (the generated row had changed; the old regex wanted "60 x 60 x 470").
6. Electrics board (MEASURED, plywood x +-457.2, y -527.2..387.2, top z 19.05; 15 mm to footprints z 25-245, 10 mm to the plywood edge; ring-group projection r > 262; about 458 mm headroom at the ring group's lowest point at capture end). Three candidates, none chosen [coordinates in x, y mm]:
  - C1: x 226.8..446.8, y -517.2..-187.2 (220 x 330 = 726 cm2; 17 to the load-cell box, 16 west to the frame, 58 north).
  - C2: x 227..447, y -390..-170 (220 x 220 = 484 cm2; 17 to the box, 40 north).
  - C3: x 262.8..446.8, y -517.2..34.8 (184 x 552; gap to box 53, 66 north).
  The release step still says 215 x 80.
7. Probes rerun in order on the final state: fcstd, parts, overlap, sweep (SWEEP_OK 595 pairs), assembly (271 links), assembly_overlap (5 explained pairs, nothing else). The heads JSON was rebuilt once more after the sweep (top-bracket regex), so overlap and sweep were rerun again (final overlap 23:26, sweep 23:49). The print plan did not need a rerun: no printed part changed.
8. Parity test: `CTRL` is now a temp file under TMP (or STEP8_FCSTD_CTRL). Check: results/probes/step8_fcstd_controls.json mtime stayed 22:09 across the 2546-test parity run.

Allow-list entries and their lines

- liftmotor/motor_keepout x3 (84261.563): params `liftmotor.rear_keepout` 95 and W11; motor_keepout.json states `not_a_part`.
- collet_100p0/holder (20754.178): ASSEMBLY.md relation "holder | collet K cone contact"; params `collet.clamped_slit` 0.584 and `collet.c_i`; W12 `holder_contact` datum in step8_parts.json (overlap_mm3 20754.171, depth_max 0.5).
- washer/wingnut (1.327): params `nut.retention`, `nut.pad_count` 3, `nut.pad_arc` 10, `nut.pad_height` 0.8; wingnut.json `pad_interference_r` 0.1.
- head_tower_X_3 -> frame_upper_X (43.507 mm3): Quinn's frame_upper is a layout box.
- head_carrier_X_0 -> carrier_screw_X: Quinn's carrier_screw_c (D8 x 4.5, z_S 977.9 to 982.4) is the head that head_carrier_c_0 models.
- unseated_gap kinds: washer (BOM row exists) and envelope (Quinn's drawn solid); `open` is not accepted.

Full-suite result

Full suite once (pytest tests, 5857 tests collected, 49 min): 118 failed, 5738 passed, 1 skipped.
- Known Step 3 to 7 reds, 78 (plan row F-24), same counts per file: test_assembly 17, test_collet_family 20, test_exports 30, test_step6_parts 4, test_step7_assembly 1, test_step7_fix_controls 2, test_thread_clamp 4. Y-03 (19) is not red in this run.
- Outside the known set, 40:
  - tests/test_topend.py, 35 reds (TE-L1 to L8, TE-K1 to K5, TE-M*, X2 and others). Cause (MEASURED): `results/topend/clash.json` and `release/topend/bom.md` and the rest of the Step 12.6 top-end outputs do not exist in the tree (probe_topend_clash.py and the 12.6.7 release have not been run). Owner: the top-end handover (Quinn 12.6.6 / 12.6.7). Not touched by this task.
  - tests/test_params_bom.py, 5 reds, listed below.

Listed set (10 files, run on the final state): 5 failed, 5191 passed, 1 skipped. The 5 reds are all in tests/test_params_bom.py and none comes from this task's files:
- test_P7_every_assumed_or_declared_listed, test_P7_control_missing_row_fires, test_P7_control_wrong_label_fires, test_P10_height_soft_recorded_reported_untested: "counts line missing or wrong". `report_assumptions.md` line 3 reads the counts of the full params (DECLARED 360, ASSUMED 430, VERIFIED 39, DERIVED 259, total 1106, MEASURED equal to common.status_counts of the full file); the test compares against jig_scope(params), which drops the TE sections. Owner: whoever generates report_assumptions.md (params.yaml and report_assumptions.md were last written 12-10 21:50, before this task's edits).
- test_P7_keys_the_cad_tests_read_exist_or_are_declared_gaps: five keys read by tests/test_step8_parts.py live only in docs/sketches/proposed_params.yaml (the layer), not in params.yaml: `jackscrew.lead`, `jackscrew.mean_diameter`, `jackscrew.thread_half_angle`, `liftload.core_mass_capture`, `jackscrew.count`. They are the capture-lift motor demand inputs. I did not add them to PARAM_GAPS, since that would make the test green by loosening it. Owner: the write-back of the layer into params.yaml.

Questions for Sean

1. Electrics board rectangle: C1, C2 or C3 above, or keep 215 x 80 at x 225..440, y -330..-250.
2. Wing nut pad overlap is 1.327 mm3 against a design of 2.40 (pad is a flat box on a round rim). Accept the printed nut as it is, or ask for a curved pad face?
3. No question needed on the floating heads: all 12 + 9 + 6 are a 3 mm plate, Quinn's drawn envelope or a bought washer.
4. The 5 params_bom reds: who writes `report_assumptions.md` counts and who promotes the 5 layer keys?
