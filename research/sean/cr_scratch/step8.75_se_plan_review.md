ACCEPT WITH FIXES (21)

Plan under review: `research/sean/jig_test_plan.md` (171 rows, 756 lines, mtime 2026-12-09 16:53). Verdict basis: the plan exists, every ruling has a row or a stated exclusion, and 0 BLOCK findings. 21 FIX and 10 NOTE findings follow. Sean's DN 63 (n) answers are applied: S-1, S-2 (named exceptions), S-3 (skirt 17.5), S-5 (re-roll) are closed; S-4 (positive capture and rail-end margin, options pending) is marked [PENDING S-4].

## Corrections to the brief

| # | Brief or plan says | Reading | Tag |
|---|---|---|---|
| 1 | Brief: "~239 keep ids read json dated 2026-11-24" | 240 keep ids in the id map carry the stale-input marker (239 enumerate into the six files; 1 more in `test_step7_assembly.py`). Cluster counts in finding 3 sum to 240. The jsons confirm an L 32 build: `results/probes/collet_100p0.json` `volume_mm3` 104 734.19 against an L 112 collet | MEASURED |
| 2 | Brief item 6: "36 pairs under g_min 10 across five parts" | 36 pairs: 12 at 6.00, 12 at 6.946, 9 at 8.00, 3 at 7.50 (`step8_sweep.json`, 574 pairs). Static ids involved: `anchor_block_x`, `anchor_cover_x`, `jackscrew_x` (9 solids). `liftmotor` (10.00 exactly), `top_guide` (11.00) and `tower` (14.87) have no pair under 10. The Engineer added 18 static solids (six names x 3 columns) and 120 moving ids | MEASURED |
| 3 | Brief item 6 and plan R-09: capture-lift record `capture_lift` with `exception: true` | The record written is `capture_lift_motor` with `status: "NAMED_EXCEPTION"`, `meets_sf_min: false`, `acceptance: "Sean, DN 62 (d)"`, `sf_min` 2.0, `grease_rule`, `rapid_cap_rpm` 450; SF 1.183 (demand 0.3549, capacity 0.42). `RATINGS_DUE` in `tests/test_step8_parts.py` does not list it, so the gate never reads it | MEASURED |
| 4 | Brief item 6: "four descendants of N5 still 1852.90-based and test_P10 red" | Confirmed: `icd.stop_rating` 1852.9 (params line 430), `icd.column_foot_moment` 285.7 (441), `descent.cleat_moment` 266.7 (660), `descent.post_tip_moment` 30.3 (670), and the `upper.metal_stop` band text "617.63 to 1852.90 N" (33). The failing id is `test_P10_stop_ownership_upper_assembly` (tests/test_params_bom.py:433); the id map files it under Y-08 (PASS-invariant). `stop.rated_load` already reads 1832.41 DERIVED with `expr` (params line 188) | MEASURED |
| 5 | Plan Corrections row 7: `jackscrew.angle` "absent from `params.yaml`" | The key exists: `jackscrew.angle` [90.0, 210.0, 330.0] (params line 762, "pinion.angle"). It holds the jackscrew and link azimuths, not the column azimuths 150 / 30 / 270 the registry row cites it for | MEASURED |
| 6 | Plan Corrections row 11, A-9, R-03: "`stop.rated_load` still carries 1852.90" | Written 1832.41 by the 8.75 defects pass (params.yaml mtime 16:42; `results/step8_ratings.json` 16:43). The plan (16:53) carries the pre-edit state in R-02, R-03, R-06, R-07, R-11, A-10 and the R-11 control line | MEASURED |
| 7 | Plan R-02, R-06, R-07, R-11: SF 2.049, 2.286, 4.637, 3.778 | `results/step8_ratings.json` now: `column_foot` and `foot_saddle_a` 2.043, `descent_cleat_joint` 2.312, `descent_pad_post_arm` 4.689, `stand_path_n5` 3.820, `core_axial_n5` 4.590 | MEASURED |
| 8 | Plan Y-03 "42 leaves", Y-04 "164 (206 less 42)" | DERIVED leaves with `expr`: 43 (`stop.rated_load` gained one). Leaves with `expr` in all: 46 (DECLARED `upper.travel_max`, `frame_upper.tie_plate_r_out`, `guide.stab_block_pitch` carry one). DERIVED without `expr`: 163 | MEASURED |
| 9 | Plan Y-09 and the stale-row table: 17 rows | The Engineer's list (`step8.75_engineer_defects.md` Item 5) also has 17 rows; 14 coincide. Engineer-only: Rails face s 245 to 260 now 266 to 281; drill-ring lobes to r 262; built rollup 62.07 now 60.43. Plan-only: sub-claims about absent keys (`stabilizer.position_above_tip`, `liftmotor.keepout`) and the false `jackscrew.angle` claim | MEASURED |
| 10 | Defects report Item 6: `guide.rail_end_margin` 5 | The key does not exist in `params.yaml`, `tests/` or `build_parts/` (grep: 0 hits). The 5.00 is arithmetic: rail top 1865.55 less block end 1860.55. The test requires 0 | MEASURED |
| 11 | Plan S-03 control: "known-bad: block 0.1 higher" | A block 0.1 higher gives room 500.10 and passes. `stroke_capture_errors` fires at block_zc 1694.59 (0.1 lower, room 499.90); 1694.64 (room 499.95) passes at tol 0.05 | MEASURED |
| 12 | Brief: "ruling 20's four process items" | Ruling 20 states four: LLM-PLM CAD, one test plan, Manager bookends and accumulator, shop release under TDD. Evidence in the repo is Detail 8.75 P-5, a fifth item outside ruling 20's text; row F-15 carries it | MEASURED |

## Verdict summary

- Plan exists: yes, 171 rows, sections Y 13, G 32, C 13, S 11, R 15, P 13, K 14, T 14, O 27, F 19; target 190 met. After the 14 merges of finding 20 the plan has 157 rows.
- End-product coverage: 20 of 20 rulings accounted for (3 exclusions, 6 context rulings with no row owed, 11 with rows); 2 requirements have no row (link length chain; footprint 952 x 704) and 3 carry a clause gap (ruling 19 jackscrew r 205 not named in G-06 text; ruling 8 "no floor anchors"; ruling 9 "no plate").
- Plan lint (F-19): 171 rows, 0 problems (function `D:/Unleashed Robotics/_scratch/cutjig/m875_w2_merge/plan_lint.py`, run copy `D:/Unleashed Robotics/_scratch/cutjig/m875_w3_plan_review_se/plan_lint.py`). The extension in finding 21 reports 26 problems on the plan as written.

## 1. Coverage matrix

Row IDs are the plan's. "No row owed" gives the reason.

### 1a. Quinn rulings 1 to 20

| Ruling | Requirement | Plan rows | Status |
|---|---|---|---|
| 1 | Sean owns detailed design; sizes are envelopes | G-05 (cites it) | Authority statement; no row owed |
| 2 | Package (DOCX, `jig3d_start.FCStd`) | G-05, C-01 read Quinn's solids | Input; no row owed |
| 3 | Columns at R, azimuths 150 / 30 / 270; tie ring; jack screws r 205 | G-06, G-16, Y-09, Pinned values | Covered. R 290 and r_out 326 are superseded (R 311, r 347, DN 63 (a)); G-06 text omits the jackscrew axis (the test covers it: `test_W1`, `axis_r` = `jackscrew.pitch_radius`). FIX 19 |
| 4 | Six uncut 1200 rails, two per column, no cut | G-03, S-06, K-04 | Covered |
| 5 | Brackets, stroke 625, capture 500, 300 print limit | S-01 to S-05, S-09, S-10, S-11, G-22 | Covered; "about 300" tested by arithmetic (A-4) |
| 6 | One block per carriage, 6 used, 2 spare, none bought | S-07 | Covered |
| 7 | Frame stiffness CLOSED | none | Exclusion; no row |
| 8 | Free-standing base, plywood, no floor anchors | T-05, R-12, G-03; pin `bolt_down.count` 0 | Star is void (DN 63 (c)). "No floor anchors" held only by two P15 pins; NOTE 4 |
| 9 | Receiver and collets, no steel under the core, open bottom, L 3 to 4 x, script-generated, compressive core | R-10, R-11, G-23, G-26 to G-30, Y-11, Pinned values (L 112) | Covered. "No plate" held only by pin `base.plate_thickness` 0.0; NOTE 4 |
| 10 | No qualification testing | F-19 (hardware-word lint) | Exclusion; no row owed |
| 11 | Minimise welding; list each with reason | T-08, R-13 | Covered |
| 12 | Printed by default, 300 per axis, share by part count | G-22, P-01 to P-13, R-13, P-10 | Covered |
| 13 | Questions to Quinn rare | none | Exclusion; no row |
| 14 | Spare extrusion 1 x 600, 5 x 455 | none | Permission, not a requirement; no row owed |
| 15 | Drill and top end (background) | G-21 (NEMA 17 frame), G-24 (W) | Context; no row owed |
| 16 | Run checks on what changed; full pytest at 8.8 | F-18 (close reports rows) | Process; no row owed |
| 17 | No cutting of 8020; whole stock | G-03, G-04, K-01, K-02, K-03, K-06, K-07 | Covered |
| 18 | Reference 8020 bracket v2 | K-06 (`test_B4`), K-08 | Superseded: t_joints are bought stock hardware (DN 63 (i)); no printed 8020 joint bracket exists; no row owed |
| 19 | Lift stack at r 205; stop sleeve 11.68 | G-06 (via `test_W1`), C-05, C-02 | r 205 covered, text gap (FIX 19). The 11.68 sleeve has no key and the sleeve is void (DN 63 (f)); no row owed |
| 20 | Process repair: four items | F-01 to F-14, Y-10, Y-11, C-11 (CAD); F-18, F-19 (one plan); F-16, F-17 (bookends); O-01 to O-27, T-01 to T-14 (release TDD) | Covered |

