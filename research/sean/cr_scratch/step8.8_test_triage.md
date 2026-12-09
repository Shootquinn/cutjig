# Step 8.8 test triage: 79 red at commit c7ea2d8 (The Software Engineer, 2026-12-09)

Source: `D:/Unleashed Robotics/_scratch/cutjig/open4/m88/full.xml` (junit) and `full_pytest.log`. Nothing in the repo was edited except this file. Experiments ran in a scratch copy, `D:/Unleashed Robotics/_scratch/cutjig/open4/t88/repo` (no git, no C: writes); logs in `.../t88/out/`.

## Corrections to the brief

1. **B is almost empty.** The brief and Loftsman F3 say the Step 7 caches "rebuild". Rebuild test in the copy with current params.yaml: `build_parts/receiver.py` FAILS (IndexError at receiver.py:121, thread tooth intervals not found; MEASURED). The old collet generator builds d100 and d97.0 but `checks_all_pass=False` (C5 "ray across a slit", MEASURED). The old `nut.py` thread build had not finished after 40 min (stopped by PID; no result). Only one test is B (common_guard, section 3).
2. **The 8.x build does have a collar.** It is a ring on the holder (`build_parts/holder.py` `step8_holder`, `collar.od` 152.4 DECLARED-by-params, r 55.0 to 76.2 MEASURED in `holder.step`), not a separate part. It matters: D-1.
3. **"A: EXPECTED-RED already rowed" covers 3 tests, not 8.** Five more are rowed with KEEP or REWRITE dispositions that were never executed (T-032, T-033, T-034, T-037, T-045). I count all 8 as A and mark which.
4. **A class E is needed.** Five tests are none of A to D: the part meets the rule or the requirement is live, but the test pins an L 32 literal, a helper constant, or a measure that no probe ever wrote. Action is REWRITE, not retire. Added as E.
5. **Parametrized nodes share a row** (79 nodes in 35 rows); the node count is in the Test column.
6. **Stale evidence date.** All Step 3 to 7 caches and probe JSONs are dated 2026-11-24 (MEASURED, file mtime); params.yaml 2026-12-09. They predate Step 8 entirely, not only 8.6.1.

Tags: MEASURED (read from a STEP, JSON or run), DERIVED (arithmetic on params or MEASURED values), DECLARED (params or standard), ASSUMED (params ASSUMED value).

## 1 Counts (79 nodes)

| Class | Nodes | Meaning |
|---|---|---|
| A | 8 | already in the change list (3 EXPECTED-RED: T-039, T-047, T-050; 5 open KEEP or REWRITE: T-032, T-033, T-034, T-037, T-045) |
| B | 1 | stale probe output; rerun fixes it (CONFIRMED in the copy) |
| C | 57 | tests a part or pair the 8.x build no longer has; RETIRE |
| D | 8 | real defect in a shipping part: D-1 (1 node), D-2 (7 nodes) |
| E | 5 | requirement live, test pinned to old literal or never had a measure; REWRITE |

By file: test_exports 30 (C 30); test_collet_family 20 (C 10, D 7, E 3); test_assembly 18 (A 5, C 11, D 1, E 1); test_step6_parts 4 (A 1, C 3); test_thread_clamp 4 (C 3, E 1); test_step7_fix_controls 2 (A 1, B 1); test_step7_assembly 1 (A 1).

## 2 D rows first

**D-1 holder collar cannot catch the wingnut (test_A1).** MEASURED in `output/step8/holder.step` and `wingnut.step`: tube r 81.499; collar cylinders r 55.0 and 76.2, z 302.889 to 308.889; wingnut plate hole r 82.499 (z 295.439 to 302.139); plate top 302.139, collar underside 302.889 (gap 0.75 = `nut.lift_play`). The collar is 6.3 mm smaller in radius than the hole, so backing the wingnut off lifts nothing. ASSEMBLY.md (row holder|nut, Release (2)) requires "plate top meets collar underside, collar lifts the holder". The 10 deg cone self-locks (tan 10 deg 0.176 against `friction.mu_k` 0.35 ASSUMED), so unload step U2 in release/assembly_order.md leaves the collet and holder wedged. Cause: the 8.6.1 atomic write grew `nut.plate_hole_dia` 136.08 to 164.9976 and left `collar.od` at 152.4 (Step 7 overlap was 76.2 - 68.04 = 8.16 radial).
Fix: `collar.od` 152.4 to 181.3176 (DERIVED: 164.9976 + 2 x 8.16; collar area on the plate 4,439 mm2 against the old 3,698). `collar.od` is read only by `step8_holder`; the holder has no envelope or clear list in test_step8_parts, so rebuild `holder` (STEP8_PARTS=holder), rerun the probe for holder, W1, W5 and the print plan (holder bbox 173.0 to 181.3, still under 300; the 9.2 mm collar overhang beyond the tube goes into the FIX 6 slicer pass). Then rewrite test_A1 (T-143). Rejected alternatives: shrink the plate hole (the tube r 81.499 passes through it); add a snap ring (a purchase and a new part).

