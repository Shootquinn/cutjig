## Corrections to the brief

1. The fix pass gives DRAW-Z2's red evidence as "fires 2" on rf. Its log p5f2\work\red_rf.log (07:18) reads `draw_z2_groove_state: pass n=0`. That run predates the section sub-context fixture (07:44). I re-ran the current fixture on a copy of rf and it fires 2: "K7 left patched ['sketch_common.GROOVE_ROWS']" and "bypass: patched sketch_common.GROOVE_ROWS" (MEASURED, p5gs\work\red_rf.log). The claim holds. The log on file does not show it.

## 1 Runs

- Scratch is `D:\Unleashed Robotics\_scratch\cutjig\open15\p5gs\`:
  - `live\` is a byte copy of docs/sketches and params.yaml. Its SHA-256 values match the fix-pass "After" column (check_sketch 3616ab4f121c, sketch_common 790b2731d600, manifest dd4d1819bced, s3_spec ac9d26bc2184).
  - `rf\` is a copy of p5f2\rf.
- TMP and TEMP were set to the D: tmp folder in every process. C:\Users\UR\AppData\Local\Temp held 75 tmp/sel/lock entries before and after (MEASURED), so this pass added none.
- Nothing under docs/sketches was written.

| # | Run | Result (MEASURED) |
|---|---|---|
| G1 | `--only "RUN-*,DRAW-*,SEL-*,ACC-*,DEPS-*,GROOVE-*,S6-VERD*,K4-B31,K4-Z9,K4-Z27,K4-B62,K4-B35"` plus the 15 FIX 7 re-plants and re-counts (K8-B112, B54, B55, B60, B69, B77, B78, B82, B85, B87; K4-B68, B69, B83; K7-B20, B37), jobs 12, on `live\` | 89 controls. Z 24/24, B 64/65. The one mismatch is K4-B31 (4 against 1, S3 base noise). 107.5 s wall, 939.5 control-seconds. work\sel.log, partial file `..._20261130T130424Z_9004_f6189c.json` |
| G2 | `--controls --fast --jobs 12` on `live\` | 146 controls. Z 70/70, B 71/71, smoke 5/5, 0 mismatches. 68.4 s. work\fast.log |
| G3 | callfx `draw_z2_groove_state`, `s6_verd_b2` on `rf\` (pre-change code) | DRAW-Z2 fires 2. S6-VERD-B2 reads clean (verdicts only). work\red_rf.log |

## 2 Findings

| # | Finding | Status | Measurement |
|---|---|---|---|
| NEW 1 | DEPS-Z4 leaves deps_tree on sys.path | **CLOSED** | `builders.script_module` loads scripts by path. grep finds no by-name script import outside deps_tree; the five call sites use `script_module`. `run_control` snapshots sys.path and the four script modules, and `deps_run_s2` restores both in its `finally`. In G1, RUN-Z4, RUN-Z5, K4-Z9, Z27, B62, B35 and DEPS-Z4 all match in one 12-job run. The red evidence is p5f2 red_rf.log (RUN-Z4 fires 4, RUN-Z5 fires 1). |
| NEW 2 | GROOVE_ROWS as module state | **CLOSED** | The constant is gone: grep finds it only in a docstring. `sc.groove_rows` is passed per call. DRAW-Z2 matches in G1 and is red in G3. |
| NEW 3 | Shared partial path, no record lock | **CLOSED** | `partial_path(run_id())` gives one file per run (UTC, pid, token), written to .tmp and then moved with `os.replace`. The O_EXCL `.lock` is taken only for kind record and released in `finally`. SEL-Z3 and ACC-B4 match in G1. The red evidence is p5f2 red_rf.log (SEL-Z3: 1 file for two runs; ACC-B4: results written True). |
| FIX 2 (b) | K7 groove measure branch without a B | **CLOSED** | GROOVE-B3 matches in G1 (2 of 2). On the deletion tree it reads "non-convex piece in ['v_insert']" (p5f2 red_del.log). |
| FIX 2 (c) | S6-VERD records verdicts only | **CLOSED** | `fixtures/s6_verd_issues.json` holds the K4 to K8 issue multisets. S6-VERD-B2 matches (6 of 6, "K7: new issue") and is clean on rf (G3). S6-VERD-B now also reads "K6: new issue" (10 of 10). |
| FIX 5 | Absolute live values in B reasons | **OPEN, class repeat** | K4-B31 is closed ("off -10.00 (K4 stack_z)"). The fix pass added one new instance and re-counted a second row without fixing its reason. (1) GROOVE-B3 reason: "v_insert\|race C: distance 3.130 mm". 3.130 is a gap measured on live race and v_insert geometry, so it is neither a key name nor the plant delta. Any edit to the groove dimensions turns it red falsely. "v_insert\|race C: distance" alone separates it from the deletion-tree red. (2) K7-B20, re-counted at FIX 7, keeps "overlap 154.416 mm2", a live area. GROOVE-B ("least distance 1.48", "2.43") is an earlier row in the same class. All three fall under the rule's scope. |
| FIX 7 | 202 K-family mismatches | **CLOSED in scope** | In G1 all 15 re-planted or re-counted controls match. In the fix-pass full run the 845 controls show 22 mismatches, exactly the S3 base-noise set. Those close at S3 r10 (P6) and are not in scope. |
| DEPS-Z4 | Frozen inputs, as a harness change | **CLOSED** | Follows NEW 1. |

NOTE 1 (no action this pass). Each `--only` or `--fast` run now leaves its own partial file in wip/fixtures/. Seven are in the copied wip, along with the retired fixed-name `controls_results_partial.json`. Nothing reads them. Clear them at the step close with the other wip leftovers.

NOTE 2 (report). The stale-lock takeover unlinks and retries without a compare. Two record runs that start together over a dead holder's lock can both proceed. Record runs are three per step and the orchestrator starts them, so this does not justify more code.

NOTE 3 (runtime, no threshold). The fast tier is 146 controls at 68.4 s (G2; 38.1 s for 86 at P10f). The fix-pass full run is 845 controls at 386.7 s (STOP S6-W accepted 297.5 s for 701). Re-measure at the pre-M2 run of record.

## 3 Signatures

| Rule | Signature |
|---|---|
| Scripts load by path; run_control restores import state (NEW 1, RUN-Z4, RUN-Z5) | SIGNED |
| Groove rows per call, no module state (NEW 2, DRAW-Z2) | SIGNED |
| Partial file per run; record lock (NEW 3, SEL-Z3, ACC-B4) | SIGNED |
| DEPS-Z4 frozen inputs as a harness change | SIGNED |
| Race-groove section-piece type (K7 groove branch, GROOVE-B3) | SIGNED |
| S6-FULL expected verdicts with issue identity (S6-VERD, S6-VERD-B2) | SIGNED. The regenerated s6_verd_issues.json is a snapshot. Each regeneration is listed in the step file with per-check added and removed counts. It retires when K4 to K8 read pass on the S6 drawing. |
| B reason texts, key names and deltas only | NOT SIGNED: GROOVE-B3, K7-B20 and GROOVE-B carry live absolute values (FIX 5, class repeat) |
| Pruning | No control pruned. GROOVE-B (groove_section_polys tangency) and GROOVE-B3 (K7 measure) test different branches, and both stay. |

## 4 Gameplan lines to change

1. Detail 1.5, insertion after the Cross-review line of detail 1.5 (line 377 as read today). Apply after research/sean/cr_scratch/step1.5_software_engineer_p5_recheck.md item 1.
Insert after:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; up-thrust and torque loop order).
```
New:
```
1.5 (c) Software Engineer P5f2 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f2_signoff.md): NEW 1 to 3, FIX 2 (b), (c), FIX 7 (in scope) and DEPS-Z4 closed and signed; selected run 89 controls, 1 mismatch (K4-B31, S3 base noise), --fast 146/146. Open, class repeat: B reasons with live absolute values (GROOVE-B3 "distance 3.130 mm", K7-B20 "overlap 154.416 mm2", GROOVE-B "least distance 1.48 / 2.43").
```
