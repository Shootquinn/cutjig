# Step 1.6 (b) The Engineer: fix pass on the Designer's S5 spec sign-off (sean, 2026-12-05, spawn pf)

## Corrections to the brief

1. **Line endings.** At the pass open, docs/sketches/checks_s5.py held CRLF line endings on all 551 lines (MEASURED, `tr -cd '\r' | wc -c` = 551). The cause was the p2 edits made through Python `write_text` on Windows. This pass's first spec apply did the same to s5_spec.yaml (309 CR). Both files are now LF (0 CR, MEASURED). Content is unchanged, but the checks_s5.py bytes differ from the committed 611581b copy. The other S5 and harness files carry 0 CR.
2. **Harness defect outside the three FIX.** `sketch_common.label_text` reads `lab["key"]` for every label that carries a value, so an `expr` label with no `key` raises KeyError (MEASURED on `rip_oh_728_1`). The S5 rows with expr-only labels are 17 bars, 6 base-frame segments, the leftover and the rip offcut. No accepted spec has one: 0 expr labels without `key` across S1 to S4 and S6 (MEASURED, grep). The drawing pass will hit this, so it joins harness item H-S5-1 (eval_expr string subscripts) for The Software Engineer at (c). The FIX 1 dry run has a `key:` label and runs through `label_text`. The rip-label note's dry run composes the string as `label_text` would (text, `label_value`, suffix).
3. **Design Note 53 (5).** It moves carried harness items to the Step 4c sketch pass. That ruling covers 1.5 harness items, while H-S5-1 and H-S5-2 are new 1.6 (c) items, so they stay at (c).

## Fix table

| FIX | Dry run (predicate that judges it) | Change (docs/sketches/s5_spec.yaml) | Evidence (MEASURED) | Status |
|---|---|---|---|---|
| 1 Bracket-arm label | `sc.label_text` and K4's text and number rule (text contained, a number after the text equal to `label_value`) on a scratch copy | `seg_bracket_guide_a` label text set to "bracket_guide_a, _b, _c, flagged (Design Note 53 (6)), ripped to half height; cut length". Key `stockmap.arm_length` and suffix "(mm) each" unchanged | Renders "bracket_guide_a, _b, _c, flagged (Design Note 53 (6)), ripped to half height; cut length 18 (mm) each"; want 18; numbers after the text ['18']; rule passes. The K4 row as a whole errors on H-S5-1 (first bar label), before and after | closed |
| 1 note (rip label) | as FIX 1 | `rip_oh_728_1` text "rip offcut, scrap, tall" changed to "rip offcut, scrap, height" | "rip offcut, scrap, height 27 (mm)"; want 27; rule passes | closed |
| 2 Node blocks | S5-2 and S5-4 key branches and the four informal B (dry_b) on the scratch copy | `hld_l34` part set to "Hexapod end fittings (tabs, clevis cheeks)". `hanger_90_30/end_fittings` chosen_by set to "R2-14 B; Design Note 52 (b) (tabs and clevis cheeks in the hanger shape text; node blocks are ring-mounted, not_drawn)". The other five read "as hanger_90_30/end_fittings", one occurrence in all. not_drawn and figure_note unchanged | Before and after alike: Z key branches pass, then cause absent (no figure). B S5-1 five 1540s fires; B S5-2 without bracket_guide_c fires; B S5-3 a 1000 from a 980 fires (left -23.00); B S5-4 sheet at 1975.40 fires. Hold l.34 on the sheet still names node blocks; that sheet text goes to the Step 4a list (shared file) | closed |
| 3 Bearings and locknut | `sc.figure_note_issues` (K4 figure-note branch, detail 1 common (b)) on the scratch copy | not_drawn entry added: {part: "anchor and top-guide bearings and locknuts (back-to-back pair, KM 0 locknut, top-guide radial bearing)", omit: outside_map, reason: "bought catalogue parts (overlay jackscrew.anchor_bearing; S3 rows anchor_bearing_c, anchor_locknut_c, guide_bearing_c)"}. figure_note: " anchor and top-guide bearings and locknuts (bought);" inserted after "(bom_purchased.md);" | Head `anchor and top-guide bearings and locknuts`; figure_note_issues returns none. **New B shown red:** the same copy with the figure_note insertion removed reports "spec figure_note lacks not_drawn part 'anchor and top-guide bearings and locknuts'". The key `jackscrew.anchor_bearing` and S3 rows anchor_bearing_c (l.1347), anchor_locknut_c (l.1378) and guide_bearing_c (l.1455) exist | closed |

The spec `status` line names this pass. The diff against the pre-pass copy is 6 lines changed and 1 added (MEASURED, diff on LF files). s5_spec.yaml SHA-256 is now 16a1b869...; checks_s5.py e0c94d68... after the LF fix only.

## Runs

TMP entries: 2 before, 2 after. One docs/sketches/__pycache__/checks_s5.cpython-312.pyc written by a `--fast` worker was deleted.

| Run | Result | Time |
|---|---|---|
| dry.py on the live spec and the scratch fixed copy | rows as in the fix table | under 30 s each |
| `check_sketch.py s5 --rev 0 --wip-dir <pf>/wip` (after apply and LF fix) | K1, K2, K3, X1 pass (guard). K4 error (H-S5-1). K9 fail. S5-1 to S5-4 fail with cause absent. RPT fail with cause absent. Same as the P2 run | 19 s |
| `--stale` | 5 records, 0 differences; deps 5, 0 exempt, 0 differences; X1 137 rows | 19 s |
| `--controls --fast` | Z clean 117/117, B fired 121/121, smoke 4/4, 0 "match no", rc 0; sibling_lint 0 over 790 pairs | wall 167.9 s, 1444.9 control-s (budget 180 s / 1660) |

Controls selection: the fast tier only. No K-family code was edited, and no S5-x or allocation-hook controls exist. The partial results file is docs/sketches/wip/fixtures/controls_results_partial_20261205T091439Z_3436_f57461.json. Scratch: D:\Unleashed Robotics\_scratch\cutjig\open3\pf\ (apply.py, dry.py, s5_spec.before.yaml, s5_spec_fixed.yaml, blockout_b.md, wip/, fast.txt).

## Gameplan lines to change

1. Detail 4, 4a change list (the bullet list after line 4a, l.508). Insert a shared-file item: the sheet edit Designer FIX 2 sends to the Step 4a list.
Insert after:
```
- ASSEMBLY.md: ICD row "travel 500 with start_z 684.84 / 815"
```
New:
```
- docs/blockout/blockout_2026-12-04.md hold-list l.34 ("Hexapod strut final length, end tabs (12 x 40), clevis cheeks (10), node blocks"): drop "node blocks"; they are ring-mounted, outside the S5 stock map (s5_spec.yaml not_drawn; Designer 1.6 (b) sign-off FIX 2; research/sean/cr_scratch/step1.6_engineer_fixes.md). Reissue with the sheet's next revision.
```