**D-2 collet chamfer and bore lip differ from params (test_C11, 7 nodes).** MEASURED in `output/step8/collet.step` (d90, d100, d105 profiles at a slit-free azimuth): bore wall straight to z 109.4 above the base, then a 45 deg chamfer starting at 109.5: c 2.5 at every size, sharp corner, no lip. Params rule `collet.chamfer_lead_in` gives c 10.50, 10.40, 9.15, 7.90, 6.65, 5.40, 4.15 for d 90 to 105 (DERIVED at L 112) and `collet.bore_lip_radius` 1.0 (ASSUMED) asks for a lip. Cause: `step8_collet` clamps `c = max(0.5, min(c, 2.5))` and builds the profile as a polygon with no arc. The built c 2.5 keeps the chamfer edge 0.5 above the relief-hole top (109.0, DERIVED) and leaves 5.35 mm of top wall at d100 against 1.2 mm at the rule value. Pick: keep c 2.5; Sean rules the lip out (`collet.bore_lip_radius` and the c rule re-worded to the built clamp) because a 1.0 lip on a 0.2 mm layer print adds nothing the 45 deg entry does not give. Rejected alternatives: grow c to the rule (knife-edge top wall) and add the lip arc to the revolve profile. Either way T-149 rewrites C11 to read chamfer c and edge z from the probe. Severity low; no strength rating reads the chamfer.

## 3 Full table (one row per test function)

Failure text is shortened. Evidence tags as above. "Copy" = scratch copy run.

