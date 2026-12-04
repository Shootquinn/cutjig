# Step 2, block 2.R: The Engineer's label pass at ORCH-R (Design Note 49 addendum)

## Corrections to the brief

1. **Wider removal than "label_at, label_poses or leader entries".** None of the three rows carried label_at, label_poses or leader entries (MEASURED, s1_spec l.563 to 564 and l.1289 to 1290, s2_spec l.580 to 583 before the edit). They did carry other placement fields that nothing reads once label is null: `label_budget: 4096` on all three, plus `label_angles: [35, -35, 45, -45]` and `label_theta: 28` (the leader anchor) on S2 screw_b. These were removed with the label, and each row's comment names what was removed.
2. **s1_mass_report.py --rev 15 was re-run.** Its JSON does not change: wip/s1_mass_report_r15.json came out byte-identical to the copy taken before the run (cmp, MEASURED). The summary does change. check_sketch.py s1 rewrites wip/s1_summary_r15.md without the mass section, so the "Moving mass W" block was missing from the summary. That applies to ORCH-R's 01:31 run and to this run: 0 occurrences before the mass run, 1 after (MEASURED). The accepted r14 summary carries the block (s1_summary_r14.md l.91). The re-run puts it back, with W 82.51 kg (MEASURED).
3. **The wip S3 r13 and S6 r6 records read both edited specs.** Their deps spec_read hold s1_spec.yaml 894e9d70... and s2_spec.yaml 432439e2..., which are the pre-change files. The live hashes are e3aa40171998 and 933ad6db0b0f (MEASURED, record JSON). Under the "nothing else" rule, neither record was re-run. See item 3.1.

Logs are in D:\Unleashed Robotics\_scratch\cutjig\open2\r6\logs\ and scripts in r6\scripts\. Pre-change copies of s1_spec.yaml, s2_spec.yaml, manifest.yaml, s1_mass_report_r15.json and s1_summary_r15.md are in r6\orig\. The red run used the scratch tree r6\sk\: a copy of docs/sketches without wip, PNGs or __pycache__, plus params.yaml and ASSEMBLY.md, with the pre-change s1_spec and s2_spec. Values are MEASURED unless tagged otherwise.

## 1 Change and controls

**Spec edits (docs/sketches/):**

| File, row | Before | After |
|---|---|---|
| s1_spec.yaml, ring (l.563) | `label: {text: ring above tip, key: ring.position_above_tip, fmt: .0f}`, `label_budget: 4096` | `label: null   # Design Note 49 addendum (ORCH-R, Sean 2026-12-04): dropped (K4 unplaceable at all four poses at r15); ...` |
| s1_spec.yaml, stabilizer_ring (l.1288) | `label: {text: "stabilizer\nring at\ntip +", key: stabilizer.position_above_tip, fmt: .1f}`, `label_budget: 4096` | `label: null   # Design Note 49 addendum ...` |
| s2_spec.yaml, screw_b (l.580) | `label: {text: "screw pitch r", key: jackscrew.pitch_radius, fmt: ".0f"}`, label_budget, label_angles, label_theta 28 | `label: null   # Design Note 49 addendum ...` |

The parts stay drawn: K9 passes on 96 S1 rows and 112 S2 rows. Every dropped value is still labelled in another sketch:
- ring.position_above_tip: s3_spec l.788, s6_spec l.1241, and the S1 summary row ring_position (840.5).
- stabilizer.position_above_tip: s2_spec l.1350 (drawn in s2_plan_r15.png as "stabilizer ring at tip + 88.5"), s3_spec l.1120 and s6_spec l.664.
- jackscrew.pitch_radius: s3_spec l.1794.

**Controls changed:**

| ID | Change | Planted, reason substring | Red shown |
|---|---|---|---|
| BUDGET-B3 | manifest l.1131: planted 4 to 3. The finding and desc cite Design Note 49 addendum ("ORCH-R: 3, load, start and park"). The plant is unchanged: drill_head label_budget deleted, NP_BUDGET 64. | planted 3. Reasons unchanged: "start/drill_head: budget label not at its judge-off choice", "no budget flag" | **Pre-change specs** (r6/sk, new row; red_budget_b3.log): fires 4, match NO. The fourth issue is "capture_end/drill_head: budget label not at its judge-off choice (245 judge calls, no budget flag)". **Live**: fires 3 (load 3689, start 2230, park 3689 judge calls), match yes (live_budget.log). **Old row on live** (planted 4; sel.log): fires 3, match NO. BUDGET-Z2 (the live S1 Z) is clean on both trees. |

Cause (DERIVED from the two firings): with the ring and stabilizer_ring labels gone, the placer judges drill_head at capture_end in 64 calls or fewer. The plant therefore no longer fires there.

Every other control the change reaches matched with no edit: K4 (all 142), K4UNPL, BUDGET-Z, Z2, B1, B2, B4, B5, LPOSES (4), LWITH (4), LAT, FREE, YLAB, TXCL, TXA, TXL, SIDEXT, SIDEHID, SCRIPT, the S1 and S2 families and X1 (sel.log). No reason substring names the three labels on a live drawing. The K4-B8, B10, B11, B14 and B17 reasons that name "ring" read builder fixtures with their own label rows, and all five match.

