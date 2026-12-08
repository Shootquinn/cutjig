## Corrections to the brief

Tags: MEASURED = probe (`results/probes/step8_parts.json`, column c unless stated); DERIVED = arithmetic on tagged inputs; DECLARED = params or ruling; ASSUMED = working value. Script: `_scratch/cutjig/open4/e861/layout861.py` (output `layout861.json`). All z are z_S (floor = 0).

1. 30-6060 is a 60 x 60 profile (`profile.width` 60, `profile.height` 60, VERIFIED), not 30 x 60. The reference bracket's 60.6 width is the 60 face. MEASURED on the STEP: bbox 60.62 x 136.41 x 136.41, one right-angle gusseted corner (two 136.4 legs, 60.6 wide), 203.06 cm3.
2. Brief: runs 3 x 701.4 and 3 x 762.8. params `guide.rail_length_low` = 701.4 and the probe lower rail is 701.4 (z 252.39 to 953.79, MEASURED). 762.8 appears nowhere in the build. Moot: both runs go void under ruling 4.
3. Brief: "column top z_S 2056.45". 2056.45 is the tie-ring underside (`frame_upper.top_tie_z` 1975.40 z_A + 81.05, DERIVED), and the tube column was 1975.40 long from the star top. The ring's top face is 2068.4 (MEASURED).
4. `collet.length` in params is still [32, 32] (round-1 L 32 build). Quinn's 12.4 collar top at L 96 is z_S 292.89 = 228.89 (params, L 32, DERIVED) + 64 (DERIVED). Task B (collet keys back to L 96) would restore it. Ring and drill poses do not move with the collet (Design Note 62 (c): core top fed into the bore, no geometry change).
5. A 1200 rail with holes at 60 pitch and 20 from one end has its last hole 40 from the far end (20 + 19 x 60 = 1160; DERIVED). 60 pitch cannot be 20 from both ends of 1200. The column slot is uncut, so drop-in T-nuts follow the rail's hole pattern wherever it lands.
6. Ruling 4 (lift carriage above the lift-stack band, stabilizer carriage below) and ruling 5 (brackets about 300 from the rings, each carriage 280 from its ring face) conflict at R 290, r 205. Section 3 has the numbers.

**Result: STOP. Three whole 1540 columns are 435.40 mm short of the tie-ring underside. Sections 2 to 4 are computed for the present poses so the number is checked; Task B is held.**

## 1 Feasibility on 1540 columns

### 1.1 Column top from the base stack

| Term | z_S or thickness (mm) | Tag |
|---|---|---|
| Floor to plywood top | 19.05 (3/4 in sheet, `base.plywood`) | DECLARED |
| Floor pad under the star | 2.00 (`base.floor_pad`) | DECLARED |
| Star member 30-6060 on edge | 60.0 (`profile.height`); star bbox z 21.1 to 81.0 | VERIFIED; MEASURED |
| Star top = datum A (`jig.datum_a_above_floor`) | 81.05 = 19.05 + 2.00 + 60 | DERIVED |
| Foot bracket seat | 0.0: the column butts on the star top, the reference corner bracket straddles the joint and adds no height under the column | ASSUMED |
| Column, whole 30-6060 | 1540.0 (`stock.on_hand`, ruling 17) | DECLARED |
| **Column top** | **1621.05** | DERIVED |
| Tie ring on top (12 thick, `frame_upper.tie_ring_thickness`) | top face 1633.05 | DERIVED |

A column that stands beside the star on the plywood instead of on it would be 60.0 lower. Not used.

### 1.2 Vertical stack that must fit

Ring bottom z by pose (drill ring 12 thick; probe start 1744.39 MEASURED, pose offsets from the brief): load 1869.39, start 1744.39, capture_end 1244.39, park 1869.39, top_stop 1874.39 (all DERIVED; present probe values agree). Ring bottom sits 840.50 above the drill tip (DERIVED: 1869.39 - park tip 1028.89, tip = `upper.park_z` 947.84 + 81.05).

