SOURCE GATE FAILED (21 defects)

## Corrections to the brief

- The brief says 35 defects. The first-pass file header says 32; the JSON holds 35 non-VERIFIED rows (32 defects plus 3 UNVERIFIED). All 35 are regraded below. MEASURED.
- The holder D-1, S-3 and S-5 run landed before the plan was written, not after: params.yaml 18:07, ratings 18:03, holder.json 18:02, tower.json 18:07, step8_sweep.json 18:27, step8_parts.json 18:28, release/print_list.md and basement_hours.md 18:30; jig_test_plan.md 18:34. Plan text that describes the pre-landing state of those files is graded DIFFERS against the repo at commit 465fa30. MEASURED (file mtimes).
- Later work (step8.75_se_outline_validation.md 21:27; t_crossbar.step, t_stem.step 21:21; foot_saddle.step, t_joint.step 18:34; step8_fcstd.json 21:21) post-dates the plan and is not graded.
- The old text for the delta came from `_scratch/cutjig/m875_w4_plan_revise/plan_orig.md` (171 rows, the 8.75.7c input). 85 rows changed, 3 are new, 14 merged away, 72 are byte-identical. MEASURED.
- No DIFFERS is counted for a DN 63 (o) pin that params does not yet hold (capture 505.00, anchor_z 1037.94, bar 841.72, guide.capture_margin 5, lift_rail_z, rail_overrun 249.5): each row says RED-expected and names the key. Tower 299.0 and the four N5 descendants are live in params and are graded against params.
- No git was run.

## Verdict

SOURCE GATE FAILED (21 defects): 20 DIFFERS, 1 WRONG LOCATION, 0 MISQUOTED, 0 NO SUCH SOURCE. Zero DIFFERS fall inside the RED-expected DN 63 (o) set. Every one of the 21 is a text edit in the plan; none changes a pinned value except the tag corrections.

## Defects

| # | Row | Grade | Note |
|---|---|---|---|
| 1 | O-06 | DIFFERS | Row and FIX 16 closure say release/assembly_order.md line 4 states both radii. Line 4 states only "the drill ring reaches r 262"; grep 265 in the file: 0 hits (Engineer defects Item 4 line 127 says the same). |
| 2 | G-29 | WRONG LOCATION | Source cell places test_T1d_control_mirrored_stl_checker_fires in tests/test_thread_clamp.py; it is tests/test_exports.py line 111 (T1d, lines 96 to 111). T1a control is in test_thread_clamp.py line 41. |
| 3 | G-22 | DIFFERS | Baseline says step8_parts.json of 18:01 reads tower 300.0 and the row is RED-expected. step8_parts.json was rewritten 18:28 (PROBE_OK): tower_a, b, c print_bbox z 299.0; every printed instance max 299.0 or less (37). Pin 299.0 agrees with tower.height_total; baseline is PASS. |
| 4 | G-26 | DIFFERS | Baseline says the probe datums and the rewritten A1 test are absent. probe_step8_parts.py and step8_parts.json carry holder collar_r_out 90.6588, collar_underside_z 302.8891, plate_contact_area_mm2 4438.964 and wingnut plate_top_z, plate_hole_r; tests/test_assembly.py has the rewritten A1 test and its control (Engineer holder D-1 report section 1: 2 passed). Pin values agree. |
| 5 | P-03 | DIFFERS | Baseline cites the 18:01 probe with tower z 300.0; the probe now reads 299.0. |
| 6 | P-06 | DIFFERS | Row and Corrections V-11, B-4 say print_list.md reads 297.1 h, holder 16.6 h, one collet size 241.6 h, a 0.6 h gap. release/print_list.md (18:30) reads 297.7, holder 17.40, one size 242.2; basement_hours.md lines 145 and 147 read 297.7 and 242.2. Gap 0.0. The NEW tests are still absent, so RED-expected stands. |
| 7 | P-11 | DIFFERS | Baseline says step8_parts.json of 18:01 is older than the 18:07 STEPs. The probe was rewritten 18:28, newer than every 18:07 STEP and params.yaml (18:07); the control would not fire on that pair. (STEPs foot_saddle, t_joint 18:34 and t_crossbar, t_stem 21:21 are newer than the probe; later work, not graded.) |
| 8 | P-12 | DIFFERS | Value pin 299.0 agrees. Baseline and source say the probe of 18:01 reads 300.0 (now 299.0). Tag: "minimum margin 1.0 is DECLARED"; DN 63 (n) S-3 states the tower prints 299.0 and no minimum; the Engineer defects report line 243 tags the 1.0 mm allowance ASSUMED. |
| 9 | C-05 | DIFFERS | Row and Corrections A-11 cite step8_sweep.json "regenerated 2026-12-09 17:13, SWEEP_OK 988 s". The file now carries run start 18:07:55, SWEEP_OK 574 pairs 1161.6 s (holder report section 8). 574 pairs, 18 static, 120 moving agree. |
| 10 | F-14 | DIFFERS | Baseline "no pd_ scripts exist". build_parts holds pd_descent_pad.py, pd_holder.py, pd_jackscrew.py, pd_t_crossbar.py, pd_t_stem.py, pd_washer.py (6). |
| 11 | T-12 | DIFFERS | Baseline "297.1 / 20 = 14.9, day 15". The print total is 297.7 (297.7 / 20 = 14.885, day 15 unchanged); basement_hours.md line 185 day 15 agrees. |
| 12 | Appendix B Q1 | DIFFERS | Key reads "297.1 h printer"; basement_hours.md line 147 reads 297.7 h. |
| 13 | Corrections A-11 | DIFFERS | Row and Corrections A-11 cite step8_sweep.json "regenerated 2026-12-09 17:13, SWEEP_OK 988 s". The file now carries run start 18:07:55, SWEEP_OK 574 pairs 1161.6 s (holder report section 8). 574 pairs, 18 static, 120 moving agree. |
| 14 | Corrections A-14 | DIFFERS | "the probe has not rerun": step8_parts.json reran 18:28 and reads tower z 299.0. |
| 15 | Corrections B-3 | DIFFERS | "probe rerun is pending": reran 18:28; tower z 299.0. |
| 16 | Corrections B-4 | DIFFERS | Row and Corrections V-11, B-4 say print_list.md reads 297.1 h, holder 16.6 h, one collet size 241.6 h, a 0.6 h gap. release/print_list.md (18:30) reads 297.7, holder 17.40, one size 242.2; basement_hours.md lines 145 and 147 read 297.7 and 242.2. Gap 0.0. The NEW tests are still absent, so RED-expected stands. |
| 17 | Corrections V-10 | DIFFERS | Baseline says the probe datums and the rewritten A1 test are absent. probe_step8_parts.py and step8_parts.json carry holder collar_r_out 90.6588, collar_underside_z 302.8891, plate_contact_area_mm2 4438.964 and wingnut plate_top_z, plate_hole_r; tests/test_assembly.py has the rewritten A1 test and its control (Engineer holder D-1 report section 1: 2 passed). Pin values agree. |
| 18 | Corrections V-11 | DIFFERS | Row and Corrections V-11, B-4 say print_list.md reads 297.1 h, holder 16.6 h, one collet size 241.6 h, a 0.6 h gap. release/print_list.md (18:30) reads 297.7, holder 17.40, one size 242.2; basement_hours.md lines 145 and 147 read 297.7 and 242.2. Gap 0.0. The NEW tests are still absent, so RED-expected stands. |
| 19 | Pinned values: print hours | DIFFERS | print_list.md reads 297.7 (18:30) |
| 20 | Pinned values: jackscrew.length tag | DIFFERS | Values agree with DN 63 (o) and capture-margin report section 2 (1037.94+81.05+30 = 1148.99). Tag DERIVED on jackscrew.length; leaf status DECLARED. |
| 21 | Pinned values: tower margin 1.0 tag | DIFFERS | 5 and 10.00 are in DN 63 (o). DN 63 (n) S-3 states tower 299.0; the 1.0 allowance is ASSUMED in Engineer defects line 243. |

