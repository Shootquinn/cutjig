# Step 1.5 (d) Software Engineer inputs to the r2 revision pass (P9i-swe)

## Corrections to the brief

1. **The white-space search is not the --fast cost.** On one S4 build (MEASURED, cProfile, loaded machine): build 751.4 s, of it `_free_space` 70.6 s; with LABEL_FREE False the build still takes 623.5 s, 489.8 s of it in 16162 placer judge calls (`np_fail`). The cost is the per-candidate K4 judge in section views, which carry no judge budget (NP_BUDGET_VIEWS is plan and side only): every candidate of a label that never passes is judged once first-firing, then again with every clause for the least-score fallback (about 9000 of the 16162 calls on S4).
2. **The --fast wall is one control.** DRAW-Z (S4-1-Z and K5-Z8 at --jobs 2, cache off and on) took 725.7 s of the 734.1 s wall. fast.yaml carries DRAW-Z although the tier rule is "least-time Z per family": DRAW-Z2 took 6.7 s at the r2 full run (MEASURED, wip controls_results.json).
3. **16 of the 40 "live-drawing residue" mismatches are not residue and already match.** K4-B7, B8, B10 to B12, B14 to B19, B23, B24, B34, B35, B63 draw the S1 r10 / S2 r11 record scripts; their extra firings were (i3) on records accepted before r2, which the post-run K4-Z3 fix exempts. Re-run on the live tree each matches with its planted count (MEASURED, item 3).
4. **BUDGET-Z2 fires for a placer reason, not K4 residue.** All 12 firings ("budget label not at its judge-off choice") are labels the white-space search placed: `_free_space` clears them from `nojudge`, so the record drops their budget flag (DERIVED from the S1 placer records, item 3).
5. **(i4) on label texts fires 0 on every live drawing.** A first count over-fired because `Annotation.get_window_extent` includes the arrow. K4 reads `Text.get_window_extent` (letters only). Corrected counts are in item 1.4.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9iswe\. root (copy of the live tree, unchanged), root2 (root plus the item 2 code), tools\ (dry-run scripts, sketch_common_exact.py, fast_pre.yaml), logs\. TMP and TEMP were on D:, PYTHONDONTWRITEBYTECODE=1. The machine was shared with other spawns for every run except the three --fast runs. No run of mine died (orchestrator note on PIDs 3400, 7844, 11040: those were k4only.py, not mine; every log here has its result).

## 1 Rules awaiting signature

