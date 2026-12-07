## Corrections to the brief

1. **The repo-root pytest set is no longer Quinn's set.** Since the Engineer's pass, four collectable files sit outside tests/: `research/sean/cr_scratch/fixtures/step83/tests_z/test_fix.py`, `tests_b/test_fix.py`, `tests_b/test_planted.py`, `tests_b3/test_fix.py` (MEASURED, find). The only other collectable file outside tests/ is Quinn's `research/quinn/sketch3d/test_sketch3d.py` (MEASURED). Quinn's 749 / 694 / 55 root run (MEASURED by Quinn) predates the fixtures. FIX 1.
2. **Counts confirmed:** 274 key rows and 58 test rows; A4-1 PASS 0, A4-2 PASS 0 on the list; `--fixtures` gives Z PASS / B FIRES for all four checks (MEASURED, run 2026-12-07, this review, hits in `D:/Unleashed Robotics/_scratch/cutjig/open4/s83/hits.json`).

## Verdict: RETURN (11 FIX items)

The audit is sound and small. The list has six rows that go red, or fail to excuse a red, at gate 2 (FIX 4 to 8). P-1 as written installs to C: (FIX 3). Gate 2 has no red-first step for the rewrites (FIX 2).

## 1 Audit script (step83_audit.py)

| Check | Detail 4 says | Script does | Z / B run (MEASURED) | Verdict |
|---|---|---|---|---|
| A4-1 | every changed or voided key: each test and probe file and function naming it (grep) has a row | 1a key row per required key (derived from sources, so empty list is red: 276); 1b Sean-owned rows owned by Sean with the signs column; 1c grep of ADD/CHANGE/VOID keys and retired terms over tests/ and tests/probes/, per function | Z 0, B 1 (`test_planted` names `column.spacing`) | Matches. 1a goes beyond Detail 4 (row per key); that is the change list itself, not ceremony. |
| A4-2 | RETIRE row has reason and replacement or "none" with reason | as stated, plus A4-2v (VOID row cites a ruling) | Z 0, B 2 (blank reason, bare "none") | Matches. A4-2v has no B fixture; it fires when probed by hand on reason "deleted" (MEASURED). FIX 8 adds the fixture. |
| A4-3 | node IDs gone after need a RETIRE row | set difference of `--collect-only -q` lines; base ID strips `[param]` | Z 0, B 1 (`test_hoist_line` deleted) | Matches. Both sides must come from the same source: the static inventory carries no parametrize IDs, so a static-before against a pytest-after reports every parametrized case as gone. Use pytest on both sides; drop the static inventory once P-1 lands. |
| A4-4 | newly red is REWRITE or expected red with a reason | red set from `FAILED`/`ERROR` lines of the `-rfE` log, mapped onto the collect list | Z 0, B 1 (`test_hoist_line` KEEP newly red) | Hole: a REWRITE row excuses a red test even when the rewrite was meant to turn it green. A `<module>` row never matches a node ID, so it excuses nothing. FIX 7, FIX 8. |

**Alias, f-string, built key.** A4-1 passes a function that reads a changed key through a module-level table: the grep hit lands on `<module>`, and the function that reads the table through `parametrize` carries no literal. Concrete miss: `tests/test_params_bom.py::test_P15_key_present` reads `NEW_P15`, which holds `base.plate_thickness` (12 ASSUMED; K-017 CHANGE to 0.0 DECLARED), `bolt_down.count` (4 ASSUMED; K-028 CHANGE to 0 DECLARED) and `bolt_down.method` (K-029 CHANGE, DECLARED). Three parametrized cases go red at gate 2 through `_problem` (value and status compared), and the function has no row (DERIVED, cross-check script `D:/Unleashed Robotics/_scratch/cutjig/open4/s83/tables.py`). Second: `test_P17_key_present` reads `NEW_P17` with `stop.collar_top_z_min` 152.75; K-191 changes it to 140.75, but T-027 says KEEP "value 50 unchanged" (DERIVED). Built keys: `f"{g}.{k}"` in `test_step6_parts.py` (LOFTSMAN_KEYS) checks existence only, and VOID keeps the leaves, so it stays green (DERIVED). No f-string param reads were found elsewhere in tests/ (MEASURED, grep).