Cause of 16 of the 21: the plan was written from the state before the holder run finished (probe, sweep, print list, A1 test). One edit pass that re-reads `step8_parts.json`, `step8_sweep.json`, `release/print_list.md` and `basement_hours.md` closes G-22, G-26, P-03, P-06, P-11, P-12, C-05, T-12, Appendix B Q1 and Corrections A-11, A-14, B-3, B-4, V-10, V-11 and the print-hours pin. O-06, G-29, F-14, the `jackscrew.length` tag and the tower-margin tag are independent text fixes.

## 1. Re-grade of the 35 first-pass defects

VERIFIED 28, UNVERIFIED 3, still defective 4 (G-22, G-26, C-05, P-12: the original value or quote is fixed; the baseline cell now carries the defect, rows above).

| Row | First pass | Now | Note |
|---|---|---|---|
| Y-01 | WRONG LOCATION | VERIFIED | params.yaml lines 1 to 3 contain the quoted header text. |
| Y-02 | WRONG LOCATION | VERIFIED | test_P2_status_counts_match_register at line 95; p2_counts.json DECLARED 138, DERIVED 206, total 780; counts recomputed from params: 138/397/39/206 = 780. |
| Y-03 | DIFFERS | VERIFIED | Recomputed: 48 DERIVED with expr, 3 DECLARED with expr (upper.travel_max, frame_upper.tie_plate_r_out, guide.stab_block_pitch). The three named leaves carry expr. |
| Y-04 | DIFFERS | VERIFIED | 158 DERIVED without expr (206 - 48). |
| Y-08 | UNVERIFIED | UNVERIFIED | Repo side verified: test_P10_coaxiality_chain_sums_inside_budget exists; chain sum 0.825; ASSEMBLY.md line 116 quote "coaxiality 1.0 (chain 0.953)" verbatim. HIWIN Table 2-1-11 not on disk [U-4]. Verifies with the standard or sheet placed under reference/. |
| Y-11 | INFERENCE | VERIFIED | Detail 8.75 P-1 line 178 quote verbatim; inference labeled. |
| Y-13 | DIFFERS | VERIFIED | The 11 named ids collect 11 nodes (pytest --collect-only). liftmotor.body 42.3, bolt_pattern 31.0, pilot [22.0, 2.0], shaft_od 5 DECLARED in params. NEMA ICS 16 figures not on disk [U-3]. |
| G-01 | WRONG LOCATION | VERIFIED | 34 JSON, 34 STEP, 266 instances; P-1b "34 designs"; Detail 8.75 P-1 line 173 "all 33 parts". |
| G-15 | UNVERIFIED | UNVERIFIED | link.pipe_cut_length 722.0 = 742 - 90 + 70 (expr in params); socket_height 45, socket_depth 35 ASSUMED; test_L1 and its control exist. ASTM D1785 not on disk [U-3]. Verifies with the standard or sheet placed under reference/. |
| G-16 | WRONG LOCATION | VERIFIED | frame_upper.tie_form (9 printed arcs, bridge arcs 2, 5, 8), tie_segments 9, tie_lap [30, 6, 5.5] in params; tests T2, T2b, T2c exist. |
| G-21 (now Y-13) | UNVERIFIED | UNVERIFIED | Merged into Y-13. The four liftmotor leaves (body 42.3, bolt_pattern 31.0, pilot [22.0, 2.0], shaft_od 5) read DECLARED in params; NEMA ICS 16 is not on disk [U-3]. Verifies with the standard text placed under reference/. |
| G-22 | DIFFERS | STILL DEFECTIVE | Old defect closed in the value or quote; defect reopened in the baseline cell: Baseline says step8_parts.json of 18:01 reads tower 300.0 and the row is RED-expected. step8_parts.json was rewritten 18:28 (PROBE_OK): tower_a, b, c print_bbox z 299.0; every printed instance max 299.0 or less (37). Pin 299.0 agrees with tower.hei... |
| G-26 | DIFFERS | STILL DEFECTIVE | Old defect closed in the value or quote; defect reopened in the baseline cell: Baseline says the probe datums and the rewritten A1 test are absent. probe_step8_parts.py and step8_parts.json carry holder collar_r_out 90.6588, collar_underside_z 302.8891, plate_contact_area_mm2 4438.964 and wingnut plate_top_z, plate_hole_r; te... |
| C-02 | DIFFERS | VERIFIED | jackscrew/drill_ring 7.50 in the sweep; named_exception fields on 36 pairs; open_under_g_min 0. |
| C-03 | DIFFERS | VERIFIED | 574 pairs: 12 at 6.00 (dz -40 to -91), 12 at 6.946, 3 at 7.50 (dz -500, -390), 9 at 8.00; 165 older pairs (144 bracket + 21 bridge) least 10.0 at tie_seg_2/hood_23c; designer gate section 3.1 line 81 quote and section 8 FIX 4 line 173 confirmed. |
| C-05 | DIFFERS | STILL DEFECTIVE | Old defect closed in the value or quote; defect reopened in the baseline cell: Row and Corrections A-11 cite step8_sweep.json "regenerated 2026-12-09 17:13, SWEEP_OK 988 s". The file now carries run start 18:07:55, SWEEP_OK 574 pairs 1161.6 s (holder report section 8). 574 pairs, 18 static, 120 moving agree. |
| C-06 | NO SUCH SOURCE | VERIFIED | descent.pad_coplanar_tol is not a leaf; shim_set source text and work order line 65 quotes verbatim. |
| C-07 | MISQUOTED | VERIFIED | params top_guide.stop_face_z source "ring to boss 11.0 ... nut stand 35 - 12 - 12"; sweep top_guide_c/drill_ring 11.0 at dz 135.16; Detail line 128 says 10.00. |
| C-08 | NO SUCH SOURCE | VERIFIED | Not a leaf; named in upper.bore_feed source text and gameplan lines 118 and 356 (Q2, N15, OWNED). |
| R-02 | DIFFERS | VERIFIED | column_foot and foot_saddle_a sf 2.072; gameplan 8.6 close row (line 251) reads lowest SF 2.049 (column foot). |
| R-03 | MISQUOTED | VERIFIED | params stop.rated_load 1832.41, expr and source text as quoted; 1852.90 - 1832.41 = 20.49 N, 1.1 %. |
| R-05 (now R-01) | WRONG LOCATION | VERIFIED | SFs match step8_ratings.json: 4.252, 5.462, 3.239, 9.437, 3.820, 6.51; t_frame_tipping basis 100 N, 108 kg; 14 ids plus capture_lift_motor; gameplan line 150 top_guide row, no tower row; DN 63 (f) SF 3.07. |
| R-06 | DIFFERS | VERIFIED | 282.5, 263.76 in params; SF 2.072 and 2.312 in ratings; DN 63 (f) quote verbatim. |
| R-07 | DIFFERS | VERIFIED | descent_pad_post_arm sf 4.689, capacity 8591.5. |
| R-08 | DIFFERS | VERIFIED | column_foot.basis "N5 x 30 mm = 55.0 N m" verbatim. |
| R-09 | DIFFERS | VERIFIED | capture_lift_motor entry: load 0.3549, capacity 0.42, sf 1.183, NAMED_EXCEPTION, meets_sf_min false, acceptance "Sean, DN 62 (d)", grease_rule, rapid_cap_rpm 450; 0.375 and 0.436 are in liftload.capture_mu source text. |
| R-10 | DIFFERS | VERIFIED | core_axial_n5 required_sigma_c_MPa 4.36. |
| R-11 (now R-01) | DIFFERS | VERIFIED | SFs match step8_ratings.json: 4.252, 5.462, 3.239, 9.437, 3.820, 6.51; t_frame_tipping basis 100 N, 108 kg; 14 ids plus capture_lift_motor; gameplan line 150 top_guide row, no tower row; DN 63 (f) SF 3.07. |
| R-14 | DIFFERS | VERIFIED | Four descendants and band text 610.80 to 1832.41 in params; test cites line 433; the rated_load assertion sits on line 434 (the ms read is line 433). |
| P-12 | DIFFERS | STILL DEFECTIVE | Old defect closed in the value or quote; defect reopened in the baseline cell: Value pin 299.0 agrees. Baseline and source say the probe of 18:01 reads 300.0 (now 299.0). Tag: "minimum margin 1.0 is DECLARED"; DN 63 (n) S-3 states the tower prints 299.0 and no minimum; the Engineer defects report line 243 tags the 1.0 mm allo... |
| K-12 | DIFFERS | VERIFIED | bom.md Bought: 17 rows; 9 untagged exactly as listed; load cell reads "user's". |
| O-11 | DIFFERS | VERIFIED | Steps 1 and 5 name a table; 23 steps. |
| O-26 | DIFFERS | VERIFIED | engineer_outline.md exists (17:45); Manager open P-4 quote verbatim. |
| F-15 | DIFFERS | VERIFIED | results/step8_gate_evidence.json holds 69 entries with the listed fields. |
| F-17 | WRONG LOCATION | VERIFIED | Manager open P-3 and Detail 8.75 line 188 quotes verbatim. |

