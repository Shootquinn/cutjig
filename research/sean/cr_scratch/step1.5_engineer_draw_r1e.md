## Corrections to the brief

1. **The Designer's patch carries no control code.** SUBH-B, ONEB-B, SUBP-B, WFRAC-B, SCALE4-Z, SCALE4-B and the Software Engineer's SUBH-B2 are written at P6e in fixtures/step15h_fixtures.py. Planted counts differ from the Designer's dry-run K4 totals: SUBH-B 2 (Designer 4), SUBP-B 2 (4), WFRAC-B 2 (4), ONEB-B 3 (amended form, P6l-swe 2.2). Each count is the K4 issue list of the planted drawing (MEASURED, logs\fx1.log).
2. **Detail D moved six more controls besides K4-B57 and B58.** On the full run: K4-B65, B66 and B79 judged S4 r2 leaders (collet across u = 0; the core_seat leader 0.56 mm from the spigot corner) that S4 r3 no longer draws; K9-Z6 judged the fixture drawer, which draws no detail D; SPEC-B1 asserted the `"on": "-u"` text; K7-B38 fires in both Axes (2 issues against 1 planted); SCORE-B had no unplaceable S4 label left. All re-planted (section 6).
3. **ONEB-B, SUBP-B and WFRAC-B enter the fast tier.** The FAST lint requires a B per family in the tier (FAST-Z, B1 to B5 fired on the full run). Each is a fresh S4 build, about 20 s.
4. **The K4 (n2) distance is in paper mm (NP_VERTEX_MM).** The old K4-B66 docstring says "0.2 data mm". The P6e re-plants of B66 (0.25) and B79 (0.56) set the distance on paper.

## 1 Per-sketch check table

Records in docs/sketches/wip/ (MEASURED, check_sketch.py on the live tree, five in parallel, logs\a_s*.log).

| Sketch | Record | Pass | Not pass | Wall |
|---|---|---|---|---|
| S1 r11 | s1_checks_r11.json | 19/19 | none | 79 s |
| S2 r12 | s2_checks_r12.json | 18/18 | none | 62 s |
| S3 r10 | s3_checks_r10.json | 16/16 (with SYM, SYM-P) | none | 63 s |
| S4 r3 | s4_checks_r3.json | 14/14 | none (K4 0 in section and detail_d) | 66 s |
| S6 r1 | s6_checks_r1.json | 19/24 | S6-3 to S6-7: stale certifiers (s3_checks_r9, s2_checks_r11, s4_checks_r2) | 109 s |

S4 K4 30 (P6d) to 0. S4 judges two Axes: section 27 labels, detail_d 9.

## 2 Patches applied and the S4 hold

| Step | Files | Result |
|---|---|---|
| p6ldes\detail_d.patch | sketch_common.py, s4_spec.yaml, s4_base_section.py | clean apply on the live base (timestamps equal to the patch headers) |
| p6lswe\tools\detail_d_amend.patch | sketch_common.py | clean; ONE_BODY_OF deleted, `ax._sc_one_body`, `_p_relief`, SUBH_DRAWN premise lint |
| p6lswe\tools\script_rebase.patch | builders.py, step14r2_fixtures.py, manifest.yaml, fast.yaml, step15h_fixtures.py (new) | clean; live files byte-equal to p6lswe root and droot |
| hold drop | builders.SCRIPT_JUDGE_HOLD `()` | S4 script-drawn controls draw judge on |
| K4-B57 re-plant | s4_fixtures `_s4_label` searches every Axes | 1, label read in detail D |
| K4-B58 re-plant | leader end on the -u slit line (main Axes) against `on: +u` | 1: "carrier/collet:slits: label leader ends at u -55.42, not on the +u side named by label.on" |

New controls (MEASURED, logs\fx1.log, fx_pre1.log):

