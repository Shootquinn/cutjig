## Corrections to the brief

1. Item 3: the S2 ring and its three lobes do not form one region in plan. Each lobe is a radial rectangle from r_in = ring.r_base 230 to 262, half-width 40. Its inner edge is a straight chord at r 230 and meets the base circle only at its midpoint. The corners stand at r 233.45, with a sliver up to 3.50 mm deep between the chord and the circle (DERIVED: 230 - sqrt(230^2 - 40^2)). The union boundary of the drawn pieces is therefore not one ring, and a one-ring dashed outline would draw geometry that the plan pieces do not have. The note's claim was removed (item 3). The lobe-to-ring gap goes to the Designer as finding P9d-1. For one body in plan the lobe needs r_in <= 226.50 (DERIVED), or a lobe drawn as an arc-based sector.
2. s1_mass_report_r12.json is written by s1_mass_report.py, not by check_sketch.py s1. It was regenerated after the record (10:56:33). Its content is byte-identical to the 2026-11-30 file (MEASURED, cmp).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9d\. Contents: pre\ (live files before P9d), pre_tree\ (live tree with the pre-change sketch_common.py), tA\ and tB\ (byte-identity trees before and after item 5), acc\ (scratch acceptance copy), logs\. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, with PYTHONDONTWRITEBYTECODE=1. No other python process was running before the --fast run (process count 0). No --accept in the live tree, no git.

## 1 Items

| # | Item | State | Dry run (MEASURED) | Live change |
|---|---|---|---|---|
| 1 | Topologist FIX TP1.5r2-1 | CLOSED | **Pre-change code** (pre_tree, logs\pre_block_b3.log): BLOCK-B3 observed clean, 0 of 2 (red). **Live** (logs\only_block.log): BLOCK-Z clean; BLOCK-B 2/2, B2 2/2, B3 2/2. Only S6 back_cap:psru reaches the block admission (every other u/z sub-artist is a wing, admitted earlier), and BLOCK-Z is clean, so no drawing fires. | **Code:** sketch_common.block_sub_issues. The 9 x 9 grid is replaced by `MPath(block shrunk by TOL_Z, closed).intersects_path(MPath(piece, closed), filled=True)` over every drawn Patch piece of the parent, hidden copies excluded. Message: "block <sub> on <row> (u a to b): overlaps n drawn piece(s) of <row>, first u .. z .. (R4 premise ...)". **Manifest:** new BLOCK-B3 (step15r2b_fixtures.block_b3, u +-125, planted 2). BLOCK-B2 reason re-worded, with plant values tagged as reason_values. The shared `_block_wide(hw)` helper serves both B2 and B3. |
| 2 | Designer FIX D1 | CLOSED | KEYMARK-Z clean, B 1/1, B2 2/2, PRE-Z clean (logs\only_d1_rst.log). On the S6 r2 PNG, "1: drill pinion 16 T, axis above ring top 44.0" sits on its own line between the hatch legend and "Not drawn:". | s6_ring_gear.py l.406: the key-mark lines are now their own note entries, before the figure note. Same text as the Designer's patch_s6_D1. |
| 3 | S2 ring dashed union outline | CLOSED by removing the claim | Correction 1: no one-ring union exists to draw. | s2_plan.py l.332: the clause "; its outline dashed under the nearer parts" is deleted. The note now reads "lobed ring (pale fill between the drill bevel and the box tie ring): base r 230, lobes to r 262 under the support boxes". |
| 4 | RST-B2 count (Sean, "Drop the count (Rec.)") | CLOSED | RST-B2 fires 3/3. RST-B1 and B3 match. reason_lint accepted the manifest on every run (a refusal stops the runner, as at the first BLOCK run). sibling_lint 0 over 74 pairs (logs\only_d1_rst.log). | manifest.yaml RST-B2 reason: "hanger_210_150: 2492 sample(s) hidden drawn solid" is replaced by "hanger_210_150:" and "hidden drawn solid". |
| 5 | SWE NOTE 1, dead VEC and LEAST branches | CLOSED | **Byte identity** (logs\byte.log): all five scripts at --rev 99 in tA (flags) and tB (deleted). 9/9 PNGs identical by cmp: four S1 poses, S2, S3, two S4, S6. **Placer families:** --only on PLC, DET, PREM, SCORE, BUDGET, WRAP, FREE, YLAB, LAT. | sketch_common.py: deleted the flags LEAST_CAP, LEAST_EARLY, LABEL_FREE_VEC, the per-box `white()` and both False branches. The scan keeps the early skip, and the cap is passed as best_. |
| 6 | Designer D2, re-draw all five | CLOSED | Section 2 | PNGs, records and the S1 mass report in wip/ |
| 7 | Runs | CLOSED | Section 3 | |

Live files changed: sketch_common.py, s6_ring_gear.py, s2_plan.py, fixtures/step15r2b_fixtures.py, fixtures/manifest.yaml (3 rows: BLOCK-B2, BLOCK-B3 new, RST-B2). All files are LF. No spec or overlay value changed.

## 2 Check results and PNGs (wip, live tree, MEASURED)

Last live code edit: sketch_common.py 2026-12-02 10:42:11 (local). s2_plan.py 10:41:25, s6_ring_gear.py 10:38:06. Every PNG and record below is later.

