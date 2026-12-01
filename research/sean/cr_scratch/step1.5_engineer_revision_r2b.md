## Corrections to the brief

1. The `--only` re-run (P9b logs\only1.log, 80 controls) left 3 mismatches and 6 sibling_lint issues, not 70: K8-B69 (reason), VERDF-B (12 against 10), RST-B2 (3 against 1); sibling_lint K8-B60 against K8-B69, K4-B38 same_firing K4-B36 stale, K4-B64 against K4-B36, B38, B47, B52 (MEASURED). All 9 closed by re-plant or re-count (section 2). No drawing, spec value or check code was changed in P9c; the only live edit is fixtures/manifest.yaml (7 rows).
2. S6-8 torque term reads 0.071 mm on the S6 r2 record and in the scratch copy (MEASURED); Design Note 37 (addendum after P2f2) quotes 0.058. Reported beside the gated lateral term (0.263 against 0.30); no check gates it. To the orchestrator to note or trace.
3. The Software Engineer's VEC-Z and LEAST-Z (P9i-swe 2.1, 2.2) are not in the manifest; the cost code (white_np, LEAST_EARLY, LEAST_CAP) is live. The Designer's S2 F3 dashed union outline of ring and lobes (one_body plan form, "Engineer code with Z and B") is not in s2_plan.py; the figure-note line is. Both open (section 3).
4. Git was not run. Section 1 is read from the Progress Log row of P9b, the live tree and P9b's scratch (`_scratch/cutjig/open15/p9b`), not from a diff against 0aa97cf~1.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9c\ (logs\, tools\, dry\, manifest_pre.yaml = manifest before P9c). TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1. No other agent ran controls during P9c (process list checked before the full run).

## 1 What P9b landed (live tree, save point 0aa97cf)

