## Corrections to the brief

1. **pytest is not installed on this machine.** `python -m pytest` on Python 3.12 (`C:\Users\UR\AppData\Local\Programs\Python\Python312\python.exe`, the only interpreter `py -0p` lists) returns "No module named pytest" (MEASURED, log `D:/Unleashed Robotics/_scratch/cutjig/open4/e83/pytest_before.log`). No `_pytest` package exists under C:\Users\UR\AppData or D:\ (MEASURED, find). The baseline was not run. Installing it downloads from PyPI; that needs Sean's approval (change list Decision P-1).
2. **Quinn's 12.4 close figure is 55 failed, 694 passed (749 collected), not 694 collected.** research/quinn/cr_scratch/step12.4_manager_close.md section 1 (MEASURED by Quinn; 212.5 s). The run includes research/quinn/sketch3d/test_sketch3d.py (1 failed, 76 passed).
3. **57 of the 63 Sean-owned keys are live and 6 are NO ROLE, not 61 and 2.** The 12.4 overlay source marks NO ROLE on `ring.ear_s_out`, `ring.ear_theta_offset`, `guide.k_ring_ear`, `guide.k_stab_ear` ("ring ears and R1 drop brackets deleted"), `frame_upper.foot_krot` and `frame_upper.foot_c_plate_mass` (MEASURED, overlay source text). All six are VOID.
4. **`install.hook_height_min` moves +9.05, not +21.05.** Frame top z_S = tie underside 1975.40 (12.3, -12) + box 50 + datum 81.05 = 2106.45; hook = 2106.45 + rod top 960.41 + rigging 250 = 3316.86 z_S (DERIVED), was 3307.81. R2-15e names both terms; the +21.05 is the datum shift alone.
5. **"Fixed keys DECLARED by Quinn" goes in the owner column.** Quinn's leaf statuses are kept (e.g. `printed.E_xy` ASSUMED, `stop.height_z` DERIVED). One exception: `upper.travel_max` stays DECLARED (human gate 3g ruling 3; test_P2 REGISTER_STATUS).
6. **Three promotion blockers not in the brief.** (a) `printed.material`, `top_bracket.material` and `bottom_bracket.material` match the gate B2 printer-key regex in build_parts/common.py. Promoted under those names, validate_params, test_P1_accepts_seed and both test_P20 printer tests go red (Decision K-2). (b) Quinn's `frame.members` entries lack the `source_mm` and `role` fields and the integer cut lengths that bom_tools.gen_stock_md and check_allocation read (Decision K-3). (c) With `guide.stab_block_count` 1 (Design Note 55 (4)), the exprs of `guide.k_stab_couple` and `guide.stiffness_stabilizer_frame` no longer reproduce the accepted 0.2504 N/um (Decision K-1).
7. **Promotion turns Quinn's tests red.** research/quinn/sketch3d/test_sketch3d.py test_t1249_layer_and_baseline compares the 12.4 overlay with params + proposed + 12.3 (`keys_changed14`). Promotion shrinks that set, so the manifest list mismatches. test_t3d0_input_gate gates the frozen records against params + proposed. The file is read-only to this gameplan, so both are listed EXPECTED-RED and go to Quinn.
8. **Some 12.3 keys belong to parts the 12.4 layout deleted.** `receiver_seat.*` (7), `stab_bracket.*` (9) and the R1 post-bracket terms in `guide.*` (8) are in the 12.3 overlay. design_12.4.yaml `delete:` removes those parts, so they are VOID. The stack chain values Quinn kept (`icd.floor_above_datum_a` 28, `receiver.shoulder_z` 0, `collet.core_stop_z` 30.5, `stop.collar_top_z` 147.84 and what derives from them) rest on the deleted receiver seat. They are promoted as Quinn's layout values and flagged for restatement at 8.5.

## 1 pytest baseline

