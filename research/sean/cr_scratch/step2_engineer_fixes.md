# Step 2 fix pass after the P2 reviews (The Engineer, spawn PF, 2026-12-03)

## Corrections to the brief

Tags: MEASURED (read from the named file, record field or run), DERIVED (arithmetic, premise stated; script `D:\Unleashed Robotics\_scratch\cutjig\open2\pf\calc.py`, log calc.log), DECLARED (Sean, Quinn or a file's own tag), ASSUMED (working value).

1. **P2Y FIX 7 premise: batch 2 B2-3 to B2-6 are Sean's rows, not Quinn's.** Owner column "Sean" on all four (MEASURED, step1_quinn_batch2.md l.9 to 12). B2-3 is answered by Design Note 45 item 6 (300 N), B2-4 by Design Note 31 (SF 3), B2-5 by the Design Note 37 addendum after P2f (slow rapid, curve later). Applied as Sean-owned rows in the option sheet section 4 and the batch 5 header; B2-6's drill-to-ring bearing mass withdrawn (R2-17h).
2. **P2S FIX 4 measurement.** On a copy with S3 r12 superseded by an identical accepted r13 (MEASURED, pf/prechange.py): pre-change X2-5-Z fails "s3_checks_r12.json superseded_by 13"; re-based X2-5-Z no longer reports superseded and fails on one issue, stale_deps "s6_checks_r5.json: deps certifier s3 recorded s3_checks_r12.json, latest accepted is s3_checks_r13.json (certifier superseded)". That second issue is a true `--stale` state of the copy: after any 2.R acceptance X2-5-Z stays red until every record certified by the superseded revision is re-accepted. X2-6-Z stays pinned and green (superseded files stay on disk).
3. **Two reviews supersede option-sheet gameplan item 4 with different loops.** P2Y item 1: ring, pad, post, arm, cleat, member a, bracket_anchor_a, anchor a, screw a, nut a, ring. P2L item 1: ring, pad, arm, cleat, member a, base frame. The P2Y loop closes to the ring; member a stands on the base plate, not the base frame (`frame_upper_a|base_plate` face record, P2Y MEASURED). Item 1 below merges both and supersedes all three.
4. **X2-6 anchored rule scope.** Applied to any Field that resolves to text (the RPT text items are the only ones in the Z record). An anchor missing from the text gives field_absent "anchor '...' not in the item text" through branch X2-6b (no separate B).
5. **Member a centre** for P2Y's 126.2 mm offset: `frame_upper.radius` 274 at `jackscrew.angle[1]` 150 (MEASURED, proposed_params.yaml l.312; s6_spec.yaml frame_upper_a place). The Loftsman's arm frame puts the cleat on "the member face s 274"; the offset uses the member centre.
6. Nut c at T 0.6, mu 0.15 reads 318.68 unrounded (calc.py and P2L); the sheet keeps 318.69. Print rounding.

## 1 FIX table

| Raiser | FIX | Dry run | Change | Control (ID, planted, reason substring, red shown) | Status |
|---|---|---|---|---|---|
| P2S | 1 X2-1 case absent | branch exists; P2S deletion: plant passes (MEASURED there) | case-absent append marked `# BRANCH X2-1e` | X2-1-B5: `stall_up <n>` removed from the floating per-screw segment (item and rows); margin_missing 1, "case stall_up absent"; red: X2-1e deleted, B5 MISMATCH, result pass (MEASURED) | closed |
| P2S | 2 X2-3 s5_format | as FIX 1 | s5_format append marked `# BRANCH X2-3e`; the membership loop runs only on a list (deletion is a silent pass, no crash) | X2-3-B5: S5 fixture accepted with no `allocation`; s5_format 1, "carries no allocation list"; red: X2-3e deleted, B5 MISMATCH, result pass (MEASURED) | closed |
| P2S | 3 X2-4 lost role class | pre-change code on the B3 plant: pass (MEASURED) | branch X2-4c (role_lost): a class R2-7 names as `NEMA <n> x <k>` with zero role rows in the accepted S3 and S6 specs | X2-4-B3: every row named "NEMA 23 ..." in the S3 and S6 spec copies renamed "Drill motor NEMA 23 ..."; role_lost 1, "NEMA 23"; red: pre-change code MISMATCH (result pass) and X2-4c deleted MISMATCH (MEASURED) | closed |
| P2S | 4 Z re-base | probe, correction 2 | `rev_map`, `rebase`; X2-5 controls run on the Z text re-based to the latest accepted revision per sketch in DIR (Sketch revision cells and Cited values Record cells); X2-5-B2, B5, B6 take the source revision from the map (no literal `S1 r14` or `S3 r12`); X2-6-Z pinned; `rev_map` in the controls JSON | X2-5-Z, B2, B5, B6 re-based; live map s1 14, s2 14, s3 12, s4 6, s6 5 (MEASURED); probe on a superseded copy: superseded issue gone (correction 2) | closed |
| P2S | 5 chain Bs re-planted | P2S probe2 (MEASURED there) | `_drop_check` removes the check entry from the latest accepted copy; `_set_check` removed | X2-1-B3 (S3-2), X2-3-B4 (S6-3), X2-5-B3 (S6-5), X2-5-B4 (S3-3), each kind count 1, "result None"; red: X2-1c, X2-3b, X2-5d deleted, all four MISMATCH (MEASURED) | closed |
| P2S | 6 X2-6 anchored match | pre-change: three wrong values passed (P2S MEASURED) | Field `<item>:<anchor>` for text; printed numbers matched in order against the numbers after the first occurrence of the anchor; a text field without anchor fails field_absent "a text item needs :<anchor>" (`# BRANCH X2-6d`); z_record.md Fields `pcr_margin:P_cr`, `lift_pullout:required pull-out` | X2-6-B4: P_cr printed 1556.0 N; value_mismatch 1, "printed 1556.0 against 3175.6". X2-6-B5: Field `pcr_margin`; field_absent 1, "a text item needs :<anchor>". Red: pre-change both MISMATCH; X2-6a deleted B4 MISMATCH (pass); X2-6d deleted B5 MISMATCH (value_mismatch "printed 3175.6 against 0.7") (MEASURED) | closed |
| P2S | 7 remove not_latest | read: no B, unreachable | branch and the `checked` set removed | none owed | closed |
| P2Y | 1 R2-10 closure | calc.py: 400.06 N m, nut table (4 rows), 126.2 mm, 243.3 / 214.5 / 204.6 / 183.0 N m (DERIVED) | R2-10: closure condition per option (A, A + D need stop at contact: pad switch or per-driver stall detection; B by geometry; C collet nut collar after 25 mm); nut table marked stopped-driver case; member a moment path; landing-loop chain for 2.R; C failure path corrected in the table, D5 and B5-2 (c) | none (sheet) | closed |
| P2Y | 2 R2-1 homing capacity | calc.py: 0.342 / 0.420 / 0.392 / 0.481 N m = 76.0 / 93.3 / 87.0 / 106.9 percent of 0.45; stall_up at T 0.6 3175.6 / 409.44 = 7.76 (DERIVED) | R2-1 table and conflict; options (i) home with no core aboard, (ii) reopen 1A; Correction 16; D13 (no Rec); pin interlock both directions (R2-11, D6 C); step (i) rows | none | closed; pick to Sean (section 3) |
| P2Y | 3 R2-5 undesigned joint | loads read: 1583.10 (S6 r5), 1928.02 (S3 r12), 344.92 N (S6-4) | R2-5 item 6; section 4 R2-5 / B4-2; B5-4 (e) and batch 5 header | none | closed |
| P2Y | 4 one W | calc.py slopes: 9.81 N/kg, 2.036 N m/kg (axis), 1.238 N m/kg (member a), 4.79 / 5.89 mN m/kg (DERIVED) | section 6 "One W" paragraph (both routes stated); batch 5 header carries the slopes (second route) | none | closed; sequencing route to Sean (section 3) |
| P2Y | 5 R2-16 statuses | values read (S3 r12, R2-10) | R2-16 one item per line a to o; added d `stop.rated_load`, e `icd.stop_rating`, f ASSEMBLY.md l.116, g `icd.column_foot_moment`, h `icd.coaxiality_chain`, i U15 jam-force limit; b names the flag's fate under each option; m rewritten to the S6-5 route (drive side, a and b on the plate, c on the base frame, descent-end loop closed to the ring); n, o updated; inventory items 79 to 83 (M1 to M5) | none | closed |
| P2Y | 6 unflagged reopens | none | labelled: R2-11 B and D6 B "reopens Design Note 31 M2"; R2-8 (b) and D4 B "reopens the Design Note 37 addendum after P2f"; R2-10 D, R2-5 (b) and D5 D "reopens Design Note 37 addendum 1A"; R2-7 (b) dropped (duplicate of R2-11 B) | none | closed |
| P2Y | 7 section 4 and batch 5 | none | section 4: R2-4 / B5-7, R2-8 / B5-1, R2-5 / B4-2 added; R2-9 / B2-3, R2-6 / B2-4, R2-8 / B2-5 as Sean-owned rows (correction 1); B2-6 withdrawn (bearing mass); B5-2 premise (stopped drivers; driven couple 387.3 N m) and ASSUMED value "Sean's STOP S2-A pick"; B5-1 on-hand class unconfirmed | none | closed, with correction 1 |
| P2Y | 8 checklist and row split | none | R2-15a to f, R2-16a to o, R2-17a to j one item per line; checklist wording is P2Y gameplan item 3 (not repeated) | none | closed |
| P2L | 1 over-run hand value | calc.py: distances 336.71 / 265.95 / 200.89 mm; M_ov 387.3 / 341.4 / 325.6 / 291.2 N m; nut row T 0.45, mu 0.20 +1129.24 / -561.01 / +181.76 (DERIVED; P2L values reproduce) | R2-10 over-run bullet replaced by the values; table rows; D5 Rec **B** by the D5 rule; A + D kept as an option with a stop-at-contact means or accepted screw yield | none | closed; Rec change to Sean at S2-A |
| P2L | 2 race 0.922 governing | 0.581 x 1.5867 = 0.922; 0.581 x 1.5867^(1/3) = 0.678 (P2L reproduces) | R2-5 item 1, section 4, D1, B5-4 (a) asks quantity, allowable and ball-load distribution; B5-4 ASSUMED cell | none | closed |
| P2L | 3 stale overlay texts | read (P2L section 9) | R2-17j: `descent_arm_thickness`, `stop_pad_r_in`, `stop_pad_r_out`, `jackscrew.lead` / `starts`, `jackscrew.length`; owner the Engineer at 2.R if S1, S3 or S6 opens, else Step 4c | none | closed |

P2S rulings on the P1 items: (1) R2-4 names rail_c, carriage_c, ring_ear_c, a and b by symmetry in the Reason, no symmetry branch: written into the option sheet R2-4 and the suite correction 10; the Z record already names the c set. (2) S5 allocation ASSUMED: carried (P1 gameplan item 2). (3) R2-7 text `NEMA <class> x <n>`: kept; X2-4c reads the same form.

Files changed: research/sean/cr_scratch/step2_check.py (941 lines, SHA-256 fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688), step2_fixtures/z_record.md (two Field cells), step2_engineer_check_suite.md (sections 1, 2, 4, 5, correction 10), step2_engineer_options.md, step1_quinn_batch5.md; new step2_check_r1.json (all runs below, both SHAs). Pre-change copies: `D:\Unleashed Robotics\_scratch\cutjig\open2\pf\pre\` (step2_check.py SHA-256 46fa0806ada97f5a28413b1707eaff4fe7b818caeb6ccc4dc4e66f3fdc1151de).

## 2 Runs

| Run | Result | Seconds |
|---|---|---|
| step2_check.py on empty_record.md | 6/6 fail by cause "row absent: ...", exit 1 | 0.3 (MEASURED) |
| step2_check.py on a missing record | 6/6 fail "record missing", exit 1 | 0.0 (MEASURED) |
| step2_check.py on z_record.md, live docs/sketches | X2-1, X2-2, X2-4, X2-5, X2-6 pass; X2-3 deferred ("S5 branch deferred to 1.6 close"); exit 0 | 17.8 (MEASURED; one --stale 15.1) |
| step2_check.py --controls | Z 8/8 clean, B 25/25 fired, 0 mismatches, exit 0 | 109.8 (MEASURED; four --stale 15.1 to 15.7) |
| pre-change red (pf/prechange.py: fixed controls, pre-change check functions) | X2-4-B3, X2-6-B4, X2-6-B5 MISMATCH (new branches red); X2-1-B3, B5, X2-3-B4, B5, X2-5-B3, B4 MATCH (their branch exists in the pre-change code; red shown by deletion) | (MEASURED) |
| branch deletion (pf/branch_delete.py, one copy per `# BRANCH` marker) | 23/23 branches: every B of the branch MISMATCH after deletion | 149.7 (MEASURED, sum) |
| FIX 4 probe (S3 r12 superseded by identical r13 in a copy) | pre-change X2-5-Z: superseded 1 + stale_deps 1; re-based: stale_deps 1 only (correction 2) | (MEASURED) |
| check_sketch.py --stale | 5 records, 0 differences; deps 5 records, 0 exempt, 0 differences; X1 pass, 95 shared rows; exit 0 | 14.7 (MEASURED) |

Test selection: no check_sketch.py --controls of any tier (outside the 2.R block); the touched code is step2_check.py only, whose own --controls ran in full (33 controls). TMP (`D:\Unleashed Robotics\_scratch\cutjig\tmp`) entries: 1 before and 1 after every run (MEASURED; the entry is `mpl`). The `step2chk_*` and `pf_fix4_*` roots were removed at exit. No `__pycache__` under research/sean/cr_scratch/ (MEASURED). docs/sketches/: no file newer than the pre-change copy (MEASURED by find). One text-substitution script ran under the `python` on PATH without TMP set; it used no temp (count unchanged). Logs and JSONs: `D:\Unleashed Robotics\_scratch\cutjig\open2\pf\` (run_*.json, run_controls.log, prechange.json/.log, branch_delete.json/.log, branch_copies\, stale.log, calc.log).

## 3 Items returned or sent to Sean

Returned to a raiser: none (every dry run reproduced the raiser's value).

FIXes that change a design value or a ruled pick: none applied. The fixes add options and recommendations that Sean decides at STOP S2-A:

1. **D5 Rec changed from A + D to B** (P2L FIX 1). B reopens Design Note 27 ("keep one pad"). A + D stays an option with a stop-at-contact means or with screw yield accepted as the over-run failure mode.
2. **D13 homing capacity** (P2Y FIX 2): (i) home with no core aboard, or (ii) reopen Design Note 37 1A. No Rec.
3. **One W** (P2Y FIX 4): fix the W-moving rows first and regenerate batch 5, or send batch 5 with the per-kg slopes (drafted that way).
4. **R2-16b** visible locked flag dropped under R2-11 A or B, or D's lamp named; **R2-16i** U15 jam-force limit: retract current limit, or recorded as dropped.
5. **R2-4 member naming** (P2S ruling recommended, c set with a and b by symmetry): for the orchestrator to confirm.

## 4 Gameplan lines to change

1. Detail 2, descent-end row (l.453). Supersedes step2_engineer_options.md item 4, step2_systems_engineer_options_review.md item 1, step2_loftsman_hand_values.md item 1.
Old:
```
and the off-axis moment of the one pad at theta 176, Design Notes 27, 37)
```
New:
```
and the off-axis moment of the one pad at theta 176: 400.06 N m at the pad mid-radius 207.5 with all drivers stopped at contact; under continued drive a binding couple of 387.3 N m about the pad-to-nut-a line, 325.6 N m at the 0.45 cap, which the three Tr14x3 roots carry only at sigma_y >= 669 MPa, Loftsman P2L; the pad force enters member a 126.2 mm off its axis, 243.3 N m; all DERIVED), with the landing loop ring, pad, post, arm, cleat, member a, bracket_anchor_a, anchor a, screw a, nut a, ring, which no check asserts (descent_arm, descent_stop_post, descent_stop carry chain [] in s6_spec.yaml; S6-5 is the cutter-obstruction loop); the option states whether it closes under a driven landing or only with the drivers stopped at contact (pad switch or per-driver stall detection), Design Notes 27, 37)
```

2. Detail 2, statuses row (l.459).
Old:
```
- Statuses set at Step 2 (Design Notes 2): `upper.metal_stop`, `upper.park_lock`, the strap keys, `icd.torque_reaction`, `icd.tipover_statement`, the ASSEMBLY.md Load path;
```
New:
```
- Statuses set at Step 2 (Design Notes 2): `upper.metal_stop`, `upper.park_lock`, the strap keys, `icd.torque_reaction`, `icd.tipover_statement`, the ASSEMBLY.md Load path; `stop.rated_load`, `icd.stop_rating` and the ASSEMBLY.md ICD row "stop rating 1000 N" (source `loads.axial_design` retired, Design Note 37 A3); `icd.column_foot_moment` and `icd.coaxiality_chain` (name members R2-4 replaced); the U15 jam-force limit (`upper.raise_fuse`) the powered lift does not replace;
```

3. Detail 2, line 477. Applies after step2_engineer_check_suite.md item 1 and step2_software_engineer_suite_review.md item 1 at the same anchor.
Insert after:
```
Red-first: the script on an empty record fails all six.
```
New:
```
Fix pass PF (research/sean/cr_scratch/step2_engineer_fixes.md, step2_check_r1.json): P2S FIX 1 to 7 closed (X2-1e, X2-3e, X2-4c role_lost, X2-6d anchored text items, Z record re-based for X2-5, chain Bs re-planted as check absent, not_latest removed); controls Z 8/8, B 25/25, 109.8 s; 23/23 branches deleted turn their B clean; X2-5-Z stays red after any 2.R acceptance until every record certified by the superseded revision is re-accepted. P2Y FIX 1 to 8 and P2L FIX 1 to 3 applied to the option sheet and batch 5; D5 Rec B, D13 homing capacity added for STOP S2-A.
```
