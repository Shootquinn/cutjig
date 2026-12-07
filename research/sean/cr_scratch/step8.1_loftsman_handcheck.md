# Step 8.1 hand check of block-out r2 (The Loftsman)

## Corrections to the brief

1. **Quinn's key order is not a, b, c.** `jackscrew.angle` is [30, 150, 270] (ASSUMED, proposed_params). Quinn's own `frame_upper.foot_bolts_a` sits at negative x, which is theta 150. The descent posts also fit that reading: a at theta 176, c at 296. So the sheet's naming (a 150, b 30, c 270) matches Quinn's per-column keys, but not the list index. A and B are identical cuts, so no size changes.
2. **Quinn's note 6 says "6 HGR15 rail runs cut from the 4 kit rails."** That cannot be done: the two shortest runs already total 701.4 + 701.4 = 1402.8, more than 1200 (DERIVED). Design Note 55 (3), six rails with two bought, is the ruling that holds. The sheet follows it.
3. **Quinn's 12.4 model has no tie-ring row.** `design_12.4.yaml` holds no tie solid. Quinn fixes only r_out 326 (his note 3). The `tie_plate_r_out` key source reads "Sean re-draws the box". The box section (r_in 200, flange 5, web 3, height 50) is ASSUMED from proposed_params and is Sean's. See section 3.

Arithmetic script: `D:/Unleashed Robotics/_scratch/cutjig/open4/l81/hand.py`. Key reader: `D:/Unleashed Robotics/_scratch/cutjig/open4/l81/keys.py` (layers params, proposed, 12.3, 12.4; last wins). `blockout_check.py` on the r2 sheet: PASS, 0 failures.

## 1 Row by row

### Row 1. Columns a, b, c: 1965.40, qty 3, 60 x 60 x 4 tube. PASS

- `frame_upper.top_tie_z` = `upper.park_z` 947.84 + `supportbox.top_above_tip` 1012.56 + `jackscrew.top_stop_overtravel` 5 + `frame_upper.top_tie_clear` 10 = 1975.40 (DERIVED).
- Column = 1975.40 - `base.plate_thickness` 0 - `foot_plate_thickness` 10 = **1965.40** (DERIVED). The foot plate runs from z_A 0 to 10 (`icd.datum_a`: the foot-plate underside is z_A 0).
- Mass = (60² - 52²) x 1965.4 x 7.85e-6 = 896 x 1965.4 x 7.85e-6 = 13.82 kg (DERIVED). The sheet agrees.
- Top clearance at the top stop: the support box top is at 947.84 + 5 + 1012.56 = 1965.40, which leaves 10 under the tie (DERIVED).

### Row 2. Column-top stub: 40, qty 3. PASS

- 50 - 2 x 5 = **40** (DERIVED from ASSUMED `tie_box_height` and `tie_flange_thickness`).
- Mass = 896 x 40 x 7.85e-6 = 0.28 kg (DERIVED).
- Fit inside the box: the stub's outer corner is at r √(320² + 30²) = 321.40. The outer web's inner face is at r 323, so the corner clears by 1.60 and the face centre by 3.00 (DERIVED). The stub fits. You cannot get a torch onto its outer face, though. The stub-to-flange weld detail is for 8.6, not a cut issue.

### Row 3. Tie flange: annulus OD 652 / ID 400, 5 thick, qty 2. PASS

