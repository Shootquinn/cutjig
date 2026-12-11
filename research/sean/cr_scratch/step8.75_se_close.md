SIGNED

Software Engineer, fresh, closing pass of Step 8.75. Tags: MEASURED (run or read 2026-12-11), DECLARED (rulings). Env: venv python, TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1.

## 1. Plan: the 17 items of step8.75_se_recheck2.md (H1 to H8, O1 to O9) against step8.75_se_plan_fix.md and the current plan

| Item | Verdict | Reading |
|---|---|---|
| H1 R-08 PASS on a missing id | CLOSED | R-08 now cites `test_W9b_rating_outside_gate_recomputes_from_params[foot_saddle_a]`; the id exists and `pytest tests/test_step8_parts.py -k "W9b and foot_saddle or control_rating_basis"` 7 passed. The F-19 fourth check sits in `tests/plan_lint.py` (dangling test id on a PASS row), control `test_F19_control_dangling_test_id_on_pass_row_fires` green |
| H2 G-26 PASS with a case not yet in the test | CLOSED | The r 90.0 case was missing. Added to `test_A1_control_holder_nut_catch_predicate_fires_on_a_small_collar` (r 90.0, overlap 7.50 against 8.16 fires); `-k holder_nut` 2 passed; row now PASS-invariant |
| H3 `test_release_check.py` literal 41.7 | CLOSED | `_tower_total_text()` reads `groups.tower` from `results/step8_print_time.json`; file passes |
| H4 stale 297.x, margin, TOL tags | CLOSED | P header 296.9 h, json 2026-12-10; tower margin and its ASSUMED tag gone (grep); TOL 1.0 DECLARED (DN 63 (t)) in C-09, C-14, W-10, Pinned; C-09 carries the OPEN line (+0.848 mm3) |
| H5 O-16 bare "block" | CLOSED | O-16 names park pin, park block, flag, gear guard, floor anchor; controls name the wood blocks as zero |
| H6 O-10 "less spares" | CLOSED | "equals the `bom.md` Fasteners Qty (spares are bought on top)" |
| H7 F-23 id-list re-read | CLOSED | F-23 Evidence states the re-read of C-02, C-03, C-05, C-14 and the 36 exceptions |
| H8 stale sources and T-06 | CLOSED | O-08 Source "outline CN3, ST4, TM7"; K-17 Source "(T2, TM4, FC8)"; family map drops T-06 and says no row owns the PNG check; Appendix A heading "(O-22, retired ...)" |
| O1 to O9 (outline text) | CLOSED in the shipped release | See section 2 |

Plan state: 154 rows, `python tests/plan_lint.py` 0 problems.

## 2. Release outline: the 15 gaps of step8.75_se_outline_validation.md against the shipped `release/`

`pytest tests/test_release_rows.py tests/test_release_check.py tests/test_plan_lint.py tests/test_plan_keys.py`: 322 passed, 1 skipped (79 s, MEASURED). `release_check.py` 0 failures (Manager close, same tree).

| Gap | Verdict | Where in the shipped text |
|---|---|---|
| O-02 floor strips | CLOSED | row retired (DN 63 (q)); assembly step 5 lays the 60 x 2 floor strips |
| O-04 ledger | CLOSED | Order constraint 2 and the Covers and Needs column; `test_O04` green |
| O-06 265.04 | CLOSED | Order and access: 262 on the lobe axis, 265.04 at the corners, 170.99 |
| O-08 / O-28 hold | CLOSED | Order constraint 3, steps 15 to 19 (three wood blocks, 210, 250, 330 deg); no "stop sleeve" text; `test_O08` green |
| O-10 counts | CLOSED | Fasteners by stage table; `test_O10` green; roll-in 98 + 6 = 104 equals bom.md |
| O-11 cell per step | CLOSED | row retired; every step has a Covers and Needs cell |
| O-13 tools and electrics | CLOSED | bom.md Bought rows for supply, isolator, tag, padlock, drivers, shim set; `test_O13` green |
| O-14 phrases | CLOSED | "before the stem is set", "locked out", "enable lamp", "coplanar", "box beside foot c", "bottom end" present; `test_O14` green |
| O-17 lamp and electrics | CLOSED | steps 23 and 24; `test_O17` green |
| O-23 glossary | CLOSED | row retired; Terms section |
| O-24 Q3 | CLOSED | bom.md rail and block rows (6 owned, 4 kit + 2 ordered; 6 blocks, 2 spare); `test_O24_*` green |
| O-25 third reader | CLOSED | `test_O25_value_copy_changes_1540_in_every_file` green |
| O-26 stage lines | CLOSED | row retired; Stage column in the step table |
| K-17 | CLOSED | `test_K17` green on the live bom.md |

