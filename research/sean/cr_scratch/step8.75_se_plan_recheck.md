RETURN (7 open)

## Corrections to the brief

| # | Brief or revision report says | Reading | Tag |
|---|---|---|---|
| 1 | Revision report, FIX 12 row: "43 / 163" (Y-03, Y-04) | The plan carries 48 DERIVED leaves with `expr` and 158 without; params.yaml read at recheck: 780 leaves, DERIVED 206, 48 with `expr`, 3 DECLARED with `expr`. The plan is right; the report's table and its Corrections line repeat the review's pre-S-5 count | MEASURED |
| 2 | Revision report, Registry row: "`link.pipe_cut_length` 812" | params and plan G-15 read 722.0 (742 - 2 x 45 + 2 x 35). The report's 812 is a typo; the plan is right | MEASURED |
| 3 | Brief: plan rows state the post-D-1 build | Plan 18:34 was written from the 18:07 state. After it: `results/probes/step8_parts.json` rerun 18:28 (tower z 299.0, holder datums present), `step8_sweep.json` 18:27 (574 pairs, `exception` objects on 36 pairs, `open_under_g_min` empty, 1161.6 s), `release/print_list.md` 18:30 (297.7 h). Eight rows still describe the 18:01 and 17:13 state (open item D) | MEASURED |
| 4 | Review FIX 13 (`jackscrew.angle` exists) | Withdrawn. params.yaml line 761 is `link:`, line 762 is `link.angle`; `jackscrew:` begins at line 742 with no `angle`. The review misread the line. Three leaves cite the absent key in their `expr` (`base.node_member_back`, `tray.notch_ab_x_jig`, `tray.notch_ab_y_jig`); see open item C | MEASURED |
| 5 | Brief: "plan lint then reconcile" | Lint function is a wrapper over three scratch directories (`m875_w2_merge`, `m875_w3_plan_review_se`, `m875_w4_plan_revise`); open item G | MEASURED |

## 1. The 21 FIX

