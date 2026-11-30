## Corrections to the brief

1. **S4 is not landed: the bore column with a passing text fit leaves K4 at 24, not 0.** Two-line text (`wrap`) fits collar (28.5 mm) and core_seat (26.8 mm) inside the box, right edges at u -18.5 and -20.2, 18.5 mm off u = 0 (MEASURED, p6d\fit.py). The remaining 24 are leaders from the bore to -u parts that cross the holder, collet and carrier walls: end in hatch, rule (l) on holder:outline, (p) at 0.00 mm, (n1) on the far half (MEASURED, p6d\logs\tab1.log). Live S4 stays at P6c (K4 30). Section 3.
2. **NP_BUDGET 128 landed as a per-row field (`label_budget: 128` on S1 stabilizer_ring).** The global stays 64; S2, S6 and the BUDGET plants are unchanged by it. Gate shown (MEASURED, logs\s1_time128.log): 0.0064 s per judge call (598 calls, 3.81 s; the slowest row 0.0146 s), S1 check 70.7 s alone, against 0.02 s and 177 s.
3. **S2 BUDGET-B1 lost its plant.** frame_upper_c's label is null (Designer P6k-des), and no S2 r12 label reaches 64 judge calls (screw_b 60 the most). Re-planted with NP_BUDGET 32: drill_tube fires 1.
4. **SCORE has no unplaceable label left on S3 or S6.** SCORE-Z and SCORE-B now judge S4 r3 (bore-family labels unplaceable). SCORE goes `full_only` (106.0 and 109.2 s at 12 jobs; an S4 judge-on build), FAST-B4 re-planted 6.
5. **The S3 scale premise fired on the S3 fixture drawer (K3-Z4, B10, B11, 1.579 px/mm at 20 x 30).** The premise now judges figures drawn with the sketch layout only. The S3 script draws with it; fixture and record drawers keep FIGSIZE (P6c Correction 8).
6. **The S3 base group grew from 12 to 16 mismatches.** On the judge-off S3 drawing (NP_PLACER False, the drawing script-drawn controls use) one issue remains in place of 13: guide_c's leader runs 86.8 mm along span_lt's leader (K4 collinear). The judge-on S3 r10 drawing places guide_c in the left column (K4 0); judge off, guide_c takes the right column. Cause: the deleted label_anchor_frac and the 20 x 44 figsize (Designer P6k-des). `label_side: left` and `label_anchor_frac: 0.95` were dry-run (p6d\treeG) and do not move it (MEASURED, logs\tabG_off.log). To the Software Engineer and the Designer.

## 1 Per-sketch check table

Records in docs/sketches/wip/ (MEASURED, check_sketch.py on the live tree, final run b, five in parallel).

| Sketch | Record | Pass | Not pass (issues) | Wall |
|---|---|---|---|---|
| S1 r11 | s1_checks_r11.json | 19/19 | none | 79 s |
| S2 r12 | s2_checks_r12.json | 18/18 | none | 60 s |
| S3 r10 | s3_checks_r10.json | 16/16 (with SYM, SYM-P) | none | 62 s |
| S4 r3 | s4_checks_r3.json | 13/14 | K4 (30) | 126 s |
| S6 r1 | s6_checks_r1.json | 19/24 (with SYM, SYM-P) | S6-3 (4), S6-4 (25), S6-5 (26), S6-6 (6), S6-7 (13): stale certifiers only | 107 s |

K4 against P6c: S1 20 to 0, S2 5 to 0, S3 13 to 0, S4 30 (unchanged), S6 0. S1 mass report r11 re-run: W 71.33 kg, unchanged.

## 2 Harness and Designer items

### 2.1 Fast tier (P6k-swe 1)

tools\fast_tier.patch applied as written (check_sketch PREBUILD_KEYS "s6 script" and prebuild on --fast; builders `_disk_blob` lock waits added to BUILD_SECONDS, prebuild "s6 script"; step15e stub_b2, arrowv_b2, rhub_b2, plc_b2; fast.yaml BUDGET full_only, CALL-B2, STUB-B2, ARROWV-B2, RHUB-B2, PLC-B2 in place of the build-time Bs; manifest four rows, FAST-B4 planted 4, STUB-B same_firing STUB-B2). FAST_WALL_MAX 180 and the fast.yaml header: 180 s until the S6 build is under 60 s alone. Then SCORE full_only (Correction 4); FAST-B4 planted 6.

### 2.2 FIX TP-P6k-1 (R-CV rule 2, amended)