No OPEN, PENDING or TBD tag remains in `release/*.md` (grep). Outline signed as the shipped release.

## 3. Tests written (each with zero and known-bad control)

| File | Rows | Result |
|---|---|---|
| `tests/test_process_repo.py` | F-16, F-17, F-04 | 8 passed. Known-bad fired live before the exclusion was set: the Designer's `step8.75_designer_recheck.md` was newer than the Manager close. F-16 counts every 8.75 report except names ending `_close.md` or `_recheck.md` (sign-off passes that follow the close). A later pass with another file name turns `test_F16_manager_open_and_close_exist_and_close_is_last` red |
| `tests/test_echo_sites.py` | Y-09 | 10 passed. 36 registry-to-params pins, named keys exist; known-bad: old values 831.56, R 290, 1852.90, 255.3, L 96, 3316.86 and a changed g_min each fire |
| `tests/test_release_plan.py` | P-04, P-10, R-13 | 6 passed |
| `tests/test_step8_assembly_overlap.py` | wing nut pad (C-16) | `test_AO5_wingnut_pad_overlap_within_params_min_and_max` reads `nut.pad_overlap_min` 2.0 and `nut.pad_overlap_max` 2.45; strict xfail, reason "wing nut pad, Sean gate 8.75"; with `--runxfail` it fails on "washer|wingnut overlap 1.327 mm3 outside ... 2.0 to 2.45". Control `test_control_AO5_pad_overlap_predicate_zero_and_known_bad` passes |

Run of the new and plan files: `test_process_repo`, `test_echo_sites`, `test_release_plan`, `test_plan_keys`, `test_plan_lint`, `test_step8_assembly_overlap`: 55 passed, 1 skipped, 1 xfailed.

## 4. Plan statuses changed

PASS-invariant now: Y-09, F-04, F-16, F-17, P-04, P-10, R-13, G-26, and K-07, K-08, K-12, K-13, K-17, O-13, O-17 (tests existed and pass on the shipped release; Method NEW became AUTO). C-16 names the xfail pad test. Lint 154 rows, 0 problems.

## 5. Rows still RED-expected (46), none with a test; owner

Not written here: each needs a probe run, a new probe datum or a design decision, over 30 lines.

| Owner | Rows |
|---|---|
| Engineer (params and ratings recompute tests, `tests/test_params_expr.py`) | Y-01, Y-03, Y-04, Y-05, Y-06, R-02, R-03, R-04, R-10, R-14 |
| Engineer (new probe datums or `tests/test_plan_geometry.py`) | G-01, G-04, G-05, G-15, G-17, G-18, G-19, G-23, G-25, G-28, G-29, G-32 |
| Engineer (sweep and clearance coverage) | C-01, C-02, C-03, C-04, C-05, C-06, C-10, S-01, S-03, S-04, S-07, S-09, S-10, S-11 |
| Engineer (background FreeCAD builds) | Y-10, Y-11, F-12, F-14 |
| Engineer (print and probe age: `test_P11`, P-06 NEW P07 and P08, F-15 evidence recompute) | P-06, P-11, F-15 |
| Fact-Checker (cold readers) | O-24 |
| Reviewer with images (Sean opens the five poses) | C-12 |
| Quinn (`output/topend/topend_assembly.step`) | F-23 |

## Notes

1. The baseline text of the retired-NEW rows (K-07 to K-17, O-13, O-17) still says "baseline snapshot run w12"; accurate as history.
2. Y-09 Requirement still says the row "goes green when they are rewritten"; the registry is rewritten and the row is green.
3. `test_F19_zero_control_known_bad_plan_original_is_not_clean_when_present` skips (the original plan file is absent), as recheck2 note 1 said.
4. F-16 relies on file mtimes; a copy or checkout resets them.
5. The wing nut pad stays a Sean gate item; the strict xfail turns red the day the built overlap lands in 2.0 to 2.45.