Registry rows 9, 11, 15 and face z_S: VERIFIED (`link.pipe_cut_length` 722.0 in params; the plan row 9 reads 722.0; N5 1832.41; thread major 178.4976; 1087.99 marked as arithmetic with no authority key).

Pinned-table status mismatches of the first pass (cone.alpha, collar.od, coaxiality chain, density, shim_set): VERIFIED, each now equals the params leaf status (ASSUMED).

## 2. Rows new or changed (88)

VERIFIED 75, UNVERIFIED 3 (Y-08, G-15, R-16: standard or sheet not on disk; repo side and arithmetic checked), DIFFERS 9, WRONG LOCATION 1. Per-row notes are in the JSON (`delta_rows`). Rows whose only change is the Baseline tag (PASS-invariant to RED-expected) were checked for test absence: `tests/` holds no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py or test_release_comprehension.py.

| Row | Grade | Note |
|---|---|---|
| Y-01 | VERIFIED | params.yaml lines 1 to 3 contain the quoted header text. |
| Y-02 | VERIFIED | test_P2_status_counts_match_register at line 95; p2_counts.json DECLARED 138, DERIVED 206, total 780; counts recomputed from params: 138/397/39/206 = 780. |
| Y-03 | VERIFIED | Recomputed: 48 DERIVED with expr, 3 DECLARED with expr (upper.travel_max, frame_upper.tie_plate_r_out, guide.stab_block_pitch). The three named leaves carry expr. |
| Y-04 | VERIFIED | 158 DERIVED without expr (206 - 48). |
| Y-07 | VERIFIED | ICD_FROZEN lines 357 (1832.41) and 360 (282.5); 113 less 7 = 106 CL-PIN arithmetic ties to the pin-rulings section. |
| Y-08 | UNVERIFIED | Repo side verified: test_P10_coaxiality_chain_sums_inside_budget exists; chain sum 0.825; ASSEMBLY.md line 116 quote "coaxiality 1.0 (chain 0.953)" verbatim. HIWIN Table 2-1-11 not on disk [U-4]. |
| Y-09 | VERIFIED | Quote "verify that each derived location matches the authoritative source" is in operational guide A.16 line 741; "Authority is params.yaml" is gameplan line 321; Engineer defects Item 5 holds 8 Old/New blocks listed as 17 rows; V-1 confirmed (params line 762 sits under link:). |
| Y-11 | VERIFIED | Detail 8.75 P-1 line 178 quote verbatim; inference labeled. |
| Y-12 | VERIFIED | test_C10a exists in tests/test_collet_family.py. |
| Y-13 | VERIFIED | The 11 named ids collect 11 nodes (pytest --collect-only). liftmotor.body 42.3, bolt_pattern 31.0, pilot [22.0, 2.0], shaft_od 5 DECLARED in params. NEMA ICS 16 figures not on disk [U-3]. |
| G-01 | VERIFIED | 34 JSON, 34 STEP, 266 instances; P-1b "34 designs"; Detail 8.75 P-1 line 173 "all 33 parts". |
| G-05 | VERIFIED | icd.footprint_x 952.0 and icd.footprint_y 704.0 DERIVED in params. |
| G-06 | VERIFIED | jackscrew.pitch_radius 205; DN 63 (o) pins agree with the capture-margin report; test_W1_placement_against_layout at line 788. |
| G-08 | VERIFIED | test_M8, test_M9_stabilizer_to_camera_declared_face_mount exist. |
| G-13 | VERIFIED | Detail 8.6.2 line 128 quote verbatim; test_M1, M2, M4 exist. |
| G-15 | UNVERIFIED | link.pipe_cut_length 722.0 = 742 - 90 + 70 (expr in params); socket_height 45, socket_depth 35 ASSUMED; test_L1 and its control exist. ASTM D1785 not on disk [U-3]. |
| G-16 | VERIFIED | frame_upper.tie_form (9 printed arcs, bridge arcs 2, 5, 8), tie_segments 9, tie_lap [30, 6, 5.5] in params; tests T2, T2b, T2c exist. |
| G-22 | DIFFERS | Baseline says step8_parts.json of 18:01 reads tower 300.0 and the row is RED-expected. step8_parts.json was rewritten 18:28 (PROBE_OK): tower_a, b, c print_bbox z 299.0; every printed instance max 299.0 or less (37). Pin 299.0 agrees with tower.height_total; baseline is PASS. |
| G-25 | VERIFIED | bbox 493.8 x 492.0 (x +-246.899, y -230.0 to 262.0, z 1744.39 to 1756.39) equals drill_ring.json; sqrt(262^2+40^2) = 265.036; lobe piece 31 838 mm3 less four D6.6 x 12 holes (1 643) = 30 195, 3 x = 90 588, 6.4 % of 1 415 828; ring.r_base, lobe_r_out, lobe_half_width are in docs/sketches/proposed_params.yaml (the step8lib overlay), not params.yaml; the row cites no file for t... |
| G-26 | DIFFERS | Baseline says the probe datums and the rewritten A1 test are absent. probe_step8_parts.py and step8_parts.json carry holder collar_r_out 90.6588, collar_underside_z 302.8891, plate_contact_area_mm2 4438.964 and wingnut plate_top_z, plate_hole_r; tests/test_assembly.py has the rewritten A1 test and its control (Engineer holder D-1 report section 1: 2 passed). Pin values agree... |
| G-27 | VERIFIED | c values 10.50 to 4.15 and lip 1.0 match the triage and params; triage line 33 reads 1.2 at d100 and 5.35 at c 2.5; cad_helpers.check_wall at line 292; collet.step dated 2026-12-08 22:02; test_C11 and test_C_rule_arithmetic exist. |
| G-28 | VERIFIED | Test names exist in tests/test_collet_family.py (C9a, C9b, C14, C12, C4/C8/C3 controls). |
| G-29 | WRONG LOCATION | Source cell places test_T1d_control_mirrored_stl_checker_fires in tests/test_thread_clamp.py; it is tests/test_exports.py line 111 (T1d, lines 96 to 111). T1a control is in test_thread_clamp.py line 41. |
| G-30 | VERIFIED | Leaves holder.key_width 11.75, receiver.key_slot_width 12, holder.json key 11.56; ASSEMBLY.md line 40 states 0.125; test_A3b control sits in tests/test_step7_fix_controls.py (not claimed by file). |
| G-31 | VERIFIED | HD5, HD6 and the combined control exist in tests/test_step6_parts.py. |
| G-32 | VERIFIED | access.head_clear_radius 25, key_sector_deg 60, key_arm_length 150 ASSUMED; test_A1b exists in tests/test_assembly.py. |
| C-02 | VERIFIED | jackscrew/drill_ring 7.50 in the sweep; named_exception fields on 36 pairs; open_under_g_min 0. |
| C-03 | VERIFIED | 574 pairs: 12 at 6.00 (dz -40 to -91), 12 at 6.946, 3 at 7.50 (dz -500, -390), 9 at 8.00; 165 older pairs (144 bracket + 21 bridge) least 10.0 at tie_seg_2/hood_23c; designer gate section 3.1 line 81 quote and section 8 FIX 4 line 173 confirmed. |
| C-05 | DIFFERS | Row and Corrections A-11 cite step8_sweep.json "regenerated 2026-12-09 17:13, SWEEP_OK 988 s". The file now carries run start 18:07:55, SWEEP_OK 574 pairs 1161.6 s (holder report section 8). 574 pairs, 18 static, 120 moving agree. |
| C-06 | VERIFIED | descent.pad_coplanar_tol is not a leaf; shim_set source text and work order line 65 quotes verbatim. |
| C-07 | VERIFIED | params top_guide.stop_face_z source "ring to boss 11.0 ... nut stand 35 - 12 - 12"; sweep top_guide_c/drill_ring 11.0 at dz 135.16; Detail line 128 says 10.00. |
| C-08 | VERIFIED | Not a leaf; named in upper.bore_feed source text and gameplan lines 118 and 356 (Q2, N15, OWNED). |
| C-12 | VERIFIED | Rubric text; V7 view is named in gameplan line 134. |
| C-13 | VERIFIED | 43 retire ids (G2 12, G3 1, G5 1, G6 7, G7 22) and 6 re-point clusters (A1, A1a, A3e, A3h, F2, F3) in the id map. |
| S-01 | VERIFIED | Arithmetic: 1865.55 - 1153.99 - 10 - 61.4 = 640.16 (+10.00 over 630.16); after DN 63 (o) 1870.55 - 1148.99 - 10 - 61.4 = 650.16 (+20.00). test_P18_* and test_P6c exist. |
| S-03 | VERIFIED | (1694.69 - 30.7) - (1148.99 + 10) = 505.00; 0.1 lower reads 504.90; 1694.64 reads 504.95. |
| S-04 | VERIFIED | 1870.55 - 1860.55 = 10.00; guide.stab_stand_offset 200 ASSUMED, ring_bracket_offset 55.7 DERIVED; test_R4 exists with 0.3 tolerance and the quoted docstring. |
| S-06 | VERIFIED | 589.5 + 81.05 = 670.55; 1789.5 + 81.05 = 1870.55; 1870.55 - 1621.05 = 249.50; rail/top_bracket 13.00 per capture-margin report section 3. |
| S-11 | VERIFIED | All DN 63 (o) values agree with the DN text and the capture-margin report; thread_start_z 1077.94 and anchor_bearing_z 1057.94 read in params today (new values 5 lower, per the report). |
| S-12 | VERIFIED | Tag change to n.a.; re-point named. |
| R-01 | VERIFIED | SFs match step8_ratings.json: 4.252, 5.462, 3.239, 9.437, 3.820, 6.51; t_frame_tipping basis 100 N, 108 kg; 14 ids plus capture_lift_motor; gameplan line 150 top_guide row, no tower row; DN 63 (f) SF 3.07. |
| R-02 | VERIFIED | column_foot and foot_saddle_a sf 2.072; gameplan 8.6 close row (line 251) reads lowest SF 2.049 (column foot). |
| R-03 | VERIFIED | params stop.rated_load 1832.41, expr and source text as quoted; 1852.90 - 1832.41 = 20.49 N, 1.1 %. |
| R-06 | VERIFIED | 282.5, 263.76 in params; SF 2.072 and 2.312 in ratings; DN 63 (f) quote verbatim. |
| R-07 | VERIFIED | descent_pad_post_arm sf 4.689, capacity 8591.5. |
| R-08 | VERIFIED | column_foot.basis "N5 x 30 mm = 55.0 N m" verbatim. |
| R-09 | VERIFIED | capture_lift_motor entry: load 0.3549, capacity 0.42, sf 1.183, NAMED_EXCEPTION, meets_sf_min false, acceptance "Sean, DN 62 (d)", grease_rule, rapid_cap_rpm 450; 0.375 and 0.436 are in liftload.capture_mu source text. |
| R-10 | VERIFIED | core_axial_n5 required_sigma_c_MPa 4.36. |
| R-14 | VERIFIED | Four descendants and band text 610.80 to 1832.41 in params; test cites line 433; the rated_load assertion sits on line 434 (the ms read is line 433). |
| R-15 | VERIFIED | Tag change to n.a. |
| P-01 | VERIFIED | STEP8_PRINT_PLACEMENT at holder.py:155, collet_family.py:483, nut.py:408, receiver.py:241; release_check controls orientation_blank, mass_tiny, mass_blank, print_row_dropped exist; FAIL strings in release_check lines 255, 273, 291. |
| P-03 | DIFFERS | Baseline cites the 18:01 probe with tower z 300.0; the probe now reads 299.0. |
| P-06 | DIFFERS | Row and Corrections V-11, B-4 say print_list.md reads 297.1 h, holder 16.6 h, one collet size 241.6 h, a 0.6 h gap. release/print_list.md (18:30) reads 297.7, holder 17.40, one size 242.2; basement_hours.md lines 145 and 147 read 297.7 and 242.2. Gap 0.0. The NEW tests are still absent, so RED-expected stands. |
| P-11 | DIFFERS | Baseline says step8_parts.json of 18:01 is older than the 18:07 STEPs. The probe was rewritten 18:28, newer than every 18:07 STEP and params.yaml (18:07); the control would not fire on that pair. (STEPs foot_saddle, t_joint 18:34 and t_crossbar, t_stem 21:21 are newer than the probe; later work, not graded.) |
| P-12 | DIFFERS | Value pin 299.0 agrees. Baseline and source say the probe of 18:01 reads 300.0 (now 299.0). Tag: "minimum margin 1.0 is DECLARED"; DN 63 (n) S-3 states the tower prints 299.0 and no minimum; the Engineer defects report line 243 tags the 1.0 mm allowance ASSUMED. |
| P-13 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| K-01 | VERIFIED | cut_list.md line 32 "1540 x 3 of 4, 952 x 1 of 1, 644 x 1 of 2"; release_check line 233 FAIL format; cut_8020_over_stock control exists. |
| K-03 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| K-06 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| K-10 | VERIFIED | bom.md line 114: 12 M3 x 36 standoffs; locknut qty 3; gameplan line 132. |
| K-11 | VERIFIED | hardware.tnut_type, tnut_thread, tnut_sku, tnut_fit_30series DECLARED; adjust_interface ASSUMED; bom Qty 108. |
| K-12 | VERIFIED | bom.md Bought: 17 rows; 9 untagged exactly as listed; load cell reads "user's". |
| K-15 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| T-04 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| T-09 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| T-11 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| T-12 | DIFFERS | Baseline "297.1 / 20 = 14.9, day 15". The print total is 297.7 (297.7 / 20 = 14.885, day 15 unchanged); basement_hours.md line 185 day 15 agrees. |
| T-13 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| O-01 | VERIFIED | release_check lines 417 and 424 FAIL strings. |
| O-06 | DIFFERS | Row and FIX 16 closure say release/assembly_order.md line 4 states both radii. Line 4 states only "the drill ring reaches r 262"; grep 265 in the file: 0 hits (Engineer defects Item 4 line 127 says the same). |
| O-08 | VERIFIED | steps 15 to 18 carry no stop-sleeve text (grep: 0 hits in assembly_order.md). |
| O-11 | VERIFIED | Steps 1 and 5 name a table; 23 steps. |
| O-12 | VERIFIED | Steps 17 and 18 read "snug 2 N m". |
| O-13 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| O-15 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| O-16 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| O-17 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| O-19 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| O-21 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| O-26 | VERIFIED | engineer_outline.md exists (17:45); Manager open P-4 quote verbatim. |
| F-04 | VERIFIED | Tag changed to RED-expected or n.a.; the named test file is absent (tests/ listing: no test_release_plan.py, test_release_order.py, test_plan_geometry.py, test_params_expr.py, test_echo_sites.py, test_plan_lint.py, test_process_repo.py, test_release_comprehension.py). |
| F-05 | VERIFIED | 6 FCStd in parts_cache/step8. |
| F-15 | VERIFIED | results/step8_gate_evidence.json holds 69 entries with the listed fields. |
| F-17 | VERIFIED | Manager open P-3 and Detail 8.75 line 188 quotes verbatim. |
| F-19 | VERIFIED | plan_lint.py exists under m875_w4_plan_revise; plan_lint2.py exists under m875_w3_plan_review_se. |
| R-16 | UNVERIFIED | Recomputed: Pcr pi^2 x 210000 x 596.6 / (0.7 x 830.72)^2 = 3657 N (SF 9.08); critical speed 3.927^2 sqrt(EI / (rho A L^4)) = 2897 rpm; d3 6.0 gives 390 N; capture-margin report section 6 states the bar was not checked. DIN 103 d3 10.5 not on disk [U-3]. |
| K-17 | VERIFIED | OPEN-2 text and outline lines GL28 (70), G25 (114), T7 (135); bom.md Bought lists none of the four; cell box row holds the D16 lamp. |
| O-28 | VERIFIED | DN 63 (o) OPEN-1 text; steps 15 and 19 as described; no stop-sleeve text in steps 15 to 18. |