| Item | Value | Tag |
|---|---|---|
| `python -m pytest --collect-only -q -p no:cacheprovider` | not run: No module named pytest | MEASURED |
| `python -m pytest -q -p no:cacheprovider` | not run: No module named pytest (exit 1) | MEASURED |
| Static inventory (AST, `def test*` in tests/*.py; parametrize ids not expanded; probes and Quinn's file excluded) | 245 test functions, `D:/Unleashed Robotics/_scratch/cutjig/open4/e83/static_inventory_before.txt` | MEASURED |
| Quinn's 12.4 close (repo root) | 749 collected, 694 pass, 55 fail (test_assembly 19, test_exports 30, P10 working stroke 1, P22 2, common guard 1, T7 holding torque 1, t1247 1) | MEASURED by Quinn |
| Difference | cannot be measured until pytest is installed | |

The static inventory stands in for the before-inventory of A4-3 at function level only. Gate 2 needs a real `--collect-only` before the params edit.

## 2 Audit red-first

Script: `research/sean/cr_scratch/step83_audit.py`. Fixtures: `research/sean/cr_scratch/fixtures/step83/`. The required key set is derived from the source files (all 210 keys of the 12.3 and 12.4 overlays, the Detail 4 seed keys, every params key in `upper.*`, `stop.*`, `icd.*`, `hoist.*`, `column.*`, `strap.*`, and the 63 Sean-owned keys), so an empty list is red.

| Check | Implements | Z fixture | B fixture | Fixture run |
|---|---|---|---|---|
| A4-1 (a, b, c) | key row per required key; Sean-owned rows owned by Sean with a "Sean signs" column; a test row per tests/ and tests/probes/ file and function naming an ADD, CHANGE or VOID key or a retired structure term | `tests_z/` with `a4_1_list_z.md` | `tests_b/` adds test_planted naming `column.spacing`, no row | Z PASS 0, B fires 1 |
| A4-2 (and A4-2v) | RETIRE rows carry a reason and a replacement or "none" with a reason; VOID key rows cite their ruling | `a4_2_list_z.md` | `a4_2_list_b.md` blank reason, bare "none" | Z PASS 0, B fires 2 |
| A4-3 | node IDs gone after need RETIRE rows (pytest `--collect-only -q` files or the static inventory) | `tests_z/` against itself | `tests_b3/`: test_hoist_line deleted, no row | Z PASS 0, B fires 1 |
| A4-4 | newly red tests are REWRITE or EXPECTED-RED with a reason (`--collect-only` plus `-rfE` log, before and after) | `a4_4_log_after_z.txt` (test_spacing newly red, REWRITE row) | `a4_4_log_after_b.txt` (test_hoist_line newly red, KEEP row) | Z PASS 0, B fires 1 |

Retired structure terms: `column.spacing`, hoist, park, strap, 1540, manual_raise, raise_fuse, base plate / `plate_thickness`, spigot, ring ear, gear guard, column notch / `frame.notch`, 644 / 608, column foot, carriage guide, metal stop. These are the Detail 4 terms plus the parts the 12.3 and 12.4 layout and Design Note 55 delete. The bare words "column" and "carriage" were narrowed to these phrases: unqualified, they hit every column and carriage reference in the CAD probes.

Red-first on an empty list (MEASURED, `D:/Unleashed Robotics/_scratch/cutjig/open4/e83/audit_empty.log`): **A4-1 FAIL 276** (A4-1a 250 keys without a row, A4-1c 26 test functions naming a term without a row); A4-2 PASS 0 (no rows to judge).

Limit: A4-1 greps names in test and probe files. Keys read indirectly through build_parts (Step 6 and Step 7 part builders) are caught at gate 2 by A4-4.

## 3 Change list summary

File: `research/sean/cr_scratch/step83_change_list.md` (section 0 rules, 1 decisions, 2 gate 2 order, 3 keys, 4 overlay reduction, 5 tests, 6 R2-16, 7 ASSEMBLY.md items, 8 retirements).

**Keys, 274 rows** (268 key rows plus 6 group rows; every count DERIVED from the list):

| Disposition | Rows | Of which from the 210 overlay keys |
|---|---|---|
| ADD | 149 | 148 (109 new, 39 promoted from the docs/sketches overlay) |
| CHANGE | 26 | 18 |
| VOID | 72 (incl. 6 group rows: `park_pin.*`, `guard.*`, `hanger.*`, `ring.ear_*`, `frame_upper.foot_c_*`, `foot.*`) | 44 |
| KEEP | 27 | 0 |

**Keys by owner:** Quinn (fixed) 179 rows (ADD 90, CHANGE 18, VOID 62, KEEP 9). Sean-owned table 63 rows (ADD 57, VOID 6), each with a blank "Sean signs" cell. Sean rulings and held Sean items 21 more rows (`guide.stab_block_count` 1 per Design Note 55 (4), `upper.park_lock` per (7), `park_pin.*` VOID, 18 KEEP rows held to 8.5 or 8.6). Engineer (Sean approves) 11 rows: the R2-16 rewrites and `install.hook_height_min` 3316.86.

Detail 4 seed keys on the 12.4 layout (step2_lift_decision.md section 6 row): `upper.park_z` CHANGE 947.84; `upper.park_stroke` CHANGE 625; `upper.park_lock` CHANGE (R2-16b); `upper.manual_raise` VOID (R2-16n); `upper.raise_fuse` VOID (R2-16n); `upper.load_clearance` KEEP; `upper.metal_stop` CHANGE (R2-16a); `hoist.anchor_member` VOID (R2-15e, R2-16n); `column.spacing` VOID (Quinn R 290); `strap.*` KEEP (R2-16c); `stop.height_range`, `stop.start_z` CHANGE (Quinn 12.3 / 12.4); `stop.pad_xy` KEEP held 8.6 (R2-10); `stop.rated_load` CHANGE 1852.90 (R2-16d); `icd.stop_rating` CHANGE (R2-16e); `icd.coaxiality_chain` CHANGE source (R2-16h); `icd.column_foot_moment` CHANGE source, value pending 8.6 (R2-16g); `icd.torque_reaction` CHANGE (R2-16j); `icd.tipover_statement` CHANGE (R2-16k, R2-12); `icd.mass_target` KEEP (Decision D-4); `icd.footprint_x/y` CHANGE 789.16 / 683.43 (R2-12); `frame.members` CHANGE (Decision K-3).

**Overlay reduction:** 40 keys deleted from docs/sketches/proposed_params.yaml in the params edit. VOID overlay keys stay as frozen history.

**Tests and probes, 58 rows:** KEEP 33, REWRITE 9, RETIRE 10, EXPECTED-RED 6. Every RETIRE row names a replacement; one is "none: the lead-only hold has no raise path to test" (test_A2h). Two rows are Quinn's read-only tests (EXPECTED-RED, to Quinn).

New finding in the rows: test_P18_stop_height_is_collar_top_plus_g_stop goes red at gate 2 (147.84 + 25 = 172.84 against 322.84, DERIVED). Quinn 12.3 sets `stop.height_z` = park - stroke. The test retires, and test_P18_stop_height_is_park_minus_stroke replaces it. Its rule is equality to park - stroke, with collar top + g_stop as a lower bound.

**Held rows:**
- N9: test_P10_every_key_in_concept_icd_table_exists (KEEP, no change; stays green because no leaf is deleted).
- N8: test_P10_stop_ownership_upper_assembly (sentence part), test_P10_assembly_load_loop_ten_members; R2-16f, l, m, o; the 10 ASSEMBLY.md items in change list section 7, which go to The Systems Engineer with no text drafted.
- Pending write-back: 8.5 (A3b key-pin and spigot entries, collet and stand fits; icd datum B and C; stack chain); 8.6 (R2-16a rating, R2-16d component rating, R2-16g foot moment, R2-16h allocations; A2c; A3b column foot and carriage; ST1 pad); 8.4 (P6b, step7 footprint rows, P5 frame profiles rebuild).

Block-out hold-list line "node blocks": handled by r2 (docs/blockout/blockout_2026-12-07.md l.85 lists them retired; no hexapod line in the r2 hold list; MEASURED, grep).

## 4 Runs

Environment: TMP and TEMP = D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, repo root. No check_sketch.py run.

| Run | Result | Tag |
|---|---|---|
| `step83_audit.py --fixtures` | A4-1 Z 0 / B 1, A4-2 Z 0 / B 2, A4-3 Z 0 / B 1, A4-4 Z 0 / B 1: FIXTURES OK | MEASURED |
| `step83_audit.py --list <empty> --checks A4-1,A4-2` | **red: A4-1 FAIL 276** (1a 250, 1c 26); A4-2 PASS 0 | MEASURED |
| `step83_audit.py --list research/sean/cr_scratch/step83_change_list.md --checks A4-1,A4-2` | **green: A4-1 PASS 0, A4-2 PASS 0**; key rows 274, test rows 58 | MEASURED (`D:/Unleashed Robotics/_scratch/cutjig/open4/e83/audit_final.log`) |
| Same list with the test_A2h row deleted and one RETIRE reason blanked (`mut_list.md`) | A4-1 FAIL 1, A4-2 FAIL 1 | MEASURED |
| `step83_audit.py --static-inventory` | 245 test functions | MEASURED |
| pytest before | not run (no pytest) | MEASURED |

A4-3 and A4-4 are implemented and pass their fixtures. They run at gate 2 on the real before and after files.

Scratch: `D:/Unleashed Robotics/_scratch/cutjig/open4/e83/` (keys.json, overlay_rows.json, hand_rows.json, gen.py, gen2.py, build_list.py, hits.json, logs).

## 5 Gameplan lines to change

1. Steps row 8.3, Status cell.
Old:
```
| A4-1 to A4-4 red on an empty list; pytest before and after | Not started |
```
New:
```
| A4-1 to A4-4 red on an empty list; pytest before and after | Gate 1 list ready for Sean 2026-12-07 (research/sean/cr_scratch/step8.3_engineer_list.md, step83_change_list.md, step83_audit.py): A4-1 red 276 on an empty list, green on the list (A4-1 0, A4-2 0); keys 274 rows (ADD 149, CHANGE 26, VOID 72, KEEP 27), tests 58 (KEEP 33, REWRITE 9, RETIRE 10, EXPECTED-RED 6); decisions K-1 to K-3, D-3, D-4, P-1; pytest baseline not run (pytest not installed, P-1) |
```

## 8 Fix pass

Fix pass on the Software Engineer's RETURN (research/sean/cr_scratch/step8.3_software_engineer_review.md, FIX 1 to 11), 2026-12-07. P-1 ruled by Sean: pytest 9.2.0 in the venv `D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe`. Sections 1 and 3 above stand as the first pass; where this section differs, it governs. Previous list kept at `D:/Unleashed Robotics/_scratch/cutjig/open4/e83/step83_change_list_r1.md`.

### 8.1 pytest baseline (MEASURED)

Repo root, venv python, TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1, FIX 1 conftest in place, no builder run. Commands: `python -m pytest tests research/quinn/sketch3d/test_sketch3d.py --collect-only -q -p no:cacheprovider` and the same paths with `-q -rfE -p no:cacheprovider`. A bare root `--collect-only` gives the same 749 node IDs (sorted diff empty), so the FIX 1 conftest keeps the four fixture files out.

| Item | This run | Quinn 12.4 close | Difference |
|---|---|---|---|
| Collected | 749 | 749 | 0 |
| Pass | 692 | 694 | -2 |
| Fail | 57 | 55 | +2 |
| Error | 0 | 0 | 0 |
| Time | 957.7 s | 212.5 s | +745 s (no cause established) |

Failing node IDs, 57 (`D:/Unleashed Robotics/_scratch/cutjig/open4/e83/before_failed_ids.txt`; log `before_log.txt`, inventory `before_collect.txt`):
- tests/test_assembly.py: 19 (Step 7 MISSING / ABSENT parts, as Quinn).
- tests/test_exports.py: 30 (Step 7 MISSING STEP exports, as Quinn).
- tests/test_params_bom.py: test_P10_working_stroke_per_core_class, test_P22_live_files_have_no_banned_language, test_P22_control_planted_iso_string_fires (as Quinn).
- tests/test_step7_fix_controls.py::test_common_guard_shifted_partner_reads_its_known_overlap_and_an_invalid_result_raises (as Quinn).
- tests/test_thread_clamp.py::test_T7_holding_torque_prediction_record_with_labelled_inputs (as Quinn).
- research/quinn/sketch3d/test_sketch3d.py: test_t1234_layer_and_baseline, test_t1249_changes_from_r1, test_t1249_layer_and_baseline.

Differences, named:
1. test_t1247_frame_stiffness: red at Quinn's close (no ACCEPTED line), green now. The ACCEPTED line is in step12.4_engineer_layout.md `## Requirement and acceptance`. -1 fail.
2. test_t1234_layer_and_baseline: red, "MISSING out_run7/clash_load.json" and the other out_run7 files. +1 fail.
3. test_t1249_changes_from_r1 and test_t1249_layer_and_baseline: red, "MISSING research/quinn/sketch3d/out_r1/clash_load.json" and the other out_r1 files. +2 fail.

Items 2 and 3 come from Quinn's build-output directories `research/quinn/sketch3d/out_run7/` and `out_r1/`, which are absent from this checkout (MEASURED, ls). It is a pull from Quinn, not a params effect. Consequence for T-057: test_t1249_layer_and_baseline is already red before gate 2, so A4-4 never consults its row. The row stays as the record of the second cause (keys_changed14).

### 8.2 FIX items

| FIX | Applied | Where |
|---|---|---|
| 1 | Applied | `research/sean/cr_scratch/fixtures/step83/conftest.py`: `collect_ignore_glob = ["tests_*/*.py"]`; root collection 749, same set as the pinned paths |
| 2 | Applied | Change list section 2. Gate 2 now has 9 steps: pinned pre-run (venv, paths, flags, outputs in step83_runs/); red-first on T-001, T-006, T-027, T-059 and the new test_P18_stop_height_is_park_minus_stroke before the params edit, then green after it; after-run; A4-3 and A4-4 commands; builders last. T-009 is a refactor (green on both sides) and is left out of the red-first set |
| 3 | Applied as ruled | Decision P-1 rewritten: venv on D:, `--no-cache-dir` |
| 4 | Applied | T-001 criterion carries NEW_P15 and NEW_P17. New T-059 test_P15_key_present REWRITE. T-027 KEEP to REWRITE. Cross-check of all NEW_P11 to P17 tables against the list (MEASURED, script in the scratch folder): only NEW_P15 (8 keys; the 5 VOID entries keep value and status) and NEW_P17 (`stop.collar_top_z_min`) are touched; the 8 baseline node IDs exist |
| 5 | Applied | T-006 criterion: the base-side stop-key scan exempts `collet.core_stop_z` by name |
| 6 | Applied | Decision K-3: `Cut_mm` = round(cut_mm) (560, 378); `frame.members` keeps 0.01. T-017 REWRITE to KEEP; T-018 REWRITE to EXPECTED-RED, pending 8.4; gate 2 step 7 retires the "whole stock piece, no saw cut" sentence |
| 7 | Applied | T-047 names test_G1_measure_passes_its_good_value_and_fires_on_its_known_bad_control (case frame_footprint_y, in the baseline inventory). New T-060 KEEP `<module>` row (MEAS table), which A4-1c required once T-047 left the module |
| 8 | Applied red-first | a4_4 accepts REWRITE or EXPECTED-RED only with a reason and a Hold. New B fixture `a4_4_list_b_nohold.md` was SILENT on the old code ("FIXTURES BAD 1", MEASURED) and FIRES 1 after the patch. A4-2v: new dedicated B fixture `a4_2v_list_b.md` (FIRES 1); `a4_2_list_b.md` also gains a VOID row with reason "deleted" (B fires 3). `a4_1_list_z.md` T-1 Hold "pending 8.4". Holds filled on T-005, T-057, T-058. Detail 4 A4-4 wording in the audit docstring: "REWRITE or EXPECTED-RED with a reason and a Hold naming the clearing step" |
| 9 | Applied | K-085 `guide.k_stab_couple`, K-109 `guide.stiffness_stabilizer_frame`: status ASSUMED; source opens with the two-block basis and B7-2 (N18); Decision K-1 notes it |
| 10 | Applied | K-005 `base.foot_gusset_material`, K-013 `base.node_bracket_material`: New `printed.material_grade` |
| 11 | Applied | Gameplan line 1 below |

Review note taken: A4-3 runs on pytest inventories on both sides. The static inventory is not used again.

### 8.3 Counts after the fix pass (DERIVED from the list)

Keys: 274 rows, unchanged (ADD 149, CHANGE 26, VOID 72, KEEP 27). Tests: 60 rows (KEEP 34, REWRITE 9, RETIRE 10, EXPECTED-RED 7). The review predicted REWRITE 11, KEEP 32, total 59. The differences are FIX 6 (T-017 to KEEP, T-018 to EXPECTED-RED) and T-060. Held rows unchanged (N9: 1 test; N8: 2 tests, R2-16f/l/m/o, 10 ASSEMBLY.md items).

Limit added beside the build_parts limit (section 2): A4-1 does not follow module-table aliases (NEW_P15 and NEW_P17 class). The gate 1 table cross-check and A4-4 at gate 2 cover them.

### 8.4 Runs (MEASURED)

| Run | Result |
|---|---|
| `step83_audit.py --fixtures` | A4-1 Z 0 / B 1; A4-2 Z 0 / B 3; A4-3 Z 0 / B 1; A4-4 Z 0 / B 1; A4-4h Z 0 / B 1; A4-2v Z 0 / B 1: FIXTURES OK |
| `--list step83_change_list.md --checks A4-1,A4-2` | A4-1 PASS 0, A4-2 PASS 0; key rows 274, test rows 60 |
| `--checks A4-3,A4-4` with the baseline on both sides (identity, harness check only) | A4-3 PASS 0, A4-4 PASS 0 |
| pytest collect / full (venv) | 749 collected; 57 failed, 692 passed, 0 error; 957.7 s |

### Gameplan lines to change

1. Detail 8 rosters table, row 8.4 to 8.6, inputs cell (Software Engineer FIX 11).
Old:
```
| 8.4 to 8.6 | The Engineer, The Software Engineer, The Designer, The Loftsman, The Topologist | Step12.4_3D_Handoff.docx, jig3d_start.FCStd, design_12.4.yaml, placeholders.md, clash_report.md, params.yaml after 8.3, supplements/llm_plm_cad.md (7.2, 7.6, 8.4), Notes from Quinn 2026-12-07 |
```
New:
```
| 8.4 to 8.6 | The Engineer, The Software Engineer, The Designer, The Loftsman, The Topologist | Step12.4_3D_Handoff.docx, jig3d_start.FCStd, design_12.4.yaml, placeholders.md, clash_report.md, params.yaml after 8.3, research/sean/cr_scratch/step83_change_list.md section 5 (RETIRE replacements, pending and EXPECTED-RED rows: each becomes a test in the step's red-first plan), supplements/llm_plm_cad.md (7.2, 7.6, 8.4), Notes from Quinn 2026-12-07 |
```

2. Steps row 8.3, Status cell (replaces item 1 of section 5).
Old:
```
| A4-1 to A4-4 red on an empty list; pytest before and after | Not started |
```
New:
```
| A4-1 to A4-4 red on an empty list; pytest before and after | Gate 1 list ready for Sean 2026-12-07 after the Software Engineer fix pass (research/sean/cr_scratch/step8.3_engineer_list.md sections 1 to 8, step83_change_list.md, step83_audit.py): A4-1 red 276 on an empty list, green on the list (A4-1 0, A4-2 0); fixtures Z/B all pass; keys 274 rows (ADD 149, CHANGE 26, VOID 72, KEEP 27), tests 60 (KEEP 34, REWRITE 9, RETIRE 10, EXPECTED-RED 7); baseline 749 collected, 692 pass, 57 fail (Quinn 749 / 694 / 55: t1247 now green; t1234, t1249 x2 red on Quinn's absent out_run7/ and out_r1/); decisions K-1 to K-3, D-3, D-4 open; P-1 ruled (venv) |
```