| FIX | Status | Row and line read |
|---|---|---|
| 1 | CLOSED for the 20 named rows; class repeat on 8 more rows (open item A) | P-06, P-11, K-03, K-06, K-10, K-11, K-12, K-15, T-04, T-11, T-12, T-13, O-12, O-15, O-16, O-19, O-21, F-04, F-19 all read RED-expected (test absent; reads PASS when written). Repeat: Y-01, G-01, G-23, S-01, R-01, R-10, T-08, O-14 read PASS-invariant with a NEW piece absent |
| 2 | CLOSED | G-30, G-31, C-13, S-12, R-15, P-13 read n.a. (unrun on 8.x input); P-11 Requirement reads "every results/probes/*.json that a PASS row cites is newer than every output/step8/*.step and than params.yaml" |
| 3 | CLOSED | Id map read: RE-POINT 189, RETIRE 122 (48 + 56 + 18), KEEP 56 (2 + 54), REWRITE 11 (1 + 10), review 0; G-28 to G-31, C-13, S-12, R-15 Methods name `probe_step8_stand_poses.py` or `probe_step8_parts.py`; G-29 drops T1a, T1b, T1c, T3; C-13 drops the WS list |
| 4 | CLOSED | C-02 and C-03 read RED-expected with the 36 named exceptions; values 12 at 6.00, 12 at 6.946, 3 at 7.50, 9 at 8.00 equal `step8_sweep.json` (Counter of `exception` objects, MEASURED) |
| 5 | CLOSED | C-05 and A-11 read 574 pairs, 18 static, 120 moving; the 18 ids join `SWEEP_PARTS`; pytest completeness test NEW. Text stale on run time and date (item D) |
| 6 | CLOSED | R-09, R-01, A-12 read `capture_lift_motor`, `status == "NAMED_EXCEPTION"`; `results/step8_ratings.json` has the key, SF 1.183 |
| 7 | CLOSED | R-02 2.072, R-06 2.072 / 2.312, R-07 4.689, R-01 3.820; ratings json read: column_foot 2.072, descent_cleat_joint 2.312, descent_pad_post_arm 4.689, stand_path_n5 3.82; R-03 RED-expected, known-bad a params copy at 1852.90 |
| 8 | CLOSED | R-14 names the four descendants and the band text; Y-08 moves `test_P10_stop_ownership_upper_assembly`; Y-07 names the re-pin. `tests/test_params_bom.py` lines 357 and 360 read 1832.41 and 282.5; `-k P10` 10 passed. R-14 tolerance missing (item C) |
| 9 | CLOSED | S-03 known-bad 0.1 lower, boundary pair at 504.90 / 504.95 (arithmetic: 1694.69 - 1148.99 - 10 - 30.7 = 505.00); S-01 known-bad 624.90 |
| 10 | CLOSED | S-04 `guide.rail_end_margin_min` 10.00, S-03 and S-11 `guide.capture_margin` 5; V-4 explains the leaf names. The pins carry no assertion (item B) |
| 11 | CLOSED | P-12 299.0, margin 1.0 DECLARED, zero z 299.0, known-bad z 300.0 and 299.9; G-22, P-03, Pinned values read 299.0 |
| 12 | CLOSED | Y-03 48 and 3; Y-04 ceiling 158; both equal my count |
| 13 | WITHDRAWN (reviewer error, Corrections 4); plan Corrections row 7 stands |
| 14 | CLOSED | G-13 `test_M4`, G-08 `test_M9`, K-06 `test_B4`, S-01 five P18 / P6c tests named |
| 15 | CLOSED | G-27 carries the 0.01 tolerance (ASSUMED), zero 1.2000, known-bad 1.18, the OPEN line for Sean; chamfer list 10.50, 10.40, 9.15, 7.90, 6.65, 5.40, 4.15 equals `collet_dims` output of the review |
| 16 | CLOSED | G-25 lobe corners r 265.036; O-06 states both radii |
| 17 | CLOSED | G-05 footprint clause 952.0 x 704.0 with known-bad 644.0; retire entries T-039, T-050 read "T frame" |
| 18 | CLOSED | Pin table sums: KEEP 11+10+1+9+5+9+3+1+2+2+1 = 54; RETIRE 4+6+1+3+17+3+2+8+2+3+7 = 56; REWRITE 3+4+3 = 10; marks 18 RETIRE |
| 19 | CLOSED | G-15 chain 722.0 (zero 722.0, known-bad 723.0); G-06 jackscrew axis r 205; K-06 and O-16 word scans; K-10 12 standoffs and 3 locknuts |
| 20 | CLOSED | 14 merges in the Merges table (20 rows with the earlier ones), 171 - 14 + 3 = 160; C-12 rubric present (five poses x plan, side, V7 stack; 3 columns, 6 rails, 6 blocks, 3 pads) |
| 21 | CLOSED as written; the check it installs has a hole (item A, G) | F-19 names the combined lint; Baseline RED-expected |

Counts: 20 closed, 1 withdrawn, 0 open from the 21. Open items below are new.

## 2. Lint, reconcile, controls

| Run | Result |
|---|---|
| Plan lint (combined, `m875_w4_plan_revise/plan_lint.py`) on the plan | rows 160, problems 0 |
| Same lint on `plan_orig.md` (known-bad) | rows 171, problems 26 (fires) |
| `reconcile.py --controls` | inventory 1260, map 1260, plan rows 160, errors 0; zero control PASS; known-bad 1 to 4 each fire |
| `pytest tests/test_assembly.py -k holder_nut` (G-26 D-1 test and its predicate control) | 2 passed, 25.4 s |
| `pytest tests/test_params_bom.py -k P10` (R-14, Y-07, Y-08 N5 pins) | 10 passed |
| `pytest tests/test_release_check.py -k hours` (P-06 controls) | 4 passed |
| `pytest tests/test_step8_parts.py -k "W5 or R1 or R2 or R3 or W9 or control"` | 62 passed, 1 failed: `test_W5_printed_within_build_volume[foot_saddle]` ("probe older than foot_saddle.step": `foot_saddle.step` 18:34:40, `step8_parts.json` 18:28:57). A writer touched the STEP after the probe; not a plan defect. The existing assertion is the P-11 control firing today |
| Row counts, 6-cell rows | 160: Y 13, G 31, C 13, S 9, R 13, P 9, K 13, T 13, O 27, F 19. Baseline PASS 45, RED 100, n.a. 15 |

Cheap controls of new numeric families (arithmetic, no FreeCAD):

