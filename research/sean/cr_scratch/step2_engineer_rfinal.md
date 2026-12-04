# Step 2, block 2.R: The Engineer's short fix pass after STOP M2-R (Design Note 49 (a))

## Corrections to the brief

1. **S3 r13 also had to be re-run.** The brief said to re-run S6 r6 "and any sketch whose check output the items touch". Item 3 edits s6_spec.yaml, and the S3 record reads that file: s3_checks_r13.json deps spec_read held s6_spec.yaml sha256 a15de2c0c415 (MEASURED). Without a re-run, S3 r13 would go stale against the live spec the moment it is accepted. S3 r13 was re-run. Checks and the summary body are unchanged; only the timestamp and deps moved. Its s6_spec read is now fbe0281b982b (MEASURED). S1, S2 and S4 do not read s6_spec (MEASURED, deps).
2. **Item 2 also needs a B8 reason edit.** With B16 filed, sibling_lint flagged "S6-14-B8: reason and planted count match sibling S6-14-B16's observed firing" (MEASURED, live_s614_preB8.log). B8's three substrings ("withdrawn tip", "outside the lug", "want park_pin.switch_withdrawn_clear") all appear in B16's firing at planted 1. B8's third substring now carries its plant value: "want park_pin.switch_withdrawn_clear 40". The number is an integer, so reason_lint does not read it. sibling_lint now reports 0 (sel.log).
3. **PLANCVX-PRE-Z is not in fast.yaml.** The Software Engineer said it "can sit in --fast". The fast rule is one least-time Z and one least-time B per family, and PLANCVX-Z and PLANCVX-B already fill those slots. fast.yaml is unchanged. SIDEHID is full_only, so SIDEHID-PRE-Z runs at the runs of record.

Logs: D:\Unleashed Robotics\_scratch\cutjig\open2\r5\logs\. Scripts: r5\scripts\. Mutants ran on the scratch tree r5\sk\ (copies of docs/sketches without wip and PNGs, plus params.yaml and ASSEMBLY.md). Each mutant was restored and checked byte-equal to live with filecmp (logged in red_*.log). Every value below is MEASURED unless it is tagged otherwise.

## 1 Item table

| Item | Change made | Control (ID, planted, reason substring) | Red shown | Status |
|---|---|---|---|---|
| 1. SWE NEW 2 | step2r4_fixtures.py: new helpers `_full_issues` (runs sc.CHECKS[check] with the whole issue list joined by " ;; ", because a PLANCVX issue text holds ";"), `_plancvx_k2` and `_sidehid_k8`. PLANCVX-B now judges the filed-L S6 spec through K2 and keeps the PLANCVX issues. SIDEHID-B now judges S1 load (SIDE_HIDDEN False, labels off, script_paths [s1_side_poses.py]) through K8 and keeps the "hidden drawn solid ... SIDEHID" issues. New `plancvx_pre_z` and `sidehid_pre_z`. manifest.yaml: PLANCVX-B and SIDEHID-B finding and desc updated, PLANCVX-PRE-Z and SIDEHID-PRE-Z added (l.1322, 1323). | PLANCVX-B: planted 1, reasons unchanged. SIDEHID-B: planted 22, reasons unchanged. PLANCVX-PRE-Z: Z, PLAN_CONVEX_LINT False on the B plant, clean. SIDEHID-PRE-Z: Z, SIDEHID_CHECK False on the B plant, clean. | **Call deleted** (both lines removed from scratch sketch_common.py, red_nocall.log): PLANCVX-B "observed clean (0, planted 1) match NO"; SIDEHID-B "observed clean (0, planted 22) match NO"; Z 4/4, B 0/2. **Flag guard removed** (red_noflag.log; the flags are then read by nothing): PLANCVX-PRE-Z and SIDEHID-PRE-Z "observed fires, match NO". **Live** (sel.log): all four match. | closed |
| 2. SWE NEW 3 | step2r4_fixtures.py `s6_14_lug_past_tip`: park_pin_lug plan_poly at lug_s_out + 5, live keys. manifest l.1312: S6-14-B16. B8 reason edit (Correction 2). | S6-14-B16: planted 1, reason "outside the lug (drawn outer s 279)". Live firing: "withdrawn tip s 286 only 7 outside the lug (drawn outer s 279), want park_pin.switch_withdrawn_clear 10". | **Old read restored** (checks_s6 l.1328 `lug_out = s_out` in scratch, red_oldtip.log): B16 "observed clean (0, planted 1) match NO"; the other 17 S6-14 controls match. **Live**: B16 match (sel.log). | closed |
| 3. Loftsman LF2RX-2a | s6_spec.yaml l.148 (only that line changed, cmp of the rest): "a, b, c 1965.40 long each on the foot plates (top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness), 5896.20 of column tube (41.47 kg, ...) from one 6 m length (103.80 left before kerfs)". The source field now reads "frame_upper.top_tie_z, base.plate_thickness, frame_upper.foot_plate_thickness, member_material; params stock.on_hand" (member_length and member_length_rail dropped; the code does not read them). | none (text) | n/a. Arithmetic (DERIVED; keys MEASURED: top_tie_z 1987.4, plate 12, foot plate 10): 1987.40 - 12 - 10 = 1965.40; x 3 = 5896.20 <= 6000; tube area 60² - 52² = 896 mm², 896 x 7.85e-6 x 1000 = 7.0336 kg/m, x 5.8962 m = 41.472 kg; 6000 - 5896.20 = 103.80. The S6 r6 summary row s6_members_stock now prints the new text beside the reported 1965.40 each, 5896.20. | closed; Loftsman confirms |
| 4. BUDGET-B4 | manifest l.1225: planted 10 to 3; reasons re-based to the live S1 r15 drawing; finding cites Design Note 49 (b). No label_at change. | BUDGET-B4: planted 3, reasons "start/guide_b: budget label not at its judge-off choice", "capture_end/core_750: budget label not at its judge-off choice", "capture_end/guide_b: budget label not at its judge-off choice". | **On its plant** (BUDGET_FREE False, probe_live2.log): fires 3, the three issues above, each "(87 / 98 / 87 judge calls, no budget flag)". **Plant removed** (BUDGET_FREE True, same build and lint, budget_unplanted.log): 0 issues. **Old row** on the live tree: 3 against 10, reason mismatch (SWE sel9r.log). **Live new row**: match (sel.log). | closed |

