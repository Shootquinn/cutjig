# Step 1.6 (h) The Engineer: S5 r2, M1 s5r1 F1 to F3 (sean, 2026-12-05, spawn p9r2)

## Corrections to the brief

1. **F1 covers more than six rows.** The r1 leftover label (left_oh_728_1) and the arm and rip-offcut labels (seg_bracket_guide_a, rip_oh_728_1) also enter oh_728_1. S5-5 (a) on the r1 script finds 9 leaders inside a bar (MEASURED, section 3). Rule (h) says the predicate covers the whole class, so r2 fixes all 9 under F1. F2's text test fires on one more r1 pair outside the finding: rip label against arm label, 7.6 px apart (MEASURED). r2 fixes that pair too.
2. **F2 leader-end part: r1 already met the predicate.** The r1 callout's own line started on the first tick's bottom end at x 19.5 (DERIVED, stockmap.arm_length + stockmap.kerf / 2). The diagonal leg was 15 mm, about 14 px (MEASURED), too short to read, so the reader took its end for the bar corner. S5-5 (b) does not fire on that r1 end. B3 plants the reading the reviewer described: the line starts at x 0. The r2 fix makes the leg visible: a vertical drop from the tick, then a horizontal run left.
3. **F1 needs a spec field.** A piece's leader can end on its part without entering the bar only on an edge the piece shares with the bar outline. K4 (p) refuses that end while the bar is "another row". r2 adds `label_with: [<bar>]` to the 9 rows (6 base-frame segments, seg_bracket_guide_a, left_oh_728_1, rip_oh_728_1). It is the R1 relief that already exists (P9b; s2 and s4 use it). K4 premise: the piece lies inside the bar outline. K4 passes (MEASURED). This is a spec field, so The Designer signs it.
4. **Bytecode.** My local fixture tries ran with `python -I`, and `-I` ignores PYTHONDONTWRITEBYTECODE. They wrote 5 .pyc files under docs/sketches/__pycache__ and fixtures/__pycache__ (06:25 to 06:26). All 5 are deleted; 0 .pyc newer than the edit remain (MEASURED).

## 1 Findings