| Family | Check | Result |
|---|---|---|
| S-01 room | 1865.55 - 1153.99 - 10 - 61.4 = 640.16; after DN 63 (o) 1870.55 - 1148.99 - 10 - 61.4 = 650.16, margin 20.00 | holds |
| S-03 room | block_zc 1694.69 - 1148.99 - 10 - 30.7 = 505.00; 504.90 fires, 504.95 passes at 0.05 | holds |
| S-04, S-06 rails | 589.5 + 81.05 + 1200 = 1870.55; end gap 1870.55 - 1860.55 = 10.00; `tower.rail_overrun` 1870.55 - 1621.05 = 249.50 | holds |
| R-16 buckling | d3 10.5, I 596.6 mm4, E 210 GPa, K 0.7, L 830.72: Pcr 3657 N, SF 9.08; d3 6.0: 390 N | holds |
| R-16 critical speed | fixed-pinned, bar 0.6797 kg/m: 2897 rpm; 0.8 x = 2318; 2400 rpm cap fires | holds |
| G-26 | 164.9976 + 2 x 8.16 = 181.3176; r 90.659; annulus pi (90.659^2 - 82.499^2) = 4439 mm2 | holds |
| Y-03 evaluator over 51 `expr` leaves (scratch evaluator, leaf namespace) | 31 evaluate within 0.005; 4 residual; 16 cite names that are not leaves | open item C |
| R-14 recompute | `icd.column_foot_moment` recompute 282.536 against stored 282.5 (0.036); cleat 263.757 against 263.76; post tip 29.921 against 29.92 | open item C |

## 3. New, merged and changed rows

New rows:

| Row | Test | Result |
|---|---|---|
| R-16 | Euler and critical speed of the 841.72 bar | arithmetic correct, controls fire, RED-expected right. R-01 still counts 14 + 1 gate entries; the two R-16 ids make 17 (item A) |
| K-17 | isolator, tag, three drivers, supply in bom.md | zero and known-bad stated, RED right. O-13 and O-17 restate the same four items (item F) |
| O-28 | ring group rests on the stop sleeves, steps 15 to 18 | same test, steps and known-bad as O-08 (item F) |

Merge targets (S-01, S-04, R-01, P-01, P-06, K-01, K-12, T-09, O-01, Y-13): each carries the merged ids and controls (ids in the Merges table, accepted by F-18). R-01 and S-01 are the two with a Baseline defect (item A). Changed rows read: G-05, G-06, G-13, G-08, G-15, G-22, G-25, G-26, G-27, C-02, C-03, C-05, S-03, S-04, S-06, S-11, R-02, R-03, R-06, R-09, R-14, P-06, P-12, K-06, K-10, O-06, O-16. Those not named in an open item pass the coverage, control and simplicity tests.

## 4. DN 63 (m) to (o) pins

| Pin (ruled value) | Row | Value equals ruling | Baseline | Authority key named | Verdict |
|---|---|---|---|---|---|
| (m) D-1 `collar.od` 181.3176 | G-26 | yes | RED-expected; tests and datums now exist and pass | `collar.od`, `nut.plate_hole_dia` | Baseline stale (D) |
| (m) D-2 collets built to the rule | G-27 | yes (`collet.chamfer_lead_in`, `collet.bore_lip_radius`) | RED-expected (`collet.step` 2026-12-08 22:02) | yes | ok |
| (n) S-1, S-2 36 named exceptions | C-02, C-03 | yes (6.00, 6.946, 7.50, 8.00; 36 pairs) | RED-expected | DN 63 (n); no params key exists; the record field is `exception` | ok; C-03 should read the field (D) |
| (n) S-3 skirt 17.5, 299.0 | P-12, G-22 | yes (`tower.skirt`, `tower.height_total` live) | RED-expected (margin test NEW) | yes | text stale (D) |
| (n) S-5 four descendants and band | R-14 | yes (1832.41, 282.5, 263.76, 29.92; band 610.80 to 1832.41) | RED-expected (recompute test NEW) | yes | tolerance missing (C) |
| (o) capture margin 5, capture 505.00, `jackscrew.anchor_z` 1037.94, `bar_length` 841.72 | S-03, S-11, G-06 | yes | RED-expected | `guide.capture_margin` (absent leaf) | no test asserts the stack keys (B) |
| (o) lift rails [589.5, 1789.5], `tower.rail_overrun` 249.5, end gap 10.00 | S-04, S-06, G-06 | yes | RED-expected | `guide.lift_rail_z`, `guide.rail_end_margin_min` | rail_overrun and lift_rail_z have no assertion (B) |
| (o) OPEN-1 ring group rests on stop sleeves | O-08, O-28 | yes | RED-expected | none (text) | duplicate rows (F) |
| (o) OPEN-2 isolator, tag, drivers, supply | K-17, O-13, O-17 | yes | RED-expected | none (model or standard cell) | triple statement (F) |

