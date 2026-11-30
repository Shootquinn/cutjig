## Corrections to the brief

1. **The four K4 parallel-only failures are not caused by concurrency or shared wip paths. They are caused by sys.path state the fix pass itself introduced.**
   - The Engineer's FIX 6 change to `step14_fixtures.deps_run_s2` (DEPS-Z4) patches `cs.load_module` to load `fixtures/deps_tree/s2_plan.py`.
   - That frozen script runs `sys.path.insert(0, HERE)` on import (line 16), with HERE = fixtures/deps_tree. Nothing removes it.
   - Every later `importlib.import_module("s1_side_poses" | "s2_plan" | "s3_jackscrew_section")` in the same worker (`builders._script_ctx`) then resolves to the frozen pre-R8 copies in deps_tree.
   - Reproduced in one process, with no other process running (MEASURED, p5rs\work\seq_deps_first.log). Run alone, K4-Z9 reads clean. After DEPS-Z4, sys.path[0] = fixtures\deps_tree and `s1_side_poses.__file__` = deps_tree\s1_side_poses.py:
     - K4-Z9, K4-Z27 and K4-B62 read "TypeError: draw_gear_section() missing 1 required positional argument: 'rise'".
     - K4-B35 reads 15 issues, planted 1.
   - These are byte-for-byte the full-run observations.
   - The four read no wip or record path. Their `reads` in p5f\work\full_results.json are params, overlay, specs, scripts, fixtures and five fixtures/deps_tree files (MEASURED).
2. **The fix pass's "23 attributed to the S3 r9 script" is 26 as written.** 14 K8 + 9 K4 + 3 plants (K4-B68, B69, B83) = 26. With 5 + 2 + 1 + 4 that sums to 38 (DERIVED from fix-pass section 3). The orchestrator's "remaining 15" therefore holds the 3 retired-row plants, 5 S3 fixture plants, 2 S3 spec content controls, K7-B20 and the 4 parallel-only K4 controls.
3. **K4-B69 in the full run was also DEPS pollution.** It read "KeyError: 'place'" there. In an `--only` run without DEPS it reads clean (planted 1) (MEASURED, p5rs\work\m38.json). Its real defect is a lost plant, not an error.