| Control | Plant | Fires | Pre-change branch |
|---|---|---|---|
| SUBH-B | SUBLABEL_HOME False, fresh build | 2: both slit labels unplaceable in section | is the deletion |
| SUBH-B2 | slit artists and labels removed from detail D | 2: "labelled sub-artist not drawn in its row's label home detail_d (K4 sub home)" | SUBH_DRAWN False: 0 |
| ONEB-B | ONEBODY_OWN False, fresh build | 3: collar (both figures), core_seat unplaceable | is the deletion |
| SUBP-B | SUBP_PARENT False, fresh build | 2: both slit labels unplaceable | is the deletion |
| WFRAC-B | washer label_anchor_frac deleted | 2: washer unplaceable, both figures | is the pre-change spec |
| SCALE4-Z | live, 44 x 38 | 0 | |
| SCALE4-B | copy at 44 x 26 | 2: "scale 28.031 px/mm below the scale premise 30.000" | SCALE_PREMISE_OFF: 0 |

K4-Z14 (live S4, judge on, both Axes) is the S4 drawing Z: K4 0.

## 3 PNG paths

D:\Unleashed Robotics\cutjig\docs\sketches\wip\:
- s4_base_section_r3.png, s4_liner_section_r3.png (new: detail D, 44 x 38, written by s4_base_section.py --rev 3)
- s1_pose_load_r11.png, s1_pose_start_r11.png, s1_pose_capture_end_r11.png, s1_pose_park_r11.png, s2_plan_r12.png, s3_jackscrew_section_r10.png, s6_ring_gear_r1.png (P6d, unchanged inputs)

M1 note: the figure-note block sits under the main Axes and ends against the detail D left label column ("12 slits", "core stop" texts); K3 and K4 pass.

## 4 Scratch acceptance dry run

Copy D:\Unleashed Robotics\_scratch\cutjig\open15\p6e\dry\sketches; S1 r11, S2 r12, S3 r10, S4 r3, S6 r1 accepted in the copy with p6\dbg\force_accept.py (only S6-3 to S6-7 forced); live params.yaml by --params (MEASURED, logs\dry_s3.log, dry_s6.log).

| Check | Links | Result |
|---|---|---|
| S3-3 | 39, local segment, stall_down | pass |
| S6-3 torque | 27 | pass |
| S6-4 weight | 44 | pass |
| S6-5 stall_down | 42 | pass |
| S6-6 stall_up | 10 | pass |
| S6-7 lateral | 29 | pass |
| S6-8 | lateral 0.263 mm at park against 0.30 | pass |
| S6-9 iris | 18 | pass |

S6 r1 24/24 in the copy.

## 5 Reported items

RPT passes on all five (MEASURED): S1 8, S2 12, S3 11, S4 11, S6 17 items. Values as P6d; S4 adds no reported item.

## 6 Runs with selections

TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1 in every process. No other Python process ran during the control runs (tasklist). C:\Users\UR\AppData\Local\Temp 208 entries, no tmp* entry newer than this spawn (MEASURED). Logs D:\Unleashed Robotics\_scratch\cutjig\open15\p6e\logs\; pre-change copy ...\p6e\pre\.

1. Sketch runs (all five) and selected fixtures through p6e\runfx.py: the seven new controls, K4-Z14, B57 to B59, the pre-change branches of SUBH-B2 and SCALE4-B, then the re-plants.
2. Full --controls (not a run of record): Z 227/229, B 714/725, smoke 5/5, wall 637.5 s, 7174.9 control-seconds at 12 jobs; sibling_lint 2 over 37691 pairs (logs\full.log). 13 mismatches, by cause:
   - FAST-Z, FAST-B1, B2, B3, B5: ONEB, SUBP, WFRAC with no B in the fast tier. FAST-B4: its expected "SCORE has no B" pushed past the summary by the three extra issues. Fixed: the three Bs added to fast.yaml.
   - K9-Z6: fixture drawer s4_ctx draws no detail D ("declared Axes detail_d absent"). Fixed: s4_live draws by the live script.
   - SPEC-B1: AssertionError on the `"on": "-u"` text. Fixed: the plant unquotes `"on": "+u"`.
   - K7-B38: core_seat depth band fires in section and detail_d (2). Re-planted 2, reason adds "| [detail_d] core_seat: spec depth band ["; same_firing K7-B37 dropped from B38 and B38 dropped from B36 (the lint called both admissions stale).
   - K4-B65: no n1 on collet (label in detail D). Re-plant: "carrier 160" text moved to u -150 in the main section; fires 1, "carrier/carrier: drawn leader crosses u = 0".
   - K4-B66: StopIteration (core_seat label not in axes[0]). K4-B79: the r2 drawn firing is gone. Re-plant both on detail D: the "collet d 100" text moved along z until the leader passes 0.25 mm (B66) and 0.56 mm (B79) on paper from the receiver vertex (67.29, 100.00); each fires 1 (step15_fixtures.plant_n2_s4).
   - SCORE-B: no unplaceable label on S3, S4 or S6. Re-plant: SCORE-B and SCORE-Z also judge an S4 build with SUBP_PARENT False (both slit labels unplaceable); SCORE-B 1 "collet:slits: unplaceable label drawn at score above the least", SCORE-Z clean (117.8 s; SCORE stays full_only).