## 5. Open items

| # | Rows | Exact change |
|---|---|---|
| A | Y-01, G-01, G-23, S-01, R-01, R-10, T-08, O-14; F-19 | Baseline of each to `RED-expected (NEW <piece> absent; the existing tests pass today)`, the form G-04, G-05 and G-15 use. Pieces: Y-01 known-bad fixture; G-01 `tests/test_plan_geometry.py` (file absent); G-23 step8 pair coverage; S-01 NEW row and boundary case; R-01 gate extension to `capture_lift_motor` (the gate does not read it today, R-09) and the boundary case; R-10 `required_sigma_c_MPa` recompute (no test reads it: grep 0 hits); T-08 `test_T08`; O-14 five B controls. R-01 Requirement: "17 entries": the 14, `capture_lift_motor`, `jackscrew_bar_buckling`, `jackscrew_bar_critical_speed`. F-19 lint check: PASS-invariant with `NEW` in Method is a problem whatever the Baseline wording (`plan_lint2.py` keys on the word "predicted", so deleting the word passes; 8 rows pass that way today). Zero control: the plan after this change; known-bad: the plan with "(predicted)" deleted from F-04 and F-19 |
| B | S-11, S-06, C-05, S-03 | S-11 becomes the DN 63 (o) pin test: Method `AUTO NEW tests/test_step8_parts.py::test_DN63o_pins` reading the Pinned-values keys `jackscrew.anchor_z` 1037.94, `.length` 830.72, `.bar_length` 841.72, `.thread_start_z` 1072.94, `.anchor_bearing_z` 1052.94, `guide.capture_margin` 5, `guide.lift_rail_z` [589.5, 1789.5], `tower.rail_overrun` 249.5; zero control: params after the S-4 apply; known-bad control: today's params (1042.94, 836.72, 244.5) fire. G-06's W1 test compares the probe with params and cannot go RED on these keys. Drop the margin test from S-11 (S-03 holds it). S-06: delete "the lift rail to top_bracket lateral gap reads 13.00" (C-05 owns it). C-05 zero control: "the 574 pairs plus the rail / top_bracket pair added at the apply cover the required set" (the sweep has no `rail_*` static, so the stated zero cannot read clean) |
| C | Y-03, R-14 | Y-03: 16 of the 51 `expr` leaves cite names that are not leaves: `jackscrew.anchor_allowance` (in `guide.stroke` and `jackscrew.anchor_bearing_z`), `jackscrew.guide_allowance`, `guide.carriage_ktheta`, `ring.nut_housing_height` (`guide.ring_bracket_offset`, `top_bracket.blade_height`), `stabilizer.position_above_tip` (`link.length`, `guide.carriage_separation`), `loadcell.cable_relief`, `loadcell.cable_bend_r`, `loadcell.body`, `jackscrew.angle` (3 leaves), `frame_upper.foot_plate_y`, `frame_upper.foot_c_plate_y`, `frame_upper.foot_plate_thickness`, `tray.clear_jig`. Four evaluate off the stored value by more than 0.005: `icd.column_foot_moment` 282.536 vs 282.5, `frame_upper.member_length_rail` 1928.66 vs 1923.5, `loadcell.s_out` 341.0 vs 320.0, `stockmap.arm_length` 45.0 vs 55.0. The row's zero control "`guide.stroke` 630.16 evaluates" cannot pass. Change: Requirement adds "the evaluator resolves leaf names only; a leaf citing a non-leaf name, and a residual above the tolerance, are reds listed in the Evidence (20 today; the Engineer repairs each `expr` or its source at 8.75.10)"; tolerance "half the stored last digit (0.005 for 2 decimals, 0.05 for 1)"; zero control a leaf that resolves (`link.pipe_cut_length` 722.0, `stop.rated_load` 1832.41, `tower.height_total` 299.0). R-14: "within half the stored last digit (0.05 N m on 282.5)" |
| D | G-26, G-22, P-12, P-06 (with B-4, V-11, Pinned values line "print hours"), C-03, C-05 (with A-11), P-11 | Texts to the landed state. G-26: Baseline `PASS-invariant (red shown first: 1 failed on the r 76.2 holder, 2026-12-09 17:42; 2 passed after the D-1 rebuild)`; delete "probe datums and rewritten A1 test absent"; name datums `collar_r_out`, `collar_underside_z`, `plate_contact_area_mm2`, `plate_top_z`, `plate_hole_r`; controls r 80, r 82.6, gap 2.0 against 0.75, area 1000, ABSENT datum (the test's own). G-22, P-12: probe reads tower z 299.0 (18:28); RED stays on the NEW margin test only. P-06, B-4, V-11, Pinned values: `print_list.md` and the json both read 297.7 h, holder 17.4, tower 41.8, one size 242.2; RED stays on the NEW P07, P08 tests. C-03, C-05, A-11: `step8_sweep.json` 18:27, SWEEP_OK 574 pairs 1161.6 s, 36 pairs carry `exception {by, family, gap_mm}`, `coverage.named_exceptions` 36, `coverage.open_under_g_min` []; the C-03 all-pairs test reads those fields (zero: each exception `gap_mm` equals its pair `min` and `open_under_g_min` is empty; known-bad: one `min` 0.5 under its `gap_mm`, one non-exception pair at 9.0). P-11: replace "`step8_parts.json` of 18:01 is older than `tower.step`" with the live case (probe 18:28:57, `foot_saddle.step` 18:34:40; `test_W5_printed_within_build_volume[foot_saddle]` fires) and name that assertion as the zero and known-bad pair |
| E | P-06 controls (P controls table), T-01 | Two controls in `tests/test_release_check.py` (lines 89, 90) pin literal text from the live print list: "tower hours total 41.8" and "hours total 305.9". The Engineer edited both after D-1 moved the numbers; 305.9 = total 297.7 + 8.2, so the D-2 collet regeneration reds `hours_over_cap` again. Control cells in the P controls table read "gives 305.1" and "against total 42" (stale). Change: the expected text is computed from the live total (planted 50.0 gives `live_total - tower_hours + 50.0`; planted 5.00 x 3 against `tower_hours`), and the table cells say so. Revert the literal edit when the computed form lands |
| F | O-28, O-08, O-17, O-13, K-17 | Merge O-28 into O-08 (same steps 15 to 18, same phrase test, same known-bad; O-08 already names the stop sleeves): O-08 gains O-28's zero control; Merges table adds `O-08 \| O-28`; 160 becomes 159. O-17 keeps only "a step mounts and wires the lamp before step 23"; its BOM clause cites K-17. O-13 cites K-17 for the isolator, tag, drivers, supply |
| G | F-19, Id map text | The lint is three scratch files chained by path; the reconcile script is one scratch file. Copy both into the repo (`tests/plan_lint.py` self-contained; `tests/reconcile_idmap.py`) and name those paths in F-19 and the Id map paragraph; `tests/test_plan_lint.py` imports the repo copy |

## 6. Notes (no change required)

1. G-26 known-bad has r 82.0 and r 82.6 only; a collar at r 90.0 (9 mm short of the rule) has no control. Add `r 90.0 fires` if the rule is a 8.16 overlap, not a bare catch.
2. C-03 pins hold the pre-DN 63 (o) gaps. The sweep rerun after the anchor drop (336 pairs) may move a vertical-limited pair; a changed pin needs a Design Note naming who ruled.
3. K-06 and O-16 both scan "floor anchor" (review FIX 19 asked for both); the duplicate is one grep.
4. Rows after items A to G: 159 rows; PASS 38 (45 - 8 + 1), RED 106, n.a. 15.

## 7. Counts

| Item | Count |
|---|---|
| Review FIX closed / withdrawn / open | 20 / 1 / 0 |
| New open items | 7 (A to G) |
| Rows read | 160 (full plan), 40 in detail (new, merged, changed, DN 63 (m) to (o)) |
| Plan lint | 160 rows, 0 problems; known-bad 171 rows, 26 problems |
| Reconcile | 1260 / 1260 / 160, 0 errors, 4 known-bad fire |
| Tests run | 4 selections: 78 passed, 1 failed (foot_saddle probe age, not a plan defect) |
| Blocked | none |

Files: run logs and scripts in `D:/Unleashed Robotics/_scratch/cutjig/m875_w4_recheck_se/` (`ctrl.log`, `y03.py`, `cnt3.py`). Not edited: the plan, params.yaml, tests, gameplan, accumulator, CLAUDE.md.