| Item | Present z_S (range) | Source / tag | Column top needed | Short on 1540 (1621.05) |
|---|---|---|---|---|
| Lift rail top, carriage at top_stop plus 5 end margin | 1158.99 to 1860.39 | MEASURED rail_upper | 1860.39 | 239.34 |
| Jack screw top, top guide (stop face at nut top: ring bottom 1874.39 + 23 = 1897.39) | 1897.39 to 1944.55 | MEASURED top_guide, jackscrew; `top_guide.stop_face_z` | 1944.55 | 323.50 |
| Tie-ring underside (drill top end at park, plus overtravel 5, plus clearance) | 2056.45 = park tip 1028.89 + 1027.56 | `frame_upper.top_tie_z` expr, DERIVED | 2056.45 | **435.40** |
| Anchor, motor, load cell (lift-stack band) | 992.99 (motor keep-out) to 1153.99 (anchor cover) | MEASURED | below the ring at capture_end 1244.39: fits | n/a |
| Lift motor and keep-out 95 | motor 1039.99 to 1111.99, keep-out 992.99 to 1087.99 | MEASURED | fits | n/a |
| Jack screw bar 831.56 | 1112.99 to 1944.55 | `jackscrew.bar_length`, DERIVED | top is the 1944.55 row | |
| Drill ring at start / park | 1744.39 / 1869.39 bottom | DERIVED | 123.3 / 248.3 above the 1540 column top | |
| Install core (Design Note 62 (c)) | core top 750 above collar top 292.89 = 1042.89, tip at park 1028.89, core top 14.0 inside the bore | DERIVED | no height term; bore ceiling 800 ASSUMED | |
| Drill hung from the bevel ring gear | ring bottom 840.50 above tip; rod top 960.41 above tip (`drill.rod_top_above_tip`) | DERIVED; DERIVED | inside the tie row | |

The binding term is the tie ring: the drill top end at park cannot pass a ring tying the column tops. The jack screw top guide bolts to the column, so even with the tie ring raised off the columns the columns fall 323.50 short. Jig height with the tie ring on 1540 columns would be 1633.05 and the drill would stand 435.40 above it.

### 1.3 Stroke and capture on 1540 columns

Method: lower the whole drill and lift stack together by the shortfall of each row; tip at capture_end floor = collar top at L 96 292.89 + `stop.g_stop` 25 + `stop.margin` 5 = 322.89 (DERIVED). Present capture_end tip 403.89 (`stop.height_z` 322.84 + 81.05), so the drill can drop at most 81.00 (DERIVED). Capture = stroke - 125 (start to park, DERIVED from the poses).

| Governing row | Drill lowered by | Park tip | Stroke max | Capture max | Targets 625 / 500 |
|---|---|---|---|---|---|
| Lift rail top | 239.34 | 789.55 | 466.66 | 341.66 | fail |
| Top guide top | 323.50 | 705.39 | 382.50 | 257.50 | fail |
| Tie underside | 435.40 | 593.49 | 270.60 | 145.60 | fail |

All DERIVED. Lowering is also capped at 81.00 by the collar, so none of these is reachable by lowering alone (section 4, option C).

## 2 Rail and carriage layout by pose

Computed for the present offsets (`guide.ring_bracket_offset` 55.7 below ring mid-plane, `guide.stab_hang_offset` 235.0 below stabilizer mid-plane; DECLARED/DERIVED), carriage 61.4 long (`guide.carriage_length`, ASSUMED model value; kit listing 41.4), end margin 5.0, g_min 10. Rails fit only on a column that reaches the tie underside; on a 1540 column the lift rail top is 239.34 over the column.