| # | Rule | Ruling | Dry run (MEASURED unless tagged) | Engineer applies |
|---|---|---|---|---|
| 1.1 | K4 (q1) to (q3) | **Signed.** | `--only Q-*,TXL-*,M1PX-*` on root: Z 9/9, B 10/10, 14.0 s at 4 jobs, sibling_lint 0 over 54 pairs (logs\only_q.log). | nothing |
| 1.2 | (q1) plan underlay; (q3) nested target | **Both signed.** Premises have their checks: Q-UNDER-Z / Q-UNDER-B by deletion with Q-OVER-B as the converse (drawn above fires); Q-NEST-Z / Q-NEST-B by deletion. | All five match (same run). | nothing |
| 1.3 | K4 (i3) | **Signed.** Scope: every Axes text against every drawn line of a tagged row, solid or dashed. Gridlines stay with rule (l) (leaders); text over the grid is the plot convention and no finding names it. | TXL-Z clean, TXL-B 1, TXL-PRE-Z clean (same run). | nothing |
| 1.4 | K4 (i4) | **Signed, amended.** Premise text: "a label text inside an Axes (white-space placer)" in place of "premise of label_at". Class: every Axes text in section and side views (tags and notes as well as labels); plan views keep labels only, because S2 tags and datum texts sit on the plate stack by design. | Planted (tools\p9_fixtures.py, logs\p9_fixtures.log): TXA-Z (hatched plate off the text) 0; TXA-B (hatched plate under the text) 1; TXA-B2 (filled plate) 1; TXA-PRE-Z (TEXT_AREA_OFF True) 0. Live builds, every Axes text (logs\i4all_s*.log): labels 0 on S1, S2, S3, S6; other texts 0 on S1, S3, S6; S2 21 (tags screw a, b, pinion a to c and datum +X, +Y, theta over base_plate, top_tie_plate, iris_bevel, operator_sector, base_spigot_hole). | TXA-Z, TXA-B, TXA-B2, TXA-PRE-Z from p9_fixtures.txa; the text-kind widening in `_text_area_issues` (section, side). The S2 tags over fills go to the Designer as a NOTE. |
| 1.5 | K4 stub end | **Signed.** Premise: the stub_at points the script writes (`ax._sc_stub_at`). | STUBE-Z (leg on its stub) 0; STUBE-B (leg 50.00 off its stub) 1, "callout leg to web ends at (60.00, 90.00), 50.00 from its stub_at point (60.00, 40.00)"; STUBE-PRE-Z (STUB_END False) 0. Live S6: 2 (S6 F3 open). | STUBE-Z, STUBE-B, STUBE-PRE-Z from p9_fixtures.stube. |
| 1.6 | White-space placer (FREE) | **Signed.** Premise: `white()` is a pre-filter only (3 px pad, its own 7 x 7 area grid). The premise checks are K4 (i2), (i3), (i4) on the record. | FREE-Z: the 12 labels the search placed on S1 (ring at 4 poses, stabilizer_ring 3, guide_b 2, drill_tube, anchor_b, core_750) carry 0 of the 22 S1 K4 issues (logs\k4live_s1.json). S3 places 12, S6 2 (rod, drill_coupling_c); none is in its K4 list. | FREE-Z on S3 (cheapest live build with placements; issues naming a free_space label: 0). FREE-B by deletion (LABEL_FREE False): the B counts only issues on those labels (item 3 rule). |
| 1.7 | Two-line wrap (WRAP) | **Signed.** | Wrapped on live builds: S1 start drill_tube, start stabilizer_ring, capture_end anchor_b; S3 core_750, hold_callout; S6 drill_coupling_c. None fires the K4 template match. | WRAP-Z: those labels pass the template match. WRAP-B: a wrapped text with one character changed fires the template match (planted, no build). |
| 1.8 | y-label clash (YLAB) | **Signed.** | Live S2, TICK_YLABEL False: K4 4 to 8, of them 2 "(i2)" on 'y (mm)' (descent_stop, drill_tube) (logs\k4live_s2_noylab.json); True: 0 on 'y (mm)'. | YLAB-Z (live S2, no (i2) on 'y (mm)'), YLAB-B (TICK_YLABEL False, planted 2, plant-only count). |
| 1.9 | label_at | **Deleted.** No spec or fixture writes the key: grep over s1, s2, s3, s4, s6 specs and fixtures finds `label_at` in sketch_common only. | Byte-identical drawings follow from zero readers (DERIVED). | Delete the LABEL_AT block (place_plan_labels) and the LABEL_AT constant. Keep `fixed = {}`: `_free_space` writes it. |
| 1.10 | M1PX | **Signed, amended.** The premise "the shift keeps the parts" gets a lint, M1PX-K: per Axes of each control instance, the tagged ink keeps a gap to every view limit at least the applied shift; otherwise the round is refused as M1PX refuses duplicates. | Gaps on the four control figures (tools\m1px_margin.py, logs\m1px_margin.log): side 0.0455 of the range on all four sides, plan 0.1555 least, against M1_SHIFT 0.03. | M1PX-K in m1_save; M1PX-K-Z (the four figures); M1PX-K-B (planted ink 0.02 of the range from a limit, shift 0.03). |

## 2 --fast cost

