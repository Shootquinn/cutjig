# Step 2 suite re-check after fix pass PF (The Software Engineer, spawn P2SR, 2026-12-03)

## Corrections to the brief

None. step2_check.py SHA-256 fe3cfc79...e2fe688, 941 lines, matches the PF file (MEASURED).

## 1 Runs

| Run | Result | Seconds |
|---|---|---|
| empty_record.md | 6/6 fail "row absent: ...", exit 1 | 0.3 (MEASURED) |
| --controls | Z 8/8 clean, B 25/25 fired, 0 mismatches, exit 0; rev_map s1 14, s2 14, s3 12, s4 6, s6 5 | 112.7 (MEASURED) |
| probe.py (P1 to P6 below) | as listed | 27.0 (MEASURED) |

TMP (`D:\Unleashed Robotics\_scratch\cutjig\tmp`) entries: 1 before and 1 after each run (MEASURED; `mpl`). No `__pycache__` under research/sean/cr_scratch/ (MEASURED). Probe copies rooted under the spawn folder and removed at exit. Driver, logs, JSONs: `D:\Unleashed Robotics\_scratch\cutjig\open2\p2sr\` (probe.py, probe.log, probe_results.json, empty.json, controls.json, controls.log). No check_sketch.py --controls run.

## 2 Findings

| FIX | Status | Control or measurement (MEASURED) |
|---|---|---|
| 1 X2-1 case absent | CLOSED | X2-1-B5 MATCH, margin_missing 1 "case stall_up absent". P5: X2-1e set `if False`, X2-1-B5 MISMATCH (0/1 fired). |
| 2 X2-3 s5_format | CLOSED | X2-3-B5 MATCH, s5_format 1. Deletion is a silent pass by code read (membership loop guarded by `isinstance`); PF branch_delete MISMATCH. |
| 3 X2-4 lost role class | CLOSED | X2-4-B3 MATCH, role_lost 1 "R2-7 names NEMA 23". P5: X2-4c deleted, X2-4-B3 MISMATCH. Partial loss within a class stays in the JSON `roles` field, as raised. |
| 4 Z re-base | CLOSED | P6: copy with S3 r12 superseded by an identical r13; rev_map s3 13; re-based Z cites S3 r13 and s3_checks_r13.json in 11 lines; X2-5 fails on stale_deps 1 only ("s6_checks_r5.json: deps certifier s3 recorded s3_checks_r12.json, latest accepted is s3_checks_r13.json"); superseded issue gone; pinned X2-6-Z pass. No literal `S1 r14` or `S3 r12` in controls_table (l.779 builds both from rev_map). |
| 5 chain Bs re-planted | CLOSED | X2-1-B3, X2-3-B4, X2-5-B3, X2-5-B4 MATCH, each "result None"; `_drop_check` asserts exactly one entry removed; `_set_check` gone. |
| 6 X2-6 anchored match | CLOSED | P1 Required pull-out printed 0.6 N m: value_mismatch "against 0.481". P2 printed 0.392 N m: value_mismatch. P4 P_cr printed 1556.0 N: value_mismatch "against 3175.6". P3 anchor absent: field_absent "anchor ... not in the item text". The three wrong values that passed at P2S now fail. X2-6-B4, B5 MATCH; P5: X2-6d deleted, X2-6-B5 MISMATCH. |
| 7 not_latest removed | CLOSED | Branch and `checked` set absent (read l.398 to 442). |

Branch roster: 23 `# BRANCH` markers, each named by at least one B in controls_table (read). Spot deletions P5 (3 of 23) reproduce the PF branch_delete result.

## 3 New findings from the fix pass

None owed a FIX.

NOTE 1. After FIX 4, X2-5-Z goes red after any 2.R acceptance until every record certified by the superseded revision is re-accepted (P6). That red is the true `--stale` state of the tree and the record cannot pass X2-5 in it either. Run step2_check.py --controls after the 2.R re-acceptance chain closes; a red X2-5-Z before then is read against `--stale`, not as a suite defect. PF gameplan item 3 carries the statement.

NOTE 2. The anchor-absent path of X2-6 exits through X2-6b, whose B is X2-6-B2 (unresolved field). One B per branch holds. No B owed.

NOTE 3 (scratch rule, not the suite). PF ran one text-substitution script under the PATH `python` without TMP set; entry count unchanged (PF MEASURED). For the orchestrator.

Ceremony: none added. The five new Bs each guard a branch whose deletion was shown silent or a defect shown passing.

## 4 Verdict: SIGNED

The Software Engineer signs step2_check.py at SHA-256 fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688 with z_record.md as committed: 7/7 P2S findings closed, 0 open, 0 class repeats.

## 5 Gameplan lines to change

1. Detail 2, line 477. Applies after step2_engineer_check_suite.md item 1, step2_software_engineer_suite_review.md item 1 and step2_engineer_fixes.md item 3 at the same anchor.
Insert after:
```
Red-first: the script on an empty record fails all six.
```
New:
```
P2SR re-check (research/sean/cr_scratch/step2_software_engineer_p2_recheck.md): P2S FIX 1 to 7 closed; controls Z 8/8, B 25/25, 112.7 s; three wrong text values now fail X2-6; Software Engineer SIGNED step2_check.py at SHA-256 fe3cfc79. Run the suite controls after the 2.R re-acceptance chain closes (X2-5-Z red until then is the --stale state).
```