Rails: two uncut 1200 HGR15 per column, side by side in the two slots of the inboard 60 face (slot centres 30 apart, `profile.slot_pitch`, rail 15 wide).
- Lift rail (rail A): z 660.39 to 1860.39 (top flush to the lift block's top_stop end).
- Stabilizer rail (rail B): z 221.69 to 1421.69 (bottom flush to the stabilizer block's capture_end end).

| Pose | Lift block centre | Lift margin to rail top / bottom | Stab block centre | Stab margin to rail top / bottom | Block gap (lift bottom to stab top) |
|---|---|---|---|---|---|
| load | 1819.69 | 10.0 / 1128.6 | 882.39 | 508.6 / 630.0 | 875.9 |
| start | 1694.69 | 135.0 / 1003.6 | 757.39 | 633.6 / 505.0 | 875.9 |
| capture_end | 1194.69 | 635.0 / 503.6 | 257.39 | 1133.6 / 5.0 | 875.9 |
| park | 1819.69 | 10.0 / 1128.6 | 882.39 | 508.6 / 630.0 | 875.9 |
| top_stop | 1824.69 | 5.0 / 1133.6 | 887.39 | 503.6 / 635.0 | 875.9 |

All DERIVED (margins are rail end to block end; every margin is at least 5.0). Stroke the rails allow 625 (630 with the 5 overtravel); capture 500.

Clearance to the lift-stack band (992.99 to 1153.99, MEASURED): lift block bottom at capture_end 1163.99, gap 10.00 above the anchor cover (equals g_min). Stabilizer block top at top_stop 918.09 to the keep-out 992.99 = 74.9. Both clear at every pose. 

Rail holes: 20 holes at 20 + 60k from the rail's bottom, last hole 40 from the top (DERIVED); M4 drop-in T-nuts in one slot per rail, positions follow the holes.

## 3 Bracket offsets

Print limit: bracket at most 300 per axis; carriage centre 280 from its ring face if the lower bolt row and flange share the 300 (DERIVED, per Engineer 8.A).

| Carriage | Offset with ~300 brackets | Capture_end position | Result |
|---|---|---|---|
| Lift, 300 bracket | centre 280 below ring bottom: 964.39 | block 933.7 to 995.1 against motor keep-out 992.99 and anchor 1123.99 | IN BAND; s gaps: block face 232.0 to anchor s 233.0 = -1.0, to motor s 226.15 = 5.85, need 10 (MEASURED). Fails. |
| Stab, 300 bracket | centre 300 above the stabilizer ring top (stab mid + 10 + 280 = 782.39 at capture_end, 1282.39 at start) | passes through the band between capture_end and start | Fails the same s gaps. |

A carriage that moves 630 cannot pass the anchor or motor with s clear of -1.0 and 5.85. Each carriage must stay on one side of the band for the whole stroke: the lift carriage above it (offset at most 55.7, the present value) and the stabilizer carriage below it (hang at least 235.0). The two ~300 offsets cannot be made to work at R 290 and r 205. They work only if the block face gains 11.0 in s (needed 10 - (-1.0), DERIVED):
- columns at R 301 (ruling 3 changes by +11.0), or
- lift stack at r 194 (void under ruling 19).

Neither is mine to pick. The 300 offsets are not needed for stroke: stroke 625 and capture 500 already hold at 55.7 / 235.0 (`guide.stroke` 625.0, DERIVED).

## 4 Message for Quinn and options

**Message (ruling 17, one line):** Three whole 1540 columns top out at z_S 1621.05; the drill top end at park needs the tie-ring underside at 2056.45, so the columns are 435.40 mm short (top guide 323.50, lift rail 239.34); on 1540 the stack gives stroke 270.60 and capture 145.60 against 625 and 500.

Options inside rulings 1 to 19. No pick.

| Option | Number | Basement build cost |
|---|---|---|
| A. Whole extension piece spliced on each column (ruling 17 allows whole lengths) | 468: top 2089.05, margin +32.60 on the tie row; 488: 2109.05, +52.60; 644: 2265.05, +208.60; 980: 2601.05, +544.60. Jig height with the tie ring: 468 gives 2101.05. | Three whole pieces from stock plus one printed splice per column (four plates ~60.6 x 240 x 8 on the four faces from the reference bracket, 16 M8 + T-nuts per joint; ASSUMED). No cut, no weld; about 12 prints, 2 to 3 h each (ASSUMED); the splice sits in the column's bending path, one rating by arithmetic (ruling 10). Equal triples exist only at 980; 468, 468, 488 needs a 20.0 printed spacer under the two 468 columns. Stock: star members A, B, C take whole pieces too, so the stock count (468 x2, 488 x2, 644 x2, 728 x2) is shared with the star (8.6.2). |
| B. Printed riser under each column foot | 435.40 needs two stacked risers of at least 217.70 each (print limit 300) | Six printed blocks under the foot bracket in the 255.3 N m foot moment path, two printed interfaces per column. Prints only; weakest load path of the set. |
| C. Lower the drill and lift stack | Maximum 81.00 (collar at L 96 plus g_stop and margin); the tie row then still needs 354.40 more | Re-pins the poses, anchor, motor, pads and load-cell seat z; no new parts; alone it leaves the shortfall at 354.40. With A at 468: margin +113.60. |
| D. Shorter stroke, no extension | Stroke 270.60, capture 145.60 (tie row); stroke 382.50, capture 257.50 (top guide row); stroke 466.66, capture 341.66 (rail row) | No new parts; every row misses the 500 capture target. |
| E. Tie ring removed from over the drill (columns tied lower or open at the top) | Governing row becomes the top guide: 1944.55, short 323.50 | Changes Quinn's frame layout (ruling 3); drill ring OD 493.8 passes a ring opening of r 262 only with about 15 radial clearance; no cost estimate for the frame stiffness (closed, ruling 7). |

## 5 Params write-back

Held. Task B runs only if the stack fits; it does not. `params.yaml` unchanged; no build files touched.

## 6 Gameplan lines to change

1.
Old:
```
**Current step:** 8.6 (exploratory build and three reviews done 2026-12-08; next: rail and carriage layout on two uncut 1200 rails per column (ruling 4), then the review fixes and the weld/print conversion). Compacted 2026-12-08 on Quinn's authority (DECLARED).
```
New:
```
**Current step:** 8.6.1 STOPPED 2026-12-08 (research/sean/cr_scratch/step8.6.1_engineer_layout.md): three whole 1540 columns top out at z_S 1621.05 against the tie-ring underside 2056.45, 435.40 short (top guide 323.50, lift rail 239.34); stroke 270.60 and capture 145.60 on 1540. One line to Quinn (ruling 17); options A to E in section 4 of that file. No params or part edits made. Compacted 2026-12-08 on Quinn's authority (DECLARED).
```

2.
Old:
```
- Top bracket hangs the lift carriage about 300 below the drill ring; bottom bracket stands the stabilizer carriage about 300 above the stabilizer ring. Each bracket at most 300 per axis after `PRINT_PLACEMENT`. Both brackets are redesigned for the new reach (gusseted, ruling 12; Quinn: "make a stronger bracket ... use a gusset").
```
New:
```
- Top bracket hangs the lift carriage 55.7 below the ring mid-plane and the bottom bracket hangs the stabilizer carriage 235.0 below the stabilizer mid-plane (present values): a carriage that moves 630 cannot pass the anchor (s gap -1.0) or the motor (5.85) at R 290 and r 205, need 10. The ~300 offsets (ruling 5) need R 301 or r 194; held for Quinn. Brackets stay at most 300 per axis after `PRINT_PLACEMENT`, gusseted (ruling 12).
```

## 7 Flip: stabilizer bracket above the stabilizer ring (Sean, 2026-12-08)

Scripts: `_scratch/cutjig/open4/e861/flip861.py` (gaps), `step861.py` (STEP). Column c frame: s radial from the axis, t tangential (t = x at column c), z_S. Tags: MEASURED = probe; DERIVED = arithmetic; ASSUMED = working value.

### 7.1 Layout

- Bottom bracket stands on the stabilizer ring top (ring top = stabilizer bottom + 20: capture_end 502.39, start 1002.39, park/load 1127.39, top_stop 1132.39; DERIVED). Stabilizer carriage centre = ring top + d.
- Rails (inboard 60 face, slot centres 30 apart): lift rail at t = -15, stabilizer rail at t = +15 (column c frame; the load-cell seat is at t -64 to -30 on the -t side, so the stabilizer block, t -2 to +32, keeps t gap 28.0 to it; ASSUMED handedness, mirrored on a and b per Designer P-1). Both uncut 1200, z 660.39 to 1860.39 (identical placement).
- Top bracket: unchanged (offset 55.7 below the ring mid-plane, lift block above the band at every pose, gap 10.0 at capture_end).
- Bracket form (ASSUMED, detail is 8.6.2): flange plate 10 thick on the block face, vertical gusseted web, arm on the ring top. The arm must run at t >= 31.15 (anchor t 21.0 and motor t 21.15, plus 10; DERIVED), on the +t side only because the load-cell carrier fills t -62 to -21. Plate then spans t -2 to 61.1.

### 7.2 Offset window and pick

| Constraint | Result |
|---|---|
| Print: block top above ring top = d + 30.7, bracket at most 300 per axis | d <= 280 (centre 280 from the ring face; DERIVED) |
| Block above the ring with g_min 10 (block bottom 10 over ring top) | d >= 40.7 (ASSUMED) |
| End margin >= 0 on the 1200 rail, any placement | any d; the stabilizer run is 630 + 61.4 = 691.4 against 1200 |
| Same rail placement as the lift rail (z 660.39 to 1860.39, end margin 5) | 193.7 <= d <= 280 (DERIVED) |
| **Clear the lift-stack band in s and t at R 290, r 205** | **no d works** (7.3) |

**Pick: d = 200** (centre 200 above the ring top, bracket 230.7 tall, inside the 300 limit; end margin >= 11.3 on the common rail). The pick holds only with the s clearance in 7.3.

### 7.3 Why no offset clears the band at R 290

The stabilizer block (t -2 to +32) overlaps the anchor (t +/-21.0) and motor (t +/-21.15) in t, so t gives -23.0, and only s can clear. Block face s 232.0 against anchor s_max 233.0 and motor 226.15; the flange is 10 inboard of the face (s 222.0).
- s gaps at R 290: anchor and cover -11.0 (flange), motor and keep-out -4.2 (flange); the block face alone gives -1.0 and 5.85. Need 10.
- Pose z positions at d = 200 are all clear of the band (z gap below) but the carriage moves 630 and the band is 161 tall: the block is inside the band's z range (952.3 to 1194.7 for centre z, DERIVED) for ring offsets -250.1 to -7.7 between capture_end and start. Hence a z-separation cannot exist for any d from 40.7 to 280: travel range 502.39 + d to 1132.39 + d always contains 952.3 to 1194.7.
- The bracket arm on the ring top also crosses the anchor s range (174 to 233) at ring tops 992.99 to 1153.99 (start, park, load, top_stop all sit in that range). It must pass at t >= 31.15 (7.1).
- Needed: block face >= anchor s_max 233.0 + 10 + flange 10 = 253.0, a shift of +21.0 in s (DERIVED); motor needs +14.15. Either columns at R 311 (ruling 3 +21.0) or lift stack inboard by 21.0 (r 184; ruling 19 void). For the unflanged block alone, 11.0. Held for Quinn and Sean.

### 7.4 Per pose at d = 200 (stabilizer block, 61.4 long, rail z 660.39 to 1860.39)

Gaps in mm, z / s / t, to each part; s given at R 290 and (with +21.0 shift). Separation = largest of the three; a negative s with z overlap is a collision.

| Pose | Block z | Margin to rail top / bottom | Anchor + cover z gap | Motor / keep-out z gap | Carrier z gap | Seat z gap |
|---|---|---|---|---|---|---|
| load (+125) | 1327.39 | 502.3 / 636.3 | 142.7 | 184.7 / 208.7 | 149.7 | 236.7 |
| start (0) | 1202.39 | 627.3 / 511.3 | 17.7 | 59.7 / 83.7 | 24.7 | 111.7 |
| capture_end (-500) | 702.39 | 1127.3 / 11.3 | 413.9 | 306.9 / 259.9 | 360.9 | 236.9 |
| park (+125) | 1327.39 | 502.3 / 636.3 | 142.7 | 184.7 / 208.7 | 149.7 | 236.7 |
| top_stop (+130) | 1332.39 | 497.3 / 641.3 | 147.7 | 189.7 / 213.7 | 154.7 | 241.7 |

- s gaps (flange face), same at every pose: anchor -11.0 (R 290) / +10.0 (R 311), motor and keep-out -4.2 / +16.8, carrier -11.0 / +10.0, seat +8.3 / -12.7 (seat is at s >= 264, t gap 28.0 so it clears in t).
- t gaps: anchor -23.0, motor -23.1, carrier +19.0, seat +28.0.
- Every pose position clears the band in z by at least 17.7; the transit between capture_end and start does not (7.3).
- Block-to-lift-block gap: lift bottom - stabilizer top = 630.9 - d = 430.9 at every pose (different rails).
- Stroke 625 and capture 500 unchanged (`guide.stroke` 625.0: lift block at capture_end 10.0 above the anchor cover; the stabilizer carriage does not limit).

### 7.5 Column height need (flip)

The flip moves only the stabilizer carriage; the drill poses are unchanged. Stabilizer rail top, d = 200: 1132.39 + 200 + 30.7 + 5 = 1368.09 (DERIVED), below every other row.

| Governing row | Top z_S needed | Short against 1621.05 |
|---|---|---|
| Lift rail top (lift block at top_stop plus 5) | 1860.39 | 239.34 |
| Top guide top | 1944.55 | 323.50 |
| Tie-ring underside | 2056.45 | 435.40 |
| Stabilizer rail top (new, d = 200) | 1368.09 | fits, margin 252.96 |

Shortfall unchanged: 435.40 against the tie ring, 323.50 without it. Section 4 options A to E stand.

### 7.6 3D files (z_S world placement, columns at R 290, a 150, b 30, c 270 deg; R 290 geometry of record, so the stabilizer flange sits in the anchor's s range)

- D:/Unleashed Robotics/_scratch/cutjig/view3d/layout861_flip.step (start pose)
- D:/Unleashed Robotics/_scratch/cutjig/view3d/layout861_flip_capture_end.step
- 47 solids each: 3 columns (1540), 6 rails (1200, z 660.39 to 1860.39), 6 blocks with flanges, 3 lift brackets, 3 stabilizer brackets (arm, web, flange plate), drill ring (r 230 envelope), stabilizer ring (r 165), screw, anchor + cover, motor, keep-out slab, load-cell carrier envelopes. Drill, tie ring and load-cell seat not drawn.

### 7.7 Gameplan lines to change (flip)

1.
Old:
```
- Top bracket hangs the lift carriage 55.7 below the ring mid-plane and the bottom bracket hangs the stabilizer carriage 235.0 below the stabilizer mid-plane (present values): a carriage that moves 630 cannot pass the anchor (s gap -1.0) or the motor (5.85) at R 290 and r 205, need 10. The ~300 offsets (ruling 5) need R 301 or r 194; held for Quinn. Brackets stay at most 300 per axis after `PRINT_PLACEMENT`, gusseted (ruling 12).
```
New:
```
- Top bracket stays 55.7 below the ring mid-plane. Bottom bracket flipped (Sean 2026-12-08): stands on the stabilizer ring top, carriage 200 above it (window 40.7 to 280, pick 200), arm at t >= 31.15 on the +t side; lift rail t -15, stabilizer rail t +15. At R 290 and r 205 the stabilizer block (with its 10 flange) cannot pass the anchor (s gap -11.0) or motor (-4.2), need 10: needs a +21.0 s shift (R 311 or lift stack at r 184); held for Quinn and Sean. Stroke 625, capture 500 hold. Column need unchanged (tie underside 2056.45, 435.40 short on 1540). Brackets at most 300 per axis, gusseted.
```

## 8 Round 3 (Sean, 2026-12-08): columns at R 311 (Sean's pick pending Quinn; changes ruling 3), tie ring moved to the column tops

Scripts: `_scratch/cutjig/open4/e861/step861_r3.py`. All z_S. q = optional drop of the whole drill and lift stack (0 to 81.00, section 1.3).

### 8.1 Tie ring

- Z: 1609.05 to 1621.05 (12 thick, top flush with the 1540 column top 1621.05; DERIVED). It no longer sits over the drill, so the 2056.45 row is void.
- Form: three bay arcs between columns, bolted to the column side faces with printed brackets; each bay arc about 590 long, so 3 printed segments per bay, 9 in all, each at most 300 (Design Note 62 (b); ASSUMED count).
- Opening r_in 290.0, r_out 347.0 (DECLARED pick; was r_out 326, +21 with R). Clearances at top_stop (DERIVED/MEASURED):
  - drill ring OD 493.8 (r 246.9; ring lobe to r 262, MEASURED): 28.0 inside the opening.
  - lift block and flange, t 32 at s 276.7: arc inner edge at t 32 is s 288.2, gap 11.5 (>= 10).
  - stabilizer arm and plate (s <= 253): 37.0.
  - jack screw r 205 plus top guide s 180 to 260: inside the opening.
- Columns R 311: face s 281.0 to 341.0 (DERIVED). The stabilizer block face is 253.0, s gaps anchor 10.0, motor 16.8 (section 7).

### 8.2 Rows above the column top 1621.05

| Row | Sets it | Lowest value (q = 0 / q = 81.00) | On the column? |
|---|---|---|---|
| Drill ring bottom at top_stop | capture_end 1244.39 + 625 stroke + 5 overtravel; capture_end tip floor = collar L 96 292.89 + g_stop 25 + margin 5 | 1874.39 / 1793.39 | rises through the tie opening; not on the column |
| Drill top end at park (rod top, `drill.rod_top_above_tip` 960.41) | park = capture_end + 625; install rule DN 62 (c): core top 14.0 inside the bore at park, no height term | 1989.30 / 1908.30 | free in the opening; nothing above it |
| Stop face (nut top at top_stop, ring bottom + 23) | stroke 625 and overtravel | 1897.39 / 1816.39 | printed tower on the column cap |
| Top guide top = screw top | stop face + 47.16 guide body; screw bar 831.56 | 1944.55 / 1863.55 | printed tower, bolted (not on the tie ring: the ring is 276 below it) |
| Lift rail top | lift block top at top_stop + 5 (ring mid - 55.7 + 30.7 + 5) | 1860.39 / 1779.39 | rail runs 239.34 / 158.34 above the column top on the tower's inboard face |
| Stabilizer rail top | block at top_stop with d = 200 | 1368.09 / 1287.09 | on the column |

All DERIVED. The lift rail and the stop face cannot go lower than the poses allow; the 625 stroke is tied to capture_end 1244.39 and the collar floor caps q at 81.00.

### 8.3 Result

- Printed tower per column (3): 60 x 60 section on the column top, inboard face flush with the column face carrying the rail's top 239.34 and the top guide, bridge arm to the screw (s 180 to 260). Height to the stop face 276.34 (q = 0) / 195.34 (q = 81); bbox <= 300 per axis (rule: tower <= 300, ruling 5 / Detail 8.6.1). Printed share goes up; rated once by arithmetic (ruling 10): stall-up 402.61 N at the stop acts about 76 to 100 mm from the tower centreline, a bending moment of about 31 to 40 N m at the tower base (DERIVED, ASSUMED lever).
- **Smallest column top that keeps 625 / 500 with the tower at 300: 1597.39 (q = 0), 1516.39 (q = 81.00).** 1540 column top 1621.05: **fits**, margin +23.66 (q = 0), +104.66 (q = 81). Without towers the rows still need 1860.39 / 1944.55 on the column.
- Lift-stack z shift: none needed. Optional drop up to 81.00 (collar floor) lowers anchor, motor, carrier, pads and screw by the same amount and raises the margin to 104.66.
- Stroke 625, capture 500, unchanged.
- Remaining checks owed to 8.6.2: base and star at R 311 (foot gussets s 260 to 390 become 281 to 411; member C ends at r 395), plywood sheet, drilling pattern, load-cell seat s 264 to 320 becomes 285 to 341; `install.hook_height_min` recomputed (frame top is now 1621.05 + 50 box).
- No closing options needed. If Sean wants the tower below 300 at the 23.66 margin: q = 81.00 (tower 195.34, no new parts).

### 8.4 3D files (R 311, tie ring solid, towers)

- D:/Unleashed Robotics/_scratch/cutjig/view3d/layout861_r3.step (start)
- D:/Unleashed Robotics/_scratch/cutjig/view3d/layout861_r3_capture_end.step
- D:/Unleashed Robotics/_scratch/cutjig/view3d/layout861_r3_top_stop.step
- 57 solids each: the 47 of section 7 at R 311, 3 towers, 3 top-guide bodies, 3 bridge arms (replacing the 6 not drawn), plus the tie ring cut to 3 bay arcs.

### 8.5 Gameplan lines to change (round 3)

1.
Old:
```
- Top bracket stays 55.7 below the ring mid-plane. Bottom bracket flipped (Sean 2026-12-08): stands on the stabilizer ring top, carriage 200 above it (window 40.7 to 280, pick 200), arm at t >= 31.15 on the +t side; lift rail t -15, stabilizer rail t +15. At R 290 and r 205 the stabilizer block (with its 10 flange) cannot pass the anchor (s gap -11.0) or motor (-4.2), need 10: needs a +21.0 s shift (R 311 or lift stack at r 184); held for Quinn and Sean. Stroke 625, capture 500 hold. Column need unchanged (tie underside 2056.45, 435.40 short on 1540). Brackets at most 300 per axis, gusseted.
```
New:
```
- Top bracket stays 55.7 below the ring mid-plane. Bottom bracket stands on the stabilizer ring top, carriage 200 above it (window 40.7 to 280), arm at t >= 31.15; lift rail t -15, stabilizer rail t +15. Columns at R 311 (Sean's pick, pending Quinn; changes ruling 3) give block face s 253.0 and gaps anchor 10.0, motor 16.8. Tie ring moves to the column tops (z 1609.05 to 1621.05, r 290 to 347, 9 printed arc segments); a printed tower (<= 300) on each column top carries the lift rail's top 239.34 and the top guide (stop face 1897.39). 1540 columns fit with +23.66 margin; stroke 625, capture 500. Brackets at most 300 per axis, gusseted.
```