## 3. DN 63 (o), (m), (n) pins against the Design Note text and the capture-margin arithmetic

All DN 63 (o) numbers reproduce from `step8.75_engineer_capture_margin.md`: cover top 1037.94 + 81.05 + 30 = 1148.99; room (1694.69 - 30.7) - (1148.99 + 10) = 505.00; rails 584.5 + 5 = 589.5 and 1784.5 + 5 = 1789.5; rail top 1870.55 less column top 1621.05 = 249.50; block end 1860.55 gives gap 10.00; stroke room 1870.55 - 1148.99 - 10 - 61.4 = 650.16. Corrections V-5 is right: the report's "650.16 (+10)" for the anchor drop alone is 645.16 (1865.55 - 1158.99 - 61.4); R-16 Euler and critical-speed figures reproduce (3657 N, 2897 rpm). DN 63 (m) D-1 181.3176 and DN 63 (n) S-3, S-5 values equal the live params leaves.

| Pin | Result | Note |
|---|---|---|
| columns R 311, azimuths 150/30/270 | VERIFIED | frame_upper.radius 311.0 DECLARED |
| poses; stroke 630.16 = 953.00 - 322.84 | VERIFIED | params and sweep dz_range [-500, 135.16] |
| capture 500; room 505.00 (DN 63 (o)) | VERIFIED (RED-expected) | (1694.69-30.7)-(1148.99+10)=505.00; guide.capture_margin absent in params; row names the key |
| anchor_z 1037.94; length 830.72; bar 841.72; cover top 1148.99 | DIFFERS (tag only) | Values agree with DN 63 (o) and capture-margin report section 2 (1037.94+81.05+30 = 1148.99). Tag DERIVED on jackscrew.length; leaf status DECLARED. |
| lift_rail_z [589.5, 1789.5]; rail_z [584.5, 1784.5]; rail_overrun 249.5; gap 10.00 | VERIFIED (RED-expected) | 584.5+5, 1784.5+5; 1870.55-1621.05 = 249.50; 1870.55-1860.55 = 10.00; guide.rail_z DERIVED, tower.rail_overrun 244.5 DERIVED today |
| capture margin min 5; rail-end min 10.00; tower margin min 1.0 (DECLARED) | DIFFERS (tag, 1.0 only) | 5 and 10.00 are in DN 63 (o). DN 63 (n) S-3 states tower 299.0; the 1.0 allowance is ASSUMED in Engineer defects line 243. |
| collar.od 181.3176 etc. | VERIFIED | collar.od ASSUMED, nut.plate_hole_dia DERIVED 164.9976, chamfer_lead_in DERIVED, bore_lip_radius ASSUMED 1.0, min_wall ASSUMED 1.2 |
| N5 1832.41 and four descendants; band 610.80 to 1832.41 | VERIFIED | params leaves DERIVED with expr; stall_up 402.61, holding_torque 0.59 |
| capture lift 0.3549 / 0.42 / SF 1.183 | VERIFIED | ratings capture_lift_motor |
| named exceptions 6.00, 6.946, 7.50, 8.00; 36 pairs | VERIFIED | sweep: 12, 12, 3, 9 pairs |
| bar 841.72 buckling and critical speed | VERIFIED (arithmetic); DIN 103 UNVERIFIED | Pcr 3657 N; 2897 rpm |
| coaxiality [0.27, 0.25, 0.283, 0.022] sum 0.825 | VERIFIED | ASSUMED leaf |
| print hours 297.7; print_list.md 297.1 until regenerated | DIFFERS | print_list.md reads 297.7 (18:30) |
| printed share 50.7 % (37 of 73) | VERIFIED | holder report section 5; print_list/bom |
| remaining pins (g_min, sf_min, T frame, print envelope, density, shim set, rails/blocks, stock, T-nuts 108, ring-to-boss 11.0, coplanar 0.05) | VERIFIED | leaf values and statuses match params; bom.md and sweep agree |