### 1b. Detail 8.6 deliverables

| Deliverable | Plan rows | Status |
|---|---|---|
| 8.6.1 six rails 1200 uncut, both blocks on rails with end margin | G-03, S-06, S-04 | Covered; min margin leaf absent (FIX 10) |
| 8.6.1 brackets, offsets, <= 300 per axis | S-05, G-22 | Covered |
| 8.6.1 pose report (block position, end margin, block gap, stroke, capture) | S-04, S-09, S-10, S-01 | Covered |
| 8.6.1 lift stack clears both carriage paths at g_min 10 | C-02, C-03, C-05 | RED-expected after FIX 4 (36 pairs) |
| 8.6.1 params keys and write-back | Y-01, Y-03, Y-05, Y-13 | Covered |
| 8.6.2 install core, park rule | C-08, S-02 | Covered |
| 8.6.2 link rods engage (cut length, gap 742) | G-15 covers the socket bore only | No row for the length chain. FIX 19 |
| 8.6.2 Topologist clashes R1 to R6 | G-13 (R1; text gap FIX 14), G-11 (R2, R5), G-09 (R3), G-10 (R6); R4 void | Covered |
| 8.6.2 print orientation S4, S5, S6 | P-02, P-13 | Covered |
| 8.6.2 a/b/c handedness | G-17, G-18 | Covered |
| 8.6.2 capture lift rating | R-09 | Covered; record name differs (FIX 6) |
| 8.6.2 cleat joint, crush sleeves | G-14, R-01, G-07 | Covered |
| 8.6.2 ligament, stop face | G-12, C-07 | Covered |
| 8.6.2 D5 B keys, re-pin lines | Y-13 | Covered |
| 8.6.2 coaxiality entry [3] | Y-08 | Covered |
| 8.6.2 smaller items (gusset sleeve, locknut M10 x 0.75, 4 x M3 x 36 standoffs) | K-10 (counts from proxies) | Standoff and locknut quantities have no row. NOTE 5 |
| 8.6.2 suite edits W4 zone filter, head proxies | G-07, G-08 | Covered |
| 8.6.2 renders R-1 to R-7 | C-12 | MANUAL, no written rubric; finding 20 |
| 8.6.2 ASSEMBLY.md ICD rows | Y-06 | Covered |
| 8.6.3 make method and reason per metal part | R-13, P-01, T-08 | Covered |
| 8.6.3 rate each converted part once | R-01 | Covered |
| 8.6.4 rebuild reproduces the records | Y-11 | Covered |
| 8.6.4 cross-review, gate to Sean | C-12; operational (A.4 step 2) | Process; no row owed |

### 1c. Detail 8.7 items

| Item | Plan rows | Status |
|---|---|---|
| 8.7.1 every built part in the BOM | K-09 | Covered |
| 8.7.1 cut list stock and cuts only, no rail rows; fits stock | K-01, K-02, K-03, K-04, K-07 | Covered |
| 8.7.1 printed part: orientation, bbox, mass | P-01, P-02, P-03, P-05 | Covered |
| 8.7.1 printed share by part count | P-10 | Covered |
| 8.7.1 every drilled member has a template | T-02 to T-07, G-17, G-18 | Covered |
| 8.7.1 weld with reason | T-08 | Covered |
| 8.7.2 tables: BOM, cut list, print list, drilling templates, weld list | K, P, T families | Covered |
| 8.7.2 assembly order, load and unload under lead-only hold | O-01 to O-21 | Covered |
| 8.7.2 cable route to the box beside foot c | O-18, O-19 | Covered |
| 8.7.2 descent pads shimmed coplanar | O-20 | Covered |
| 8.7 block-out r3 replaces r2 | none | Housekeeping in `docs/blockout/`; no row owed (NOTE 7) |

### 1d. Ruling 20 process items

| Item | Rows | Status |
|---|---|---|
| CAD per LLM-PLM: finder, preflight, PartDesign FCStd per part, assembly FCStd | F-01 to F-09, F-11, F-12, F-14, Y-10, Y-11, C-11 | Covered; F-05 baseline now 6 of 34 FCStd present (pilot) |
| One test plan | F-18, F-19, Id map | Covered |
| Manager bookends, accumulator | F-16, F-17 | Covered |
| Shop release under TDD | O-01 to O-27, T-01 to T-14 | Covered |
| (P-5) evidence in the repo | F-15 | Covered |

Requirements with no row: link length chain (pipe cut 722.0 + 2 x socket depth 35 = ring gap 742 less sockets; FIX 19) and the plan footprint of the T frame (`icd.footprint_x` 952.0, `icd.footprint_y` 704.0; FIX 17). Rows owed in the pending-S-4 case: min margin leaves (FIX 10).

## 2. Red-first state

### 2a. Rows by Baseline

| Section | Rows | PASS-invariant as written | RED-expected | n.a. | PASS after FIX 1, 2, 4 | RED after | n.a. after |
|---|---|---|---|---|---|---|---|
| Y | 13 | 6 | 7 | 0 | 6 | 7 | 0 |
| G | 32 | 22 | 10 | 0 | 20 | 10 | 2 |
| C | 13 | 5 | 8 | 0 | 2 | 10 | 1 |
| S | 11 | 7 | 4 | 0 | 6 | 4 | 1 |
| R | 15 | 9 | 6 | 0 | 8 | 6 | 1 |
| P | 13 | 9 | 3 | 1 | 5 | 6 | 2 |
| K | 14 | 10 | 4 | 0 | 4 | 10 | 0 |
| T | 14 | 12 | 1 | 1 | 8 | 5 | 1 |
| O | 27 | 8 | 13 | 6 | 3 | 18 | 6 |
| F | 19 | 4 | 14 | 1 | 2 | 16 | 1 |
| Total | 171 | 92 | 70 | 9 | 64 | 92 | 15 |

Counted with the lint's own cell parser over the 171 six-cell rows.

### 2b. PASS-invariant rows that are not green now (FIX 1)

The plan defines RED-expected as "fails or its file is absent now". 20 rows read PASS-invariant "(predicted)" on tests that do not exist: P-07, P-08, P-11, K-03, K-06, K-10, K-11, K-14, K-15, T-04, T-11, T-12, T-13, O-12, O-15, O-16, O-19, O-21, F-04, F-19. Rule: RED-expected, test absent.

### 2c. PASS-invariant rows on Step 3 to 7 caches (FIX 2, 3)

Six PASS rows carry the stale-input note: G-30, G-31, C-13, S-12, R-15, P-13. Their evidence is `results/probes/*.json` dated 2026-11-24 19:47 (59 files; all the Step 3 to 7 jsons, uniform mtime). Rule: n.a. (unrun on 8.x input) until the re-pointed probe runs. G-28 and G-29 already read RED-expected.

Cluster rulings for the 240 stale keep ids (`step8.75_se_idmap.json`):