Fix the rows (FIX 4). Leave A4-1 as it is. Teaching it to follow module-table aliases costs more than it saves: A4-4 catches these at gate 2, and a one-off table cross-check like the one above catches them at gate 1. Add the alias limit next to the build_parts limit in the report.

**Ceremony.** Keep: A4-1a/1c, A4-2, A4-3, A4-4 (each is a few lines and each fixture fires). Low value but cheap: the A4-1b column-count check, and the broad `park` term (it adds KEEP rows like T-015 because of function names). Drop after P-1: the static inventory path. The 63 per-row "Sean signs" cells could be one signature on the Sean-owned block; that is Sean's call, not a FIX.

## 2 Test dispositions

**REWRITE (9).** T-001: criterion stated and checkable but incomplete (no `NEW_P15`, `NEW_P17`; FIX 4). T-006: the criterion covers the '1000' literal but misses the base-side stop scan in the same test. K-048 promotes `collet.core_stop_z` to params. Its prefix `collet.` is in `base_side`, its last segment contains "stop" and not "stroke", so `bad == ['collet.core_stop_z']` and the test goes red (DERIVED; FIX 5). T-009: checkable: 7.5 + 1.3 - 0.8 = 8.0, so the literal 8 stays exact (DERIVED from params.yaml lines 238, 275, 227). T-017, T-018: depend on K-3 (FIX 6). T-033, T-036, T-037, T-045: criteria stated; measures pending 8.5 / 8.6, Hold cells filled. They stay red after gate 2 and must be treated as expected red by A4-4 (FIX 7).

**RETIRE (10).** Every reason holds against design_12.4.yaml `delete:` or a Quinn DN. T-010's replacement (`stop.height_z == upper.park_z - guide.stroke`, 947.84 - 625 = 322.84, bound 322.84 >= 172.84; DERIVED) is right, and the rename forces RETIRE under A4-3. T-035 "none" is sound (DN 55 (7)). Seven replacements name an "8.4 suite" or "8.5 suite" that no gameplan input row points to. As things stand they lapse (FIX 11).

**EXPECTED-RED (6).** T-039, T-050: pending 8.4, sound. T-047 is a `<module>` row and cannot excuse the node that goes red: `tests/test_step7_assembly.py::test_G1_measure_passes_its_good_value_and_fires_on_its_known_bad_control[frame_footprint_y]` (MEAS threshold `G("icd.footprint_y")`, good control 608 against 683.43; DERIVED). A4-4 stops gate 2 on it (FIX 7). T-005 (red before and after, so A4-4 never consults it), T-057 and T-058 have empty Hold cells and name no clearing step (FIX 8).

**Unrowed tests naming VOID or CHANGE keys.** By literal name: none (A4-1 PASS 0, MEASURED). By alias: `test_P15_key_present` (FIX 4). Through a table that names no key and reads a CHANGE schema: `test_P3_1540_unused` (T-016 KEEP) calls `int(r["Cut_mm"])`. Under K-3 as written, `Cut_mm` becomes 559.96 and `int("559.96")` raises ValueError (DERIVED; FIX 6). `test_P3_control_overallocation_fires` and `test_P3_control_extra_cut_in_main_table_fires` have no row and go red the same way through `bom_tools.check_allocation` unless it is changed (DERIVED).

## 3 Decisions