3. Rerun (--only FAST, K9-Z6, SPEC-B1, K7, K4-B5*, K4-B6*, K4-B79, K4-Z14, SCORE, SUBH, ONEB, SUBP, WFRAC, SCALE4, SCRIPT): **Z 25/25, B 77/77, wall 182.8 s, 1297.4 control-seconds, sibling_lint 0 over 3969 pairs** (logs\rerun1.log). Every mismatch of the full run is closed; none open.
4. --controls --fast: **Z 96/96, B 102/102, smoke 5/5, wall 133.0 s, 1069.0 control-seconds**, sibling_lint 0 over 626 pairs. Inside 180 s and 1400 (logs\fast.log; P6l-swe tree 128.1 s).
5. --stale (logs\stale.log): 4 records, 93 key differences; deps 4 records, 0 exempt, 12 differences (P6d 11; the new one is s4_base_section.py on s4_checks_r2); X1 passes, 93 shared rows, section_true on 7.
6. Changed files (live tree):

| File | SHA-256 first 12 |
|---|---|
| sketch_common.py | 389e4d28eee6 |
| s4_spec.yaml | c6d170b3a02b (LF) |
| s4_base_section.py | 4a719b2d4398 |
| fixtures/builders.py | 5ab2b4b9961e |
| fixtures/step14r2_fixtures.py | 1a9c5faed982 |
| fixtures/step15_fixtures.py | 0b5b4b57a9ce |
| fixtures/step15d_fixtures.py | f29b19a2ad65 |
| fixtures/step15f_fixtures.py | 3001039804fb |
| fixtures/step15h_fixtures.py | new, dfa4b504404d |
| fixtures/s4_fixtures.py | 4de52d00f5d5 (CRLF kept) |
| fixtures/manifest.yaml | 35dc26c77b66 (959 entries) |
| fixtures/fast.yaml | 1a565f0a1610 |

Open items: S6-3 to S6-7 wait on acceptance of S1 r11 to S4 r3 (pass in the copy). M1 on S4 r3 detail D (the Designer's NOTE: no "D" boundary mark in the main view).

## Gameplan lines to change

1. Detail 1.5, after line 400 (after the P6 to P6d, P6l-des and P6l-swe lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) draw P6e (research/sean/cr_scratch/step1.5_engineer_draw_r1e.md): Designer detail D and the Software Engineer amendments and script re-base applied; S4 judge-off hold dropped. S1 r11 19/19, S2 r12 18/18, S3 r10 16/16, S4 r3 14/14 (K4 30 to 0, section and detail D), S6 r1 19/24 (S6-3 to S6-7 stale certifiers; scratch acceptance S3-3 39, S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links, 24/24). New controls SUBH-B 2, SUBH-B2 2, ONEB-B 3, SUBP-B 2, WFRAC-B 2, SCALE4-Z, SCALE4-B 2; re-planted on S4 r3: K4-B57, B58, B65, B66, B79, K7-B38, K9-Z6, SPEC-B1, SCORE-Z and B. Full --controls (not of record) 13 mismatches, all closed by the rerun (102/102); --fast 133.0 s, 1069.0 control-seconds.
```
