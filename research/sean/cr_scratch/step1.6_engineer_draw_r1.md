# Step 1.6 (d) The Engineer: s5_stock_map.py, S5 r1 to wip/, X2-3 dry run (sean, 2026-12-05, spawn p6)

## Corrections to the brief

1. **K4 refuses bare-Text labels in a script figure.** Every `label:` text must be an annotation with a drawn leader (sketch_common.leader_premise_issues, "label drawn as a bare Text, not an annotation"). The fixture drawer `s5_fixtures.draw_s5(labels=True)` writes bare Texts. K4-S5-Z passes on it only because the fixture context has no script path, so the leader rules (n) to (q), (i1) to (i4) and collinear do not run there. The script draws every label as a one-piece leader annotation (MEASURED: K4 27 labels, 0 issues).
2. **Full-height pieces are drawn three quarters tall.** A whole-length piece on a bar has every edge on a bar edge. K4 (p) then has no end for the bar label (no other row's line within 0.75 paper mm) and (q) none for the piece label (no run inside its own fill). The script draws a segment with no `height` and the leftover from the bar bottom to `profile.height - profile.height / 4` (45 of 60). Ripped arms and the rip offcut stay at true height. Only x extents are checked (S5-1, S5-3), and the key note states the convention. This is a drawing choice for The Designer and M1 (V8), not a key.
3. **The arm and rip-offcut labels sit at the K4 limit.** The arms are 18 x 30 with 3 mm kerfs, at 0.953 px/mm (MEASURED). No edge of `seg_bracket_guide_a` or `rip_oh_728_1` is free of another row's line. The one end both (p) and (q) admit is a level leader ending `NP_OTHER_MM * (1 + TOL_ANCHOR)` paper mm inside the bar's left edge, at a level at least the rule (l) distance from every y gridline (helper `level`). This passes, but a scale change can turn it red. A detail inset of the 728 #1 cut end (a spec `insets` entry, Designer) is the durable form.
4. **`s5_tube_plan`: two of the three stubs fit the column remnant.** The tube left after the three columns is 6000 - 3 x (1965.40 + 3) = 94.80 (DERIVED; tube length ASSUMED). The stubs need 3 x (40 + 3) = 129.00 (DERIVED), so 2 fit and 1 does not. The spec allocation sources all three stubs from "tube length 2", and block-out row 2 reads "second length or offcut". One 6 m tube covers all six pieces at a length of at least 3 x 1968.40 + 3 x 43 = 6034.20 (DERIVED). This is a Step 4a stock line, item 5 in section 6.
5. **The stock view's y axis reads "bar (mm)" with negative tick values.** The values are bar positions at pitch 90 (DERIVED) and mean nothing to a reader. The axis label is the harness's VIEW_LABELS["stock"]. This is left for M1 (V8). K3 requires the (mm) label.
6. **Detail 1.6 at the open already prints 1965.40.** The stale 1975.40 / 1987.40 text named in the brief facts is no longer in detail 1.6 (MEASURED, grep). S5-4 compares the bought table to block-out rows 1 to 9 and passes.

## 1 Check table

`check_sketch.py s5 --rev 1` (2026-12-05T06:02:02, 27.2 s wall; MEASURED):

| Check | Result | Reason (abridged) |
|---|---|---|
| K1 | pass | no literal outside [-1, 0, 0.5, 1, 2], no figure setting (s5_stock_map.py) |
| K2 | pass | 68 spec keys resolve; 614 overlay leaves sourced; 94 expr leaves agree within 0.05 |
| K3 | pass | [main] title, (mm) labels, equal aspect, grids, figsize (14, 20), dpi 150, every text inside the saved image; [bought_table] table Axes, title, id, clear of the main Axes |
| K4 | pass | [main] 27 labels carry their key value, each leader ends on its part, no two leaders cross; figure note names every not_drawn part |
| K9 | pass | every spec row drawn (29 rows), every tagged artist in the spec |
| S5-1 | pass | 7 of 17 on-hand bars assigned, every length within its quantity; bars drawn at their lengths |
| S5-2 | pass | 65 scope rows over s1, s2, s3, s6 and the Step 2 members map to 76 allocation entries; one-tube premise holds on 3 columns |
| S5-3 | pass | every cut within its source after kerfs 3; cut bars left {oh_728_1: 665.0}; tube plans fit |
| S5-4 | pass | bought table rows 1 to 9 equal docs/blockout/blockout_2026-12-04.md (part, qty, stock, size) |
| X1 | pass | 137 shared rows compared |
| RPT | pass | 7 reported items declared, every one has a value |
| ALLOC | pass | s5_checks_r1.json carries allocation, 76 entries, one per spec allocation member |

12 of 12 pass. S5-4 was adopted at STOP S5-0 (Design Note 53 (3)) and runs.

Iteration log (MEASURED, K-family reds before green):
- K1: 2 hits, `grid()` and `set_aspect()` on the table Axes. Both calls were removed: the table keeps equal aspect and data limits equal to its rectangle in px.
- K4 (i2): 66 hits, table columns overlapping. Fixed by the table limits fix and the two-line wrap of the widest cell.
- K4: 27 hits, bare Text labels (correction 1).
- K4 (i3): 29 hits, rule (l) text clearance against the bar above.
- K4: 12, then 5, then 2 hits, from leader ends inside a fill or hatch, a drawn vertex at 0.96 mm, and collinearity with gridlines -750 and -800.
- K1: 2 hits (`chr(10)`, `1e-9`).
- Then 0.

Files (LF; SHA-256 prefix MEASURED):

| File | Change |
|---|---|
| docs/sketches/s5_stock_map.py | new, 400 lines, 510a9328bbd6 |
| docs/sketches/sketch_common.py | a30b681b5e4a to 067abc148a8a. Designer FIX 1, two lines: `FIGSIZE_SKETCH["s5"] = {"stock": (14, 20)}`; `FIGURE_LAYOUTS["s5"]` main (0.08, 0.42, 0.88, 0.55), bought_table (0.04, 0.02, 0.92, 0.32) (ASSUMED, Designer 1.6 (c) re-sign) |
| docs/sketches/s5_spec.yaml, checks_s5.py, check_sketch.py | unchanged (9b97f75371d9, ecb09aef51bf, 6e8e149c9b0f) |

Script form:
- Every length comes through `Params` and `check_stack.eval_expr` on the spec expressions. The rail cut comes through `checks_s5.evaluate_allocation` (from_row on s6_spec.yaml).
- Labels come from `sketch_common.label_text`.
- Table sizes come from `size_text` with every `{expression:fmt}` field evaluated.
- qty is the count of allocation entries naming the row.
- Offsets are px at the saved scale (TEXT_LABEL_CLEAR_PX), converted after the limits are set (PLACER_PASSES iterations).
- Designer re-sign NOTE applied: every bar is an outline (black when cut from, grey when unused), allocated pieces are filled (orange when flagged), the leftover is hatched "//" and the rip offcut cross-hatched.
- Ticks sit at the kerf centres (19.5, 40.5, 61.5, DERIVED).
- The kerf callout uses the own-artist form: one end on the 728 #1 bottom edge at the first kerf, the leader into the gap below, and its label at the end.

Drawn scale (MEASURED): main Axes 0.953 px/mm, 60 bar 57 px tall, 18 mm arm 17 px wide. The Designer's dry run gave 1.000 px/mm. The left label column (x to -369 mm) costs the difference.

## 2 PNG and record paths

- docs/sketches/wip/s5_stock_map_r1.png (2904 x 1992 px, bbox tight)
- docs/sketches/wip/s5_checks_r1.json. It holds `allocation`, 76 entries; keys_read 60; deps.certifiers s1_checks_r16, s2_checks_r16, s3_checks_r14, s6_checks_r7 with SHA-256.
- docs/sketches/wip/s5_summary_r1.md

For M1 (V8, V9): the 728 #1 left-end cluster (arm, rip and kerf labels in the left column), the three-quarter piece convention (correction 2), and the y axis (correction 5).

## 3 Reported items (RPT, from s5_checks_r1.json reported_drawn)

| Item | Value | Tag |
|---|---|---|
| Leftovers per length | 1540 x 4, 980 x 4, 952: unused, whole length left. 728 #1: cut, left 665.00. 728 #2: unused. 644 x 2, 488 x 2, 468 x 2: whole, left 0.00. Used 3254.00 + kerf 9.00 of 15688.00; 12425.00 left with the shared stock (stockmap.kerf 3.0 ASSUMED) | DERIVED |
| Cut and whole (R16) | On-hand 30-6060: 6 whole (base_frame rail, end, plate_support x 2 each), 3 cut (bracket_guide_a, _b, _c), 3 rips. R16 met by 6 of 9 on-hand pieces. Bought raw: 14 saw cuts (3 columns, 3 stubs, 2 webs, 6 struts), 6 blanks. Vendor-cut: 3 rails 851.40 | DERIVED |
| 1540 use | 0 of 4 assigned. test_P3_1540_unused stays green; reservation text to the Step 4a list | DERIVED |
| Tube plan | Columns 3 x 1965.40 from tube length 1 (6000, ASSUMED): 94.80 left after 3 kerfs. Stubs need 129.00, 2 fit the remnant, 1 from a second length (correction 4) | DERIVED |
| Distinct stock lines | 9: 30-6060 on hand; steel tube 60 x 60 x 4; S355 plate 5; steel strip 3; steel plate 10; plate 12; steel tube 48.3 x 4.0; HGR15 vendor cut; HGH15CA. Held rows carry no stock line (flat bar 40 x 20 named, not on file) | DERIVED |
| Simpler stock (flags only) | simpler_arm: bracket_guide_a/_b/_c. A steel block 60 x 30 or a tab welded at column fabrication removes the extrusion piece, the 3 rips and the only 30-6060 saw cuts; 728 #1 stays whole and R16 rises to 6 of 6. simpler_cleat: descent_arm/_b/_c. One L profile-cut from 20 plate removes 3 cleats and 3 joints | DECLARED |
| Drawn lengths | Bars 1540 x 4, 980 x 4, 952, 728 x 2, 644 x 2, 488 x 2, 468 x 2 at their lengths; segments 644, 644, 488, 488, 468, 468, 18 x 3; leftover 665.00; rip offcut 60.00 | MEASURED |

**R16:** no. The base frame (6 pieces) comes from whole on-hand lengths. The three bracket arms need saw cuts and rips from 728 #1 (flagged, Design Note 53 (6)). The columns, stubs, tie ring, plates and struts are bought stock with saw cuts or blanks.

## 4 X2-3 dry run

Copy: D:\Unleashed Robotics\_scratch\cutjig\open3\p6\x23\sketches. It is docs/sketches copied whole, with wip/s5_checks_r1.json placed at the copy root as s5_checks_r1.json (accepted true, superseded_by null). step2_check.py was unedited (fe3cfc79bbf33e0d before and after; MEASURED). Nothing under docs/sketches changed (`ls docs/sketches/s5_*`: s5_spec.yaml, s5_stock_map.py).

| Run | Allocation | Exit | X2-3 | Branches | Issues | Wall |
|---|---|---|---|---|---|---|
| 1 | 76 entries as written | 0 | pass | s6 pass, s5 pass; members rail_c, carriage_c, ring_ear_c; s5_record s5_checks_r1.json | none | 28 s |
| 2 | ring_ear_c removed (75) | 1 | fail | s6 pass, s5 fail | absent_s5: "R2-4 member ring_ear_c is not allocated in s5_checks_r1.json" | 28 s |

X2-1, X2-2, X2-4, X2-5 and X2-6 pass in both runs. JSON: p6\x23\run1.json, run2.json.

## 5 Runs with selection and times

Selection, controls:
- the S5-x families (S5-1 to S5-4, Z and B1 to B7), ALLOC (Z, B1 to B3) and K4-S5 (Z, B), whose inputs (the s5 spec, checks, drawing) this pass exercises;
- the K3 family including K3-T-Z and K3-T-B, because the FIGSIZE_SKETCH and FIGURE_LAYOUTS edit sits in K3 code. The re-run after FIX 1 is requested by the Designer.

No K4 or K9 code was edited. No full `--controls`.

| Run | Result | Time (MEASURED) |
|---|---|---|
| `s5_stock_map.py --rev 1` | wip/s5_stock_map_r1.png | 15.8 s |
| `check_sketch.py s5 --rev 1` (final) | 12/12 pass | 27.2 s |
| `--controls --only "S5-*,ALLOC*,K3,K4-S5*"` (44) | Z 11/11, B 33/33, 44 match, rc 0; sibling_lint 0 over 308 pairs; wip/fixtures/controls_results_partial_20261205T110230Z_1400_8736d1.json | wall 48.5 s (53 s shell), 332.1 control-s |
| `--controls --fast` (252) | Z 122/122, B 126/126, smoke 4/4, FAST-Z clean, rc 0; sibling_lint 0 over 808 pairs (5 same_firing pairs untested); wip/fixtures/controls_results_partial_20261205T110332Z_8840_caa7b6.json | wall 171.7 s against 180; 1433.7 control-s against 1660 |
| step2_check.py dry run 1, 2 | section 4 | 28 s each |
| `--stale` (end) | 5 records, 0 differences; deps 5, 0 exempt, 0 differences; X1 pass on 137 rows | 23 s |

TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before (mpl, system-commandline-sentinel-files), 2 after. The runner reported and removed its own temp entries (K3-B9, ACC-B4, M1PX-Z, M1PX-B). No .pyc under docs/sketches.

The s5 stub (rev 0) now draws at figsize (14, 20) through layout s5. It was not re-run; `--baseline s5` is due with the next S5 run of record. Harness fingerprint: sketch_common.py changed, so the next run of record is the full set (orchestrator).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open3\p6\ holds pre/ (pre-change copies), only.txt, fast.txt, crop_notes.png, crop_728.png, x23/, pl.py, loop.py and s5_stock_map_try.py.

## 6 Gameplan lines to change

1. Detail 1.6, Harness paragraph, fragment.
Old:
```
H-S5-2 FIGURE_LAYOUTS s5 (bars across the top, table full width below; rectangles ASSUMED, to the Designer)
```
New:
```
H-S5-2 FIGURE_LAYOUTS s5 (bars across the top, table full width below; Designer 1.6 (c) re-sign FIX 1 applied at 1.6 (d): main (0.08, 0.42, 0.88, 0.55), bought_table (0.04, 0.02, 0.92, 0.32), FIGSIZE_SKETCH s5 stock (14, 20), ASSUMED; research/sean/cr_scratch/step1.6_engineer_draw_r1.md)
```

2. Detail 1.6, Script line, insert after.
Insert after:
```
Script: `docs/sketches/s5_stock_map.py`. PNG: `s5_stock_map_r1.png` (location per the Design Notes 25 output rule).
```
New:
```
Drawing pass r1 (1.6 (d), research/sean/cr_scratch/step1.6_engineer_draw_r1.md): K1 to K4, K9, S5-1 to S5-4, X1, RPT, ALLOC 12/12 pass on wip/s5_checks_r1.json. Drawing conventions for M1 (V8): a full-height piece (segment without `height`, the leftover) drawn to three quarters of profile.height so the bar outline carries the bar label's leader end (K4 (p), (q)); ripped arms and the rip offcut at true height. The 728 #1 arm and rip labels end on level leaders at the K4 (p)/(q) limit; a detail inset of the cut end is the durable form (spec insets entry, Designer).
```

3. Detail 4, 4a seed list, insert after the hold-list l.34 line.
Insert after:
```
- docs/blockout/blockout_2026-12-04.md hold-list l.34 (
```
New:
```
- bom_stock_allocation.md line 23 ("1540 mm lengths are reserved for columns at Step 12 and are unused here."): REWRITE. The columns are bought steel tube 60 x 60 x 4 (Design Note 37 C4, R2-4), and S5 r1 reports 0 of 4 1540 lengths assigned (s5_1540, research/sean/cr_scratch/step1.6_engineer_draw_r1.md section 3). New text: the four 1540 lengths are unallocated shared stock. test_P3_1540_unused: KEEP.
```

4. Detail 4, 4a seed list, insert after item 3's line.
Insert after:
```
- bom_stock_allocation.md line 23 ("1540 mm lengths are reserved for columns at Step 12 and are unused here.")
```
New:
```
- S5 simpler-stock flags (Design Note 51 (D3); flag only, no drawn change; s5_spec.yaml simpler_stock_flags): (a) simpler_arm, top-guide bracket arms bracket_guide_a/_b/_c, 30-6060 cut to stockmap.arm_length 18 and ripped to jackscrew.guide_allowance 30 from 728 #1: a steel block 60 x 30 cut to 18, or a tab welded on at column fabrication, removes the extrusion piece, the 3 rips and the only 30-6060 saw cuts in the jig; 728 #1 stays whole and R16 rises from 6 of 9 to 6 of 6 on-hand pieces whole (Design Note 53 (6); reopens Designer M1 r2 F2, S1 r2 T2-b). (b) simpler_cleat, descent arm and cleat descent_arm/_b/_c, two flat-bar 40 x 20 pieces per set (not on file): one L profile-cut from 20 mm plate removes 3 cleats and 3 arm-to-cleat joints (reopens R2-10 two-piece arm text). Ruling at 4a.
- bom_purchased.md carries no bought raw stock or bought guide components (23 lines: brackets, T-nuts, fasteners). Add from the S5 bought table (block-out rows 1 to 9 and the bought components): steel tube 60 x 60 x 4 (columns a, b, c 1965.40 x 3; stubs 40 x 3), S355 plate 5 (tie ring flanges 2), steel strip 3 (tie ring webs 2), steel plate 10 (foot plates 3), plate 12 (base plate, material to confirm), steel tube 48.3 x 4.0 (struts 750.47 x 6), HGR15 rail vendor cut 851.40 x 3, HGH15CA carriage x 3. Quantities from s5_checks_r1.json allocation (DERIVED).
- Bought tube 60 x 60 x 4 stock length (stockmap.tube_length 6000 ASSUMED): 3 columns leave 94.80 after kerfs, enough for 2 of the 3 stubs (3 x 43 = 129.00 needed); the third stub needs a second length, or one tube of at least 6034.20 covers all six pieces (DERIVED, S5 r1 s5_tube_plan). The s5_spec.yaml allocation sources all three stubs from "tube length 2" and block-out row 2 reads "second length or offcut". Pick the purchase at 4a, then align the allocation source text, block-out row 2 and the stockmap.tube_length source.
```