- r_out = `radius` 290 + `profile.width`/2 30 + 6 = **326**, so OD **652** (DERIVED; Quinn's note 3 fixes 326).
- r_in = 200, so ID **400** (ASSUMED key).
- Area = π(326² - 200²) = π(106276 - 40000) = π x 66276 = 208,212 mm² (DERIVED). Mass = 208,212 x 5 x 7.85e-6 = 8.17 kg each (DERIVED).
- Weld land at the column top: the column's outer corner is at r 321.40, so the flange runs 4.60 past it, and 6.00 past the face centre (DERIVED). That leaves room for a 4 fillet.
- The inner corner is at √(260² + 30²) = 261.73, well inside the annulus.

### Rows 4 and 5. Rolled webs: inner 1266, outer 2039. PASS on the finished size; see FIX 1 on the rough cut

**Rule.** The strip is 3 thick and 40 high, rolled the easy way. R/t is 67 for the inner web and 108 for the outer. At those ratios the neutral axis sits at mid-thickness (k = 0.5), so I develop at the mean radius. For a closed butt-welded ring, the blank is 2π r_mean, less the root gap.

| Web | r in / mean / out | 2π r at inside | **at mean** | at outside |
|---|---|---|---|---|
| Inner | 200 / 201.5 / 203 | 1256.64 | **1266.06** | 1275.49 |
| Outer | 323 / 324.5 / 326 | 2029.47 | **2038.89** | 2048.32 |

All DERIVED. The sheet gives 1266 and 2039: correct.

- Masses: 1266.06 x 40 x 3 x 7.85e-6 = 1.19 kg; 2038.89 x 120 x 7.85e-6 = 1.92 kg (DERIVED).
- Box total: 2 x 8.172 + 1.193 + 1.921 = 19.46 kg (DERIVED). This matches the Engineer's figure.
- The web height of 40 sits between the flanges: 50 - 10.

### Row 6. Foot plate: 210 x 210 x 10, qty 3, holes. PASS

- `foot_plate_x` 210 is DECLARED (12.4).
- `foot_plate_y` 210 and thickness 10 are ASSUMED keys. Quinn's DECLARED `frame_upper.foot` text names them ("foot_plate_y x foot_plate_x x 10"), so the size is fixed.
- Status tag: the sheet's blanket "DECLARED" covers this through Quinn's text. That is acceptable, but "DECLARED (frame_upper.foot)" would be exact.
- Mass = 210 x 210 x 10 x 7.85e-6 = 3.46 kg (DERIVED).

**Hole positions.** Column a centre: (290 cos 150, 290 sin 150) = (-251.15, 145.00). Radial unit u = (-0.866, 0.5); tangential unit t = (0.5, 0.866).

- At -90 along: (-251.15 + 77.94, 145 - 45) = (-173.21, 100.00).
- Then ±15 t = ±(7.50, 12.99), which gives (-165.71, 112.99) and (-180.71, 87.01).
- Quinn's `foot_bolts_a` has (-165.705, 112.99) and (-180.705, 87.01). Match (DERIVED).
- Column b is the mirror and matches.
- Column c is at (0, -290): ±15 across, and 290 ∓ 60, ∓ 90 gives y -200, -230, -350, -380. Match.

**Edge and clearance checks** (DERIVED):

- Hole centre to plate edge along the member: 105 - 90 = 15. That is 1.67 x d0 for a 9 hole, above the usual 1.2 d0.
- Hole to tube wall: 60 - 30 = 30.
- The bolts at t ±15 lie inside the member width. The gusset envelope is |t| 30 to 80 and s 260 to 390, which is -30 to +100 along, inside the plate half of 105. No bolt falls under a gusset.

### Row 7. Member C: 559.96, square both ends, from a 644. PASS

- Tail past the axis: 30 x (1 + sin 150)/(-cos 150) + 100 + 13 = 30 x 1.5/0.8660 + 113 = 51.96 + 113 = **164.96** (DERIVED).
- Here 51.96 is the y of the A/B short point on C's side face. The acute wedge leg is 100, and 13 is the T-nut end distance.
- Outer end: `member_end_r` = 290 + 210/2 = **395** (DERIVED). It is flush with the outer edge of foot plate c.
- **C = 164.96 + 395 = 559.96** (DERIVED).

### Row 8. Members A, B: long point 377.68, short point 343.04, 30 deg. PASS

Member A axis u = (-0.866, 0.5). The edges are at ±30 along n = (-0.5, -0.866). The cut face lies in C's side face, x = -30.

- **Edge +30n**: x = -0.866 s - 15 = -30, so s = **17.32**. There y = 8.66 - 25.98 = **-17.32**. Length = 395 - 17.32 = **377.68**: the long point.
  - This edge faces C's column-c arm. The angle between A's outward axis and the arm (0, -1) is arccos(-0.5) = 120 deg, the obtuse corner. The sheet is correct.
- **Edge -30n**: x = -0.866 s + 15 = -30, so s = **51.96**. There y = 25.98 + 25.98 = **51.96**. Length = 395 - 51.96 = **343.04**: the short point, in the acute 60 deg corner toward C's tail.
- Check: 377.68 - 343.04 = 34.64 = 60 tan 30 (DERIVED).
- **Mitre**: the face is the line x = const, direction (0, 1). Its angle to u is arccos(0.5) = 60 deg, so the saw is set **30 deg from square** (DERIVED).
- The face spans y -17.32 to 51.96 on C's side face, inside C's length (y -395 to +164.96). A and B bear on opposite faces (x = ∓30), so they do not meet.
- Mirror pair: a single saw setting cuts both. Flipping one piece about any horizontal axis gives the mirror in plan, and the 30-6060 section is symmetric. The sheet's "turn one over" holds.

**Footprint cross-check** (DERIVED):

- Plate a's corners reach x = -251.15 - 105 x (0.866 + 0.5) = -394.58, so the width is 789.16.
- Its top reaches y = 145 + 143.43 = 288.43. Plate c's edge is at y -395, so the depth is 683.43.
- Both match `icd.footprint_x` and `icd.footprint_y`. The star is consistent with Quinn's model.

### Row 9. Floor pad: 210 x 60 x 2, qty 3. PASS

- `base.floor_pad` [210, 60, 2] is DECLARED. It is centred on the column, from R - 105 to R + 105, which is s 185 to 395: flush with the member end and as wide as the member.
- Mass 0.198 kg (DERIVED).
- Floor stack: 60 + 2 + 19.05 = 81.05, which equals `jig.datum_a_above_floor` (DERIVED).

### Row 10. Stand node pad: 120 x 120 x 8. PASS

- `base.stand_node_size` is DECLARED. Mass 0.90 kg (DERIVED).
- Its corners are at r 84.85, inside the r 100 limit for the A/B slot bolts (DERIVED).

### Row 11. Plywood: 914.4 x 914.4 x 19.05. PASS

- 36 x 25.4 = 914.4 (DERIVED). `base.plywood` is DECLARED.
- Note for 8.7 only: commercial "3/4 in" sheet often MEASURES about 18.3, not 19.05. That does not change any cut, because z_A starts from the member top. It does change the `plywood_bolt` stack of 20.85 and the counterbore depth of 8. Measure the sheet before 8.7.

### Rows 12 and 13. HGR15 runs 701.4 and 762.8 against the stack. PASS

| Run | Formula (DERIVED) | Length |
|---|---|---|
| Upper | `stroke` 625 + overtravel 5 + 1 x `carriage_length` 61.4 + 2 x `rail_end_margin` 5 | **701.4** |
| Lower | 625 + 5 + `stab_carriage_span` 122.8 + 2 x 5 | **762.8** |

The stroke key also checks: 947.84 + 840.5 + 6 - 55.7 - 30.7 - 1042.94 - 30 - 10 = 625.00 (DERIVED).

**Upper run in z_A** (from the `rail_a` z_rule, DERIVED):

- Ring mid-plane at park: 947.84 + 840.5 + 6 = 1794.34.
- Block centre at park: 1794.34 - 55.7 = 1738.64. Block top: 1769.34. Add the 5 overtravel: 1774.34. Add the 5 margin: **rail top 1779.34**.
- Rail bottom: 1779.34 - 701.4 = **1077.94**. That is the anchor top (1042.94 + 30 = 1072.94) + 5. It matches the row text "bottom end 5 above the anchor top".
- Lowest block bottom: 1707.94 - 625 = 1082.94, which is rail bottom + 5.

**Lower run in z_A** (DERIVED):

- Stabilizer mid-plane at park: 947.84 + 88.5 = 1036.34. Pair centre: 1036.34 - 235 = 801.34. Pair top: 862.74, then +5 +5 gives **rail top 872.74**.
- Rail bottom: 872.74 - 762.8 = **109.94**.
- Lowest pair bottom: 801.34 - 625 - 61.4 = 114.94, which is rail bottom + 5.

**Fit against the column** (z_A 10 to 1975.40, DERIVED):

- Lower run: 109.94 to 872.74. Upper run: 1077.94 to 1779.34.
- The gap between the runs is 205.20. The descent arms at 955.04 to 975.04 sit in that gap.
- Clearance to the tie underside: 196.06. Clearance above the foot plate top: 99.94.
- The gussets are at |t| ≥ 30, outboard of s 260. The rails are at s 245 to 260, |t| ≤ 7.5. No overlap.

**Cut through a hole?** With a 60 pitch and a factory end distance E of 20 or 30 (ASSUMED; kit rails vary):

- At 701.4, the last hole sits at 680 or 690. The far-end E is 21.4 or 11.4.
- At 762.8, the last hole sits at 740 or 750. The far-end E is 22.8 or 12.8.
- With a 7.5 counterbore, no cut, finished or rough (710, 770), lands in a hole (DERIVED).
- Minimum E is checked at 8.6.

**One-block note.** With one HGH15CA on each stabilizer carriage (DN 55 (4)), the lower run needs only 625 + 5 + 61.4 + 10 = 701.4. Each 1200 rail yields one run either way, so 762.8 cut long wastes nothing. 8.6 trims it. I agree with the sheet.

## 2 Stock fit (kerf 3 ASSUMED, `stockmap.kerf`)

**30-6060.** The "On hand" table lists 1540 x 4, 980 x 4, 952, 728 x 2, 644 x 2, 488 x 2, 468 x 2 (DECLARED).

| Piece | From | Leftover after one 3 kerf (DERIVED) |
|---|---|---|
| C 559.96 | one 644 | 644 - 559.96 - 3 = **81.04** |
| A 377.68 | one 468 | Square measure 468 - 377.68 - 3 = **87.32**. Along the edges the mitre kerf is 3/cos 30 = 3.46, so the offcut is a trapezoid: 86.86 on the long-point edge and 121.50 on the other. |
| B 377.68 | other 468 | same as A |

- Each piece keeps one factory end as its r 395 end. If the factory ends need squaring, the leftovers still cover a second kerf.
- Free after the cuts: one 644, both 488s, and all of the 1540s, 980s, 952 and 728s.

**HGR15** (6 x 1200, DN 55 (3)):

- Each rail yields one run. Offcuts: 1200 - 701.4 - 3 = **495.6** (x 3) and 1200 - 762.8 - 3 = **434.2** (x 3) (DERIVED).
- The four kit rails give three upper runs and one lower run. The two bought rails give the other two lower runs.

**Column tube 60 x 60 x 4** (6000 lengths, `stockmap.tube_length` ASSUMED):

- Three columns at their finished length: 6000 - 3 x 1965.40 = 103.80, then 94.80 after three kerfs (DERIVED).
  - That offcut gives two stubs: 2 x 43 = 86, leaving 8.80.
  - The third stub comes from a second length (from it: 6000 - 43 = 5957).
- If the columns are rough cut at 1975: 6000 - 3 x 1975 - 9 = 66, which gives one stub and leaves 23. Two stubs then come from a second length.
- Either way the sheet's "from a second length or an offcut" holds.
- Before any cut, MEASURE the actual mill length. 6 m stock is often supplied a little long or short.

## 3 Released without a Quinn fix, or held when it could release

1. **Tie box section.** Rows 2, 3 (the ID), 4, and the height and thickness in 5 rest on ASSUMED keys from before 12.4: r_in 200, flange 5, web 3, box 50. Quinn fixes only r_out 326 and leaves the box to Sean.
   - The r1 sheet released the same section, and the sheet tags these values ASSUMED. Acceptable once Sean's release takes the box section as his.
   - Risk is one-sided. A 400 ID can be opened up later; it cannot be closed. Nothing in the 12.4 stack needs a smaller ID: the screws stop at z_A 1863.5, below the tie at 1975.40.
2. **Lower rail run 762.8** releases a two-block key against a one-block ruling. No metal is at risk (section 1, rows 12 and 13).
3. **Foot plate holes** could be released: the positions are fixed by Quinn, and an M8 clearance hole of 9 is standard. Holding them to 8.5 so the gusset holes go in the same setup costs nothing tonight. I agree with the hold.
4. **Lead screw** `jackscrew.length` 820.56 is DECLARED, but its source also gives a drawn bar of 831.56, and the journal and coupling ends are not drawn. The hold is correct.

Nothing else on the sheet is released without a Quinn key. No hold below the 8.5 / 8.6 level could be released to gain anything tonight.

## 4 Verdict: FIX (1 item, rough-cut only). Every finished size, qty and stock is PASS

**FIX 1. Rough-cut strip for the rolled webs (rows 4 and 5).**

- On a slip roll, each end stays flat for about half the lower-roll spacing: 25 to 50 per end on shop rolls (ASSUMED).
- The sheet allows 1300 - 1266 = 34 for the inner web and 2070 - 2039 = 31 for the outer, about 16 per end (DERIVED). If the flats are trimmed off, the ring comes out short.
- Corrected:
  - Pre-bend both ends over a form to r about 200 / 325 before rolling. Then the strips of about 1300 and about 2070 stand.
  - If the shop cannot pre-bend, cut the outer strip at about 2039 + 2 x 50 = **2140**. An inner strip not yet rolled gets its ends pre-bent; otherwise cut a new strip at about 1266 + 100 = **1370**.
- The finished developed lengths, 1266 and 2039 at mid-thickness, are unchanged.

**Notes, not FIXes:**

- (a) Row 6 status would be exact as "DECLARED (frame_upper.foot)".
- (b) The stub sits 1.60 from the outer web at its corner. The weld detail is for 8.6.
- (c) MEASURE the plywood thickness before the 8.7 bolt stack.
- (d) MEASURE the tube mill length before nesting the stubs.

## Gameplan lines to change

1. Steps table, row 8.1 (line 177), status cell.

Old:
```
| blockout_check.py red on the 2026-12-04 sheet, Z new sheet, B planted r 310, 210 x 90, 6 runs from 4 rails | Not started |
```
New:
```
| blockout_check.py red on the 2026-12-04 sheet, Z new sheet, B planted r 310, 210 x 90, 6 runs from 4 rails | Draft 2026-12-07: docs/blockout/blockout_2026-12-07.md, check pass; Loftsman hand check (research/sean/cr_scratch/step8.1_loftsman_handcheck.md) all 13 finished sizes PASS, FIX 1 web rough-cut allowance (pre-bend ends or outer strip 2140); Sean release open |
```

2. Progress Log, new row after line 909.

Old:
```
| 8.1 | 2026-12-07 | Engineer block-out r2 (`step8.1_engineer_blockout.md`):
```
New (insert this row after the existing line 909; line 909 unchanged):
```
| 8.1 | 2026-12-07 | Loftsman hand check (`step8.1_loftsman_handcheck.md`): all 13 rows re-derived from Quinn's keys, finished sizes, qty and stock PASS (column 1965.40; flange OD 652 / ID 400; webs 1266.06 / 2038.89 at mid-thickness; C 559.96; A/B 377.68 / 343.04 at 30 deg; foot holes match foot_bolts_a/b/c; rails 701.4 z_A 1077.94 to 1779.34, 762.8 z_A 109.94 to 872.74). FIX 1: rolled-web rough cut short of slip-roll flats; pre-bend ends or outer strip 2140. Stock: 644 leaves 81.04, 468s leave 87.32 each, rail offcuts 3 x 495.6 and 3 x 434.2. Next: Sean's release. |
```