Corrections table

| Row | Result | Note |
|---|---|---|
| A-11 | DIFFERS | Row and Corrections A-11 cite step8_sweep.json "regenerated 2026-12-09 17:13, SWEEP_OK 988 s". The file now carries run start 18:07:55, SWEEP_OK 574 pairs 1161.6 s (holder report section 8). 574 pairs, 18 static, 120 moving agree. |
| A-14 | DIFFERS | "the probe has not rerun": step8_parts.json reran 18:28 and reads tower z 299.0. |
| B-3 | DIFFERS | "probe rerun is pending": reran 18:28; tower z 299.0. |
| B-4 | DIFFERS | Row and Corrections V-11, B-4 say print_list.md reads 297.1 h, holder 16.6 h, one collet size 241.6 h, a 0.6 h gap. release/print_list.md (18:30) reads 297.7, holder 17.40, one size 242.2; basement_hours.md lines 145 and 147 read 297.7 and 242.2. Gap 0.0. The NEW tests are still absent, so RED-ex... |
| V-10 | DIFFERS | Baseline says the probe datums and the rewritten A1 test are absent. probe_step8_parts.py and step8_parts.json carry holder collar_r_out 90.6588, collar_underside_z 302.8891, plate_contact_area_mm2 4438.964 and wingnut plate_top_z, plate_hole_r; tests/test_assembly.py has the rewritten A1 test an... |
| V-11 | DIFFERS | Row and Corrections V-11, B-4 say print_list.md reads 297.1 h, holder 16.6 h, one collet size 241.6 h, a 0.6 h gap. release/print_list.md (18:30) reads 297.7, holder 17.40, one size 242.2; basement_hours.md lines 145 and 147 read 297.7 and 242.2. Gap 0.0. The NEW tests are still absent, so RED-ex... |
| V-1 to V-9 | VERIFIED | V-1 (params line 762 under link:), V-2 (48/158/3/51/780), V-3 (2.072, 4.168), V-4, V-5 (645.16, 650.16 recomputed), V-6, V-7, V-8 (11 ids collect 11), V-9 (tower.json "299.00 tall") |
| Appendix B Q1 answer key (O-24) | DIFFERS | Key reads "297.1 h printer"; basement_hours.md line 147 reads 297.7 h. |