| Decision | Pick | Review |
|---|---|---|
| K-1 drop the two stabilizer exprs | Agree | Simplest. No test in tests/ evaluates params exprs (MEASURED, grep). Quinn's t1247 stale check skips keys held in the overlay. Condition: without the expr, DERIVED points at a two-block basis that DN 55 (4) removed, and the one-block hand figure is 0.109 against the 0.143 minimum (replan F-4). Tag the two leaves ASSUMED and name the basis in the leaf source (FIX 9). |
| K-2 rename to `material_grade` | Agree | Simpler than amending gate B2, which `test_P20_printer_filter_not_weakened` pins. Incomplete: Quinn's 12.4 overlay references `printed.material` in four values (lines 325, 426, 513, 544; MEASURED). The list updates K-045 and K-201 but leaves K-005 `base.foot_gusset_material` and K-013 `base.node_bracket_material` pointing at a key that will no longer exist (FIX 10). |
| K-3 complete `frame.members` with `source_mm`, `role`; saw cuts | Agree on the schema. Return the decimal `Cut_mm`. | Writing `Cut_mm` as whole mm in bom_stock_allocation.md (560, 378), with `frame.members.cut_mm` kept at 0.01, leaves `check_allocation`, `test_P3_1540_unused`, both P3 controls and the P5 compare (`round(m["cut_mm"])` against `int(Cut_mm)`) unchanged. A chop-saw cut list in whole mm is Sean's manufacturability rule applied (FIX 6). |
| D-3 carry test_P10_working_stroke as expected red | Agree | Red before and after (959.84 vs 965; 947.84 vs 953; DERIVED). Name the clearing item (FIX 8). |
| D-4 KEEP `icd.mass_target` 40, ask Quinn | Agree | No test compares W with the target. ICD_FROZEN pins 40, so KEEP keeps test_P10 green. |
| P-1 install pytest | Agree to install. Return the command. | `python -m pip install pytest` writes to the C: interpreter's site-packages and pip cache. Standing rule: nothing to C: (FIX 3). |

## 4 Gate 2 order and the before/after measurement

The order (pre-run, params, overlay, tests, regenerated files, after-run, A4-3 and A4-4) is sound except for three points:

- **Collection.** As the repo stands, a root run imports three modules named `test_fix` from directories with no `__init__.py`. pytest reports an import-file-mismatch collection error and, by default, runs no tests ("Interrupted: errors during collection") (DERIVED from pytest's default rootdir import mode; not run, P-1). FIX 1.
- **Red-first.** The REWRITE re-pins are written after the params edit, so no one sees them fail. Rewrite first and run only those node IDs on the old params.yaml; they must be red. Then edit params; they must turn green. That is one `tests/test_params_bom.py` run with no FreeCAD involved (FIX 2).
- **Same conditions on both sides.** Use the same interpreter, the same explicit paths and `-p no:cacheprovider`. Run no `freecadcmd` builder between the two runs: the CAD tests compare cached results/ files against params, and a rebuild between the runs would mix layout change with rebuild change.

**What A4-3 and A4-4 need from the before run.** A4-3: the `--collect-only -q` output, captured before any edit to tests/ or params.yaml, with the same paths as the after run. A4-4: that same collect file plus the `-q -rfE` log of the full run (the `FAILED <nodeid>` and `ERROR <nodeid>` summary lines). The before counts (collected, pass, fail) go next to Quinn's 749 / 694 / 55. With FIX 1 in place the sets should match; any difference is a pull from Quinn and is named before the edits (Detail 4).

## 5 FIX items

**FIX 1. Keep the 8.3 fixtures out of pytest collection.** Basis: section 4, Correction 1. Edit: create `research/sean/cr_scratch/fixtures/step83/conftest.py` containing:
```
collect_ignore_glob = ["tests_*/*.py"]
```
(The audit globs inside `tests_z/`, `tests_b/` and `tests_b3/` only, so it does not read this file.)

**FIX 2. Gate 2 order: red-first for the rewrites; pinned commands.** Basis: TDD method (red before green); A4-3 and A4-4 need identical collection sets. Edit change list section 2:
Old:
```
1. Pre-run: pytest `--collect-only -q` and full `-q -rfE` (needs P-1); record collected / pass / fail.
2. params.yaml: section 3 ADD and CHANGE rows; VOID marks; K-1, K-2, K-3 as ruled; R2-16 texts (section 6).
```
New:
```
1. Pre-run (needs P-1 and FIX 1), repo root, venv python, no builder run until step 8: `python -m pytest tests research/quinn/sketch3d/test_sketch3d.py --collect-only -q -p no:cacheprovider > before_collect.txt` and `python -m pytest tests research/quinn/sketch3d/test_sketch3d.py -q -rfE -p no:cacheprovider > before_log.txt`, saved to research/sean/cr_scratch/step83_runs/; record collected / pass / fail against Quinn's 749 / 694 / 55 and name any difference.
2. Red-first: section 5 REWRITE rows in tests/test_params_bom.py and the new test_P18_stop_height_is_park_minus_stroke written first; run those node IDs on the old params.yaml: each is red. Record the log.
3. params.yaml: section 3 ADD and CHANGE rows; VOID marks; K-1, K-2, K-3 as ruled; R2-16 texts (section 6). Rerun step 2's node IDs: each is green (or in an EXPECTED-RED or held REWRITE row).
```
Renumber the remaining steps. In the old step 7, name the A4-3 and A4-4 commands with the before and after files from step 1.

**FIX 3. P-1: install pytest into a venv on D:.** Basis: standing rule, nothing written to C:. The current command writes to the C: interpreter and pip cache. Edit Decision P-1:
Old:
```
(`python -m pip install pytest`, download from PyPI)
```
New:
```
(`python -m venv --system-site-packages "D:/Unleashed Robotics/_scratch/cutjig/venv"` then `"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" -m pip install --no-cache-dir pytest`, download from PyPI; nothing written to C:; the gate 2 runs use this python)
```

**FIX 4. Add rows for the module-table aliases.** Basis: section 1, alias miss (DERIVED). Edits: (a) T-001 criterion: append `; NEW_P15: base.plate_thickness 0.0 DECLARED, bolt_down.count 0 DECLARED, bolt_down.method K-029 text DECLARED; NEW_P17: stop.collar_top_z_min 140.75 DERIVED`. (b) New row:
```
| T-059 | `tests/test_params_bom.py` | `test_P15_key_present` | REWRITE | base.plate_thickness, bolt_down.count, bolt_down.method (via NEW_P15) | reads the re-pinned NEW_P15 (T-001); VOID entries keep value and status |  |  |
```
(c) T-027: disposition KEEP to REWRITE; names `upper.load_clearance, stop.collar_top_z_min (via NEW_P17)`; criterion `reads the re-pinned NEW_P17 (T-001): stop.collar_top_z_min 140.75 DERIVED; upper.load_clearance 50 unchanged`. Recount: REWRITE 11, KEEP 32, total 59.

**FIX 5. T-006: the base-side stop scan meets `collet.core_stop_z`.** Basis: K-048 ADD; `base_side` includes `collet.`; DERIVED red. A rename would break the sketch readers that use the name (check_sketch.py, check_stack.py, checks_s4.py; MEASURED, grep). Edit T-006 criterion: append `; the base-side stop-key scan exempts collet.core_stop_z by name (core-seat ledge height, not the descent stop; precedent collet.core_seat_width, renamed from core_stop_width)`.

**FIX 6. K-3: whole-mm `Cut_mm` in the allocation table.** Basis: `int("559.96")` raises in test_P3_1540_unused (T-016 KEEP), in both P3 controls and in `check_allocation` (DERIVED). Whole-mm saw cuts keep those four unchanged and suit the shop. Edits: Decision K-3 append `; bom_stock_allocation.md Cut_mm = round(frame.members cut_mm) (C 560, A/B 378), frame.members keeps 559.96 / 377.68; check_allocation unchanged`. T-017: REWRITE to KEEP, criterion `whole-mm saw cuts from 644 and 468; check_allocation unchanged (K-3)`. T-018: criterion `unchanged rule (round(cut_mm) == Cut_mm); red until results/frame_profiles.json is rebuilt`, disposition EXPECTED-RED, Hold `pending 8.4`. Gate 2 step "bom_stock_allocation.md regenerated": add `gen_stock_md writes round(cut_mm); the 'whole stock piece, no saw cut' sentence retires with the 1540 sentence`. If Sean keeps 0.01 cuts instead: T-016 becomes REWRITE (float parse), and both P3 controls need rows.

**FIX 7. T-047 names the node, not the module.** Basis: A4-4 matches node IDs; the `[frame_footprint_y]` case goes red (DERIVED). Edit T-047:
Old:
```
| T-047 | `tests/test_step7_assembly.py` | `<module>` | EXPECTED-RED | icd.footprint_y | Step 7 frame footprint against the 12.4 keys until the 8.4 build |  | pending 8.4 |
```
New:
```
| T-047 | `tests/test_step7_assembly.py` | `test_G1_measure_passes_its_good_value_and_fires_on_its_known_bad_control` | EXPECTED-RED | icd.footprint_y (MEAS, case frame_footprint_y) | good control 608 against 683.43 until the 8.4 build; other cases unchanged |  | pending 8.4 |
```

**FIX 8. A4-4 accepts a newly red test only when the row names its clearing step.** Basis: section 1. A REWRITE meant to go green should not excuse a red, and the brief asks for the clearing step on every EXPECTED-RED. Edits: (a) step83_audit.py `a4_4`:
Old:
```
    ok = {(t["file"], t["func"]) for t in tests
          if t["disp"] in ("REWRITE", "EXPECTED-RED") and len(t["reason"].strip()) >= 5}
```
New:
```
    ok = {(t["file"], t["func"]) for t in tests
          if t["disp"] in ("REWRITE", "EXPECTED-RED") and len(t["reason"].strip()) >= 5 and t["hold"].strip()}
```
(b) Fixture `a4_1_list_z.md` T-1 Hold `pending 8.4`. (c) `a4_2_list_b.md`: add a VOID row with reason `deleted`, so A4-2v has its B case. (d) Hold cells: T-005 `cleared by Quinn (park rule U13, D-3)`; T-057, T-058 `cleared by Quinn (batch 8 item; file read-only to this gameplan)`. (e) Update Detail 4 A4-4 wording in the report: "REWRITE or EXPECTED-RED with a reason and a Hold naming the clearing step".

**FIX 9. K-1: tag the two stabilizer values ASSUMED.** Basis: style rule (DERIVED needs a derivation on the current design); DN 55 (4) one block; F-4 hand figure 0.109 < 0.143. Edit K-085 and K-109: Status `DERIVED` to `ASSUMED`; the params source text begins `two-block value accepted by Quinn 2026-12-07 (DN 29), expr dropped at 8.3; one-block estimate open as B7-2 (N18):`.

**FIX 10. K-2: repoint the two Sean-owned references.** Basis: the overlay's four `value: printed.material` references (MEASURED); the list renames the leaf and updates two of the four. Edit K-005 and K-013 New:
Old:
```
printed.material
```
New:
```
printed.material_grade
```

**FIX 11. Carry the RETIRE replacements and pending rows into 8.4 to 8.6.** Basis: seven replacements name an 8.4 or 8.5 suite, and the 8.4 to 8.6 input row names params.yaml only. See gameplan line 1.

## Gameplan lines to change

1. Detail 8 rosters table, row 8.4 to 8.6, inputs cell.
Old:
```
| 8.4 to 8.6 | The Engineer, The Software Engineer, The Designer, The Loftsman, The Topologist | Step12.4_3D_Handoff.docx, jig3d_start.FCStd, design_12.4.yaml, placeholders.md, clash_report.md, params.yaml after 8.3, supplements/llm_plm_cad.md (7.2, 7.6, 8.4), Notes from Quinn 2026-12-07 |
```
New:
```
| 8.4 to 8.6 | The Engineer, The Software Engineer, The Designer, The Loftsman, The Topologist | Step12.4_3D_Handoff.docx, jig3d_start.FCStd, design_12.4.yaml, placeholders.md, clash_report.md, params.yaml after 8.3, research/sean/cr_scratch/step83_change_list.md section 5 (RETIRE replacements, pending and EXPECTED-RED rows: each becomes a test in the step's red-first plan), supplements/llm_plm_cad.md (7.2, 7.6, 8.4), Notes from Quinn 2026-12-07 |
```

## Re-check

Inputs: step8.3_engineer_list.md section 8, step83_change_list.md (60 test rows), step83_audit.py, fixtures/step83/. Runs used the venv python `D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe`, TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1.

| Run (this re-check) | Result | Tag |
|---|---|---|
| `step83_audit.py --fixtures` | A4-1 Z 0 / B 1; A4-2 Z 0 / B 3; A4-3 Z 0 / B 1; A4-4 Z 0 / B 1; A4-4h Z 0 / B 1; A4-2v Z 0 / B 1; FIXTURES OK | MEASURED |
| `--list step83_change_list.md --checks A4-1,A4-2` | A4-1 PASS 0, A4-2 PASS 0; key rows 274, test rows 60 | MEASURED |
| `python -m pytest --collect-only -q -p no:cacheprovider` (bare repo root) | 749 collected, 0 node IDs under fixtures/step83, 1 node ID for `[frame_footprint_y]` | MEASURED |

| FIX | State | Evidence |
|---|---|---|
| 1 | CLOSED | fixtures/step83/conftest.py holds `collect_ignore_glob = ["tests_*/*.py"]`. Bare root collection gives 749 with no fixture node (MEASURED). |
| 2 | CLOSED | Section 2 now has 9 steps: pinned pre-run (venv, explicit paths, `-p no:cacheprovider`, output files); red-first run of T-001, T-006, T-027, T-059 and the new P18 test on the old params; green rerun after the params edit; after-run with the same command; A4-3 and A4-4 commands named; builders only after step 8. T-009 is left out of the red-first set as a refactor (8.0 on both sides, DERIVED); that is correct. |
| 3 | CLOSED | P-1 is ruled: a venv on D: with `--no-cache-dir`, pytest 9.2.0. |
| 4 | CLOSED | T-001 names NEW_P15 and NEW_P17. T-059 `test_P15_key_present` is REWRITE. T-027 is REWRITE and names `stop.collar_top_z_min` 140.75. |
| 5 | CLOSED | T-006 criterion exempts `collet.core_stop_z` by name, with its reason. |
| 6 | CLOSED | K-3 sets `Cut_mm` = round(cut_mm) (560, 378). T-016 and T-017 are KEEP with `check_allocation` unchanged. T-018 is EXPECTED-RED, pending 8.4. Gate 2 step 7 retires both generator sentences. |
| 7 | CLOSED | T-047 names `test_G1_measure_passes_its_good_value_and_fires_on_its_known_bad_control`, which is in the collection (MEASURED). T-060 KEEPs the `<module>` hit. |
| 8 | CLOSED | `a4_4` requires a Hold (lines 289-290). The new B fixture was SILENT on the old code and FIRES 1 now (Engineer, MEASURED; the FIRES result reproduced here). A4-2v has its own B fixture (FIRES 1). Holds are filled on T-005, T-057 and T-058. |
| 9 | CLOSED | K-085 and K-109 are ASSUMED, and the source opens with the two-block basis, B7-2 and N18. |
| 10 | CLOSED | K-005 and K-013 New = `printed.material_grade`. |
| 11 | CLOSED in the list, pending in the gameplan | The Engineer's section 8 gameplan item 1 carries the edit. The gameplan does not hold it yet (grep "step83_change_list.md section 5" in gameplan.md: 0, MEASURED). It is repeated below for the orchestrator. |

**Baseline difference (749 / 692 / 57 against Quinn's 749 / 694 / 55).** The difference is named and none of it comes from params. t1247 went green (the ACCEPTED line is now present). t1234 and both t1249 tests are red because Quinn's `out_run7/` and `out_r1/` are absent from this checkout. All three are red before gate 2, so A4-4 never consults their rows. T-057 stays as the record of the keys_changed14 cause. The missing build outputs are a pull from Quinn and go in the next Quinn batch; they do not block gate 1. The 957.7 s run time against 212.5 s has no stated cause. It changes no result. Note it at gate 2 if the after-run differs.

**Residual risk, accepted.** test_t1247_frame_stiffness is green before and has no row. If promotion turns it red, A4-4 stops gate 2 on it. That is the intended behaviour; no row is needed in advance.

### Verdict: SIGN

The test audit and the change list (274 key rows, 60 test rows) are signed for Sean at gate 1.

### Gameplan lines to change

1. Detail 8 rosters table, row 8.4 to 8.6, inputs cell (FIX 11; same text as Engineer section 8 item 1).
Old:
```
| 8.4 to 8.6 | The Engineer, The Software Engineer, The Designer, The Loftsman, The Topologist | Step12.4_3D_Handoff.docx, jig3d_start.FCStd, design_12.4.yaml, placeholders.md, clash_report.md, params.yaml after 8.3, supplements/llm_plm_cad.md (7.2, 7.6, 8.4), Notes from Quinn 2026-12-07 |
```
New:
```
| 8.4 to 8.6 | The Engineer, The Software Engineer, The Designer, The Loftsman, The Topologist | Step12.4_3D_Handoff.docx, jig3d_start.FCStd, design_12.4.yaml, placeholders.md, clash_report.md, params.yaml after 8.3, research/sean/cr_scratch/step83_change_list.md section 5 (RETIRE replacements, pending and EXPECTED-RED rows: each becomes a test in the step's red-first plan), supplements/llm_plm_cad.md (7.2, 7.6, 8.4), Notes from Quinn 2026-12-07 |
```

## Gate 2 review

Inputs: step8.3_engineer_list.md section 9, step83_test_retirement.md, step83_runs/ (before and after collects and logs, red-first logs, unrowed_reds.txt, t1246_reason.txt), `git diff`. My runs used the venv python, TMP and TEMP on D:, and PYTHONDONTWRITEBYTECODE=1. Scratch: `D:/Unleashed Robotics/_scratch/cutjig/open4/s83/` (six.log, spot.py, a.txt, b.txt).

| Run (this review) | Result | Tag |
|---|---|---|
| `step83_audit.py --checks A4-1,A4-2,A4-3,A4-4` on the list with the step83_runs before and after files | all four PASS 0; 274 key rows, 65 test rows | MEASURED |
| Red set difference, before_log against after_log | 57 to 70; 3 cleared (A1c, A1d, A2h, all RETIRE); 16 new, each with a row | MEASURED |
| `pytest research/quinn/sketch3d/test_sketch3d.py -k "test_t3d4_echo or test_t1246_sean_owned"` | 6 failed, 71 deselected | MEASURED |

### (1) REWRITE: red before, green after

Five REWRITE rows were executed in tests/test_params_bom.py: T-001 (ICD_FROZEN, CHANGED), T-006, T-027, T-059, plus the T-010 replacement (T-065). On the old params, redfirst_log.txt has 14 failed: test_P10_icd_frozen, test_P18_changed_value x7, test_P15_key_present x3, test_P17_key_present[stop.collar_top_z_min], test_P10_stop_ownership and test_P18_stop_height_is_park_minus_stroke. The 28 passes are the unchanged parametrized cases and T-009. On the new params, redfirst_green_log.txt has 42 passed (MEASURED). T-009 is green on both sides, as ruled: 7.5 + 1.3 - 0.8 = 8.0 (DERIVED). The diff matches each criterion: values re-pinned, `three pads` plus `stop.rated_load:.2f` asserted, `collet.core_stop_z` exempted, `plate` read from three keys.

The other four REWRITE rows (T-033, T-036, T-037, T-045) were not edited (section 9.5). Their Hold cells say "pending 8.5 / 8.6", which reads as if the measure were pending and the code done. T-045 is one of the 16 newly red. FIX 1.

### (2) RETIRE table

step83_test_retirement.md has 10 rows (T-010, T-030, T-031, T-035, T-038, T-041 to T-044, T-046). Each has an old criterion, a reason and a replacement. T-035's replacement is "none" with a reason. A4-3 passes on the real inventories: 749 - 10 + 1 = 740 (MEASURED).

### (3) Newly red tests, rows and Holds; the six ruled Quinn tests

Each of the 16 newly red maps to a row with a reason and a Hold: T-018, T-039, T-047, T-050 pending 8.4; T-045 pending 8.6 (see FIX 1); T-058 x5 Quinn; T-063 x5 and T-064 Quinn re-base. A4-4 PASS 0 (MEASURED).

The diagnosis holds. All four T3D-4 echo findings are offset by exactly 12.00. Tie underside 2056.45 against echo 2068.45, highest point 2106.45 against 2118.45, and moving top 2050.295 against 2062.30 (12.005, inside the 0.01 tolerance on top of 12.00) (MEASURED, six.log). `echo()` subtracts `params().get("base.plate_thickness")` from ECHO_R7 (test_sketch3d.py l.70 to 74). params.yaml l.499 now holds 0.0 DECLARED, where run 7 had 12. The built tie underside 2056.45 = 1975.40 + 81.05 (DERIVED) agrees with `frame_upper.top_tie_z` 1975.4. T12.4-6 reports 45 Sean-owned keys "not changed in the 12.4 overlay" (MEASURED); promotion makes params equal the overlay. Both tests are Quinn's assumption that nothing is promoted. They are not params errors.

### (4) params against the list

- **Spot check** (MEASURED, spot.py, seed 83): 10 ADD (K-164, K-154, K-024, K-036, K-130, K-009, K-013, K-072, K-057, K-048), 5 CHANGE (K-117, K-029, K-028, K-193, K-052) and 5 VOID (K-256, K-254, K-262, K-247, K-260). Value and status match the list in each case. Each VOID leaf keeps its value and has the source prefix `VOID 2026-12-07 (...)`.
- **Full sweep:** all 149 ADD keys present (the three `material` rows under their `material_grade` names). All 25 VOID rows with a params leaf carry the prefix. The 30 prefixed leaves all trace to a VOID row or group row.
- **K-1:** K-085 and K-109 are ASSUMED, have no `expr`, and the source opens "two-block value accepted by Quinn 2026-12-07".
- **K-2:** no leaf named `material`. `printed.material_grade` is "Prusament PC Blend Carbon Fiber". Four values point to `printed.material_grade`: top and bottom bracket, K-005, K-013.
- **K-3:** `frame.members` holds C 644 / 559.96 x1 and A/B 468 / 377.68 x2, each with `source_mm` and `role`. bom_stock_allocation.md lists 560 and 378, and both old sentences are gone.
- **Overlay:** docs/sketches/proposed_params.yaml loses 40 leaves (614 to 574). Every section-4 key is gone from the overlay and present in params. Keys in both files: none (MEASURED).

### (5) Files outside the list

`git diff --name-only` lists 12 files. Eleven are in the list's set: params.yaml, the overlay, three test files, bom_tools.py (K-3 / FIX 6), bom_stock_allocation.md, report_assumptions.md, step2_lift_decision.md (one hunk, section 6 R2-16 rows only), the change list and the engineer list. The twelfth, `results/p2_counts.json`, is written by test_P2 on every pytest run, so it is a run artefact, not an edit. ASSEMBLY.md is unchanged (N8). No production file is outside the list.

### Verdict: FIX (1 item)

**FIX 1. Record the four deferred REWRITEs as deferred.** Basis: check (1). These rows were not rewritten at 8.3, and section 5 is the input to 8.4 to 8.6, so the Hold must say so. Edit the Hold cells in step83_change_list.md section 5:

T-033:
Old:
```
|  | pending 8.6 |
```
New:
```
|  | test not edited at 8.3; rewrite at 8.6 with the stop-path measure (G-3) |
```
T-036:
Old:
```
|  | pending 8.5 measures |
```
New:
```
|  | test not edited at 8.3; rewrite at 8.5 with the stand fit measures |
```
T-037:
Old:
```
|  | pending 8.6 measures |
```
New:
```
|  | test not edited at 8.3; rewrite at 8.6 with the rail and carriage fit measures (G-4) |
```
T-045:
Old:
```
|  | pending 8.6 build |
```
New:
```
|  | test not edited at 8.3; red until rewritten at 8.6 on the descent-arm pad (R2-10) |
```
The Old strings are unique within each row; match on the row ID. A4-4 stays at 0 because every Hold remains non-empty. Once applied, the gate 2 record is signed with no further review.

### Gameplan lines to change

none beyond the Engineer's section 9 Status line. FIX 11's 8.4 to 8.6 inputs line (Re-check section) still stands if it has not been applied.