| Cluster | Ids | Rows | Ruling | Reason |
|---|---|---|---|---|
| A1, A1a pair matrix, A3e holder above floor, A3h skirt above floor, F2 core in collet, F3 sweep | 72 | C-13 | RE-POINT | One new probe, `tests/probes/probe_step8_stand_poses.py`, builds R / Kd1 / Kmax x 7 sizes from `output/step8/{stand_receiver, holder, collet, wingnut, washer}.step` plus the core, and writes `results/probes/step8_stand_<pose>_<size>.json`. The Step 7 pose FCStds carry `base`, `nut`, `frame`, `bracket`, `tnut`, `cutter` objects; four of those parts are void and `base` and `nut` are not the 8.x stand_receiver and wingnut |
| A3i engaged thread, F6 stroke gap, T4 thread engagement, T5 clamp range, F4 exposed core, G1 nut stop travel | 36 | S-12 | RE-POINT, RED-expected | Same probe. The 8.x wingnut feature list reads "thread as root bore (helix at the production pass)": no helix exists, so engagement and travel read RED until the production pass builds it |
| C1 validity, C3 bore, C4 invariants, C5 slits, C6 wall, C7 topology, C8 coverage, C9a, C9b, C12 markers, C14 clamped slit | 53 | G-28, R-15, S-12 | RE-POINT | `probe_step8_parts.py` records the same datums for `collet_<tag>` (valid, solids, bore, slits, `wall_min_cone_top`, topology, markers) and the tests read `step8_parts.json`. The requirements describe the shipping collet |
| C11 chamfer and lip | 7 | G-27 | RE-POINT | Reads regenerated collets after the D-2 rebuild; RED until then |
| A3a cone half-angle (7), A3c core offset (2), A3f clamped tilt (2), F1 collet seat fit (7) | 18 | G-30 | RE-POINT | Collet and stand datums from the stand-pose probe |
| A3b built fits (key pin, spigot) | 1 | G-30 | REWRITE | The spigot and plate are void with the base plate; the key pin remains. New id: holder key vs `receiver.key_slot_width` on the 8.x STEPs (NOTE 1: holder record `key_width` 11.56 against params 11.75) |
| T9 register tilt | 1 | G-30 | RETIRE | Triage T-155: new only if Sean keeps the register tilt rule; no ruling or DN names it |
| HD5 jacking holes, HD6 hard stop face | 2 | G-31 | RE-POINT | Reads the holder STEP holes and faces; the 8.x holder lists "4 x M6 inserts" (NOTE 9) |
| T8 no down-facing flank under 45 deg | 1 | P-13 | RE-POINT | Profile read from `wingnut.step` (NEW test, same control) |
| T1a, T1b, T1c, T3 chirality and flank gap | 4 | G-29 | RETIRE | Read `thread.json` of the Step 3 receiver and nut. G-29's NEW wingnut tests replace them; their synthetic controls stay |
| G2 planted states WS1 to WS11 and WS table, G3, G5, G6, G7 | 43 | C-13 | RETIRE | The WS harness proves the Step 7 pose gates against eleven planted Step 7 states (`ws0.json` to `ws11.json`). The re-pointed probe carries per-measure good and bad controls (probe header, MEASURE DEFINITIONS); rebuilding eleven planted states on 8.x parts duplicates them |
| C10a refusal above the envelope | 1 | Y-12 | KEEP | Params-only; confirm at 8.75.10 that it reads no json |
| common-guard shifted partner | 1 | C-09 | KEEP | Synthetic control; rerun `probe_common_guard.py` (triage B, T-142) |

Totals: RE-POINT 189, RETIRE 48, REWRITE 1, KEEP 2 = 240.

Add one control to P-11 so a stale probe cannot return: every `results/probes/*.json` that a PASS row cites is newer than the newest STEP and `params.yaml` it describes (FIX 2).

## 3. Controls

15 or more numeric gate families spot-checked by reading the test or the function and, where cheap, running it. Runs from the venv (TMP and TEMP on D:); logs in `D:/Unleashed Robotics/_scratch/cutjig/m875_w3_plan_review_se/` (`ctrl_run1.log`, `boundary.py`).

| # | Family (rows) | Control read or run | Fires? | Finding |
|---|---|---|---|---|
| 1 | Ratings (R-01, R-05, R-07, R-08, R-11, R-12) | `test_control_rating_fires`: capacity 199 against 2.0 x 100 fires; load 90, unit, missing field fire. Function at capacity exactly 200.0 reads clean | yes | Zero in the test is 250 (2.5 x); the plan's "exactly 2.0 x load" zero is a NEW case |
| 2 | Print fit (G-22, P-03) | `test_control_print_volume_fires`: 301 fires, empty record reads ABSENT. Function: 300.0 reads clean, 300.1 fires | yes | Plan names 300.0 / 300.1; the test plants 301. Boundary pair is NEW |
| 3 | Stroke (S-01) | `stroke_capture_errors`: rail top 1850.39 (room 625.00) reads clean; 1850.34 (624.95) and 1850.29 (624.90) fire | yes | Named control test plants 40 mm and 60 mm; 624.90 is a NEW case |
| 4 | Capture (S-03) | block_zc 1694.69 (room 500.00) clean; 1694.74 (500.05) clean; 1694.64 (499.95) clean; 1694.59 (499.90) fires | yes, downward only | Plan's "block 0.1 higher" does not fire (FIX 9) |
| 5 | Block margin (S-04) | `test_control_block_margin_stroke_and_position_fire`: rail 40 short and block below rail bottom fire; margin 5.00 and 0 pass | yes | No leaf for a positive minimum (FIX 10) |
| 6 | Clearance (C-02) | `test_control_clearance_good_passes_planted_bad_fires`: 9.9 fires, absent fires. Function: 10.0 clean | yes | Zero in the test is 12.0; 10.0 holds (matches the plan) |
| 7 | Swept gap (C-03) | `test_control_sweep_gap_deflection_and_absent_pair_fire`: 9.4 fires, 9.6 passes, absent fires. Function: 9.5 clean, 8.0 fires | yes | Control is sound. The tests (`test_S1` to `test_S3`) read wanted-pair lists only; the 36 pairs at 6.00 to 8.00 sit in no list, so the suite is green while the row text ("every sweep pair") is false (FIX 4) |
| 8 | Envelope (G-05) | `test_control_envelope_good_passes_planted_bad_fires`: +5 mm on xmax fires | yes | |
| 9 | Placement (G-06) | `test_control_placement_eq_le_ge_fire`: eq, le, ge each fire | yes | |
| 10 | Whole stock, rails (G-03, S-06) | `test_control_whole_stock_cut_and_missing_length_fire`, `test_control_rail_set_good_passes_cut_short_and_same_side_fire` run; 14 selected controls in `test_step8_parts.py` passed in 2.6 s | yes | |
| 11 | Keep-out, rollup, socket, stub, hole pattern (G-20, G-24, G-15, G-02, G-07) | same 14-test run | yes | |
| 12 | release_check families (K-01, K-04, P-03, P-06, T-08, T-09, O-14) | `[cut_8020_shortened]`, `[rails_spares]`, `[bbox_over_300]`, `[hours_over_cap]`, `[weld_without_reason]`, `[grand_total_wrong]`, `[phrase_missing]`, `test_empty_release_red`: 14 passed in 18.2 s | yes | |
| 13 | Params (Y-01, Y-02, Y-07, Y-12, S-10) | `test_P8_known_bad_throat_100_fires`, `test_P6_icd_blank_field_fires`, `test_P7_control_wrong_label_fires`, `test_P23_control_planted_bound_fires`, `test_P24_control_bad_status_and_row_fire`, `test_P7_control_missing_row_fires`: 6 passed in 9.2 s | yes | |
| 14 | N5 (R-03) | Zero control arithmetic: 3 x 409.44 + 63.67 x 9.81 = 1852.92 reproduces the old 1852.90 within 0.05 N (0.02); live key recompute 3 x 402.61 + 63.668 x 9.81 = 1832.41 | zero yes | Known-bad "the live 1852.90" no longer exists: `stop.rated_load` reads 1832.41. Known-bad becomes a copy of params with 1852.90 (FIX 7) |
| 15 | Ratchet (Y-04) | Zero "live count 164" | no | Live count is 163 (Corrections 8; FIX 12) |
| 16 | Capture-lift gate (R-09) | Known-bad "the live JSON (no `capture_lift` key) fires" | no | The live JSON has `capture_lift_motor`; the gate does not read it (FIX 6) |
| 17 | Tower margin (P-12) | Zero "z 300.0 at minimum 0.0 passes; known-bad minimum 1.0 fires" | stale | Sean set the 1.0 margin; the minimum is now DECLARED (FIX 11) |
| 18 | G-27 (C11, C6) | `test_C11` asserts c to 0.01 against `collet_dims`: values 10.4028, 9.1528, 7.9028, 6.6528, 5.4028, 4.1528 for d 92.5 to 105 (run via `cad_helpers.collet_dims`); C6 asserts `wall >= min_wall` with no tolerance | n.a. | Knife-edge (finding 15) |

Plan controls that do not exist in the cited test: S-01 (624.9), S-03 (0.1), G-22 (300.1), R-01 (exact 2.0 x). Each is a NEW boundary case; FIX 9 states the values.

## 4. Pins and review ids

### 4a. Retire-pending-review table (120 pins)

Method: for each of the 113 key pins (P11 to P18) the key was searched in the five shipping builders (`receiver.py`, `collet_family.py`, `holder.py`, `nut.py`, `washer.py`, plus `step8lib.py`, `step8_ratings.py`, `pd_holder.py`, `pd_washer.py`, `step8pd.py`) and in the plan's six-cell rows and Pinned-values table. Result: the merge's covering row for 42 pins is G-02 (valid solid, mass above 0), which states no dimension; all 42 keys are consumed by a shipping builder, so the pin is the only place the number is held outside params. The merge keeps the 54 pins with no covering row; most of those keys feed Step 3 to 6 accessory builders that the plan itself retires (base, tray, plug, gauge, rest, caddy, bracket, stop pad). The merge's recommendation (RETIRE for the 42, KEEP for the 54) points the wrong way for both groups. Rulings:

| Group | Ids | Map says | Ruling | One-line reason |
|---|---|---|---|---|
| P11 receiver, thread, holder keys | 11 | RETIRE (G-02) | KEEP | `receiver.py` and `holder.py` consume them; values were re-pinned at 8.6.2 for L 112 (DN 63 (b)); G-02 states validity only. Add to Y-07 as covering row |
| P12 nut keys (washer pocket, arrow, tommy holes, dead turn, windows) | 10 | RETIRE (G-02) | KEEP | `nut.py` consumes them; they shape the shipping wingnut |
| P13 wingnut and witness keys (count, root, tip, thickness, edge radius, witness zone, scale, bands) | 9 | RETIRE (G-02) | KEEP | `nut.py` and `receiver.py` consume them; witness items wait on G-31 |
| P14 collet keys (relief, foot ring, core seat, notch width and depth, label height and depth, lip, colour) | 10 | RETIRE (G-02) | KEEP 9, RETIRE 1 | `collet_family.py` consumes them. `collet.bore_lip_radius` 1.0 is asserted by `test_C11` (G-27): redundant, RETIRE |
| P15 `caddy.socket_clear`, `caddy.socket_depth` | 2 | RETIRE (G-02) | RETIRE | Caddy is not in `release/bom.md` (triage T-148) |
| P12 `nut.tommy_bar_length`, `nut.release_marker`, `loads.nut_torque_abuse`, `loads.hand_force_bar` | 4 | KEEP (none) | RETIRE | Step 3 nut replaced by the wingnut (T-154); `hand_force_bar` x grip radius = 15 N m is asserted by `test_P18_tommy_bar_gives_15_nm` (R-15) |
| P12 `washer.retention` | 1 | KEEP | KEEP | Washer ships; press-pad text waits on the C-13 re-point |
| P13 `rest.*` (6) | 6 | KEEP | RETIRE | The steady rest is not among the 34 designs (plan retire list, line 589) |
| P13 `wingnut.wing_height`, `hand_clearance`, `sweep_clear_radius`, `turns_to_clamp`; `witness.step_per_family` | 5 | KEEP | KEEP | Wingnut and G-31 values with no other holder |
| P13 `access.key_sector_deg`, `key_arm_length`, `head_clear_radius` | 3 | KEEP | REWRITE | G-32 names the keys: state 60, 150, 25 in G-32, then retire the pins |
| P14 `collet.chamfer_lead_in` | 1 | KEEP | RETIRE | G-27 holds the rule and `test_C11` the seven values |
| P14 `collet.rim_notch_count`, `collet.label_text_format` | 2 | KEEP | RETIRE | `test_C12` (G-28) asserts notch count and label text per size |
| P14 `collet.chamfer_floor`, `collet.file_name_pattern`, `strength.tensile_design` | 3 | KEEP | KEEP | No other holder |
| P15 `base.plate_thickness` 0.0 | 1 | KEEP | KEEP | Only record of ruling 9 "no plate" |
| P15 `bolt_down.method`, `bolt_down.count` | 2 | KEEP | KEEP | Only record of ruling 8 "no floor anchors" |
| P15 `base.spigot_hole_dia`, `slot_width`, `slot_length`, `tray.*` (7), `gauge.*` (2), `bracket.face`, `bolt_down.floor_fastener`, `bolt_down.head_access` | 15 | KEEP | RETIRE | Base plate, tray, gauge, bracket and bolt-down parts are not among the 34 designs |
| P16 `hardware.tnut_thread`, `tnut_type`, `adjust_interface`, `tnut_fit_30series` | 4 | KEEP | REWRITE | K-11 names PZRT 3030 M6 and the declared fit; then retire |
| P16 `hardware.printed_bracket_file`, `slot_width`, `slot_pitch` | 3 | KEEP | RETIRE | `bom.md` has no printed bracket (B-1); K-08 covers |
| P17 `stop.pad_width`, `stop.pad_length` | 2 | KEEP | RETIRE | Step 4 stop pad replaced by `descent_pad` (Detail 8.6.3) |
| P17 `stop.collar_top_z_min`, `upper.load_clearance` | 2 | KEEP | KEEP | No other holder |
| P18 `stop.g_stop` 25 (DECLARED) | 1 | RETIRE (S-02) | KEEP | Declared input; no other holder |
| P18 `core.min_exposed`, `stop.collar_top_z`, `stop.height_z`, `icd.stop_height`, `stop.height_range`, `stop.start_z`, `upper.park_z`, `upper.park_stroke` | 8 | RETIRE (S-02) | RETIRE | DERIVED chain; the arithmetic tests (`test_P18_collar_top_recomputed_from_params`, `min_exposed_arithmetic`, `start_z_and_park_arithmetic`, `stop_height_is_park_minus_stroke`) assert it, and S-02 and the Pinned-values table state 322.84, 953.00, 630.16 |
| P18 `hardware.bracket_sku` | 1 | RETIRE (K-12) | RETIRE | K-06 and Appendix A state 8020-14089 |
| P18 `hardware.tnuts_per_bracket` | 1 | RETIRE (K-11) | RETIRE | K-11 sums from the key; the value 8 appears in the K-11 formula |
| P18 `hardware.tnut_sku`, `tnut_thread`, `tnut_fit_30series` | 3 | RETIRE (K-11) | REWRITE | Same as the P16 T-nut line |
| P19 rename guards (2), P20 merge guard (1) | 3 | KEEP | RETIRE | One-time guards; the rename and merge are done |
| P21 hand-written file text (7) | 7 | RETIRE (K-08) | RETIRE | The fixed text (29.2, printed-bracket measurement) contradicts K-08, which removes the printed-bracket paragraph |

Totals: KEEP 54, RETIRE 56, REWRITE 10 = 120.

CL-PIN value pins (113): 7 are redundant by value in a plan row or an arithmetic test (`stop.height_z`, `upper.park_z`, `upper.park_stroke`, `collet.bore_lip_radius`, `collet.chamfer_lead_in`, `hardware.tnuts_per_bracket`, `hardware.bracket_sku`). The other 106 hold the only copy of the number outside params; those stay Design-Note-governed. Y-07's text should say so (Old/New below).

### 4b. The 81 review ids

| Cluster | Ids | Ruling | One-line reason |
|---|---|---|---|
| G-02 pins | 42 | KEEP 39, RETIRE 3 | See 4a (P11 to P15 live keys; lip and 2 caddy keys retire) |
| S-02 pins | 9 | KEEP 1, RETIRE 8 | See 4a |
| K-12 pin | 1 | RETIRE | See 4a |
| K-11 pins | 4 | REWRITE 3, RETIRE 1 | See 4a |
| K-08 P21 | 7 | RETIRE | Contradicts K-08 |
| G-31 Step 6 marks: RC6 scale (2), HD7 tick (2), NT8 arrow area (1), witness ray cast (2), control tests (5), probes (2), jsons (4) | 18 | RETIRE | No ruling, Design Note or release table names a scale, tick, release arrow or witness line; the 8.x `stand_receiver`, `wingnut`, `holder` feature lists carry none ("glyphs and windows at the production pass"); `release/*.md` has 0 hits for witness, graduation, arrow, tick. A mark Sean wants becomes a NEW row on the 8.x STEP. HD5 and HD6 stay under G-31 (RE-POINT, section 2c) |

Total 81 = 42 + 9 + 1 + 4 + 7 + 18.

## 5. Triage dispositions

| Triage row | Id | Merge | Ruling | Mapped requirement |
|---|---|---|---|---|
| T-039 | `tests/test_assembly.py::test_P6b_frame_solids_644_by_608` | retire, G-03 | CONFIRM retire, with a G-05 clause | The test reads the Step 6 frame json (644 x 608). G-03 holds whole stock lengths (952, 644, 1540). No row asserts `icd.footprint_x` 952.0 and `icd.footprint_y` 704.0 on the 8.x STEP. Add the footprint clause to G-05 (FIX 17). The merge text "644 footprint" is wrong: footprint_y is 704.0, the stem length is 644 |
| T-047 | `test_step7_assembly::test_G1_...[frame_footprint_y]` | retire, G-05 | CONFIRM retire | Case compares the stale 608 with 683.43; the same G-05 clause replaces it |
| T-050 | `test_step7_fix_controls::test_P6b_frame_footprint_x_passes_good_and_fires_on_bad_control` | retire, G-03 | CONFIRM retire | Asserts 644 against 952; retire reason cites "the 12.4 star": write "the T frame (DN 63 (c))". Retire it in the same change as `test_params_bom.py` line 1015, which asserts the name `test_P6b_frame_solids_644_by_608` exists |

Triage text "keep; rename or retire per T-039" resolves as retire for all three.

## 6. Defects report items the plan must carry