| Sketch | Record (time) | Pass | Not pass | PNG (time) |
|---|---|---|---|---|
| S1 r12 | s1_checks_r12.json (10:51:33); s1_mass_report_r12.json (10:56:33) | 19/19 | | s1_pose_start_r12.png 10:48:24, s1_pose_load_r12.png 10:48:21, s1_pose_capture_end_r12.png 10:48:28, s1_pose_park_r12.png 10:48:32 |
| S2 r13 | s2_checks_r13.json (10:54:02) | 18/18 | | s2_plan_r13.png 10:50:16 |
| S3 r11 | s3_checks_r11.json (10:54:23) | 16/16 | | s3_jackscrew_section_r11.png 10:50:31 |
| S4 r4 | s4_checks_r4.json (10:49:26) | 14/14 | | s4_base_section_r4.png 10:47:12, s4_liner_section_r4.png 10:47:21 |
| S6 r2 | s6_checks_r2.json (10:51:58) | 19/24 | S6-3 to S6-7: stale certifiers (target) | s6_ring_gear_r2.png 10:48:51 |

The PNGs are in D:\Unleashed Robotics\cutjig\docs\sketches\wip\. K4, K5 and K8 pass on all five records. The five sketches were drawn and checked in parallel. Walls (draw / check, s): S1 121 / 181, S2 225 / 226, S3 241 / 231, S4 51 / 125, S6 141 / 186 (logs\redraw.log).

## 3 Runs (MEASURED)

| Run | Result | Log |
|---|---|---|
| --only BLOCK-* (live) | Z 1/1, B 3/3, sibling_lint 0 over 6 pairs, 86.6 s at 4 jobs | logs\only_block.log |
| --only BLOCK-B3 (pre-change code, pre_tree) | B fired 0/1 (red) | logs\pre_block_b3.log |
| --only KEYMARK-*, RST-*, BLOCK-* | Z 3/3, B 8/8, sibling_lint 0 over 74 pairs, 178.0 s at 4 jobs | logs\only_d1_rst.log |
| --only PLC, DET, PREM, SCORE, BUDGET, WRAP, FREE, YLAB, DETT, S6-VERD, LWITH, LPOSES, Q-UNDER, LAT | 64 controls, Z 18/18, B 46/46, sibling_lint 0 over 557 pairs (1 same_firing pair untested), 528.1 s, 5266.1 control-seconds at 12 jobs | logs\only_touched.log |
| --controls --fast, 12 jobs | 210 controls: Z 102/102, B 104/104, smoke 4/4. Wall 178.0 s against 180, 1368.8 control-seconds against 1400: gate met, margins 2.0 s and 31.2. sibling_lint 0 over 629 pairs; 4 same_firing pairs untested | logs\fast.log |
| Scratch acceptance (acc\, S1 r12, S2 r13, S3 r11, S4 r4 force-accepted with p6\dbg\force_accept.py, none forced past a check) | S6 r2 24/24: S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links; S6-8 0.263 against 0.30 (torque term 0.071, sum 0.335). S3 r11 16/16, S3-3 39 links (stall_down, local segment) | logs\force.log, dry_s6.log, dry_s3.log |

No full --controls was run. --stale was not run.

## 4 Rules and items awaiting signature

| Item | Premise and its check | Signer |
|---|---|---|
| BLOCK premise by exact overlap (FIX TP1.5r2-1) | BLOCK-B3 red on the grid code (0/2), 2/2 live; BLOCK-Z clean | Topologist |
| FIX D1 placement | KEYMARK-* match; PNG line order | Designer |
| S2 ring note: outline clause removed; P9d-1 lobe-to-ring gap (lobe r_in 230 against <= 226.50 for one body) | Correction 1 | Designer (value to set, or a ruling) |
| RST-B2 reason without the count; dead-branch deletion | RST-B2 3/3; 9/9 PNGs byte-identical | Software Engineer |

## Gameplan lines to change

1. Progress Log, insert after line 701.
Insert after:
```
| 1.5 | 2026-12-02 | Sean: RST-B2 reason count (class repeat of P5f2 FIX 5), "Drop the count (Rec.)"; integers stay a declared reason_lint limit. P9d (Engineer) fix pass opened: TP1.5r2-1, D1, S2 ring outline, RST-B2 count, dead VEC/LEAST branches, re-draw of all five (D2). |
```
New:
```
| 1.5 | 2026-12-02 | P9d (Engineer, `step1.5_engineer_revision_r2c.md`): TP1.5r2-1 landed (block premise by exact path overlap, BLOCK-B3 planted 2, red 0/2 on the grid code; no drawing fires); D1 landed (S6 key-mark line its own note entry); S2 ring outline clause removed from the note (the lobes meet the base circle at one point each, 3.50 mm corner sliver; P9d-1 to the Designer: one body needs lobe r_in <= 226.50); RST-B2 reason without 2492; LEAST_CAP, LEAST_EARLY, LABEL_FREE_VEC and white() deleted (9/9 PNGs byte-identical). All five re-drawn to wip after the last code edit: S1 r12 19/19, S2 r13 18/18, S3 r11 16/16, S4 r4 14/14, S6 r2 19/24 (S6-3 to S6-7 stale certifiers). `--only` touched families 0 mismatches; `--fast` 178.0 s, 1368.8 control-seconds (gate met). Scratch acceptance S6 r2 24/24 (S6-3 27, -4 44, -5 42, -6 10, -7 29, -9 18; S6-8 0.263), S3-3 39. |
```