| Test (nodes) | Failure | Class | Evidence | Action |
|---|---|---|---|---|
| test_assembly::A1_holder_nut_contact_area | 3658.1 <= -3140.4 | D-1 | section 2; 3658 is the Step 7 pose area (json 2026-11-24); `collar_plate_area_max()` is negative at current params | fix collar.od; T-143 |
| A1b_fastener_head_clear_radius_and_key_sector | ABSENT head_clear_radius_min | E | `probe_poses.py` never wrote the Step 12 measures (header line 40; grep: no producer for 11 keys); `access.*` ASSUMED, requirement live (hand tools) | T-144 REWRITE onto the head proxies |
| A1e_strap_handle_clears_the_parked_upper_assembly | ABSENT strap_handle_parked_overlap_mm3 | A | T-032 KEEP "measured by the 8.4 suite": never done; no strap in release/bom.md | T-157 |
| A2a_frame_rest_and_cable_solids_clear_the_keepout_cylinder | ABSENT keepout_radius_used | C | rest arm and cable solids are not 8.x parts; measure never written | T-145 RETIRE |
| A2b_stop_gap_above_the_collar_top (7) | ABSENT cutter_gap_to_collar_top | C | cutter not a Sean part; the gap rule `stop.g_stop` is held by test_W1[holder] collar_top_z (test_step8_parts.py line 252) | T-146 RETIRE |
| A2c_stop_and_torque_path_holds_no_printed_member | ABSENT stop_path_forbidden_members | A | T-033 REWRITE open; 8.x stop path has printed foot_saddle (rated SF 2.40, results/step8_ratings.json column_foot) | T-157 |
| A2d_no_cutter_or_lead_in_face_bears_on_the_core_at_the_stop | ABSENT core_cutter_contact_area_mm2 | A | T-034 KEEP open; cutter and core are Quinn-side | T-157 |
| A2e_released_rest_arm_stays_outside_the_swing_radius | ABSENT rest_arm_min_radius | C | rest arm not built in 8.x | T-145 RETIRE |
| A2f_cam_lug_not_below_the_cutter_and_swept_volume_clear | ABSENT cam_lug_minus_cutter_lowest_z | C | cam lug not built in 8.x | T-145 RETIRE |
| A2g_released_arm_clear_of_the_cutter_and_lug_swept_volume | ABSENT rest_arm_swept_overlap_mm3 | C | as A2e | T-145 RETIRE |
| A3b_built_fits_..._column_foot_and_carriage_guide | ABSENT fit_column_foot | A | T-037 REWRITE open; chain held by test_P10 sum and test_R2 to R4 | T-157 |
| P6b_frame_solids_644_by_608 | 308.0 <= 0.05 (644 vs 952) | A | T-039 EXPECTED-RED; stale frame 644 x 608 (json) against `icd.footprint_x` 952 (T-072) | keep; rename or retire per T-039 |
| test_collet_family::C2_volume_whole_part_and_per_cut (7) | volume ratio 0.142 to 0.161 | C | stale json is the L 32 build. Shipping part is `step8_collet`: MEASURED volume / reference (DERIVED, `collet_expected_volume`) = 1.0135, 1.0257, 1.0331, 1.0405, 1.0477, 1.0549, 1.0620 for d90 to d105, so d102.5 and d105 are outside the 0.95 to 1.05 band. The reference is pinned to L 32 (helper constants `COLLET_NOTCH_FLOOR_Z` 29.0, `COLLET_KEY_TIP_R` 70.04, label z 12 to 20, slit bands 7 / 25), and models a foot ring, label and lip that `step8_collet` does not build. Copy: old generator d100 rebuilt at L 112 gives 714,614 mm3 (ratio 1.043) but its own C5 check fails | T-147 RETIRE, NEW reference for `step8_collet` |
| C9a_control_too_few_slits_or_a_small_hole_fires | 0.00436 > 0.01 false | E | part meets C9a: web strain 4 x (pi x 3.5 / 12) / (2 x 105 x 8) = 0.00218 <= 0.01 (DERIVED, built slit 105, relief 8); the control's planted 4 mm hole now reads 0.00436 because `collet.slit_length` grew 25 to 105 | T-150 REWRITE (plant 1.5 mm: 0.0145) |
| C10b_generate_off_grid_collet_from_the_usage_doc (2: 097p0, 093p7) | volume ratio 0.157, 0.158 | C | stale json. 8.x generator builds both sizes: `CJ_D=97.0,93.7 STEP8_PARTS=collet step8_build.py` gave 2 valid instances, STEP8_BUILD_OK 5.6 s (Copy, MEASURED). `docs/collet_generator_usage.md` still describes the old generator | T-147 RETIRE; usage doc to the Systems Engineer |
| C2_control_reference_term_includes_chamfer_ledge_key_notches | key term -267 > 50 false | E | `COLLET_KEY_TIP_R` 70.04 below `r_fo` 81.45 (register radius grew 67.29 to 81.7488); helper pinned to L 32 | T-150 REWRITE |
| C_rule_arithmetic_chamfer_notch_colour_label_clamped_width_caddy | 10.403 == 10.05 | E | literal table (c 10.05 at d92.5, caddy 139.98) is the L 32 geometry; rule at L 112 gives 10.403 and caddy 168.8976 (DERIVED) | T-150 REWRITE (after D-2 ruling) |
| C11_chamfer_and_bore_lip_follow_the_rule (7) | c 10.5 ok, edge_z 21.5 vs 101.5; others c off by 0.35 | D-2 | stale json fails; the shipping part also fails the rule: section 2. Copy: old generator d100 rebuilt gives c 6.6528 and lip 1.0, test passes there | D-2 ruling; T-149 |
| C13_caddy_socket_clearance_record | 139.98 vs 168.8976 | C | caddy not in release/bom.md. Copy: rebuilt d100 record has socket_d 168.8976 but margin -72.0 (socket depth 40, collet height 112), so the test would still fail | T-148 RETIRE |
| test_exports::E1_step_export (13) | MISSING output/step/<name>.step | C | `output/step` and `output/stl` never existed in this checkout (red at Quinn's 12.4 close, 30 nodes; step8.3_engineer_list.md). Parts named: receiver, holder, nut, washer, footring, 7 collets, assembly. Shipping exports are `output/step8/*.step`, held by test_W0 (valid, one solid) | T-151 RETIRE |
| E2_stl_export (12) | MISSING output/stl/<name>.stl | C | as E1; release/print_list.md slices from STEP; no STL step in 8.x | T-151 RETIRE |
| T1d_export_chirality_stl_and_step (2: nut, receiver) | MISSING nut.stl | C | nut and receiver replaced by wingnut (helical thread built) and stand_receiver (major cylinder only, helix at the production pass); no 8.x chirality test | T-152 RETIRE + NEW |
| B1_rebuild_twice_gives_equal_volumes | MISSING rebuild_record.json | C | Step 4 rebuild record of the old parts; 8.x equivalent is the 8.8 "rerun with hash comparison" | T-153 RETIRE |
| X1_independent_remeasure_agrees_with_the_build_side | MISSING independent/x1_remeasure.py | C | Step 10 deliverable, never written, no `independent/` directory | T-153 RETIRE (8.75 plan decides) |
| X1_negative_controls_fire | MISSING independent/x1_remeasure.py | C | as above | T-153 RETIRE |
| test_step6_parts::NT4_NT5_glyph_sense_span_and_faces | tighten span 9.04 > 7.4 | C | Step 6 nut retired; wingnut has no glyphs (nut.py docstring: "at the production pass"). `nut.arrow_length` is 7.4 (T-073) but `nut.glyph_length` is 10.0, so the old nut would fail even rebuilt (DERIVED) | T-154 RETIRE |
| NT4_NT5_result_json_glyph_record_matches_probe | 9.038 <= 7.45 false | C | as above | T-154 RETIRE |
| control_nt4_nt5_fire_on_a_nut_with_the_glyph_window_filled | zero control reads 2 errors | C | as above | T-154 RETIRE |
| ST1_stop_pad_face_height_owner_and_no_nut_volume | ABSENT stop pad face at stop.height_z | A | T-045 REWRITE open; stop.FCStd pad top z 184.84 (MEASURED json) against `stop.height_z` 322.84; 8.x pad is `descent_pad` (P87 tests) | T-157 |
| test_step7_assembly::G1_..[frame_footprint_y] | 608.0 eq 704.0 | A | T-047 EXPECTED-RED | keep |
| test_step7_fix_controls::P6b_frame_footprint_x_passes_good_and_fires_on_bad | 644.0 vs 952.0 | A | T-050 EXPECTED-RED | keep |
| common_guard_shifted_partner_reads_its_known_overlap... | json older than probe_common_guard.py | B | mtime 2026-11-24 19:47:28.222 against 19:47:28.322 (0.1 s, checkout order); content passes (boxes 600.0, tubes 18849.56). CONFIRMED: probe rerun in the copy (0.1 s), test passes | T-142: rerun probe, commit json |
| test_thread_clamp::T2_thread_dimensions_against_the_step3_chain | 149.58 vs 178.497 | C | thread.json built from the Step 3 receiver (2 x crest_r 149.58, MEASURED). Not B: `receiver.py` does not rebuild (correction 1). 8.x thread: wingnut helix at crest/root from params, stand_receiver major cylinder | T-155 RETIRE + NEW |
| T2_T3_control_thresholds_fire | 28.917 <= 0.05 false | C | same json | T-155 RETIRE |
| T9_probe_is_self_consistent | short_register 1.826 vs 1.762 | C | tilt.json (Step 3 receiver, holder, nut); instrument self-check on retired parts; register bore now r 81.7488, depth 128 | T-155 RETIRE; NEW only if Sean keeps the register tilt rule |
| T7_holding_torque_prediction_record_with_labelled_inputs | ABSENT common.holding_torque | E | absent since B4 (green_at_8 never built); `loads.torque_design` 10 N m DECLARED is live; 8.x answer exists: results/step8_ratings.json `_cases_8_5.collet_length.torque_10Nm` (key force and key SF) | T-156 REWRITE |

## 4 Proposed change-list rows (section 5 columns)

| # | File | Function | Disposition | Names | Criterion or reason | Replacement | Hold |
|---|---|---|---|---|---|---|---|
| T-142 | `results/probes/common_guard.json` | common_guard test | KEEP | tests/probes/probe_common_guard.py | B: json 0.1 s older than its input in the checkout; rerun the probe (0.1 s), commit the json | | |
| T-143 | `tests/test_assembly.py` | `test_A1_holder_nut_contact_area_at_R_is_within_the_geometric_maximum`, `collar_plate_area_max` | REWRITE | collar.od, nut.plate_hole_dia, nut.lift_play | read the 8.x pair: probe datums collar radius and plate hole radius; collar r - hole r >= 8.0; plate top to collar underside = lift_play; red until D-1 | NEW datums on holder and wingnut in probe_step8_parts.py | D-1 fix |
| T-144 | `tests/test_assembly.py` | `test_A1b_fastener_head_clear_radius_and_key_sector` | REWRITE | access.head_clear_radius, access.key_sector_deg, access.key_arm_length | measure on fastener_heads proxies in step8_parts.json (distance to non-seat parts >= clear radius less head radius) | test_M8 neighbours | Sean: `access.*` ASSUMED, confirm the requirement |
| T-145 | `tests/test_assembly.py` | `test_A2a`, `test_A2e`, `test_A2f`, `test_A2g` | RETIRE | keepout_radius_used, rest_arm_*, cam_lug_* | rest arm, cam lug, cable solids not built in 8.x; the Step 12 measures were never written | none (Quinn's solids_<pose>.json) | |
| T-146 | `tests/test_assembly.py` | `test_A2b_stop_gap_above_the_collar_top` (7) | RETIRE | stop.g_stop | cutter is not a Sean part | `test_W1_placement_against_layout[holder]` collar_top_z <= stop.height_z - g_stop + D | |
| T-147 | `tests/test_collet_family.py` | `test_C2_volume_whole_part_and_per_cut` (7), `test_C10b_generate_off_grid_collet_from_the_usage_doc` (2) | RETIRE + NEW | collet.length, collet.cone_length, collet.slit_*, step8_family | reference volume of `step8_collet` from params (cone profile, ledge, chamfer, key, slits, reliefs, notches) within 0.5 percent; off-grid 97.0 and 93.7 built through CJ_D | new test on step8_parts.json collet_<tag>; usage doc rewritten for `step8_family` | |
| T-148 | `tests/test_collet_family.py` | `test_C13_caddy_socket_clearance_record` | RETIRE | caddy.* | caddy not in release/bom.md; socket depth 40 < collet height 112 | none | |
| T-149 | `tests/test_collet_family.py` | `test_C11_chamfer_and_bore_lip_follow_the_rule` (7) | REWRITE | collet.chamfer_*, collet.bore_lip_radius | read chamfer c and edge z from the collet datums; assert the ruling of D-2 (c 2.5, edge 0.5 above the relief-hole top, lip absent or 1.0) | probe datums | D-2 ruling |
| T-150 | `tests/test_collet_family.py`, `tests/cad_helpers.py` | `test_C9a_control_...`, `test_C2_control_...`, `test_C_rule_arithmetic_...`, `COLLET_*` constants | REWRITE | collet.slit_length, receiver.register_bore_radius | planted hole 1.5 mm; key tip and notch floor derived from params (h - 3); rule table from `collet_dims` at current params; caddy literal dropped | | after T-147, T-149 |
| T-151 | `tests/test_exports.py` | `test_E1_step_export` (13), `test_E2_stl_export` (12) | RETIRE | output/step, output/stl | never produced here; parts retired or replaced | `test_W0`, `test_W5` on output/step8 | |
| T-152 | `tests/test_exports.py` | `test_T1d_export_chirality_stl_and_step` (2) | RETIRE + NEW | thread.pitch, common.HAND | no chirality test on the 8.x wingnut helix | NEW ridge-phase test on `output/step8/wingnut.step` (right hand) | |
| T-153 | `tests/test_exports.py` | `test_B1_rebuild_twice_gives_equal_volumes`, `test_X1_independent_remeasure_agrees_with_the_build_side`, `test_X1_negative_controls_fire` | RETIRE | rebuild_record.json, independent/x1_remeasure.py | Step 4 and Step 10 artifacts never produced | 8.8 rerun with hash comparison; independent re-measure left to the 8.75 plan | |
| T-154 | `tests/test_step6_parts.py` | `test_NT4_NT5_glyph_sense_span_and_faces`, `test_NT4_NT5_result_json_glyph_record_matches_probe`, `test_control_nt4_nt5_fire_on_a_nut_with_the_glyph_window_filled` | RETIRE | nut.arrow_length, nut.glyph_length | Step 6 nut replaced by wingnut, glyphs deferred | none | production pass: `nut.glyph_length` 10.0 exceeds `nut.arrow_length` 7.4; reconcile before glyphs are drawn |
| T-155 | `tests/test_thread_clamp.py` | `test_T2_thread_dimensions_against_the_step3_chain`, `test_T2_T3_control_thresholds_fire`, `test_T9_probe_is_self_consistent` | RETIRE + NEW | thread.major, thread.pitch, chain.h | Step 3 receiver and nut retired; `receiver.py` does not rebuild | NEW thread dims on wingnut STEP (pitch, flank, crest, root from params) | T9: Sean keeps or drops the register tilt rule |
| T-156 | `tests/test_thread_clamp.py` | `test_T7_holding_torque_prediction_record_with_labelled_inputs` | REWRITE | loads.torque_design, MU_GRIP | read `_cases_8_5.collet_length.torque_10Nm` from results/step8_ratings.json and assert labelled inputs | step8_ratings.py | |
| T-157 | `tests/test_assembly.py`, `tests/test_step6_parts.py` | `test_A1e`, `test_A2c`, `test_A2d`, `test_A3b_..._column_foot_and_carriage_guide`, `test_ST1_stop_pad_face_height_owner_and_no_nut_volume` | RETIRE | rows T-032, T-033, T-034, T-037, T-045 | the KEEP and REWRITE dispositions were not carried out and the measures do not exist; no strap in the bom, cutter and core are Quinn-side | A2c and A3b to `test_W9` (column_foot, descent_pad_post_arm, descent_cleat_joint), `test_R2` to `test_R4`, `test_P10_coaxiality_chain_sums_inside_budget`; ST1 to `test_P87_1` to `test_P87_4` | Sean on T-032 (keep the strap?) |

## 5 What was run

- Scratch copy of the repo minus docs and research (robocopy, then the three files the old builders read). Old collet generator d100.0 and d97.0 (204.6 s); `STEP8_PARTS=collet CJ_D=97.0,93.7` (5.6 s); old receiver, holder (volume 1,618,841, built) and nut (stopped); `probe_common_guard.py`; pytest `-k "common_guard"` (passed), `-k "C11 and 100p0"` (passed) in the copy.
- STEP measurements: `.../t88/meas_collet.py` (profiles at azimuth 0, 7 collets), `meas_hw2.py` (coaxial cylinders and z-planes of holder, wingnut, washer); outputs `out/meas_collet.json`, `out/meas_hw2.json`.
- Process IDs stopped (all mine): 4052, 15220, 16844, 13760 (probe_collet on the rebuilt sizes, unfinished; C2 on the rebuilt d100 was not run).

## Gameplan lines to change

1. Detail 8.8 (research/sean/gameplan.md, "### Detail 8.8. Close"):

Old:
```
The Manager reruns every 8.x check (step8 suite, release_check.py, ratings) and full pytest from the D: venv; Quinn's EXPECTED-RED rows (T-057, T-058, T-061 to T-064) stay rowed until Quinn's session lands B8-1 and B8-2. Accumulator entries, push, gate to Sean.
```
New:
```
The Manager reruns every 8.x check (step8 suite, release_check.py, ratings) and full pytest from the D: venv; Quinn's EXPECTED-RED rows (T-057, T-058, T-061 to T-064) stay rowed until Quinn's session lands B8-1 and B8-2. Full pytest at c7ea2d8 is 79 red, all in the Step 3 to 7 suites, triaged in research/sean/cr_scratch/step8.8_test_triage.md (A 8, B 1, C 57, D 8, E 5). D-1 (holder collar cannot catch the wingnut) is fixed and D-2 (collet chamfer and lip) is ruled before the gate; rows T-142 to T-157 are carried out in the 8.75 test plan. Accumulator entries, push, gate to Sean.
```