| Item | Row | Baseline now | Baseline after review |
|---|---|---|---|
| Sweep coverage: five static parts, 36 pairs under g_min 10 | C-02, C-03 name the pairs (finding 4); C-05 carries coverage | C-02 PASS-invariant, C-03 PASS-invariant, C-05 RED-expected | C-02 RED-expected, C-03 RED-expected, C-05 RED-expected (probe fix landed, pytest completeness test absent) |
| `capture_lift_motor` NAMED_EXCEPTION SF 1.183 | R-09 (read by R-01) | RED-expected | RED-expected (record written; gate does not read it) |
| N5 descendants (4) and band text, test_P10 red | R-14 (names two of four; finding 8) | RED-expected | RED-expected; S-5 answered: re-roll to 1832.41, 282.5, 263.76, 29.92 |
| Drill ring bbox, lobes r 262, corners 265.04 | G-25, O-06 | RED-expected, PASS... n.a. | G-25 RED-expected (datums absent); O-06 text change (finding 16) |
| 17 stale registry rows | Y-09 | RED-expected | RED-expected; apply list is the Engineer's Item 5 Old/New block |
| Tower 300.0 | P-12, G-22, P-03 | RED-expected (P-12) | P-12 RED-expected until the skirt rebuild; minimum 1.0 DECLARED (S-3) |
| Capture 500.00 and lift block 5.00 under rail top | S-11, S-03, S-04 | RED-expected (S-11) | S-11 and S-04 RED-expected [PENDING S-4] |

## 7. Simplicity gate (up to 15)

| # | Row | Re-tests | Merge target |
|---|---|---|---|
| 1 | S-02 | `test_R3` per column, same inputs as S-01; stroke 630.16 equals park less stop height is `test_P18` | S-01 |
| 2 | S-05 | block centre offsets 55.7 and 200 are placement datums | S-04 (same `_bracket_datum` inputs) |
| 3 | R-05 | `test_W9` ids already in R-01 | R-01 (SFs as evidence) |
| 4 | R-11 | same | R-01 |
| 5 | R-12 | same | R-01 |
| 6 | P-02 | release_check C3 control family of P-01 | P-01 |
| 7 | P-05 | release_check C3 | P-01 |
| 8 | P-07 | volume / rate; P-06 already ties hours to the JSON | P-06 |
| 9 | P-08 | job hours sum to the print list total, the P-06 total | P-06 |
| 10 | K-02 | release_check C2 with K-01 | K-01 |
| 11 | K-14 | Standard cell on the Fasteners rows, same file and test as K-12 | K-12 |
| 12 | T-10 | every step has an hours row, same C7 as T-09 | T-09 |
| 13 | O-03 | unique ascending step numbers, same C6 as O-01 | O-01 |
| 14 | G-21 | NEMA frame leaves declared; params-only | Y-13 |
| 15 | C-12 | MANUAL "this looks like the design" with no written rubric: nobody can run it | Rubric into the row (a list of seven views, five poses, what each shows) or move to the Sean gate and drop the row |

Rows 1 to 14 merge: 171 becomes 157. IDs stay in the Merges table; the lint accepts them as references.

## 8. Plan lint

`plan_lint.py` on the plan as written: `rows 171 problems 0`. The lint checks six cells, unique ID, Source location, allowed Baseline, backticked AUTO file existence, controls named in the row or the section, hardware words, UNVERIFIED tags. Gaps it misses (measured with `plan_lint2.py`): 20 PASS-invariant rows on NEW tests and 6 on stale input (26 problems, finding 21); the control check passes when the ID appears anywhere in a section's non-row lines; AUTO file names without backticks are not checked (all 30 such names exist). All AUTO `test_*` function names in Method cells resolve to definitions in `tests/*.py` and `release/release_check.py`.

## 9. G-27 flag

Chamfer rule (params `collet.chamfer_lead_in`): c = min(wall - `collet.min_wall`, 10.5). Run through `cad_helpers.collet_dims`: c = 10.5000, 10.4028, 9.1528, 7.9028, 6.6528, 5.4028, 4.1528 for d 90 to 105. For d 92.5 to 105 the rule is c = wall - 1.2, so the top wall after the chamfer is `collet.min_wall` 1.2 exactly on six of seven sizes (d 90 is capped at 10.5 and keeps a margin). The row measures, through C6, `wall_min_cone_top` (minimum radial wall over probe sample heights above z 3 on the regenerated solid) against `collet.min_wall`, with `wall >= min_wall` and no tolerance (`tests/cad_helpers.py` line 292). Verdict: the row as written can pass or fail on measurement noise at 1.2 +/- 0.001 on six sizes; the triage reading of 1.2 at d100 is the bound. The OPEN flag becomes a decision for Sean, one line: accept a 1.2 mm top wall with zero margin on six sizes, or set the rule to wall - 1.4. Change in FIX 15.

## 10. Findings

BLOCK: none.