| Finding | Source | Dry run | Fix | Predicate | B fixture |
|---|---|---|---|---|---|
| F1 (6 base-frame leaders inside the bar; class: leftover, arm, rip) | wip/s5_visual_gate_r1.md V8 | S5-5 (a) and K4 on the r2 build: 0 leaders inside a bar; K4 pass, 27 labels (MEASURED) | Each piece label's level leader ends on the piece's right end x = from + cut (a whole piece: the bar's right edge) at a level near mid-fill, from a label to the right. Arm and rip: leaders end on their left edge x 0 from the left column. Leftover: right end x 728. Cut bar 728 #1 label: right of the bar, ending on the bar's right edge in the open quarter. Spec `label_with` on the 9 rows (correction 3) | S5-5 (a) | S5-5-B1: rail_1 leader ends on the fill top, a quarter of profile.height inside oh_644_1 (r1 form); 1 issue |
| F2 (kerf label reads as part of the arm label; leader end reads at the bar corner) | same | S5-5 (b) and K4 on r2: callout end 0.00 from tick 1; every label pair at least one text line apart; K4 no crossing (MEASURED) | Kerf label in the left column, one text line or more below the arm label's last line. The callout's own line drops straight down from the first tick's bottom end into the gap, then runs left past x 0, where the label leader ends. Rip label one text line or more above the arm label (class pair) | S5-5 (b) | S5-5-B2: kerf label moved up against the arm block, 1 issue. S5-5-B3: callout line starts at the bar's bottom-left corner, 1 issue |
| F3 (key line against the right spine) | same | S5-5 (c) on r2: every label and note text at least TEXT_LABEL_CLEAR_PX (12 px) inside the Axes (MEASURED) | `rewrap`: room ends TEXT_LABEL_CLEAR_PX short of the Axes right edge; the line limit drops one character at a time until the box ends inside | S5-5 (c) | S5-5-B4: key wrapped by the r1 rule, 19.7 px past the right edge at r2 scale; 1 issue |

S5-5 is new. Code: `checks_s5.s5_5`. Spec: `s5_checks` S5-5 block, status line. Premise: labels are script-drawn annotations; a figure without one fails closed with cause absent (STUB_EXPECT red, STUB_CAUSE absent). Thresholds read from sketch_common:
- NP_END_MM and NP_STEP_MM (P0D signed);
- TEXT_TOL_PX and TEXT_LABEL_CLEAR_PX (signed);
- one text line, read from the drawn text box.

Sign-off due before M1: the raiser (M1 reviewer) for S5-5, The Designer for `label_with` and the S5-5 spec block.

Red-first (MEASURED): S5-5 on the r1 script (copy of s5_stock_map.py before this pass; scratch p9r2/pre/, run r1run.py) fails with 12 issues:
- F1: the 6 base-frame leaders, 2.42 paper mm (14.3 px) deep;
- F1 class: left_oh_728_1 2.42 mm, seg_bracket_guide_a 0.76 mm, rip_oh_728_1 0.76 mm;
- F2: callout_kerf against seg_bracket_guide_a, 1.9 px apart against one line of 12.6 px;
- F2 class: rip_oh_728_1 against seg_bracket_guide_a, 7.6 px;
- F3: note:key -0.8 px from the right edge against 12 px.

The 4 Bs fire 1 issue each on the r2 build. Log: p9r2/r1_s5_5.txt.

Not changed: the "about 1975" shop note (orchestrator ruling), every key value, member, allocation and bar length.

## 2 Check results

`check_sketch.py s5 --rev 2`: **13 of 13 pass**, 30 s (MEASURED):
- K1, K2, K3, K4 (27 labels, every leader ends on its part, none cross), K9 (29 rows);
- S5-1, S5-2 (65 scope rows, 76 entries), S5-3 (728 #1 leaves 665.0), S5-4, S5-5;
- X1 (137 rows), RPT (7 items), ALLOC (76).

The drawn lengths and RPT values are those of r1.

| Run | Result | Time (MEASURED) |
|---|---|---|
| `--controls --only "S5-*,ALLOC*,K4-S5*,K3-T*,FAST*,SEL*"` (49) | Z 12/12, B 37/37, 49 match, rc 0; sibling_lint 0 over 251 pairs; wip/fixtures/controls_results_partial_20261205T112752Z_2328_732050.json | wall 28.9 s, 267.1 control-s; S5-5-Z 5.4 s, B1 to B4 5.2 to 5.7 s |
| `--controls --fast` (254) | Z 123/123, B 127/127, smoke 4/4, FAST-Z clean, 0 mismatch, rc 0; sibling_lint 0 over 811 pairs; wip/fixtures/controls_results_partial_20261205T112835Z_4912_cd1208.json | wall 168.6 s against 180; 1442.8 control-s against 1660 |
| `--stale` | 5 records, 0 differences; deps 5, 0 exempt, 0 differences; X1 pass 137 rows | 23 s |

Why each family is in the selection:
- S5-*: S5-5 is new, and the S5 spec and checks module changed.
- ALLOC, K4-S5, K3-T: s5 inputs.
- FAST and SEL: fixtures/fast.yaml changed (S5-5-Z and S5-5-B1 added, least-time pair).

No K or harness code was edited: sketch_common.py 067abc148a8a and check_sketch.py 6e8e149c9b0f are unchanged. No full `--controls`.

TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before (mpl, system-commandline-sentinel-files) and 2 after. The runner removed its own entries.

Files (LF; SHA-256 prefix before, then after; MEASURED):

| File | Change |
|---|---|
| docs/sketches/s5_stock_map.py | 510a9328bbd6 to 3b4266875b0e: place_labels (F1, F2), level(near=), rewrap (F3), docstring |
| docs/sketches/checks_s5.py | ecb09aef51bf to 4c6984b8f9b7: S5-5, STUB_EXPECT, STUB_CAUSE, SOURCES, CHECKS |
| docs/sketches/s5_spec.yaml | 9b97f75371d9 to 23636e6bda67: S5-5 block, `label_with` on 9 rows, status |
| docs/sketches/fixtures/s5_fixtures.py | 4eef431c1564 to 1f8a774d9305: s5_script_ctx, s5_5_z, s5_5_b1 to b4 |
| docs/sketches/fixtures/manifest.yaml | 1f54911e40f2 to 3bdaff0d3686: S5-5-Z, B1 to B4 |
| docs/sketches/fixtures/fast.yaml | 0744a5294b7d to 710b6ae165f1: S5-5-Z, S5-5-B1 |

Pre-change copies: D:\Unleashed Robotics\_scratch\cutjig\open3\p9r2\pre\.

## 3 PNG and record

- docs/sketches/wip/s5_stock_map_r2.png, 1980 x 2911 px (MEASURED), SHA-256 187f9ac90d70.
- docs/sketches/wip/s5_checks_r2.json (allocation 76 entries) and wip/s5_summary_r2.md.

For M1 (V8):
- 728 #1: the left column holds the rip, arm and kerf labels, at least one text line apart; the right side holds the bar label over the leftover label.
- The callout's vertical drop from the first tick.
- Base-frame piece labels end on the piece's right end.
- The key wraps 12 px or more inside the spine.

## 4 X2-3 dry run on r2

- Copy: D:\Unleashed Robotics\_scratch\cutjig\open3\p9r2\x23\sketches. It is docs/sketches copied whole, with wip/s5_checks_r2.json at the copy root (accepted true, superseded_by null).
- That record came from the first green r2 run. The run of record differs only in timestamp and script hash; the allocation is identical, 76 entries.
- step2_check.py was not edited: fe3cfc79bbf33e0d before and after (MEASURED).

| Run | Allocation | Exit | X2-3 | Branches | Issues | Wall |
|---|---|---|---|---|---|---|
| 1 | 76 as written | 0 | pass | s6 pass, s5 pass; members rail_c, carriage_c, ring_ear_c; s5_record s5_checks_r2.json | none | 28 s |
| 2 | ring_ear_c removed (75) | 1 | fail | s6 pass, s5 fail | absent_s5: "R2-4 member ring_ear_c is not allocated in s5_checks_r2.json" | 30 s |

X2-1, X2-2, X2-4, X2-5 and X2-6 pass in both runs. Output: p9r2\x23\run1.json, run1.txt, run2.json, run2.txt.

## 5 Gameplan lines to change

1. Detail 1.6, check table, insert after the S5-4 row.
Insert after:
```
| S5-4 | Each raw-stock row of the bought table equals the block-out cut list rows 1 to 9
```
New:
```
| S5-5 | Labels on the stock figure (M1 s5r1 F1 to F3, rule (h)): (a) no drawn label leader or callout line enters a bar outline deeper than NP_END_MM; (b) each callout's own line ends on a tick of its bar, and every two label texts lie at least one text line apart; (c) every label and note text lies inside the Axes by at least TEXT_LABEL_CLEAR_PX; premise: script-drawn label annotations, absent otherwise (fails closed) | S5-5-Z: live s5_stock_map.py build (fixtures/s5_fixtures.py, 1.6 (h) r2) | S5-5-B1: rail_1 leader inside oh_644_1 (r1 form); B2: kerf label against the arm label; B3: callout line from the bar's bottom-left corner; B4: key wrapped by the r1 rule, past the spine. Red-first: 12 issues on the r1 script | docs/sketches/wip/s5_visual_gate_r1.md; raiser and Designer sign-off before M1 |
```

2. Detail 1.6, Script line.
Old:
```
Script: `docs/sketches/s5_stock_map.py`. PNG: `s5_stock_map_r1.png` (location per the Design Notes 25 output rule).
```
New:
```
Script: `docs/sketches/s5_stock_map.py`. PNG: `s5_stock_map_r<k>.png` (location per the Design Notes 25 output rule; r2 at 1.6 (h), research/sean/cr_scratch/step1.6_engineer_revision_r2.md: M1 s5r1 F1 to F3 fixed, S5-5 added, spec `label_with: [<bar>]` on the 9 piece rows whose leaders end on an edge shared with the bar; 13/13 on wip/s5_checks_r2.json).
```