cropped_entry_issues: `ax.apply_aspect()` before the top of every non-first section Axes is read (v1); the relief needs clip_on and a clip box equal to `ax.bbox` within 0.5 px (`_clip_box_is_axes`, v2); a clip path does not void it; the reason reads "clip box is not the Axes box". `CROPK3_P6C` restores the P6c relief.

| Control | Plant | Amended | P6c relief (CROPK3_P6C) |
|---|---|---|---|
| RCV2-Z | none | 0 | |
| RCV2-B | section_full top + 200 | 5 | |
| RCV2-B2 | the 5 above-crop artists clipped to the figure box | 5 | 0 |
| RCV2-B3 | section_full adjustable 'datalim', judged undrawn (top 1308.73) | 5 | 0 |
| RCV2-Z2 | clip path in data, Axes clip box kept | 0 | 5 |

MEASURED, logs\rcv_am.log, rcv_pre.log. RCV2-B and B3 name their plant tops (1473.34, 1308.73) so the sibling lint tells them apart. Live S6 k3 0. The amended rule found no drawing issue.

### 2.3 Designer P6k-des

| Item | Applied | Controls (MEASURED) |
|---|---|---|
| S1 ring, guide_b | labels null, label_anchor_frac deleted on both | S1 K4 0 |
| S1 stabilizer_ring | `label_budget: 128` (sketch_common `np_budget(row)`; the placer and budget_issues read it) | BUDGET-Z2 clean; BUDGET-B3 (label_budget deleted) 1: "start/stabilizer_ring: budget label not at its judge-off choice (94 judge calls, no budget flag)" |
| S1 hub | shape text "; hub D30 hidden inside the heel silhouette in this view" on pinion_a, pinion_b, iris_pinion_a, iris_pinion_b; premise lint step15g `s1_hub_issues` | S1HUB-Z clean (161.07 against 162.71); S1HUB-B (pinion.hub_d 40) 4 (163.57) |
| S2 | drill_tube label_side left (label_theta 340 deleted); frame_upper_c label null (centroid anchor deleted); base_plate label_theta 12 | S2 K4 0 |
| S3 | drill_bevel, iris_bevel labels null; the four Tr12x3-era label_anchor_frac lines deleted (nut_c, anchor_c, guide_c, load_comp_c); FIGSIZE_SKETCH s3 section_yz (20, 44); the script passes layout | S3 K4 0, 16/16 |
| S3 scale premise | spec `scale_premise: {lower: anchor_c, upper: nut_c, clearances: 2}`; K3 `scale_premise_issues` (least gap over every pose, 10.84 at capture_end; need 2.214 px/mm); `SCALE_PREMISE_OFF` for the pre-change branch | SCALE-Z clean (2.315); SCALE-B (copy at 20 x 30) 1 (1.579) |
| column_top_c | withdrawn by the Designer; no action | |
| S3 callout form | K4 `own_callout_issues`: a callout that draws own Line2D leaders has each with one end on a leaders_to row's ink (TOL_Z) or inside a closed piece; every Axes; `OWNCALL_OFF` | OWNCALL-Z clean; B1 (hold stub + 10 u) 1; B2 (sync leaders to 0.8, inset_plan) 3 |

New controls in fixtures/step15g_fixtures.py: SCALE-Z, B; OWNCALL-Z, B1, B2; S1HUB-Z, B; BUDGET-B3. In step15e: RCV2-B2, B3, Z2 (plus the four P6k-swe copy plants). Each B is red on the pre-change code by its module flag (SCALE_PREMISE_OFF, OWNCALL_OFF, CROPK3_P6C) or by a value the premise refuses (S1HUB-B); BUDGET-B3 judges the row with no label_budget.

## 3 S4 bore column (dry run, returned)

