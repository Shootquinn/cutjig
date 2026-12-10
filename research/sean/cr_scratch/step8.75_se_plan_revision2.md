Corrections to the brief

Tags: MEASURED = read or run on 2026-12-10; DERIVED = arithmetic on those; DECLARED = a ruling.

| # | Brief or input says | Reading | Tag |
|---|---|---|---|
| 1 | 83 legacy reds in the Step 3 to 7 test files | 78 on today's runs: 61 in the six files of run g3 (collet_family 20, exports 30, step6_parts 4, step7_assembly 1, step7_fix_controls 2, thread_clamp 4) and 17 in `tests/test_assembly.py` (run g4). F-24 states 78 and quotes the brief's 83 | MEASURED |
| 2 | R-01 "gate reads every rating id" | `RATINGS_DUE` in `tests/test_step8_parts.py` holds 10 ids. `foot_saddle_a`, `tower_stall_up`, `loadcell_seat_clamp`, `tie_segment_lap`, `t_frame_tipping`, `collet_stack_L112`, `capture_lift_motor` have no test (grep of `tests/`: 0 hits). The plan row cited `test_W9_...[collet_stack_L112]` and `[t_frame_tipping]`, which do not exist. R-01 reads RED-expected and names the 7 ids | MEASURED |
| 3 | Item B: `guide.rail_end_margin_min` leaf | Never written. The 10.00 is the constant `LIFT_END_GAP_MIN` in `tests/test_step8_parts.py`. S-04 and the Pinned values name the constant | MEASURED |
| 4 | Item B: S-11 pin test asserts the stack keys | `test_S4_capture_margin_anchor_stack_and_bar_follow_the_ruling` and `test_R5_rail_ends_per_rail_lift_rails_5_higher_than_the_stabilizer_rails` pin `anchor_z`, `bar_length`, `capture_margin`, `rail_overrun`, `lift_rail_z`; `test_R16_...` reads `jackscrew.length`. No test reads `jackscrew.thread_start_z` 1072.94 or `jackscrew.anchor_bearing_z` 1052.94 (grep: 0 hits); S-11 keeps that assertion as the NEW piece | MEASURED |
| 5 | Brief: P-11 reads the consolidation probes by age | Working-tree mtimes are checkout times (probes 2026-12-10 04:31:11, `params.yaml` 08:46:56 from Quinn's `te_` edit). P-11 compares a recorded hash of the non-`te_` params text first and mtime second | MEASURED |
| 6 | Brief: collet chamfer list 10.50, 10.40, 9.15, ... | That list is the rule value. Built `chamfer_c` (collet.json) is 10.50, 9.603, 8.353, 7.103, 5.853, 4.603, 3.353; top wall 2.353 at d 90 and 2.0 on six sizes | MEASURED |
| 7 | Brief: 99 physical instances (plan row A-7 text) | 96: 266 instances less 170 (fastener_heads 77, fastener_heads_mov 90, motor_keepout 3) | MEASURED |
| 8 | Brief: C-14 overlap tolerance | `overlap_rules.TOL` 1.0 mm3 (ASSUMED); LLM-PLM 7.4 gives about 0.01 mm3. C-09 and C-14 state both | MEASURED |
| 9 | Overlap placeholders "132 pairs" | `overlap_rules.PLACEHOLDER`: 54 families, 133 family pairs. C-14 states 133 | MEASURED |
| 10 | Print hours | `print_list.md` and `step8_print_time.json` both 297.0 h (holder 17.40, tower 41.7, one collet size 242.1); margin 3.0 h; sum of groups 297.0, largest group residual 0.04 h | MEASURED |
| 11 | `release_check.py` T-01 line | Reads "0 failures in 0 of 7 families; 31 built parts" | MEASURED |

## 1. Items A to G

| Item | Rows | Old | New |
|---|---|---|---|
| A | Y-01, G-01, G-23, T-08, O-14 | PASS-invariant with a NEW piece | RED-expected (NEW piece absent; existing tests pass today), each piece named |
| A | S-01, R-01, R-10 | same | S-01 RED (NEW boundary case); R-01 RED (7 ids and boundary case, Corrections 2); R-10 RED (`required_sigma_c_MPa` recompute, 0 hits) |
| A | R-01 "17 entries" | 14 plus 1 | 17 ids: the 14, `capture_lift_motor`, `jackscrew_bar_buckling`, `jackscrew_bar_critical_speed` |
| A | F-19 | lint keyed on "predicted" | `tests/plan_lint.py` flags PASS-invariant on any NEW-method row. Known-bad: `plan_before.md` reads 8 problems; the revised plan reads 0 |
| B | S-11 | margin test, RED | pin rows: `anchor_z` 1037.94, `length` 830.72, `bar_length` 841.72, `thread_start_z` 1072.94, `anchor_bearing_z` 1052.94, `capture_margin` 5, `lift_rail_z`, `rail_overrun` 249.5; asserted by S4, R5, R16 tests; RED for two keys with no assertion. Margin test moved to S-03 |
| B | S-06 | "lateral gap 13.00" clause | deleted; PASS (R1, R5, S4 tests, run g1) |
| B | C-05 | zero control "574 pairs plus the rail / top_bracket pair" | 571 pairs plus the rail / top_bracket pair; sweep has no `rail_*` static, stated |
| C | Y-03 | 0.005 tolerance, 20 reds | half the stored last digit; 19 reds (16 unresolved names, 3 residuals); zero control a resolving leaf (`link.pipe_cut_length`); known-bad 1 mm planted |
| C | R-14 | no tolerance | half the stored last digit (282.536 against 282.5 passes at 0.05) |
| D | G-26, G-22, P-12, P-06, C-03, C-05, P-11 | 2026-12-09 18:07 state | landed state per sections 2 and 3 |
| E | P controls table, T-01 | "305.1", "total 42" | `live_total - tower_hours + 50.0` (305.3 at 297.0 and 41.7); `hours_each_times_qty` pins the live "41.7" (line 96 of `tests/test_release_check.py`, red when the tower group moves) |
| F | O-28, O-08 | duplicate rows | O-28 merged into O-08 (wood blocks); Merges table row `O-08 / O-28` |
| F | O-17, O-13, K-17 | triple statement | K-17 owns the four items; O-13 and O-17 cite K-17 |
| G | F-19, Id map text | scratch scripts | `tests/plan_lint.py`, `tests/reconcile_idmap.py` (self-contained), `tests/test_plan_lint.py` |

## 2. The 21 defects

| # | Row | Old | New |
|---|---|---|---|
| 1 | O-06 | "line 4 states both radii" | row retired (DN 63 (q)) |
| 2 | G-29 | T1d control in test_thread_clamp | `tests/test_exports.py` line 111; T1a stays in test_thread_clamp line 41 |
| 3 | G-22 | RED, tower 300.0 | PASS (run g1); probe 299.0 on tower_a, b, c |
| 4 | G-26 | RED, datums absent | PASS (run hn: 2 passed); datums named; controls r 80, 82.6, gap 2.0, area 1000, ABSENT, r 90.0 on the predicate |
| 5 | P-03 | 18:01 probe, 300.0 | PASS (run g1); 299.0 |
| 6 | P-06 | 297.1 / 16.6 / 241.6, 0.6 h gap | 297.0 / 17.40 / 242.1, gap 0.0; RED stays on NEW P07, P08 |
| 7 | P-11 | 18:01 probe older than STEP | hash plus mtime; RED (test absent) |
| 8 | P-12 | margin 1.0 DECLARED, probe 300.0 | margin 1.0 ASSUMED; probe 299.0; RED (margin test absent) |
| 9 | C-05 | 17:13, 988 s | 571 pairs, 2026-12-10 rerun, 1958 s |
| 10 | F-14 | "no pd_ scripts" | 34 `pd_*.py` (the `pd_te_*.py` scripts are Quinn's); assembly AST test passes; AST test for pd_ scripts NEW, RED |
| 11 | T-12 | 297.1 / 20 = 14.9 | 297.0 / 20 = 14.85, day 15 |
| 12 | Appendix B Q1 | 297.1 | 297.0 |
| 13 | A-11 | 17:13, SWEEP_OK 988 s | 571 pairs, 1958 s, 6 overlap pairs, 36 exceptions |
| 14 | A-14 | "probe has not rerun" | consolidation probe reads 299.0 |
| 15 | B-3 | "probe rerun is pending" | same |
| 16 | B-4 | 297.1 | 297.0 |
| 17 | V-10 | datums absent | datums present, A1 test passes |
| 18 | V-11 | 297.1, 241.6 | 297.0, 242.1 |
| 19 | Pinned values, print hours | 297.7 | 297.0 |
| 20 | Pinned values, `jackscrew.length` | DERIVED | DECLARED (params leaf status) |
| 21 | Pinned values, tower margin | DECLARED | ASSUMED |

Status-tag scan: every `key ... STATUS` pair in the plan matches its params leaf; numeric pins read against `params.yaml` agree (the four value differences found are known-bad controls and Y-03 residuals by design).

## 3. DN 63 (o) to (s) re-pins

| Item | Rows | Change |
|---|---|---|
| (o) pins live | Y-09, G-06, S-01, S-03, S-04, S-06, S-11, R-16, Pinned values | read against live params; capture room 505.00; bar 841.72; R-16 records written (3657.1 N, SF 9.083; 2317.3 rpm against 450) |
| Print hours | P-06, P-12, G-22, A-n, V-11 | 297.0 h, margin 3.0 h, tower 299.0 |
| Sweep | C-02, C-03, C-05, A-11 | 571 pairs, 6 overlap pairs, 36 exceptions read from the `exception` field |
| (p) collet | G-27 | closed by `collet.top_wall_floor` 2.0; built c 10.50 to 3.353; top wall 2.353 / 2.0; controls named from `test_collet_rule.py` |
| (p) K-17 | K-17, O-13, O-17 | drivers owned, on hand, not bought; supply, isolator, tag bought |
| (p) C-06 | C-06 | `descent.pad_coplanar_tol` 0.05 |
| (p) C-07 | C-07 | ring-to-boss 11.0 |
| (p) access | G-32 | value unchanged; "kept by Sean"; RED (A1b fails: ABSENT FEATURE head_clear_radius_min) |
| (p) wood blocks | O-08 | three wood blocks, one per column |
| (r) | C-15 (new), C-14 (new), C-09 | carrier on cell top: contact, 0 overlap, foot fill 95.5 % |
| (s) | Pinned values | seat clamp bolt blind 21 deep; no row |

## 4. DN 63 (q) retirements (16 rows)

| Row | Reason |
|---|---|
| O-02 | part coverage is O-01 |
| O-05 | step-order pairs beyond T-nuts-before-brackets (O-04) |
| O-06 | ring-group derivation numbers are step wording |
| O-07 | feed-path sweep is an assembly-fixture and step-order check |
| O-09 | tools column is a special-tool and step-wording requirement |
| O-11 | table cell per step is step wording |
| O-12 | torque wording per step is step wording |
| O-18 | cable-route numbers are step wording |
| O-19 | cell-box screws are step wording; "box beside foot c" stays in O-14 |
| O-20 | pad shimming is a fitting step; tolerance is C-06 |
| O-22 | banned-code scan is step wording |
| O-23 | glossary is step wording |
| O-26 | outline file is step wording |
| O-27 | outline validation is step wording |
| T-06 | printed drilling templates are assembly fixtures |
| T-07 | template hole positions are assembly fixtures |

Kept: O-01, O-04, O-08, O-10, O-13, O-14, O-15, O-16, O-17, O-21, O-24 (7 questions), O-25. Appendix B drops the pad, cable, template and ring-derivation questions (7 questions, pass 6 of 7, Q6 lockout). Closing-list item U-5 closes with T-06. The id map needs no entry change: no inventory id maps to a retired row (reconcile errors 0).

## 5. New rows

| Row | Content | Baseline |
|---|---|---|
| C-14 | overlap probe, built against Quinn (2872 pairs, placeholder rule) and sweep overlap | PASS (g1) |
| C-15 | carrier on cell top, DN 63 (r) | PASS (g1) |
| F-22 | FCStd parity FP-1 to FP-12 with the proxy rule | PASS (g2) |
| F-23 | Quinn top-end handover: `output/topend/topend_assembly.step` absent; `te_` untouched by our writers | RED-expected |
| F-24 | Step 3 to 7 test files outside the 8.x gate, 78 legacy reds, files kept | n.a. |

The assembly FCStd (266 links) sits in C-11, F-09, F-11, F-12, F-14 with their `test_step8_assembly_fcstd.py` ids (PASS, run g1; F-12 and F-14 RED for their NEW halves).

## 6. Questions for Sean

1. Add a leaf `guide.rail_end_margin_min` 10.00, or keep the test constant `LIFT_END_GAP_MIN`?
2. Rule a minimum tower print margin, or drop the 1.0 mm (ASSUMED) from P-12?
3. Keep overlap tolerance at 1.0 mm3 or tighten toward 0.01 mm3 (LLM-PLM 7.4)?
4. Retire T-06 and T-07 (drilling templates as fixtures) as done, or restore them?
5. Add tests for the 7 ratings outside the `RATINGS_DUE` gate (R-01)?

## 7. Runs, lint, reconcile

Env: TMP and TEMP `D:/Unleashed Robotics/_scratch/cutjig/tmp`, PYTHONDONTWRITEBYTECODE=1, venv python. Logs in `D:/Unleashed Robotics/_scratch/cutjig/m875_w8_plan_revise/`.

| Run | Command | Result |
|---|---|---|
| g1 | pytest tests/test_step8_parts.py test_params_bom.py test_release_check.py test_step8_overlap.py test_step8_assembly_fcstd.py test_collet_rule.py test_freecad_finder.py test_probe_import.py | 2341 passed, 500.5 s |
| g2 | pytest tests/test_step8_fcstd_parity.py | 2501 passed, 39.0 s |
| g3 | six legacy files | 61 failed, 233 passed, 703 s |
| g4 | pytest tests/test_assembly.py | 17 failed, 137 passed, 1336 s |
| hn | pytest tests/test_assembly.py -k holder_nut | 2 passed |
| A1b | pytest tests/test_assembly.py -k A1b | 1 failed (ABSENT FEATURE head_clear_radius_min) |
| rc | python release/release_check.py | 0 failures in 0 of 7 families, 31 built parts |
| pl | pytest tests/test_plan_lint.py | 12 passed, 1 skipped (no stored copy of the reviewed plan) |
| lint | `python tests/plan_lint.py` | 148 rows, 0 problems; known-bad `plan_before.md`: 8 problems |
| reconcile | `python tests/reconcile_idmap.py --controls` | inventory 1260, map 1260, plan rows 148, errors 0; zero control PASS; known-bad 1 to 4 each fire |

Baselines: 148 rows (Y 13, G 31, C 15, S 9, R 13, P 9, K 13, T 11, O 12, F 22); PASS-invariant 57, RED-expected 80, n.a. 11. Every PASS Baseline names its run (g1, g2, hn, pl).

## 8. Outside the file set (not edited)

- `tests/test_step8_parts.py`: `RATINGS_DUE` lacks 7 ids (Corrections 2).
- `tests/test_release_check.py` line 96 pins the literal "tower hours total 41.7".
- `params.yaml`: 16 `expr` leaves cite names that are not leaves (Y-03); 3 residuals; Quinn's `te_` edit set `params.yaml` mtime newer than every probe.
- `gameplan.md`: Echo Site Registry rows (line 351, line 152) still read 1852.90 and the 8.6 jack-screw and capture values.
- `accumulator.md` has no "Cycle 8" entry; `step8.75_manager_close.md` is absent.
- `tests/test_assembly.py` A1b and 16 other legacy reds (F-24).
- `output/topend/topend_assembly.step` is absent.