| # | Change | Dry run (MEASURED) | Engineer applies |
|---|---|---|---|
| 2.1 | **Vectorised white test.** `white_np(B)`: the same tests as `white()` over every grid position at once (window, texts, `_seg_box` with the 1e-12 orient tolerance, the 7 x 7 area samples with clip region and Axes clip box). Early exit: no white position of this size, return (None, 0). LABEL_FREE_VEC (False: the r2 loop). | S4: 55000 positions, vector against scalar 0 mismatches (logs\s4_veccheck.log). `_free_space` 59.8 s to 4.6 s on S4 (same load). | tools\p9_cost.patch (2.1, 2.2); drop its dry-run knobs SECTION_CAP, LABEL_FREE_TRIES, LABEL_FREE_VEC_CHECK, VEC_LOG. Controls: VEC-Z (vector and scalar white test equal on S4), LEAST-Z (placer records equal with LEAST_EARLY and LEAST_CAP False). |
| 2.2 | **Least-score scan, exact early exit.** LEAST_EARLY: once the held least score is at most 1, a candidate the first-firing judge failed is not scored. LEAST_CAP: a scored candidate's clause count stops at the held least score (`judge(..., cap=)`). The argmin, its score and `least` are unchanged; the argmin candidate is always counted in full. | Placer records (placed, free_space, unplaceable score / index / least, judge_calls) equal to the pre-change tree on S3, S4 and S6 (logs\t_root_*.json against u_root2_*.json). S4 build 582.0 s to 150.5 s, S3 392.8 to 270.3, S6 289.8 to 181.7 (loaded machine). | same patch. |
| 2.3 | **fast.yaml: DRAW-Z2 for DRAW-Z.** The tier rule picks the least-time Z per family. | See the --fast table below. | toolsp9_fast.patch. |
| 2.4 | **Cap: rejected.** SECTION_CAP (judge calls per label in section views, least-score scan over the judged candidates) plus LABEL_FREE_TRIES 8192. | Cap 256: S3 K4 8 to 8 (same set), S6 6 to 6 (callout_cutter_joint stub end 390.93 to 350.94), S4 17 to 20 (liner carrier and core_100 fallbacks move: least index 1239 and 720 lie past 256). --fast 291.0 s to 278.9 s. A budget of 64 in section views (BUDGET_FALLBACK): S3 K4 8 to 33, S6 6 to 10, S4 build 26.7 s (logs\cap1_*). | nothing |
| 2.5 | **Tier: the existing full_only bar applied** (least-time Z or B over 60 control-seconds at --fast): CUTC, RHUB, S4-3, SCRIPT, SUBH, ONEB, SUBP, WFRAC move to full_only, each with its measured time. A change touching them selects them by family (Quinn note 1). | See the table. | fast.yaml full_only entries (root2\docs\sketchesixturesast.yaml); re-plant FAST-B4 on the new list. |
| 2.6 | **Cache: not used.** One S4 build per control that patches a flag is the B's purpose. | | nothing |

--controls --fast at 12 jobs, otherwise idle machine (MEASURED, logs\fast_*.log):

| Tree | Wall | Control-seconds | Z / B / smoke | Over 60 s |
|---|---|---|---|---|
| r2 (Engineer, logs\fast.log) | 734.1 | 4455.3 | 100/100, 100/106, 5/5 | DRAW-Z 725.7, S4-FULL 419.7 and more |
| 2.1 + 2.2 | 291.0 | 2161.1 | 100/100, 100/106, 5/5 (the same 6 mismatches, same observed counts) | DRAW-Z 260.9, CUTC-Z 204.4, S4-FULL 167.7, ONEB-B 154.9, WFRAC-B 129.6, RHUB-Z 122.0, SUBP-B 120.8, S4-3-Z 80.3 |
| 2.1 + 2.2 + cap 256 | 278.9 | 1920.2 | 100/100, 100/106, 5/5 | DRAW-Z 249.1, CUTC-Z 166.2, S4-FULL 165.7 |
| 2.1 + 2.2 + 2.3 | 275.4 | 2004.0 | 100/100, 100/106, 5/5 | CUTC-Z 203.6, S4-FULL 166.7, ONEB-B 148.3, WFRAC-B 127.4, SUBP-B 122.1, RHUB-Z 119.6, S4-3-Z 92.1, SUBH-B2 70.3, SCRIPT-Z 63.6 |
| 2.1 to 2.3 + 2.5 | 204.2 | 1522.9 | 96/96, 96/98, 5/5 (PLC-B2; FAST-B4 18 against 6, its plant reads the tier list) | S4-FULL 159.1, then K4UNPL-Z 86.2 and seven more between 62.9 and 85.3 (contention with S4-FULL) |