| Area | Landed (DECLARED from the Progress row; control ids MEASURED in manifest.yaml) |
|---|---|
| Harness cost | P9i-swe 2.1 vectorised white test (LABEL_FREE_VEC, white_np), 2.2 exact least-score early exit (LEAST_EARLY, LEAST_CAP); 2.3 DRAW-Z2 in fast.yaml; 2.5 full_only bar (CUTC, RHUB, S4-3, SCRIPT, SUBH, ONEB, SUBP, WFRAC); S4-FULL to full_only_smoke (orchestrator ruling); FAST-B4 re-planted |
| Plant-only counting | `base:` field, check_sketch.plant_only; POC-Z, POC-B; 14 residual rows on bases |
| Budget lint | BUDGET_FREE (free: True on white-space placements); BUDGET-Z2 clean, B3 re-planted, B4, B5 |
| New controls | STUBE-Z, B, PRE-Z; TXA-Z, B, B2, B3, PRE-Z; WRAP-Z, B; M1PXK-Z, B, PRE-Z; SUPSP-Z, B1, B2, PRE-Z; FREE-Z, B; YLAB-Z, B; Q-UNDER-Z, B, B2, PRE-Z (amended q1); Q-NEST-Z, B, B2; HDEP-Z, B, PRE-Z, B2; NODE-Z, B, PRE-Z; DETT-Z, B; BLOCK-Z, B, B2; LWITH-Z, B, B2, B3; LPOSES-Z, B, B2, B3; KEYMARK-Z, B, B2, PRE-Z; LAT-Z, B, PRE-Z (label_at kept: the Designer's values read it) |
| Designer patches | s1b, s2k, s3d, s4e, s6i applied on all five sketches; S6 F3 stubs, F4 barrel label home, F7 detail T, F8 PSRU block; S2 F4 struts 90-30, 90-150; S2 ring note line; S4 kerf label text; S1 guide label (label_poses); S4 chr(10) fixed (K1 pass on S4 r4) |
| Systems Engineer | k_lever in checks_s6; RPT s6_pinion_forces prints both bushing loads; s6_race_fault text "iris inner bushing at k_lever x F (s6_pinion_forces)" |
| Loftsman FIX 5, 6 | s6_f6 basis string; s6_members_stock "(41.8 kg, columns only; fixed frame, outside W)" and the RPT stock line "from one 6 m length, three 60 x 60 x 4 stubs 40 long from a second length or offcut" |
| Three deviations (Designer re-sign) | S4 carrier `label_poses: [carrier]` plus note "carrier: labelled in figure 1 (in figure 2 it lies inside the cast-on liner)" in place of label_with [drill_head, liner] (premise fails: carrier sides free of both outlines in figure 1, bottom face free in figure 2); S1 anchor_b key mark '1' at label_at (136, 1043) plus note line "anchor block b (in bracket b), z_A" in place of label_with [bracket_anchor_b] (premise fails: block x 148.85 to 184 outside the bracket box); S6 pinion_c key-mark line carried inside the figure note |

## 2 --only re-run residue (P9c step 1)

| Control | Observed (MEASURED, logs\three.log, k4sib.log) | Cause | Fix (manifest.yaml) | After |
|---|---|---|---|---|
| K8-B69 | fires 1: "standoffs_c: 266 sample(s) hidden drawn solid ... (HDEP)"; reason lacked "beyond piece partly behind a cut part" | P9b moved convention (3) to the depth check HDEP; the cut-part partial branch no longer names the straddle | reason ["standoffs_c: 266 sample(s) hidden drawn solid", "(section convention (3) by depth, HDEP)"]; the plant (10 mm behind the block) named by its hidden sample count | match |
| K8-B60 | match, but its reason matched K8-B69's firing (sibling_lint) | both plants fire the one HDEP message | reason "standoffs_c: 532 sample(s) hidden drawn solid" (20 mm wholly behind the block) | match, sibling 0 |
| RST-B2 | fires 3 against 1 | the planted strut in section_full also fires HDEP (2492 samples hidden drawn solid) and NODE (top node 12.50 from partner ink), both added at P9b, on the same plant | planted 3; reasons add "hanger_210_150: 2492 sample(s) hidden drawn solid", "hanger_210_150: top node" | match |
| VERDF-B | fires 12 against 10 | detail T (S6 F7, fourth Axes) adds two passing-Axes summaries, K6 [detail_t] and K7 [detail_t] | planted 12; reason adds "K6: new issue [detail_t]" (the K7 line sits past the 6-issue summary) | match |
| K4-B64 | match; its reason matched B36, B38, B47, B52 | at r2 the longest S3 section leader is drill_tube, so the four section plants fire on it too | reason adds "along gridline" (its plant family) | match, sibling 0 |
| K4-B38 | match; same_firing K4-B36 stale | clipped run 179.4 against B36's 184.6 on the same leader: own firing not contained in B36's | same_firing dropped; reason "179.4 mm along part edge of motor23_c", reason_values {"179.4": plant}, a live-coupled plant tag (P5f4 declared cost) | match, sibling 0 |

Each B fires on its own plant (MEASURED, logs\only2.log: 9 controls, B 9/9 after the VERDF-B reason fix, sibling_lint 0 over 824 pairs). reason_lint clean on 1037 rows.

## 3 Per-input closed or returned

| Input | Item | State | Evidence |
|---|---|---|---|
| Designer | R1 label_with | closed (code, premise, Z, B) | LWITH-Z, B, B2, B3 match |
| Designer | R2 label_poses | closed | LPOSES-Z, B, B2, B3 match |
| Designer | R3 key mark with note line | closed | KEYMARK-Z, B, B2, PRE-Z match |
| Designer | R4 block sub-artist (PSRU) | closed | BLOCK-Z, B, B2 match; S6 K5 pass |
| Designer | S1 values (tube label_at, drill_head budget, guide_b label_poses, ring) | closed | S1 r12 19/19 |
| Designer | S1 anchor_b label_with [bracket_anchor_b] | **returned for re-sign**: key mark '1' at label_at (136, 1043) plus note line (premise fails) | S1 r12 K4 pass |
| Designer | S2 values (budgets, label_with tie_post_b and descent_stop_post, theta deleted, slot line +-337) | closed | S2 r13 18/18 |
| Designer | S3 values (label_at cluster, anchor_c, tension carried by load_comp_c) | closed | S3 r11 16/16 |
| Designer | S4 values (holder home detail D, core_100 label_with, wing label_poses, note one clause per line, chr(10)) | closed | S4 r4 14/14 |
| Designer | S4 carrier label_with [drill_head, liner] | **returned for re-sign**: label_poses [carrier] plus note (premise fails) | S4 r4 K4 pass |
| Designer | S6 race label_at; pinion_c key mark | closed; **note-line placement returned for re-sign** (key-mark line inside the figure note) | S6 r2 K4 pass |
| Designer | S6 F3, F4, F7 (detail T), F8 (PSRU) | closed | STUBE-Z, DETT-Z, B, BLOCK-*; S6 r2 K4, K5 pass |
| Designer | S2 F3 ring note line | closed | S2 r13 K3, K4 pass |
| Designer | S2 F3 dashed union outline of ring and lobes | **open** (not in s2_plan.py; no Z and B) | grep, Correction 3 |
| Designer | S2 F4 struts | closed | S2 r13 18/18, X1 95 rows |
| Designer | S4 F1 kerf label text | closed | S4 r4 S4-1 to S4-3 pass |
| Designer | Loftsman FIX 5, 6 text (one word change) | closed | live spec and checks_s6 text |
| SWE | 1.1 to 1.3, 1.5 to 1.8 (q, underlay, nested, i3, stub end, FREE, WRAP, YLAB) | closed | controls match |
| SWE | 1.4 (i4) widened | closed | TXA-Z, B, B2, B3, PRE-Z match |
| SWE | 1.9 label_at deleted | **returned**: kept with LAT-Z, B, PRE-Z, because the Designer's values (S1 tube and anchor_b, S3 cluster, S6 race, cutter callout) read it | LAT-* match |
| SWE | 1.10 M1PX-K | closed | M1PXK-Z, B, PRE-Z match |
| SWE | 2.1, 2.2 cost code | landed; **VEC-Z, LEAST-Z open** (not written) | Correction 3 |
| SWE | 2.3, 2.5 tier; S4-FULL full_only_smoke | closed | --fast 177.6 s, 1352.0 control-seconds |
| SWE | 3 plant-only counting, class C re-plants, D budget lint | closed | POC-Z, B; BUDGET-Z2, B1, B3 to B5 match; full run 0 mismatches |
| Topologist | 1 SUPS | closed (signed as landed) | SUPS-* match |
| Topologist | 2 (q1) underlay amended | closed | Q-UNDER-Z, B, B2, PRE-Z match; S2 r13 K4 pass |
| Topologist | 3 (q3) nested, Q-NEST-B2 straddle | closed | Q-NEST-* match |
| Topologist | 4 F5 HDEP | closed | HDEP-Z, B, PRE-Z, B2 match |
| Topologist | 5 F6 NODE | closed | NODE-Z, B, PRE-Z match |
| Topologist | Correction 3 (Q-UNDER-Z plant off its premise) | closed by item 2 (the figure became the B) | Q-UNDER-B2 |
| Systems Eng. | 1 link text | closed (landed) | S6-5 42 links in the copy |
| Systems Eng. | 3a bushing loads from one lever function | closed | RPT s6_pinion_forces, checks_s6 l.1211 |
| Systems Eng. | 3b s6_race_fault text | closed (spec text; Designer re-sign) | s6_spec l.140 |
| Systems Eng. | 4 FIX SE1.5r2-1 premise | closed; SUPSP-B1, B2 fire; signature due | SUPSP-* match |

## 4 Check results

Records in docs/sketches/wip/ (MEASURED, P9c run on the live tree after the full controls file):

| Sketch | Record | Pass | Not pass | Z / B tally on the record | Wall |
|---|---|---|---|---|---|
| S1 r12 | s1_checks_r12.json, s1_mass_report_r12.json | 19/19 | | 124/124, 422/422 | 116 s |
| S2 r13 | s2_checks_r13.json | 18/18 | | 123/123, 422/422 | 163 s |
| S3 r11 | s3_checks_r11.json | 16/16 | | 122/122, 441/441 | 177 s |
| S4 r4 | s4_checks_r4.json | 14/14 | | 119/119, 427/427 | 63 s |
| S6 r2 | s6_checks_r2.json | 19/24 | S6-3 to S6-7: stale certifiers (S2 r11, S3 r9, S4 r2 recorded drill.head_length 106.369, live 70) | 131/131, 481/481 | 126 s |

Walls are with the five sketches run in parallel. S6-8 0.263 against 0.30 (torque term 0.071, Correction 2); S6-9 18 links; S6-10, S6-11 pass.

## 5 PNG paths

D:\Unleashed Robotics\cutjig\docs\sketches\wip\: s1_pose_start_r12.png, s1_pose_load_r12.png, s1_pose_capture_end_r12.png, s1_pose_park_r12.png; s2_plan_r13.png; s3_jackscrew_section_r11.png; s4_base_section_r4.png, s4_liner_section_r4.png; s6_ring_gear_r2.png.

## 6 Runs

| Run | Result (MEASURED) | Log |
|---|---|---|
| --only 9 re-planted controls | B 9/9 (VERDF-B after the reason fix), sibling_lint 0 over 824 pairs | logs\only2.log |
| Full --controls, 12 jobs (not a run of record) | Z 265/265, B 767/767, smoke 5/5 (1037 controls), 0 mismatches; sibling_lint 0 over 37820 pairs; wall 1352.7 s, 14755.1 control-seconds | logs\full2.log |
| --controls --fast, 12 jobs | Z 102/102, B 104/104, smoke 4/4 (210 controls); wall 177.6 s against 180, 1352.0 control-seconds against 1400 (gate met, 2.4 s and 48.0 margin); 4 same_firing pairs untested | logs\fast.log |
| --stale | 4 records, 93 differences (S1 r10 24, S2 r11 25, S3 r9 41, S4 r2 3); deps 4 records, 0 exempt, 12 differences (spec and script hashes against the accepted records); X1 pass, 95 shared rows | logs\stale.log |
| Scratch acceptance (copy p9c\dry, S1 r12, S2 r13, S3 r11, S4 r4 force-accepted with p6\dbg\force_accept.py; none needed forcing past a check) | S6 r2 24/24: S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links; S6-8 0.263 against 0.30. S3 r11 16/16, S3-3 39 links (stall_down, local segment) | logs\force.log, dry_s6.log, dry_s3.log |

## 7 Rules awaiting signature

| Rule or item | Premise and its check | Signer |
|---|---|---|
| label_with, label_poses, key mark with note line, block sub-artist | LWITH-B2, B3; LPOSES-B2, B3; KEYMARK-B2; BLOCK-B2 | Designer (raiser); Software Engineer (code) |
| Three deviations (S4 carrier, S1 anchor_b, S6 key-mark line) | as section 1 | Designer re-sign |
| (q1) underlay amended; HDEP; NODE | Q-UNDER-B2; HDEP-B2; NODE-PRE-Z | Topologist |
| SUPSP (FIX SE1.5r2-1) | SUPSP-B1, B2 fire | Systems Engineer |
| Plant-only counting, budget lint amendment, label_at kept with LAT-*, M1PX-K | POC-B; BUDGET-B3; LAT-PRE-Z; M1PXK-B | Software Engineer |
| P9c re-plants: K8-B60 and K8-B69 named by hidden sample count; K4-B38 same_firing dropped with a live-coupled plant tag 179.4; RST-B2 and VERDF-B re-counted | section 2 | Software Engineer |
| s6_race_fault text, Loftsman FIX 5, 6 text | spec text | Designer |
| VEC-Z, LEAST-Z; S2 ring dashed union outline | not written | open: Engineer at the next pass |

## Gameplan lines to change

1. Progress Log, insert after line 697.
Insert after:
```
| 1.5 | 2026-12-01 | P9b (Engineer) in progress, save point: harness (cost and fast patches, S4-FULL full_only_smoke, plant-only counting POC-Z, B, budget lint amended), new controls (STUBE, TXA, WRAP, M1PXK, SUPSP, FREE, YLAB, Q-UNDER, Q-NEST, HDEP, NODE, DETT, BLOCK, label_with, label_poses, key mark; label_at kept with LAT-Z, B because the Designer's values read it), Designer patches on all five sketches; three deviations to the Designer for re-sign (S4 carrier label_poses, S1 anchor_b key mark, S6 key-mark line in the figure note). Scratch checks: S1 r12 19/19, S2 r13 18/18, S3 r11 16/16, S4 r4 14/14, S6 r2 19/24 (stale certifiers). First full `--controls` 70 mismatches, most fixed; the `--only` re-run, final full run, `--fast`, records, `--stale` and scratch acceptance still to run. |
```
New:
```
| 1.5 | 2026-12-01 | P9c (Engineer, `step1.5_engineer_revision_r2b.md`): the `--only` residue (K8-B69, VERDF-B, RST-B2; sibling_lint K8-B60, K4-B38, K4-B64) closed by re-plant or re-count in manifest.yaml (HDEP and NODE fire on the RST-B2 plant, detail T adds two passing-Axes summaries, sample-count and plant-family reasons). Full `--controls` (not of record) Z 265/265, B 767/767, smoke 5/5, 0 mismatches, sibling_lint 0, 1352.7 s; `--fast` 177.6 s, 1352.0 control-seconds (gate met). wip records S1 r12 19/19, S2 r13 18/18, S3 r11 16/16, S4 r4 14/14, S6 r2 19/24 (S6-3 to S6-7 stale certifiers). `--stale` 93 differences, deps 12, X1 pass. Scratch acceptance: S6 r2 24/24 (S6-3 27, -4 44, -5 42, -6 10, -7 29, -9 18; S6-8 0.263, torque term 0.071 against the 0.058 of Design Note 37), S3-3 39. Open: VEC-Z, LEAST-Z; S2 ring dashed union outline. Three Designer deviations await re-sign. |
```