Scratch tree D:\Unleashed Robotics\_scratch\cutjig\open15\p6d\treeB: tools\bore_column.patch, then u_text -47, z 105 to 240, rows with the sub-label ids ("collet:slits", "collet_105:slits"; the patch's "slits" matched no row), the same column in the liner figure, and `wrap: true` on the collar and core_seat labels (label_text: the z_S form on two lines).

| Run | K4 (MEASURED) |
|---|---|
| patch as given (u -45, z 105 to 170, carrier only) | 27 (logs\bore0_s4.log) |
| u -47, z 105 to 240, both figures, sub-label ids, two-line text | 24 (logs\bore1_s4.log) |

Text fit (MEASURED, p6d\fit.py at the S4 scale): collet 11.1 mm, core_seat 26.8 mm (u -47 to -20.2), collar 28.5 mm (to -18.5). Every text box lies inside u -47 to -5, off u = 0.

Overrun (the 24): carrier collar, collet:slits, core_seat, washer and liner collar, collet_105:slits, washer unplaceable (7); 4 leader crossings; (p) 0.00 mm on collet, carrier and holder lines (4); (n1) washer and slits on the far half (4); (n2) wingnut and holder vertices (3); (o2) liner hatch (1). Bore-column candidate failures, carrier figure: collar 105 rule (l) on holder:outline, 49 end in hatch (holder), 35 (p); washer 26 end in hatch (holder, wingnut); collet:slits 133 end in hatch (collet); core_seat 26 (p) on collet and carrier (logs\tab1.log). A leader from inside the core to a -u part crosses the walls between them. Returned to the Designer (anchors or the column premise) and the Software Engineer (placer).

## 4 PNG paths and the scratch acceptance dry run

PNGs (D:\Unleashed Robotics\cutjig\docs\sketches\wip\, written by the scripts' main this session):
- s1_pose_load_r11.png, s1_pose_start_r11.png, s1_pose_capture_end_r11.png, s1_pose_park_r11.png
- s2_plan_r12.png
- s3_jackscrew_section_r10.png (20 x 44)
- s6_ring_gear_r1.png
- s4_base_section_r3.png, s4_liner_section_r3.png (P6c, S4 unchanged)

Scratch acceptance (copy D:\Unleashed Robotics\_scratch\cutjig\open15\p6d\dry\sketches; S1 r11, S2 r12, S3 r10, S4 r3, S6 r1 accepted in the copy with p6\dbg\force_accept.py, S4 K4 and S6-3 to S6-7 waived and named; logs\dry_s3.log, dry_s6.log; MEASURED): S3-3 passes, 39 links, local segment. S6-3 torque 27, S6-4 weight 44, S6-5 stall_down 42, S6-6 stall_up 10, S6-7 lateral 29, S6-9 iris 18 links. All pass. S6-8 lateral 0.263 mm at park against 0.30.

## 5 Reported items

RPT passes on all five (MEASURED). Values as in the P6b file, section 5. S1 mass report r11: W 71.33 kg, highest point 2097.40 z_S (top_tie_plate), unchanged.

## 6 Runs with selections

TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp and PYTHONDONTWRITEBYTECODE=1 for every process. C:\Users\UR\AppData\Local\Temp: 208 entries at the end; the one entry dated this session is a GUID .tmp file (17:38), not a Python tmp* folder (MEASURED). Logs: D:\Unleashed Robotics\_scratch\cutjig\open15\p6d\logs\. Pre-change copy: ...\p6d\pre\.

1. Sketch runs a and b (all five); S1 timing run (s1time.py); S4 bore dry runs (treeB); S3 guide_c dry run (treeG).
2. Selected fixtures through p6d\runfx.py: RCV2 amended and with CROPK3_P6C; S1HUB; BUDGET-B1 at NP_BUDGET 32 and 16.
3. Full --controls (not a run of record; no other python process running): Z 220/227, B 702/718, smoke 5/5, wall 623.5 s, 7115.8 control-seconds at 12 jobs; sibling_lint 2 issues over 37690 pairs (MEASURED, logs\full.log; the first attempt was refused by reason_lint on three numbers in SCALE-B and S1HUB-B reasons, fixed). 25 mismatches, by cause:
   - Scale premise on the S3 fixture drawer, K3-Z4, B10, B11 (Correction 5): fixed.
   - SCORE-B (Correction 4), BUDGET-B1 (Correction 3): re-planted.
   - OWNCALL-B2: the fixture judged the section Axes only; sync_callout draws in inset_plan. Fixed: every Axes.
   - BUDGET-B3: reason text; re-written to the observed clause.
   - sibling RCV2-B / RCV2-B3: plant tops named in the reasons.
   - Open (16, Correction 6): S3 base group K4-Z8, B27, B28, B29, B30, B31, B36, B64, K8-B119 (the 12 open at P6c less B26 and B83, which now match) and K4-Z9, Z10, Z11, Z12, B38, B52, RUN-Z4 (new: the judge-off guide_c leader along span_lt). K8-B119 fires 2 of 1 on the same drawing (anchor_bearing_c:line and home_switch_c:lever inside screw_c's outline).
   - rerun1 (--only K3, SCALE, OWNCALL, SCORE, BUDGET, RCV2, S1HUB): Z 12/12, B 21/22 (BUDGET-B1, fixed in rerun2), wall 198.2 s. rerun2 (BUDGET-B1, RCV2): 6/6, sibling_lint 0.
4. --controls --fast: first run 209.3 s, 1215.8 control-seconds, all match, over the 180 s wall (SCORE-B 109.2, SCORE-Z 106.0, CUTC-Z 100.5 s). After SCORE full_only: **Z 94/94, B 96/96, smoke 5/5, wall 170.3 s, 1146.4 control-seconds**, sibling_lint 0 over 625 pairs; within 180 s and 1400 (MEASURED, logs\fast2.log).
5. --stale (MEASURED, logs\stale.log): 4 records, 93 key differences; deps 4 records, 0 exempt, 11 differences; X1 passes, 93 shared rows, section_true on 7.
6. Changed files (live tree):

| File | SHA-256 first 12 |
|---|---|
| check_sketch.py | 9a26f9a64f17 |
| sketch_common.py | c61f807c5f76 |
| s3_jackscrew_section.py | 8c23e683afac |
| s1_spec.yaml | 0106f8efbc83 |
| s2_spec.yaml | c75e9b6a0f51 |
| s3_spec.yaml | 401ce35be4b3 |
| fixtures/builders.py | 61d272541c52 |
| fixtures/step15d_fixtures.py | b48115912982 |
| fixtures/step15e_fixtures.py | 00165e215c97 |
| fixtures/step15g_fixtures.py | new, 9e4901f97ff2 |
| fixtures/fast.yaml | 4f5f81b65c60 |
| fixtures/manifest.yaml | a0221f012c0e (950 entries) |

   s4_spec.yaml, s4_base_section.py, s6_spec.yaml, s6_ring_gear.py, s1_side_poses.py, s2_plan.py, checks_s1 to checks_s6 and check_stack.py are unchanged. YAML is written LF.

## 7 Closed or returned, per input

| Input | Item | Status |
|---|---|---|
| P6k-swe | 1.1 BUDGET full_only, 1.2 copy-plant Bs, 1.3 lock wait as build, s6 prebuild on --fast, 1.4 180 s / 1400 | closed (--fast 170.3 s, 1146.4) |
| P6k-swe | 2 S4 bore column | returned with the text fit solved, K4 24 (section 3) |
| P6k-swe | 3 s6_verd_issues.json | signed; no action |
| P6k-top | 1 FIX TP-P6k-1 with RCV2-B2, B3, Z2 | closed, red on the P6c code; no drawing finding |
| P6k-top | 2 to 5 | signed; no action |
| P6k-des | S1 ring, guide_b null; stabilizer_ring budget 128 | closed (gate shown, Correction 2) |
| P6k-des | S2 three edits | closed |
| P6k-des | S3 bevels, fracs, figsize 20 x 44, scale premise Z and B | closed |
| P6k-des | S1 hub hidden premise Z and B, shape text | closed |
| P6k-des | column_top_c withdrawn | closed |
| P6k-des | S3 callout leader lint Z, B1, B2 | closed |
| P6k-des | S4 bore-column values | returned (section 3) |

Open items and owners:
1. S4 K4 30 (bore column dry run 24): The Designer, The Software Engineer.
2. S3 base group, 16 controls on the judge-off S3 drawing (guide_c along span_lt; K8-B119): The Software Engineer (re-base on the judge-on drawing) or the Designer (a guide_c anchor both placers take).
3. S6-3 to S6-7 wait on acceptance of S1 r11 to S4 r3 (pass in the scratch copy).

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6, P6i, P6b, P6j, P6c and P6k lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) draw P6d (research/sean/cr_scratch/step1.5_engineer_draw_r1d.md): S1 r11 19/19, S2 r12 18/18, S3 r10 16/16 (K4 20, 5, 13 to 0 on the Designer P6k-des edits; S1 stabilizer_ring label_budget 128 at 0.0064 s per judge call, S1 70.7 s; S3 section_yz 20 x 44 with a K3 scale premise); S6 r1 passes every check but S6-3 to S6-7 (stale certifiers; scratch acceptance S3-3 39, S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links, all pass); S4 r3 K4 30, bore column returned (two-line text fits, dry run K4 24 on leaders crossing the holder, collet and carrier walls). Harness: P6k-swe fast tier (--fast 170.3 s, 1146.4 control-seconds), FIX TP-P6k-1 (RCV2-B2, B3, Z2), SCORE full_only on S4, own-artist callout lint, S1 hub premise. Full --controls (not of record) 25 mismatches, 9 closed by reruns; open the S3 base group (16, judge-off guide_c leader along span_lt).
```