## 2 Runs

| Run | Result | Wall |
|---|---|---|
| check_sketch.py s6 --rev 6 --docs-dir r5/acc --wip-dir docs/sketches/wip (s6_r6b.log; final, after S3) | **28 / 28**. Against the R4 record, checks are identical; deps (s6_spec hash), reported_items (l.148 text) and the timestamp differ | 158 s |
| s6_ring_gear.py --rev 6 (png_s6.log) | exit 0; wip/s6_ring_gear_r6.png re-rendered. No drawn key or script changed (DERIVED) | 120 s |
| check_sketch.py s3 --rev 13 (s3_r13.log) | **16 / 16**; checks identical to R4; deps and timestamp only | 111 s |
| r5/acc (mkacc.py, as at R4) | S1 r15, S2 r15 (K4 open, as filed), S3 r13 (re-run), S4 r7 marked accepted in scratch; the mass report copied | |
| K2, X1 | pass in S3 and S6 (K2: 1028 spec keys resolve, 523 overlay leaves; X1: 121 shared rows, skipped 5) | |
| check_sketch.py --stale (stale2.log) | 5 records, 23 differences; deps 5 records, 0 exempt, 18 differences; X1 pass. Same counts as R4. All are against the accepted 1.5 records (2.R keys and hashes), which the wip revisions supersede at acceptance | 18 s |
| --controls on scratch, nocall / noflag / oldtip (red_*.log) | section 1 (red as intended) | 78 / 36 / 34 s |
| --controls --only S6-14-* before the B8 edit (live_s614_preB8.log) | 18 / 18 match; sibling_lint 1 issue (Correction 2) | 28 s |
| **--controls --only selection** (sel.log) | **246 controls: Z 55 / 55, B 191 / 191, 0 mismatches; sibling_lint 0 over 1672 pairs** | 700 s |
| **--controls --fast** (fast.log) | **238 controls: Z 115 / 115, B 119 / 119, smoke 4 / 4, 0 mismatches; sibling_lint 0 over 792 pairs** (5 same_firing pairs untested, sibling not in the tier) | 171 s |

**Selection** (logs/selection.txt; Design Note 44 D3):
- The families of the edited fixture file step2r4_fixtures.py: PLANCVX, SIDEHID, S6-14, S6-7, RINGI, PHC.
- BUDGET (full_only, item 4).
- K2: PLANCVX-B now runs through it.
- The manifest lints: RSN, SIBL, FAST.
- The families that read s6_spec (item 3): S6-1 to S6-15, S6-VERD, RPT, X1, SYM, SYM-P and DEPS (spec hash).
- The full_only families with S6 builds: KEYMARK, BLOCK, DETT, HDEP, SCRIPT.
- K8 code is unchanged. SIDEHID-B enters through it, and the SIDEHID family is selected.
- No full --controls run was made.

**TMP** D:\Unleashed Robotics\_scratch\cutjig\tmp: 2 entries before (mpl, system-commandline-sentinel-files). 2 after the controls runs, and 2 after the last run. The runner's per-control temp folders (DEPS-*, CERT-B) were removed at exit.

**Processes.** None stopped.

## 3 Items to Sean

1. **For acceptance under Design Note 49 (d).** The wip records to accept are S3 r13 (re-run here, Correction 1) and S6 r6 (re-run here). S1 r15, S2 r15 and S4 r7 are as R4 left them. The orchestrator's --accept should run in the 49 (d) order so the S6 certifiers read the accepted S3 r13.
2. **NOTE, B16 plant literal.** The B16 reason "drawn outer s 279" is park_pin.lug_s_out 274 + the plant 5. If the Designer moves lug_s_out, B16 goes red with nothing planted. This is the same class as SWE NOTE 1 (B8, B9, B11), which Design Note 49 (d) already carries.
3. **NOTE, B8 reason edit** (Correction 2). The edit is mechanical and was forced by sibling_lint once B16 was filed. The Software Engineer may confirm it at the re-check.
4. **For the Software Engineer and the Loftsman to confirm** (Design Note 49 (a)): items 1 and 2 (SWE) and item 3 (Loftsman).

## 4 Gameplan lines to change

none