1. FIX. 20 rows read PASS-invariant "(predicted)" on tests that do not exist (P-07, P-08, P-11, K-03, K-06, K-10, K-11, K-14, K-15, T-04, T-11, T-12, T-13, O-12, O-15, O-16, O-19, O-21, F-04, F-19). Change Baseline to RED-expected (test absent; reads PASS when written). Counts in section 2a.
2. FIX. 6 rows read PASS-invariant on 2026-11-24 json (G-30, G-31, C-13, S-12, R-15, P-13). Change Baseline to n.a. (unrun on 8.x input). Add to P-11: every probe json a PASS row cites is newer than the newest STEP and `params.yaml`.
3. FIX. The 240 stale keep ids: apply the cluster table in section 2c to `step8.75_se_idmap.json` (189 RE-POINT, 48 RETIRE, 1 REWRITE, 2 KEEP) and to G-28, G-29, G-30, G-31, C-13, S-12, R-15 text: the Method names the new probe `probe_step8_stand_poses.py`, G-29 drops T1a, T1b, T1c, T3 from AUTO, C-13 drops the WS list.
4. FIX. C-02 and C-03 as written cannot pass: C-03 says every sweep pair is at least 10 and `step8_sweep.json` holds 36 under it. Sean accepted S-1 and S-2 (DN 63 (n)). Both rows become RED-expected with the 36 pairs as named exceptions, each pinned at its measured least gap (Old/New below). `sweep_errors` iterates all pairs, so a 37th pair under 9.5 fires.
5. FIX. C-05 and A-11: update to the built sweep (574 pairs, 18 static and 120 moving ids, `coverage_errors` in the probe, SWEEP_OK 988 s). The pytest completeness test stays NEW. Add the 18 new static ids to `SWEEP_PARTS` in `tests/test_step8_parts.py` so `_sweep_data` compares the sweep's mtime with their STEPs.
6. FIX. R-09, R-01, A-12: entry name `capture_lift_motor`; fields as written by `ratings_capture_lift`; the gate reads `status == "NAMED_EXCEPTION"` by name (Old/New below). Baseline RED-expected (record written, gate unextended).
7. FIX. Ratings numbers: R-02 2.043, R-06 2.043 / 2.312, R-07 4.689, R-11 3.820, A-10; R-03 Baseline RED-expected (test absent; params already 1832.41), known-bad becomes a params copy at 1852.90 (Old/New below).
8. FIX. R-14 names four descendants and the band text; add `test_P10_stop_ownership_upper_assembly` to R-14 and remove it from Y-08 (it fails today; Y-08 reads PASS-invariant). Y-07's `ICD_FROZEN` pin `icd.stop_rating` 1852.90 (tests/test_params_bom.py:357) re-pins to 1832.41 under DN 63 (n) S-5.
9. FIX. S-03 known-bad direction (0.1 lower, not higher); S-01 and S-03 boundary controls are NEW cases with the values in Old/New.
10. FIX. S-04 and S-11 [PENDING S-4]: the minimum margins read NEW leaves, not literals (`guide.capture_margin_min`, `guide.rail_end_margin_min`; the defects report's `guide.rail_end_margin` does not exist). The options with numbers are in S-11 Old/New. No row text depends on the pick except the leaf values.
11. FIX. P-12, G-22, P-03, Pinned values: Sean's S-3 sets `tower.skirt` 17.5, `tower.height_total` 299.0, margin 1.0. P-12 minimum margin 1.0 DECLARED. P-06 reruns after the tower rebuild (shorter by 1 mm).
12. FIX. Y-03 and Y-04 counts: 43 DERIVED leaves with `expr`; ratchet ceiling 163.
13. FIX. Correct Corrections row 7 (`jackscrew.angle` exists as [90, 210, 330]) and point Y-09's apply list at the Engineer's 17 Old/New block (`step8.75_engineer_defects.md` Item 5). Y-09's count "17 today" holds.
14. FIX. Four rows carry ids their requirement text does not state: G-13 (`test_M4` top guide to home switch), G-08 (`test_M9` stabilizer to camera mount), K-06 (`test_B4` t_joints bought and absent from the print plan), S-02 (`test_P18_collar_top_recomputed_from_params`, `min_exposed_arithmetic`, `start_z_and_park_arithmetic`, `clamped_range_and_step`, `test_P6c_working_stroke_per_core_class`). Add each to the row's Requirement and Method.
15. FIX. G-27: add the C6 tolerance and the decision for Sean (section 9).
16. FIX. G-25 and O-06: lobe corners reach r 265.036; `release/assembly_order.md` line 4 states "reaches r 262" (lobe axis). Old/New below.
17. FIX. G-05 gets the footprint clause (T-039, T-047, T-050 rulings, section 5); the retire list entries for T-050 change "12.4 star" to "T frame".
18. FIX. Apply section 4 rulings to the retire-pending table in the plan (Recommendation column per group) and to the map: pins KEEP 54, RETIRE 56, REWRITE 10; the 18 Step 6 mark ids RETIRE.
19. FIX. Rows owed: G-15 link length chain; G-06 jackscrew axis r 205 in the text; K-06 and O-16 "no floor anchor, no steel plate under the core" word scan. Old/New below.
20. FIX. Merge 14 rows (section 7) and give C-12 a written rubric or drop it.
21. FIX. Extend the F-19 lint with the two checks of `plan_lint2.py` and set F-19 Baseline to RED-expected until `tests/test_plan_lint.py` exists. Zero control: the plan after FIX 1 and 2; known-bad: the plan as reviewed (26 problems).

NOTE 1. The 8.x `holder` record has `key_width` 11.56 against params `holder.key_width` 11.75 (pinned, P11) and `receiver.key_slot_width` 12. Clearance 0.22 against the ASSEMBLY.md 0.125. The REWRITE of A3b (holder key vs slot on the STEP) closes it.
NOTE 2. DN 63 (k) line "drill ring OD 460 x 12" means the disc; the part bbox is 493.8 x 492.0. DN 63 (f) "SF 2.40" is stale (2.043).
NOTE 3. The 8.x wingnut has no thread helix ("at the production pass"). Thread rows G-29, S-12 read RED until it exists; the plan's G-29 already says RED-expected.
NOTE 4. Rulings 8 ("no floor anchors") and 9 ("no plate") are held only by pins (`bolt_down.count` 0, `base.plate_thickness` 0.0). FIX 19 moves them into word-scan rows; until then the pins stay.
NOTE 5. 8.6.2 "smaller items": `K-10` counts fasteners from head proxies; the 4 x M3 x 36 standoffs and the 3 x M10 x 0.75 jackscrew locknuts are not in its list. Add them to K-10 (`bom.md` Fasteners rows).
NOTE 6. Existing control tests place their zero at a comfortable value (rating 250 against 200, print 119.4, clearance 12.0). The functions hold at the boundary (checked); the boundary cases belong in the NEW tests.
NOTE 7. Block-out r3 replaces r2 (Detail 8.7): housekeeping, no test.
NOTE 8. F-05 baseline text "0 FCStd" is stale: 6 FCStd exist after the pilot.
NOTE 9. The 8.x holder lists "4 x M6 inserts"; HD5 forbids jacking holes on the flange annulus. The re-pointed HD5 reads the insert positions.
NOTE 10. Run-time: not measured. 413+ controls in the old suites; the plan's own 171 rows add controls; the --fast tier from Step 1.4 stays the daily run.

## 11. Old/New lines for each row to change

Row cells quoted are the Requirement, Method, Evidence or Baseline text. "Old" is the text in the plan; "New" replaces it.

FIX 1 (20 rows, same pattern; P-07 shown):
```
Old: | PASS-invariant (predicted; measured by hand at plan time: 10 of 10 groups within 0.06 h, one-collet 241.64 vs 241.6) |
New: | RED-expected (test absent; reads PASS when written at 8.75.10; measured by hand at plan time: 10 of 10 groups within 0.06 h, one-collet 241.64 vs 241.6) |
```
Rows with the same edit to Baseline: P-08, P-11, K-03, K-06, K-10, K-11, K-14, K-15, T-04, T-11, T-12, T-13, O-12, O-15, O-16, O-19, O-21, F-04, F-19 (F-19 text in FIX 21).

FIX 2:
```
Old (C-13): | PASS-invariant (on 2026-11-24 json of the Step 7 build, a stale input; rerun at 8.75.10) |
New (C-13): | n.a. (unrun on 8.x input; the 2026-11-24 json describes the Step 7 build; re-pointed to `probe_step8_stand_poses.py` at 8.75.10) |
Old (G-30): | PASS-invariant (on 2026-11-24 json, a stale input; rerun at 8.75.10) |
New (G-30): | n.a. (unrun on 8.x input; stand-pose probe and collet datums at 8.75.10) |
Old (G-31): | PASS-invariant (HD5, HD6 on a stale input) |
New (G-31): | n.a. (HD5, HD6 unrun on 8.x input; the 18 mark ids retire) |
Old (S-12): | PASS-invariant (on 2026-11-24 json, a stale input) |
New (S-12): | n.a. (unrun on 8.x input; thread cases RED until the wingnut helix exists) |
Old (R-15): | PASS-invariant (on 2026-11-24 json; the control rewrite is RED until T-150) |
New (R-15): | n.a. (unrun on 8.x input; the control rewrite is RED until T-150) |
Old (P-13): | PASS-invariant (on the stale Step 3 thread; rerun on the wingnut) |
New (P-13): | n.a. (unrun on 8.x input; reads the wingnut STEP profile at 8.75.10) |
Old (P-11 Requirement): | The probe results/probes/step8_parts.json is newer than every output/step8/*.step it describes, so print_bbox and mass come from the current STEP |
New (P-11 Requirement): | Every results/probes/*.json that a PASS row cites is newer than every output/step8/*.step and than params.yaml it describes (step8_parts.json first: print_bbox and mass come from the current STEP) |
```

FIX 4:
```
Old (C-03 Requirement): | Swept gap: for every sweep pair the minimum over dz -500 to +135.16 is at least 10 (0.5 deflection allowance included); the sweep steps at 10 mm coarse and 1 mm fine |
New (C-03 Requirement): | Swept gap: for every sweep pair (574) the minimum over dz -500 to +135.16 is at least 10 less the 0.5 deflection, except 36 named exceptions accepted by Sean (DN 63 (n) S-1, S-2), each pinned at its measured least gap less 0.5: 12 pairs `anchor_block_x` and `anchor_cover_x` with `head_botbracket_x_0`, `_1` at 6.00 (dz -40 to -91); 12 pairs with `_2`, `_3` at 6.946; 3 pairs `jackscrew_x` with `drill_ring` at 7.50 (dz -500, -390); 9 pairs `jackscrew_x` with `head_nutscrew_x_0` to `_2` at 8.00; the sweep steps at 10 mm coarse and 1 mm fine |
Old (C-03 Method): | AUTO `test_S1_...`, `test_S2_...`, `test_S3_...`; `test_control_sweep_gap_deflection_and_absent_pair_fire` |
New (C-03 Method): | AUTO `test_S1_...`, `test_S2_...`, `test_S3_...`; NEW all-pairs test over `step8_sweep.json` with the exception table (zero control: the 574 pairs as built read clean; known-bad control: a 37th pair at 9.0, and one exception pair at 5.4, each fire); `test_control_sweep_gap_deflection_and_absent_pair_fire` |
Old (C-03 Baseline): | PASS-invariant |
New (C-03 Baseline): | RED-expected (the all-pairs test and exception table are absent; the existing three tests read wanted-pair lists) |
Old (C-02 Requirement): | Static gap: every probed non-mate pair is at least `layout.g_min` 10 at all five poses |
New (C-02 Requirement): | Static gap: every probed non-mate pair is at least `layout.g_min` 10 at all five poses, except the C-03 named exceptions at their poses (jackscrew_x with drill_ring reads 7.50 at capture_end dz -500) |
Old (C-02 Baseline): | PASS-invariant |
New (C-02 Baseline): | RED-expected (exception table absent; jackscrew_x pairs are not in the W2 neighbour lists) |
```

FIX 5:
```
Old (C-05 Method tail): | `step8_sweep.json` omits anchor_block, liftmotor, top_guide, jackscrew and tower today: a build defect the Engineer fixes in 8.75 (sweep probe), then the row goes green |
New (C-05 Method tail): | `step8_sweep.json` (574 pairs, SWEEP_OK, 988 s) carries the 18 static and 120 moving ids; `coverage_errors` in `probe_step8_sweep.py` fires on a dropped id (zero control logged `COVERAGE_OK`); the pytest completeness test is NEW |
```

FIX 6:
```
Old (R-09): | ... `results/step8_ratings.json` carries a `capture_lift` entry ... flag `exception: true` against `rating.sf_min` 2.0, acceptance reference "DN 62 (d), Sean 2026-12-08", ...
New (R-09): | ... `results/step8_ratings.json` carries a `capture_lift_motor` entry (`ratings_capture_lift`): demand 0.3549 N m, capacity 0.42, SF 1.183, `status: "NAMED_EXCEPTION"`, `meets_sf_min: false`, `sf_min` 2.0, `acceptance: "Sean, DN 62 (d)"`, `grease_rule` (KP2K-30, relube 500 cycles), `rapid_cap_rpm` 450 (0.39 N m) ... The R-01 loop reads entries with `status == "NAMED_EXCEPTION"` by name and fails a blank `acceptance` or `grease_rule`
Old (R-09 known-bad): | the live JSON (no `capture_lift` key) fires; acceptance reference blanked fires; mu 0.20 gives demand 0.436 above 0.42 and fires
New (R-09 known-bad): | `status` removed fires; `acceptance` blanked fires; `grease_rule` blanked fires; mu 0.20 gives demand 0.436 above 0.42 and fires
Old (R-09 Baseline): | RED-expected (build defect 3b)
New (R-09 Baseline): | RED-expected (record written 2026-12-09; the gate loop `RATINGS_DUE` does not read it)
Old (R-01): | `capture_lift` (R-09) is a 15th entry
New (R-01): | `capture_lift_motor` (R-09) is a 15th entry
Old (A-12 Reading): | `results/step8_ratings.json` has 14 ids; none is the capture lift.
New (A-12 Reading): | `results/step8_ratings.json` has 14 rated ids and `capture_lift_motor` (NAMED_EXCEPTION, SF 1.183) since 2026-12-09.
```

FIX 7:
```
Old (R-02): | (2.049, column_foot)
New (R-02): | (2.043, column_foot and foot_saddle_a)
Old (R-06): | foot SF 2.049 and cleat SF 2.286 reach 2.0
New (R-06): | foot SF 2.043 and cleat SF 2.312 reach 2.0 (ratings file at N5 1832.41)
Old (R-07): | (arm bar bending 8591.5 N governs, SF 4.637)
New (R-07): | (arm bar bending 8591.5 N governs, SF 4.689)
Old (R-11): | SF 3.778 (collet ledge shear), 6.51 (key bearing)
New (R-11): | SF 3.820 (collet ledge shear), 6.51 (key bearing)
Old (R-11 control row): | SF 3.778 and 6.51 as stored
New (R-11 control row): | SF 3.820 and 6.51 as stored
Old (R-03 Baseline): | RED-expected (build defect 3c)
New (R-03 Baseline): | RED-expected (test absent; `stop.rated_load` already reads 1832.41, DERIVED with `expr`)
Old (R-03 known-bad): | known-bad control: the live 1852.90 against the recompute (gap 20.5 N)
New (R-03 known-bad): | known-bad control: a copy of params with `stop.rated_load` 1852.90 against the recompute (gap 20.5 N)
Old (A-10 Reading): | SF 2.049 (skins only, 4 perimeters x 0.45). The 8.6 close cites 2.049. DN 63 (f) is stale
New (A-10 Reading): | SF 2.043 after the N5 re-roll (2.049 at N5 1852.90; skins only, 4 perimeters x 0.45). DN 63 (f) is stale
```

FIX 8:
```
Old (R-14 Requirement): | ... `icd.column_foot_moment`, `descent.cleat_moment`; after R-03 each is rerun and the stored loads equal the new N5 (1832.4 N)
New (R-14 Requirement): | ... `icd.stop_rating` (1832.41), `icd.column_foot_moment` (282.5 N m), `descent.cleat_moment` (263.76), `descent.post_tip_moment` (29.92) and the `upper.metal_stop` band text (610.80 to 1832.41 N); each equals its recompute from the live `stop.rated_load` [DN 63 (n) S-5, Sean 2026-12-09]; `test_P10_stop_ownership_upper_assembly` (tests/test_params_bom.py:433, red today) passes after the text edit
Old (R-14 Method): | AUTO NEW (each stored N5 load against the recompute; ...)
New (R-14 Method): | AUTO `test_P10_stop_ownership_upper_assembly`; AUTO NEW (each stored N5 load against the recompute; ...); the pin `icd.stop_rating` 1852.90 in `tests/test_params_bom.py:357` re-pins to 1832.41 under DN 63 (n)
Old (Y-08 Method): | AUTO `test_P10_coaxiality_chain_sums_inside_budget`
New (Y-08 Method): | AUTO `test_P10_coaxiality_chain_sums_inside_budget` (`test_P10_stop_ownership_upper_assembly` moves to R-14)
Old (Y-07 Requirement): | Every ICD key exists in params with source and status; frozen values match `ICD_FROZEN`
New (Y-07 Requirement): | Every ICD key exists in params with source and status; frozen values match `ICD_FROZEN` (`icd.stop_rating` re-pinned to 1832.41, DN 63 (n)); the P11 to P18 value pins kept in section 4 of the plan review are the executable form of the Pinned-values table for keys the Step 8 builders consume
```

FIX 9:
```
Old (S-01 known-bad): | known-bad: 624.9 fires (`test_control_block_margin_stroke_and_position_fire`)
New (S-01 known-bad): | known-bad: room 624.90 fires (NEW boundary case; the named test plants 40 mm and 60 mm)
Old (S-03 zero and known-bad): | zero: room 500.00; known-bad: block 0.1 higher
New (S-03 zero and known-bad): | zero: block_zc 1694.69 (room 500.00) passes; known-bad: block_zc 1694.59 (0.1 lower, room 499.90) fires; block_zc 1694.64 (room 499.95) passes at tol 0.05
Old (Controls, S paragraph): | a bracket move of 0.1 mm reds it, which is the intended sensitivity
New (Controls, S paragraph): | a bracket move of 0.1 mm down reds it (a move up does not); the 0.05 tolerance admits a 0.05 mm move down
```

FIX 10 [PENDING S-4]:
```
Old (S-04): | Each block stays on its rail at all five poses, end margin at least 0 (least: lift block 5.00 at top_stop, stabilizer block 6.14 at capture_end; DERIVED)
New (S-04): | Each block stays on its rail at all five poses, end margin at least `guide.rail_end_margin_min` (NEW leaf, ASSUMED until Sean picks) [PENDING S-4] (least built: lift block 5.00 at top_stop, stabilizer block 6.14 at capture_end; DERIVED)
Old (S-11): | Until Sean rules, the minimum is ASSUMED 0.0 and the row is flagged OPEN: Sean, what capture margin above 500 does the jig need (0.0 keeps the arithmetic exact; a positive minimum moves the anchor or the bracket)?
New (S-11): | Sean 2026-12-09 (DN 63 (n) S-4): a positive margin above 500 and a positive lift-block rail-end margin are required; figure and mechanism [PENDING S-4]. The minimum reads NEW leaf `guide.capture_margin_min`. Options with numbers (Engineer defects item 6): (a) lift block 1 mm up the bracket (`guide.ring_bracket_offset` 55.7 to 54.7): capture 501.00, rail-end margin 5.00 to 4.00; (b) anchor stack 1 mm down (`jackscrew.anchor_z` 1042.94 to 1041.94): capture 501.00, rail-end margin 5.00 unchanged, `jackscrew.bar_length` 837.72, anchor and bottom-bracket 10.00 pairs re-swept
Old (Pinned values): | capture room margin minimum 0.0; tower print margin minimum 0.0 | ASSUMED (OPEN, Sean) | S-11, P-12
New (Pinned values): | capture room margin minimum and lift-block rail-end margin minimum [PENDING S-4] | ASSUMED until ruled | S-11, S-04; tower print margin minimum 1.0 | DECLARED | DN 63 (n) S-3, P-12
```

FIX 11:
```
Old (P-12): | Until Sean rules, the minimum is ASSUMED 0.0 and the row is flagged OPEN: Sean, does a tower that fills the 300 mm bed exactly stand ...?
New (P-12): | Sean 2026-12-09 (DN 63 (n) S-3): `tower.skirt` 18.5 to 17.5, `tower.height_total` 299.0; tower_a, tower_b, tower_c print z 299.0 (margin 1.0); minimum margin 1.0 DECLARED; zero control: z 299.0 passes; known-bad control: z 300.0 fires, z 299.9 fires
Old (P-12 Baseline): | RED-expected (no minimum is stated; OPEN to Sean)
New (P-12 Baseline): | RED-expected (z 300.0 today; the tower rebuilds at 8.75 with skirt 17.5)
Old (G-22): | tower exactly 300.0, margin rule P-12
New (G-22): | tower 299.0 after the S-3 rebuild (300.0 today), margin rule P-12
Old (P-03 Baseline): | PASS-invariant (tower z = 300.0, margin 0)
New (P-03 Baseline): | PASS-invariant (tower z = 300.0 today, inside the 300 limit; the 1.0 minimum is P-12)
Old (P-06 Requirement tail): | The plan reruns after the D-1 holder rebuild and the D-2 collet regeneration (G-26, G-27 change volumes)
New (P-06 Requirement tail): | The plan reruns after the D-1 holder rebuild, the D-2 collet regeneration (G-26, G-27) and the S-3 tower rebuild (1 mm shorter)
```

FIX 12:
```
Old (Y-03): | evaluator over `expr`; 42 leaves today
New (Y-03): | evaluator over `expr`; 43 DERIVED leaves and 3 DECLARED leaves (`upper.travel_max`, `frame_upper.tie_plate_r_out`, `guide.stab_block_pitch`) today
Old (Y-04): | never rises above 164 (206 DERIVED less 42; MEASURED today) ... the live count 164 passes; ... reads 165 and fires
New (Y-04): | never rises above 163 (206 DERIVED less 43; MEASURED today) ... the live count 163 passes; ... reads 164 and fires
```

FIX 13:
```
Old (Corrections row 7): | Authority key `jackscrew.angle` | absent from `params.yaml` (`jackscrew` holds `pitch_radius` 205 and no angle key) | MEASURED
New (Corrections row 7): | Authority key `jackscrew.angle` | exists, [90.0, 210.0, 330.0] (jackscrew and link azimuths); the registry cites it as the column-azimuth authority (150 / 30 / 270, `frame_upper.radius` and `step8col.COL`) | MEASURED
Old (Y-09 Evidence): | list of disagreeing rows (17 today)
New (Y-09 Evidence): | list of disagreeing rows (17 today; the apply list is `step8.75_engineer_defects.md` Item 5, which adds Rails s 266 to 281, drill-ring lobes to r 262, rollup 60.43 and drops the absent-key sub-claims)
```

FIX 14:
```
Old (G-13): | Drill ring to jack screw running clearance and top-guide stop-set clearance hold
New (G-13): | Drill ring to jack screw running clearance, top-guide stop-set clearance and top-guide to home-switch gap (no closer than the stop-sleeve footprint, `test_M4`) hold
Old (G-08): | Head proxies overlap only their own seats (0.1 mm3); `fastener_heads` and `fastener_heads_mov` seats resolve
New (G-08): | Head proxies overlap only their own seats (0.1 mm3); `fastener_heads` and `fastener_heads_mov` seats resolve; the stabilizer sits on its declared face mount (`test_M9`)
Old (K-06): | No 30-6060 or other extrusion appears in "Stock to buy" or "Bought"; 8020-14089 corner brackets are joining hardware and are allowed
New (K-06): | No 30-6060 or other extrusion appears in "Stock to buy" or "Bought"; 8020-14089 corner brackets are joining hardware and are allowed; t_joints are bought hardware and absent from the print plan (`test_B4`)
Old (S-02 Method): | AUTO `test_R3_...[x]`, `tests/test_params_bom.py::test_P18_stop_height_is_park_minus_stroke`
New (S-02 Method): | AUTO `test_R3_...[x]`, `tests/test_params_bom.py::test_P18_stop_height_is_park_minus_stroke`, `test_P18_collar_top_recomputed_from_params`, `test_P18_min_exposed_arithmetic`, `test_P18_start_z_and_park_arithmetic`, `test_P18_clamped_range_and_step`, `test_P6c_working_stroke_per_core_class`
```

FIX 15:
```
Old (G-27 tail): | OPEN (Sean): the triage measured a 1.2 mm top wall at d100 at the rule value against 5.35 mm at the built c 2.5; if C6 fails after regeneration the rule goes back to Sean
New (G-27 tail): | The rule c = wall - `collet.min_wall` leaves the top wall at exactly 1.2 on six of seven sizes (d 92.5 to 105; d 90 is capped at c 10.50). C6 asserts `wall_min_cone_top >= 1.2` with no tolerance: the result at 1.2 is measurement noise. C6 takes a 0.01 mm tolerance (ASSUMED): zero control: 1.2000 passes; known-bad control: 1.18 fires. OPEN (Sean, one line): accept a 1.2 mm top wall with zero margin on six sizes, or set the rule to wall - 1.4
```

FIX 16:
```
Old (G-25 tail, after "to r 262, 80 wide"): | ... and the bosses and features;
New (G-25): | ... lobe corners at r 265.036 = sqrt(262^2 + 40^2) (MEASURED: three pieces of 30 196 mm3 outside r 230, 90 588 mm3 in all, 6.4 % of the ring), no boss or lug beyond the plate; cause of 493.8 x 492.0 found (lobe at 90 deg reaches y +262 against -230; lobes at 210 and 330 deg reach |x| 246.899);
Old (O-06): | The ring-group derivation numbers (drill ring reaches r 262; arm starts at s 170.99) equal the STEP extents within 0.1 mm
New (O-06): | The ring-group derivation numbers (drill ring reaches r 262 on the lobe axis and 265.04 at the lobe corners; arm starts at s 170.99) equal the STEP extents within 0.1 mm; `release/assembly_order.md` line 4 states both radii
```

FIX 17:
```
Old (G-05 Requirement): | Each bbox lies inside its layout envelope within 0.5 mm (ENV_TOL, DECLARED in the suite); load-cell seat and carrier within the 41 mm shift
New (G-05 Requirement): | Each bbox lies inside its layout envelope within 0.5 mm (ENV_TOL, DECLARED in the suite); load-cell seat and carrier within the 41 mm shift; the plan extent of t_crossbar, t_stem and the columns from `step8_parts.json` equals `icd.footprint_x` 952.0 and `icd.footprint_y` 704.0 within 0.5 (zero: as built; known-bad: footprint_y 644.0, the stem length, fires)
Old (Retire list, T-050): | asserts the superseded 644 footprint, replaced by W1 and W3 on the 12.4 star
New (Retire list, T-050): | asserts the superseded 644 footprint, replaced by W1 and W3 and the G-05 footprint clause on the T frame (DN 63 (c))
Old (Retire list, T-039): | held by G-03, G-05 and G-06
New (Retire list, T-039): | held by G-03 (whole lengths 952, 644), G-05 (footprint 952.0 x 704.0) and G-06; retire in the same change as the bookkeeping id that names the test (tests/test_params_bom.py:1015)
```

FIX 19:
```
Old (G-15 Requirement tail): | ... with the fit window both ways and the socket depth
New (G-15 Requirement tail): | ... with the fit window both ways and the socket depth; the built pipe length equals `link.pipe_cut_length` 722.0 = `link.length` 742 - 2 x `link.socket_height` 45 + 2 x `link.socket_depth` 35 (zero: 722.0; known-bad: 723.0 fires)
Old (G-06): | columns at R 311 on azimuths a 150, b 30, c 270 deg; rings; brackets
New (G-06): | columns at R 311 on azimuths a 150, b 30, c 270 deg; rings; brackets; jackscrew axes at `jackscrew.pitch_radius` 205 (ruling 19)
Old (O-16): | The release fits no park pin, block, flag or gear guard, and the text says the drivers-locked-out rule replaces the gear guards
New (O-16): | The release fits no park pin, block, flag, gear guard or floor anchor, and the text says the drivers-locked-out rule replaces the gear guards; no steel plate sits under the core (ruling 9)
```

FIX 20 (merge text, applied per pair; S-01 shown):
```
Old (S-01): | Travel at least 625: room on the lift rail ... per column
New (S-01): | Travel at least 625 and equal to `guide.stroke` 630.16 = `upper.park_z` 953.00 - `stop.height_z` 322.84 with margin 10.00 = g_min: room on the lift rail ... per column (merged from S-02)
Old (C-12 Method): | MANUAL: image-capable reviewer against a written rubric, Sean at the 8.75 gate
New (C-12 Method): | MANUAL: image-capable reviewer against this rubric: the five poses (load, start, capture_end, park, top_stop) each in plan, side and the V7 rail-carriage-bracket-ring stack; per view, 3 columns present, 6 rails, 6 blocks, drill ring on 3 pads at capture_end; Sean at the 8.75 gate; "visual gate NOT RUN" if no image-capable reviewer
```
Merges table additions: S-02 into S-01; S-05 into S-04; R-05, R-11, R-12 into R-01; P-02, P-05 into P-01; P-07, P-08 into P-06; K-02 into K-01; K-14 into K-12; T-10 into T-09; O-03 into O-01; G-21 into Y-13.

FIX 21:
```
Old (F-19 Method): | NEW `tests/test_plan_lint.py` (lint function drafted at `.../m875_w2_merge/plan_lint.py` ...)
New (F-19 Method): | NEW `tests/test_plan_lint.py` (lint function `.../m875_w2_merge/plan_lint.py` plus the two checks of `.../m875_w3_plan_review_se/plan_lint2.py`: PASS-invariant on a NEW test, PASS-invariant on a stale input); zero control: this file after the review fixes; known-bad control: the file as reviewed (26 problems) and a copy with a duplicate ID and a row with no Source
Old (F-19 Baseline): | PASS-invariant (predicted; run on this file)
New (F-19 Baseline): | RED-expected (`tests/test_plan_lint.py` absent; the function reads 171 rows, 0 problems)
```

## 12. Files

- Review: `D:/Unleashed Robotics/cutjig/research/sean/cr_scratch/step8.75_se_plan_review.md`
- Working files: `D:/Unleashed Robotics/_scratch/cutjig/m875_w3_plan_review_se/` (`plan_lint.py`, `plan_lint2.py`, `lint2_run.log`, `boundary.py`, `ctrl_run1.log`, `pins.py`, `g27.py`)
- Read: `research/sean/jig_test_plan.md`, `gameplan.md` (rulings 1 to 20, Details 8.6 to 8.75, DN 63 (m), (n)), `step8.75_se_merge.md`, `step8.75_se_idmap.json`, `step8.75_engineer_defects.md`, `step8.8_test_triage.md`, `results/probes/*.json`, `results/step8_ratings.json`, `params.yaml`, test and build sources named above.
- Not run: full suites; FreeCAD probes. Not edited: the plan, gameplan, accumulator, CLAUDE.md.