## 4. Spot check of 20 unchanged rows (seed 875)

VERIFIED 19, DIFFERS 1 (F-14). No unchanged row cites a merged-away ID (scan of all 160 rows for the 14 retired IDs: hits only in the "Merged from" notes of changed rows).

| Row | Grade | Note |
|---|---|---|
| F-02 | VERIFIED | Detail 8.75 P-1 line 175 text present; test_freecad_finder exists. |
| F-03 | VERIFIED | LLM-PLM 5.2.1 line 245 and implementation line 275 present. |
| F-09 | VERIFIED | LLM-PLM 2.7 heading line 99; "App::Links" in Detail 8.75 P-1; output/step8/jig_assembly.FCStd absent. |
| F-14 | DIFFERS | Baseline "no pd_ scripts exist". build_parts holds pd_descent_pad.py, pd_holder.py, pd_jackscrew.py, pd_t_crossbar.py, pd_t_stem.py, pd_washer.py (6). |
| G-09 | VERIFIED | test_M6 exists; Detail 8.6.2 line 120 R3 text present. |
| G-11 | VERIFIED | test_M5, test_W4_hole_callouts exist; R2 at line 120. |
| G-14 | VERIFIED | DN 63 (i) B3 and (l) present; test_B3_*, test_P87_1 to _4 and both controls exist. |
| G-19 | VERIFIED | foot_saddle a and b volume 771198.606 each, c 763847.09; bboxes mirrored on x = 0; make text matches. |
| K-08 | VERIFIED | bom_purchased.md lines 13, 19: T-nuts 115, M6 x 16 106. |
| K-09 | VERIFIED | release_check lines 163 and 165 FAIL strings. |
| O-04 | VERIFIED | assembly_order.md header and steps 2, 3, 9 precede 4, 7, 8, 10. |
| O-05 | VERIFIED | Steps 6, 11, 12, 14 to 17, 10, 19 read as stated. |
| O-20 | VERIFIED | Work order line 65 row 27; step 20 present. |
| O-22 | VERIFIED | 25 A0 to A6 codes recounted in assembly_order.md; the other sub-counts were not recounted. |
| O-25 | VERIFIED | tdd_method Key Principle 9 present. |
| O-27 | VERIFIED | step8.75_se_outline_validation.md did not exist at the plan write (18:34); it exists now (21:27, later work). |
| P-04 | VERIFIED | release_check.py lines 19, 20 literals PRINT_MAX and HOURS_CAP. |
| T-05 | VERIFIED | release_check line 373 FAIL format. |
| T-08 | VERIFIED | column.json "no weld (rulings 11, 17)"; ruling 11 text; release_check line 400. |
| Y-10 | VERIFIED | LLM-PLM line 21 quote verbatim; Detail 8.75 line 178 text. |

## Zero control

`_scratch/cutjig/m875_w4_recheck_fc/pins.py` compares 17 plan literals with params leaves and lists every distinct stroke literal in the plan. Unplanted: all 17 OK, stroke literals [630.16]. Planted (630.16 changed to 630.61 once in a copy of the text): stroke literals [630.16, 630.61]. Scratch: `D:/Unleashed Robotics/_scratch/cutjig/m875_w4_recheck_fc/`.

## Outside the file set

- `ring.r_base`, `ring.lobe_r_out`, `ring.lobe_half_width` live in `docs/sketches/proposed_params.yaml` (the step8lib overlay), not `params.yaml`; G-25 cites `ring.r_base` with no file.
- `parts_cache/step8/tower.json` features and `build_parts/tower.py` lines 1 and 85 still print "skirt 18.5" (holder report section 10; plan V-9 notes it).
- `release/bom.md` lines 20 and 38 still carry the old holder (16.6 h) and tower (42.0 h) hours (holder report section 9).
- `tests/test_params_bom.py` line 433 is the `upper.metal_stop` read; the N5 assertion is line 434 (R-14 cites 433).