## 2 Runs

| Run | Result | Wall |
|---|---|---|
| check_sketch.py s1 --rev 15 (chk_s1.log) | **20 / 20**. K4 pass: "40 label(s) carry their key value, ... no two leaders cross". K2 pass: 751 spec keys (753 before; the two label keys). Against the R4 record copy (r5/acc): reported, reported_drawn, reported_items and keys_read are identical. Only K2 and K4 reasons, deps.spec and the timestamp differ. | 312 s |
| check_sketch.py s2 --rev 15 (chk_s2.log) | **19 / 19**. K4 pass: 13 labels. K2 pass: 843 spec keys (844 before). Same identity check as S1: only K2 and K4 reasons, deps.spec and the timestamp differ. | 397 s |
| s1_side_poses.py --rev 15 (png_s1.log) | exit 0. Four wip PNGs re-rendered with no ring or stabilizer-ring text (load viewed). | 154 s |
| s2_plan.py --rev 15 (png_s2.log) | exit 0. wip/s2_plan_r15.png re-rendered with no "screw pitch r" text. The "screw b 30 deg" callout stays (viewed). | 377 s |
| s1_mass_report.py --rev 15 (mass_r15.log) | exit 0. JSON byte-identical; summary mass section back (Correction 2). | 140 s |
| K2, X1 | pass in S1 and S2. X1: 121 shared rows compared, 5 skipped. | |
| --controls --only selection (sel.log) | **747 controls: Z 185 / 185, B 556 / 557, smoke 5 / 5**. The one mismatch is BUDGET-B3 (4 planted, 3 observed), re-counted in section 1. sibling_lint: 0 issues over 36944 pairs. | 1160 s |
| --controls --only BUDGET,RSN,SIBL,FAST after the re-count (live_budget.log) | **20 controls: Z 5 / 5, B 15 / 15, 0 mismatches**. sibling_lint: 0 over 48 pairs. | 585 s |
| --controls --only BUDGET-B3,BUDGET-Z2 on r6/sk with the pre-change specs (red_budget_b3.log) | BUDGET-B3 match NO (4 against 3); Z2 clean. | 289 s |
| **--controls --fast** after the re-count (fast2.log) | **238 controls: Z 115 / 115, B 119 / 119, smoke 4 / 4, 0 mismatches**. 1362.7 control-seconds. sibling_lint: 0 over 792 pairs. | 167 s |
| check_sketch.py --stale (stale.log) | Checked 5 accepted records: 23 differences. Deps: 18 differences, 0 exempt. X1 pass. These are the same counts as rfinal and all are against the accepted 1.5 records. --stale does not read the wip records' deps (Correction 3). | 18 s |

**Selection** (logs/selection.txt; Design Note 44 D3):
- **Families with a recorded read of s1_spec.yaml or s2_spec.yaml** in fixtures/controls_results.json: ALL, ARROWV, BODYAX, BUDGET, DEPS, DRAW, FPR, H5, HELP, K2, K4, K5, K6, K7, K8, K9, LPOSES, LWITH, PLC, RUN, S1-*, S1HUB, S2-*, S3-3, S6-VERD, SEL, SIDEXT, SYM, SYM-P, X1, YLAB, ZHULL.
- **Label families**: K4UNPL, LAT, FREE, TXCL, TXA, TXL.
- **Full-only families the change reaches**: BUDGET, LPOSES, LWITH, LAT, FREE, YLAB, SCRIPT.
- **Families unrecorded since the last full run that read S1 or S2**: S1-8, S2-7, SIDEHID, RINGI, PHC, PGAP, KRS.
- **Manifest lints**: RPT, RSN, SIBL, FAST.
- **Not selected**: DET and SCORE (placer code unchanged).
- No full --controls run was made.

**TMP** (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before the runs (mpl, system-commandline-sentinel-files) and 2 after the last run. A per-run root (cutjig_run_*) appeared during the concurrent runs and was removed at exit. Nothing was written to C:.

**Processes.** None stopped.

## 3 Items to Sean

1. **Before --accept, the orchestrator's call: S3 r13 and S6 r6 deps.** Both wip records read the pre-change s1_spec.yaml and s2_spec.yaml (Correction 3). If they are accepted as they stand, --stale deps will report 4 differences against them: 2 spec_read per record. Re-running them costs about 111 s for S3 and 158 s for S6 with `--docs-dir` on accepted copies of S1 r15 and S2 r15. The checks should come out identical, because S3 and S6 read those specs for shared rows and labels move no row (DERIVED). The brief limited this pass to S1 and S2, so neither was re-run.
2. **Ready for --accept:** wip S1 r15 (20 / 20, with summary and mass report) and S2 r15 (19 / 19).
3. **NOTE, for the Designer's convention at the next S1 and S2 revision.** The three labels to restore are ring.position_above_tip, stabilizer.position_above_tip and jackscrew.pitch_radius. The six labels moved in R2 stay a NOTE, as the addendum states.

## 4 Gameplan lines to change

none