The gate (wall 180 s, 1400 control-seconds) is still missed by 24.2 s and 122.9 control-seconds. S4-FULL is the long pole: it is a smoke control, and the tier rule keeps every smoke control. Two options, the orchestrator's call: accept 204 s, or move S4-FULL to full_only and keep S1, S2, S3, S6 FULL. The section cap of 2.4 would reach the gate but changes the S4 drawing.

## 3 Residual-K4 counting in the live-drawing controls

Rule: **a B on a live drawing counts its plant only.** Planted count and reason substrings are matched against issues(plant) minus issues(base), where base is the same builder's drawing with no plant, by issue text. A plant that re-lays the whole drawing (frac removal, a placer flag) keeps an absolute count. Its base must be K4-clean, or the plant is re-planted on a narrower target.

Dry run: each control re-run on root with full issue lists (tools\plant_only.py, logs\po\*.json); bases BASE:s1 0, s2 0 (record drawings, exempt), s3 4, s4 11 (MEASURED).

| Class | Controls | Plant-only count against planted | Engineer applies |
|---|---|---|---|
| A. Already match on the live tree (Correction 3) | K4-B7, B8, B10, B11, B12, B14 to B19, B23, B24, B34, B35, B63 (16) | equal; match yes | nothing |
| B. Residue, plant exact | K4-B26 4/4, B28, B30, B31, B36, B64 1/1 (S3 base 4); K4-B57, B58, B59, B61, SUBH-B2 2/2, WFRAC-B 2/2 (S4 base 11); K4-Z8 = S3 base, K4-Z14 = S4 base (14) | equal | the plant-only count (`base:` field per manifest row, subtraction in `compare`); its own Z and B: POC-Z (K4-B26 matches with the subtraction), POC-B (the subtraction deleted: B26 mismatches 8 against 4) |
| C. Plant changed, not residue | K4-B27 1 against 4 (only the anchor-record firing is new); K4-B29 10 against 13 (re-lays S3); K4-B52 fires on drill_tube, the reason names load_stall_down; ONEB-B 2 against 3, the collar firing gone; SUBH-B 3 against 2; SUBP-B 6 against 2; PLC-B2 3 against 1 ((n1) and (q) fire on the same moved leader end); SCRIPT-B 19 against 13; BUDGET-B1 3 against 1; BUDGET-B2 6 against 3 (10) | differ | re-plant or re-count each on the r2 placer. They are wrong today and stay wrong at K4 0. |
| D. Placer conflict | BUDGET-Z2 12, BUDGET-B3 12 (the B3 plant hides under the Z2 firings) (2) | | amend the BUDGET lint: a budget label sits at its judge-off choice or at its free_space text. `_free_space` keeps `budget: True` and adds `free: True`. Dry run on the S1 placer records: all 12 Z2 firings are free_space placements, so Z2 reads 0 (DERIVED). Then re-plant B3. |

The 40 of the brief (with K4-Z8, K4-Z14, BUDGET-Z2: 42 rows): A 16, B 14, C 10, D 2.

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6 to P9 lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Software Engineer r2 inputs (research/sean/cr_scratch/step1.5_software_engineer_r2_inputs.md): K4 (q1) to (q3), plan underlay, nested target, (i3), stub end, white-space placer, wrap, y-label clash signed; (i4) widened to every Axes text in section and side views (TXA-Z, B 1, B2 1, PRE-Z); M1PX signed with a shift-gap lint (least gap 0.0455 against 0.03); label_at deleted (no reader). --fast cost: the section-view judge (16162 calls, 489.8 s of an S4 build), not the white-space search (70.6 s); a vectorised white test and an exact least-score early exit leave every placer record equal and take --fast from 734.1 s to 291.0 s; DRAW-Z2 replaces DRAW-Z and the full_only bar moves CUTC, RHUB, S4-3, SCRIPT, SUBH, ONEB, SUBP, WFRAC (204.2 s, 1522.9 control-seconds; S4-FULL 159.1 s is the long pole, to the orchestrator). Live-drawing mismatches: 16 already match (record-drawing (i3) exempt), 14 residue (plant-only counting), 10 plants changed by r2 (re-plant), BUDGET-Z2 and B3 a free-space / budget-flag conflict (lint amended).
```