## 1 Findings

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p5rs\`. It holds:
- `live\`: a byte copy of docs/sketches and params.yaml.
- `del\`: the branch-deletion tree, built by p5\scripts\mkdel.py plus t2, cap and form applied by hand.
- `work\`: logs.

TMP and TEMP were `D:/Unleashed Robotics/_scratch/cutjig/tmp` in every process. 0 `tmp*` entries were created under C:\Users\UR\AppData\Local\Temp during this pass (MEASURED). Nothing under docs/sketches was written.

Runs (selected, Quinn note 1; none is a run of record):
- R1. `--only` the 26 new branch Bs on `del\` (jobs 8): B fired 0/26, i.e. 26/26 mismatch. 22 read clean; 4 fire with the planted reason or count lost (S6-2-Bw, S6-5-Bo, S6-5-Bn, S6-7-Bs). 35.9 s wall, 159.8 control-seconds (MEASURED, work\del_sel.log).
- R2. The same 26 on the live code: 26/26 match in the fix-pass full run (MEASURED, p5f\work\full_results.json).
- R3. `--only` the 38 full-run mismatches on `live\` with no DEPS control selected (jobs 12): Z 2/7, B 2/31. K4-Z9, B35, B62 and Z27 match; the other 34 mismatch. 92.7 s wall, 954.4 control-seconds (MEASURED, work\m38.log, m38.json).
- R4. `check_sketch.py s3 --rev 10` on `live\`: the r9 script drawing the live r10 spec (MEASURED, work\s3r10.log, live\docs\sketches\wip\s3_checks_r10.json):
  - K4 fail, 45 issues.
  - K5, K6 and K7 fail.
  - K8 fail, 7 issues.
  - S3-1 fail (stall-down arrow at u -230 points -Z).
  - S3-2, S3-3, X1, SYM, RPT and SYM-P pass.
- R5. Sequence DEPS-Z4, then K4-Z9, Z27, B62 and B35 in one process (MEASURED, work\seq_deps_first.log; see Correction 1).

| # | My finding | Status | Measurement |
|---|---|---|---|
| FIX 1 | 24 branches without a B | **CLOSED** | 21 S6 Bs (tags a to s, w; g = S6-6-B4) and S3-1-Bt1 to Bt3, plus S3-2-Bcap and S3-3-Bform. All match live (R2) and all are red on branch deletion (R1). Tag t2 was re-based on the FIX 6 text ("both flags but loads tension_per_screw") and deleted by hand. |
| FIX 2 | Groove type admitted by S6-5 alone; S6-FULL hides K content | **OPEN, class repeat** (3 parts) | (a) K5 admission: closed (GROOVE-Z2, GROOVE-B2 match). (b) The K7 groove branch (`_assess_pair` nonconv with GROOVE_ROWS, `pair_measure_nonconvex`) has no B. GROOVE-B3 was not written, so this is the FIX 1 class again. (c) S6-VERD records pass or fail per check only. K4, K5, K6, K7 and K8 are expected "fail", so a new issue on the faithful drawing inside any of those five moves no verdict. The original "hides it" defect stands for 5 of 9 K checks (read: s6_fixtures.S6_VERDICTS, s6_verdicts). (d) The K8 convention-4 converse on the multi-Axes figure is open (fix pass section 5 item 9). |
| FIX 3 | Duplicate-key lint over every YAML | **CLOSED** | `SpecDict.duplicates`, `Params.params_duplicates`, K2 reads both. DUPKEY-B2 and B3 match (R2). Each spec is linted on its own sketch run, so all five specs and params.yaml are covered. |
| FIX 4 | Delete S3-3 cross_record | **CLOSED** | The reader is gone (checks_s3 l.431). S3-3-Bform matches live and is red by deletion (R1). `_records` is kept with a named reader (step15_fixtures l.279). The 13 "temp left by S3-3-*" entries are gone from full.log (MEASURED). |
| FIX 5 | No absolute live values in B reasons | **OPEN, class repeat** | K2-B4 and B5 are closed ("50.00 apart", "5.00 apart"); K5-B31, B32 and B36 are closed (key expressions). K4-B31 still reads "z_S 1020.84 against check_stack nut_z at start 1030.84" (manifest l.530) and mismatches in R3. Every K4 and K8 S3 control re-based for S3 r10 must follow the rule. |
| FIX 6 | DEPS-Z4 reads live state | **CLOSED on its own row; opened NEW 1** | DEPS-Z4 matches on frozen inputs. Its implementation leaves fixtures/deps_tree at sys.path[0] (NEW 1). |
| FIX 7 | 202 K-family mismatches to 0 | **OPEN** | 38 in the full run; 34 in R3 without DEPS pollution. Classification in section 2. |
| NOTE 1 | s6_fixtures dead code | CLOSED | grep: no tempfile, `_new_tmp`, `_cleanup_tmp`, `_records_dir` or atexit. |
| NOTE 2 | cap_key required | CLOSED | S3-2-Bcap matches and is red by deletion (R1). |
| NOTE 3 | `_summ` hides the planted text | OPEN (follows FIX 7) | 13 of the 34 R3 mismatches read "reason lacks" behind a noisy base. |
| NOTE 4 | Groove r literals | CLOSED | Per the fix pass; GROOVE-Z and S6-5-Z match (R2). |
| NOTE 5 | spec_fixes | Partly closed | F1 and F3 are deleted; F2 waits on The Designer. S6-7-Z still runs a fixed spec. |

**NEW 1. DEPS-Z4 pollutes the worker's sys.path, so script imports bind to frozen copies.** The fix pass introduced this (Correction 1).
- Required fixes:
  - `_script_ctx` (and `s3_fixtures.k4_ring_mass`, `builders` l.3171) load each script by path through `cs.load_module(HERE.parent / f"{name}.py", name)`, not by name through sys.path.
  - `run_control` snapshots `sys.path` and the sys.modules entries for the four script names before each control and restores them after.
  - `deps_run_s2` restores sys.path in its `finally`.
- Controls:
  - RUN-Z (new): DEPS-Z4 then K4-Z9 in one process, both match.
  - RUN-B (new): a fixture that inserts fixtures/deps_tree at sys.path[0]; the next `_script_ctx("s1")` reads the live script's file.
  - Each is red on the current code (R5 is the red evidence for RUN-Z).
- Rule scope: every fixture that runs a script from a temporary or frozen tree. `_deps_tree` copies FROZEN_INPUTS into temporary docs/, and any `cs.main` run from there inserts that directory too.

**NEW 2. `sketch_common.GROOVE_ROWS` is process state under a constant's name.**
- It breaks two things:
  - **The draw cache.** K7 sets the set per call (l.4962). After a K7 on S6, `builders.patched_constants` reports `sketch_common.GROOVE_ROWS`. Every later `draw_cache` call in that worker then bypasses the process and disk cache and rebuilds (MEASURED: `[]` before, `['sketch_common.GROOVE_ROWS']` after one update).
  - **checks_s1.** `checks_s1` l.176 calls `assess_pair` and reads whatever set the last K7 in the worker left.
- Fix: pass the groove row set on ctx (or as an `assess_pair` argument) and delete the module-level set.
- Controls:
  - DRAW-B5 (new): K7 on the S6 fixture, then `disk_status("script s1", ...)` reads "hit", not "bypass". Red on the current code.

**NEW 3 (orchestrator note on shared paths).** K4-Z9, B35, B62 and Z27 read no shared wip or record path (Correction 1). The shared write the orchestrator names is real:
- `CONTROLS_PARTIAL` is one fixed path (check_sketch l.512). Two concurrent `--only` or `--fast` runs overwrite each other's file.
- Fix: a run-unique partial name (`fixtures/controls_results_partial_<UTC timestamp>_<pid>.json`), written by `os.replace` from the run root, with the console line naming it.
- The record path `controls_results.json` takes an O_EXCL lock for the run's duration. A second full run refuses with the holder's pid.
- Controls:
  - SEL-B7: two `controls_dst` calls in one second give two paths.
  - ACC-B4: a held lock refuses a second record run.
- The draw cache already sits under the per-run root (l.941) and is not shared.

**NOTE 6. Runtime (reported, no threshold).**
- The fix-pass full run was 827 controls, 393.2 s wall at 12 jobs, 4370.2 control-seconds (MEASURED, p5f\work\full_results.json).
- STOP S6-W accepted 297.5 s for 701 controls.
- NEW 2's cache bypass adds rebuilds in any worker after an S6 K7. Re-measure at the pre-M2 run of record after NEW 2 lands.

## 2 The 38 full-run mismatches (orchestrator note)

**The 23 "S3 r9 script" controls do not clear at S3 r10 by themselves.** R4 is the dry run on the r10 spec. The present s3_jackscrew_section.py (r9) on the live spec reads:
- K4 45 issues: anchor-record misses on nut_c, anchor_c and load_comp_c, and 0.71 mm (4.2 px) K4 p offsets on wingnut_sweep, core_750, drill_head and others.
- K8 7 issues: drill_bevel not mirrored; drill_bevel, iris_bevel and iris_pinion_c taper and face_rises with no four-vertex tooth-rim piece.

Those 22 controls (all except K8-B112) clear only when the S3 r10 script draws the 1.5 rows (bevel tooth-rim pieces, leader endpoints on their parts, anchor fractions) so that K4 and K8 read 0 on the S3 base. They are then re-run and re-counted: K4-B26 7 against 4, K4-B30 5 against 7. One of the 23 is misfiled: K8-B112 errors with StopIteration because its plant pops the hatch of row `gear`, which the live s3_spec no longer has (grep: no `id: gear`). It is a retired-row plant.

| Class | Controls | Count | Closes by |
|---|---|---|---|
| S3 base noise (r9 script on the r10 spec) | K8-Z17, Z18, Z22, B91 to B96, B113, B117, B119, B122; K4-Z8, B26 to B31, B36, B64 | 22 | the S3 r10 script, K4 = 0 and K8 = 0 on the S3 base (R4 lists what fails today); re-count and reason re-base (FIX 5) |
| Retired-row plant | K8-B112 (row `gear`), K4-B68 (`drill_top_block`), K4-B69, K4-B83 (load_comp_c over motor23_c / pinion_c: read clean in R3) | 4 | re-plant on the successor rows (drill_bevel, back_cap); each re-plant red on the faithful fixture |
| S3 fixture plants lost or miscounted | K8-B54 (164 against 141), K8-B60, K8-B69, K8-B85, K7-B37 | 5 | re-plant / re-count after the S3 r10 base is clean |
| S3 spec content (Designer) | K7-Z18, K7-B35 (drill_tube\|back_cap C 0.100; S3 stop sleeve without the top plate) | 2 | Designer values into s3_spec, S3 r10 |
| Fixture re-count | K7-B20 (35 against 12; the 45-degree plant also hits rail, carriage and ear) | 1 | re-count, or narrow the plant |
| DEPS sys.path pollution | K4-Z9, K4-B35, K4-B62, K4-Z27 | 4 | NEW 1 (all four match without it, R3) |
| **Total** | | **38** | |

**What must hold for the pre-M2 run of record to be green:**
1. NEW 1 has landed with RUN-Z and RUN-B, so no control can bind a script from a frozen or temporary tree.
2. NEW 2 has landed, so the draw cache serves its drawings after an S6 K7.
3. S3 r10, S1 r11 and S2 r12 are drawn by their r10/r11/r12 scripts with K4, K5, K7 and K8 at 0 on each base. RECORD_SPECS drops its s1 and s2 entries, and no script-drawn control reads a frozen spec.
4. Every retired-row plant (the 4 above, and every RECORD_SPECS-era plant on gear, bearing, guide ties and drill_top_block) is re-planted on its successor row and shown red on the re-planted fixture.
5. The K7 groove branch has its B, and S6-VERD records issue counts or issue heads per failing check (FIX 2 (b), (c)).
6. B reasons carry key names and deltas only (FIX 5).
7. The Designer's S3 values for K7-Z18 / B35 and the F2 roller stud are in the specs. spec_fixes is deleted.
8. A selected run of K3, K4, K5, K7, K8, K9, DEPS, GROOVE, S6-VERD, RUN and DRAW, plus `--fast`, reads 0 mismatches. No concurrent `--controls` run shares its results path (NEW 3).

## 3 Signatures

| Rule | Signature |
|---|---|
| S6-1 to S6-11 control set, one B per branch | SIGNED (FIX 1: 21 S6 branch Bs red by deletion, match live) |
| S3-1 re-base and case-flag lint | SIGNED (Bt1 to Bt3 red by deletion) |
| S3-2 cap_key | SIGNED (unchanged; Bcap added) |
| S3-3 local segment | SIGNED (cross_record deleted, Bform red by deletion) |
| Race-groove section-piece type | NOT SIGNED: the K7 groove branch has no B (FIX 2 (b), class repeat) |
| S6-FULL expected verdicts (S6-VERD) | NOT SIGNED: verdict-only record hides new issues in the 5 expected-fail K checks (FIX 2 (c), class repeat) |
| Duplicate-key lint (K2), every YAML | SIGNED |
| DEPS-Z4 frozen inputs | SIGNED on its row; NOT SIGNED as a harness change until NEW 1 lands |
| B reason texts | NOT SIGNED: K4-B31 (FIX 5, class repeat) |
| Pruning | GROOVE-B stays until the K7 groove B lands (my 1.4/1.5 ruling unchanged); no control pruned |

## 4 Gameplan lines to change

1. Detail 1.5, insertion after the Cross-review line of detail 1.5 (line 377 as read today). Apply after research/sean/cr_scratch/step1.5_software_engineer_redfirst_check.md item 1.
Insert after:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; up-thrust and torque loop order).
```
New:
```
1.5 (c) Software Engineer re-check (research/sean/cr_scratch/step1.5_software_engineer_p5_recheck.md): FIX 1, 3, 4, 6 closed (26 new branch Bs red by deletion); open: K7 groove branch without a B and S6-VERD records verdicts only (FIX 2), K4-B31 absolute reason (FIX 5), 38 full-run mismatches (22 S3 base noise closing on the S3 r10 script with K4 and K8 at 0 on its base, 4 retired-row plants, 5 S3 fixture plants, 2 S3 spec content, 1 re-count, 4 DEPS-Z4 sys.path pollution). Harness: scripts load by path and run_control restores sys.path (RUN-Z, RUN-B); groove rows on ctx, not a module constant (DRAW-B5); partial results path per run and a lock on the record path. The pre-M2 run of record is green only after these and the S1 r11, S2 r12, S3 r10 drawings.
```
