## Corrections to the brief

1. The brief's build-constraint line says one uncut 1200 HGR15 per column carries both carriages. The build, `guide.rail_count` 6 (DECLARED) and gameplan ruling 4 all carry two rails per column (lift rail at t -15, stabilizer rail at t +15). I reviewed what is built: six rails. The one-rail layout does fit by arithmetic: lowest stabilizer block edge at capture_end z_S 671.69 to highest lift block edge at top_stop 1860.55 is 1188.86 of the 1200 rail (DERIVED), margins 6.14 below and 5.00 above, and the two blocks never meet (gap 430.9 constant, DERIVED). But both carriages would then share one t line and both brackets change, so it is not a drop-in. The orchestrator should say which one governs; the archive item 6 ("three rails") and ruling 4 ("six rails", Q-1208) disagree and the brief quotes both.
2. "Runs 3 x 701.4 and 3 x 762.8" in the rulings line is void: `guide.rail_length_low` is VOID, all six rails are 1200 uncut (MEASURED, rail.step z_S 665.55 to 1865.55).
3. "The suite is 448 / 448 green": I did not run pytest (brief: tests on what changed only; I changed nothing). The last record I read is 439 / 9 (step8.6.4_engineer_fixes.md section 4). Everything below is MEASURED from `output/step8/*.step` through freecadcmd (scripts in `_scratch/cutjig/open4/l864/`), DERIVED by hand from `params.yaml`, or read from source.
4. Heights: params are z_A; the built model is z_S = z_A + 81.05 (DECLARED `jig.datum_a_above_floor`). Park 953 z_A is z_S 1034.05 for the drill tip.
5. The brief's "bore feed 24.84" is right; the words attached to it in params.yaml:42 are wrong (finding F6).
6. The tie-ring item says "chord <= 300 per segment". The ring is not nine equal arcs; it is three shapes (finding F7). Chord is still under 300.

Processes I started: freecadcmd runs for dump, probe and clash scripts, all exited or stopped by PID; one runaway b1 sampler (PID 13984), one stdin-blocked python (PID 16692) and one slow c3 (PID 11912) stopped by PID. No git, no edits outside this file and my scratch folder.

## Verdict

FIX. Two HIGH, three MED, nine LOW (counts in section 9). The placement chain itself is clean: every column, rail, tower, tie-ring, saddle, link and ring position agrees with params to 0.02 mm or better, and the stroke and capture reproduce exactly. The two HIGH findings are part defects, not placement errors: a hole 1.18 mm from the stabilizer ring edge, and a tie-down rod aimed at the hollow centre of the column.

## 1 Placement chain

Constants: R 311 (DECLARED), column azimuths a 150, b 30, c 270 deg (DECLARED, Quinn 12.4), D 81.05 (DECLARED). World = s (cos th, sin th) + t (-sin th, cos th).

By hand, column a (th 150: cos -0.866025, sin 0.5):

| Item | Hand value | Built (STEP) | Diff |
|---|---|---|---|
| column axis | 311 (cos 150, sin 150) = (-269.331, 155.500) DERIVED | saddle_a centre (-269.33, 155.50); crossbar y 155.5 (params base.t_crossbar) MEASURED | <= 0.01 |
| lift rail line, t -15 | s 273.5: (-236.86, 136.75) + (-15)(-0.5, -0.866) = (-229.36, 149.74) DERIVED | all 20 hole axes lie on the line: max offset 6e-11 mm MEASURED | 0.00 |
| stab rail line, t +15 | (-236.86, 136.75) + 15(-0.5, -0.866) = (-244.36, 123.76) DERIVED | same, 20 holes | 0.00 |
| rail z | z_A 584.50 + 81.05 = 665.55 to 1865.55 DERIVED | 665.55 to 1865.55 MEASURED | 0.00 |
| rail holes | 20 + 60k, k = 0..19: 685.55 to 1825.55, 20 from the bottom end, 40 from the top | same, D4.5 through, D7.5 x 5.3 counterbore from the inboard face | 0.00 |
| tower inserts | rail holes above column top 1621.05: k 16..19, z 1645.55 / 1705.55 / 1765.55 / 1825.55, both t | 8 inserts D5.6, s 281 to 293, same z, same t MEASURED | 0.00 |

Rotation check, columns b and c: the same chain with th 30 and 270 gives rail hole lines on the predicted line to 6e-11 mm (all six rails). In the column frame (rotate each part by -th) the column, both rails, tower, top bracket, anchor, jack screw and lift motor are identical across a, b, c: bbox spread 0.0000 mm (MEASURED). Top guide spread 0.02 (clip plane differs on c). Descent arm, load-cell seat, load-cell carrier and bottom bracket differ by design (side tables SIDE_ARM, SIDE_SEAT, ARM_SIDE).

Brackets and rings (column frame, z_S, start pose):

| Item | Expected | Built | Source |
|---|---|---|---|
| lift block centre z | ring mid 1750.39 - 55.7 = 1694.69 DERIVED (`guide.ring_bracket_offset`) | M4 hole pattern 1681.69 / 1707.69 at t -28 / -2 (centre -15, +-13) MEASURED | ring_brackets.py:41 reads Quinn's carriage_a bbox, not params |
| stab block centre z | ring top 1002.39 + 200 = 1202.39 DERIVED | holes 1189.39 / 1215.39 at t 2 / 28 (centre +15) MEASURED | ring_brackets.py:73 reads Quinn's stabilizer_ring bbox |
| block face s | 311 - 30 - 28 = 253 DERIVED | flange face s 253 MEASURED | ring_brackets.py:14 hand-coded 253.0 |
| top-bracket ring holes | drill ring D5.5 at s 198 / 214, t +-47.35 | bracket inserts D6.4 same s, t; max mismatch 0.01 MEASURED | |
| bottom-bracket ring holes | stab ring D5.5, s 122..152 step 10, |t| 37 / 49 on ARM_SIDE (a -, b +, c +) | bracket inserts same, max mismatch 0.01 MEASURED | |
| jack screws | r 205 at 150 / 30 / 270 (DECLARED, ruling 19) | com r 205.000, az 150.00 / 30.00 / 270.00; ring pass holes D29 r 205.000 MEASURED | |

Poses (all moving parts translate together: drill ring, stabilizer ring, brackets, links, roller carriers have `moves` true in parts_cache). Rail z_S 665.55 to 1865.55. Block half length 30.7 (`guide.carriage_length` 61.4, ASSUMED class).

| Pose | dz (DERIVED) | Tip z_A | Lift block z_S | End margin bottom / top | Stab block z_S | End margin bottom / top |
|---|---|---|---|---|---|---|
| capture_end | -500.00 | 322.84 | 1163.99 to 1225.39 | 498.44 / 640.16 | 671.69 to 733.09 | 6.14 / 1132.46 |
| start | 0 | 822.84 | 1663.99 to 1725.39 | 998.44 / 140.16 | 1171.69 to 1233.09 | 506.14 / 632.46 |
| park 953 | +130.16 | 953.00 | 1794.15 to 1855.55 | 1128.60 / 10.00 | 1301.85 to 1363.25 | 636.30 / 502.30 |
| top_stop | +135.16 | 958.00 | 1799.15 to 1860.55 | 1133.60 / 5.00 | 1306.85 to 1368.25 | 641.30 / 497.30 |

Both blocks stay on their rail at every pose (smallest margin 5.00 lift at top_stop, 6.14 stabilizer at capture_end).

Stroke and capture from built positions:
- Capture: lift block bottom at start 1663.99 less 500 = 1163.99; anchor cover top 1153.99 (MEASURED) + g 10 = 1163.99. Capture 500.00 exact. The drill ring bottom 1744.39 - 500 = 1244.39 equals the descent pad top 1244.39 (MEASURED), ring to pad distance 0.00 at capture_end (designed contact).
- Stroke: block bottom at park 1794.15 less 1163.99 = 630.16 (MEASURED chain). `guide.stroke` expression: 953 + 840.5 + 6 - 55.7 - 30.7 - 1042.94 - 30 - 10 = 630.16 (DERIVED). Match to 0.00.
- Room above park: top_stop is 5.00 higher (nut on the stop face z_S 1902.55 = ring top 1891.55 + 11). Total hard-stop to hard-stop 635.16.

True-pose clearance sweep (moving group against all fixed parts, distToShape, poses -500 / 0 / +125 / +130.16 / +135.16, pairs under 12 mm listed; c1.py):
- bottom bracket to anchor block 10.15 and to anchor cover 10.15 at top_stop (11.08 at park); bottom bracket c to descent arm c 10.40 (load and park), 10.55 (top_stop); top bracket to jack screw 10.50; top bracket to descent arm and pad 10.11 at capture_end; stabilizer ring to anchor block 12.00; drill ring to top guide 11.00 at top_stop (the 11 mm nut stand, by design); drill ring to jack screw 7.50 at every pose (the D29 pass hole, by design); ring to pads 0.00 at capture_end (the stop).
- No pair under g_min 10 except those by-design contacts. PVC links and sockets are more than 12 from every fixed part at every pose. The suite probes park and top_stop at +125 / +130, not these poses (finding F5), but the true poses are clean.

## 2 Tie ring

Parameters: r_in 290, r_out 347, 12 thick, z_S 1609.05 to 1621.05 flush with the column top (MEASURED; params 290 / 347 / 12 / 1528 + 81.05).

Hand geometry (DERIVED): mean radius r_m 318.5; lap length 30 along r_m gives lam = 30 / 2 / 318.5 = 2.698 deg half-lap, 5.397 deg overlap per joint. Joints at bay centre +-15: 75, 105, 195, 225, 315, 345 deg. Tower foot cut |t| 80: half angle asin(80 / 318.5) = 14.547 deg (16.01 at r 290, 13.33 at r 347). Wing tongue |t| 50 to 80.

Built (MEASURED, tie_segment.step):

| Segment | Role | bbox dx x dy | bbox diagonal (bound on chord) | Hole(s) az, z range |
|---|---|---|---|---|
| tie_seg_1, 3 | outer arc, bay 90 | 210.59 x 152.90 | 260.24 | tower tongue 41.81 / 138.19 z 1615.05 to 1621.05; joint 75.00 low half / 105.00 up half |
| tie_seg_4, 9 | outer arc, bay 210 / 330 | 74.61 x 233.88 | 245.49 | tower tongue 161.80 / 18.20; joint 195 / 345 |
| tie_seg_6, 7 | outer arc, bay 330 / 210 | 206.65 x 148.20 | 254.29 | tower tongue 258.19 / 281.81; joint 225 / 315 |
| tie_seg_2 | middle arc | 210.98 x 70.73 | 222.52 | joints 75 up / 105 low |
| tie_seg_5, 8 | middle arc | 143.85 x 194.86 | 242.21 | joints 195 up / 225 low (tie_seg_5); 315 up / 345 low (tie_seg_8) |

(Middle arcs 2, 5, 8 carry an upper tongue at one joint and a lower tongue at the other, exactly as designed: at 75 deg arc 1 holds the lower half (z 1609.05 to 1615.05) and arc 2 the upper half (1615.05 to 1621.05); at 105 deg arc 2 lower, arc 3 upper. Same pattern in bays 210 and 330.)

- Chord: largest bbox diagonal 260.24, so every segment prints inside 300 (DERIVED from MEASURED bbox). Segment volumes 125 987 (six outer arcs) and 113 783 mm3 (three middle arcs).
- Hole positions: joint holes at r 318.50 (design r_m), az exactly 75 / 105 / 195 / 225 / 315 / 345; tower-tongue holes at (s 311, t +-65) = r 317.72, matching the tower wing inserts (311, +-65, z 1607.05 to 1615.05) MEASURED.
- Closure at the mean radius (DERIVED): three bays of 120 - 2 x 14.547 = 90.906 deg net = 272.717; three towers of 29.094 = 87.283; total 360.000. Lap double coverage 6 x 5.397 = 32.38 deg; no volume interference: common volume of every neighbour pair is 0.000 (c2.py), laps are stacked, not overlapped.
- Sampling the ring in plan (2400 azimuths, r 292 / 318.5 / 345, low and upper half; b1.py): at r 318.5 every gap is a hole or bore (joint holes at 75 / 105 etc., 6.6 mm tower insert and T-nut holes, the column hollow). No open sector. At r 345 there is a notch of 6 mm or less between the wing outer face (s 341) and the ring rim for |t| 44 to 50 (upper) and 44 to 64 (lower), where the foot cut removes the arc but the wing stops short of r 347. Cosmetic; flagged only as F14.
- Opening: drill ring r 262 (lobe max, MEASURED bbox y +262) clears r 290 by 28.0; top bracket max r 260.0 clears by 30.0; rails at r 281.9 (t 22.5) clear by 8.1; the tie ring is not in the block path.

## 3 T frame

| Item | Expected | Built (MEASURED) |
|---|---|---|
| crossbar | whole 952, y centre 155.5 = R sin 30, z 21.05 to 81.05 | x -476 to 476, y 125.5 to 185.5, z 21.05 to 81.05 |
| stem | whole 644, from crossbar -y face y 125.5 to -518.5 | x +-30, y -518.5 to 125.5 |
| column a, b centres | x = -+311 cos 30 = -+269.331 (DERIVED) on the crossbar | saddle centres (-+269.33, 155.50) |
| column c centre | (0, -311) on the stem, 207.5 from the stem end | saddle c (0, -311.00) |
| saddle window | 60.6 square (60 + 2 x 0.3) rotated by the column azimuth: 30 deg to the bar on a and b (150 and 30 mod 90), 0 on c (270) | column to saddle distance 0.300, common volume 0.000, all three (c2.py): window is rotated onto the column faces |
| saddle bolts | 12 x D6.6 on the two T-slot lines (+-15 from the bar centre), rows |u| 95 / 115 / 135 | a, b: across-bar -+15.00 at u -+95, -+115, -+135; c: x -+15.00 at y -176 / -196 / -216 / -406 / -426 / -446 (u 95 / 115 / 135 both sides); all z 81.05 to 95.05 |
| saddle z | plate 14 on the bar top D = 81.05, socket 120 | z 81.05 to 201.05 |
| stand bolts | `base.stand_node_bolts` x -+15, y -+25, -+65 on the stem slot lines | 8 x D6.6 at those points on the receiver flange |
| joint holes | Qmod pitch 39.7: 42.6 / 82.3 / 122 from the corner, z 51.05 +- 15 | stem leg x 29.0 at y 17.5 / 57.2 / 96.9; cross leg y 126.5 at x 58.6 / 98.3 / 138; z 36.05 / 66.05 |

Fits: crossbar bolt rows end 71.7 short of the bar end at a (x -404.33 against -476); stem rows end 72.5 short of the stem end. Saddles a and b stay clear of each other (rows -134.33 and +134.33). Column foot stands on datum A with 0.3 side clearance; every saddle, joint and receiver contact has zero common volume (c2.py).

Notes: the crossbar (952) is 37.6 longer than the plywood (914.4 square): it overhangs the sheet 18.8 each end (sheet x +-457.2 from `base.plywood_centre` (0, -70), DERIVED; finding F13). The stand receiver (+-98) sits on the stem and rests on the top of both printed joint legs (z 81.05, contact only).

## 4 PVC links

| Quantity | Value |
|---|---|
| Ring spacing, drill ring underside to stabilizer ring top | 1744.39 - 1002.39 = 742.00 (MEASURED; `link.length` 742.0 DERIVED) |
| Socket | 45 tall, bore D26.97 depth 35, floor 10, pipe OD 26.67 so 0.15 per side (suite window 0.1 to 0.8 total OK) |
| Pipe cut | 742 - 2 x 45 + 2 x 35 = 722.00 DERIVED; built pipe z 1012.39 to 1734.39 = 722.00 MEASURED (all six) |
| Seating | bottom socket bore floor 1012.39, top socket bore floor 1734.39: the pipe seats on both floors with 0.00 slack, 35.0 inside each socket |
| Pipe pitch | two per position, t +-20 (40 apart), r 150, 13.33 between pipes; azimuth 90 / 210 / 330 checked in the link frame, pipe centres exactly s 150, t -20 / +20 |
| Poses | drill ring, stabilizer ring, sockets and pipes all carry `moves` true, so both ends move by the same dz at capture_end, start, load, park, top_stop; the spacing is 742.00 at every pose and the pipe length is constant. The suite arithmetic agrees with the build |
| Bolts | 4 x D6.4 inserts per socket at s 142 / 156, t +-39.5; ring clearance D5.8 at the same points (hole centres matched to 0.01) |

Pipe versus socket distance 0.0 (end faces on the floors); radial gap 0.15. No part of the link is within 12 mm of any fixed part at any pose.

Defect: the bolt rows at s 142 / 156 put the outer holes at r 160.92 in the stabilizer ring whose OD is r 165.0; the hole edge is 1.18 mm from the rim (F1). The socket body (s 125 to 175, |t| 45) also overhangs the ring by 10 at the centre and 15.8 at the corners; the PVC itself stays inside the ring (outer pipe edge r 164.6 against 165.0).

## 5 Collet stack at L 112 (z_S)

| Item | Hand value | Built |
|---|---|---|
| stem top = datum A | 81.05 | t_stem zmax 81.05 |
| receiver floor top | 81.05 + flange 14 + cavity 8 + slab 6 = 109.05 DERIVED | collet bottom 109.05 |
| collet top | 109.05 + 112 = 221.05 DERIVED | 221.05 (all seven sizes z 109.05 to 221.05) |
| holder bottom | 109.05 + z_hold 9.089 = 118.139 DERIVED (step8lib.derived) | 118.139 |
| collar top | `stop.collar_top_z` 227.84 + 81.05 = 308.89 DERIVED | holder top 308.889 (diff 0.001) |
| wing nut / washer | nut base 246.139 expected from derived() | wing nut z 241.95 to 302.139; washer 294.139 to 295.439 (the nut bbox starts 4.19 below nut_z0, thread ridge; not examined further) |
| park tip | 953.00 + 81.05 = 1034.05 DERIVED | ring and tip chain consistent (start tip 903.89 + 130.16) |
| core top at install | 308.89 + 750 = 1058.89 DERIVED | n/a |
| bore feed | 1058.89 - 1034.05 = 24.84 DERIVED | `upper.bore_feed` 24.84, equal |

The stack stands on the stem: receiver flange z 81.05 on stem top z 81.05, bolted with 8 M6 on the stem slot lines. Park rule `upper.park_z` = collar top 227.84 + 750 - 24.84 = 953.00 holds exactly. Core top is 24.84 above the cutter tip at park (inside the bore), so the margin to the 800 `drill.bore_ceiling_above_tip` (ASSUMED) is 775.16, not 74.84 (F6).

## 6 Findings

Severity: HIGH = part cannot be made or cannot work as drawn; MED = breaks a stated rule or hides a defect; LOW = text, test or tidiness.

F1 HIGH. Part: stabilizer_ring (and the shared LINK_BOLT_ST).
Value: link-socket bolt holes D5.8 at link-frame (156, +-39.5): hole centre r 160.92, rim 165.0, edge wall 1.18 mm (MEASURED).
Expected: wall at least 1.5 x D = 8.7 (ASSUMED rule); other ring holes on that ring have 4.0 to 12.
File: build_parts/step8col.py:102 (LINK_BOLT_ST), used by stabilizer.py:39, ring.py:52, link.py:16, step8_heads.py:102.
Fix: LINK_BOLT_ST = [(134, +-39.5), (144, +-39.5)]. Resulting walls (DERIVED): stabilizer rim 12.78; drill ring bore (r 130) 6.80; socket insert to PVC bore 8.50 and 3.72; insert to socket end 5.8. Insert-to-socket-side wall stays 2.3 at t 39.5 (also thin, unchanged). Link rows then match socket pitch 10.

F2 HIGH. Part: tower, M8 tie-down rod.
Value: rod axis (s 311, t 0) runs down into the column; the 30-6060 section has no material there: slice of column_c at z 1500: material fraction 0.000 within r 3.4 of the axis, hollow centre about 21 x 19 mm (section area 915.9 mm2 matches the STEP 916.56). `profile.centre_bore` 7.06 is the diameter of the four cell bores at (+-15, +-15), not a centre bore.
Expected: M8 tapped 20 deep (tower.rod, params.yaml:929) into material.
File: build_parts/tower.py:59 (`sm` is the tower centre), tower.py:60 (nut pocket); params.yaml tower.rod source text.
Fix: move the tie-down to the outboard cell bores (s 326, t +-15; MEASURED bore centres s 296 / 326, t +-15, D7.06) as two M8 rods, nut pockets at the same points; (326, +-15) clears the rail inserts (s 281 to 293), cap inserts (s 255 / 276) and the skirt bolts (s 341 to 355). Re-read `tower_stall_up` (SF 5.46 was one rod). Without this the stall-up 402.61 N has no vertical tie into the column.

F3 MED. Part: stabilizer_ring bracket holes.
Value: holes D5.5 at (152, |t| 49): r 159.70 + 2.75 = 162.45 against rim 165.0, wall 2.55 mm (MEASURED); the (152, 37) holes 5.8.
Expected: 1.5 x D = 8.25.
File: build_parts/step8col.py:94 (BOT_FOOT_ST), ring_brackets.py:86, stabilizer.py:35.
Fix with F4: rows s 126 / 136 / 146 (3 x 2 = 6 inserts), arm start 119 (was 115): worst wall (146, 49) 8.24 (DERIVED). Insert pull-out margin scales 6/8: SF 5.13 to about 3.85 (ASSUMED proportional). Suite W4 zone (s 120 to 152) and the 8-hole count in the bottom_bracket row (test_step8_parts.py:296) change with it.

F4 MED. Part: bottom_bracket arm against roller_carrier (both on the stabilizer ring top, same z band).
Value: 8.319 mm (MEASURED distToShape, all three columns); corner arithmetic: arm corner (115, 31.15) to carrier corner (107.3, 28) = sqrt(7.7^2 + 3.15^2) = 8.32.
Expected: `layout.g_min` 10.
File: ring_brackets.py:86 (arm start `122 - 7`). The suite does not look: the bottom_bracket row clear list (test_step8_parts.py:291) has no roller_carrier, and the roller_carrier row has `clear=[[], [], []]` (:308). c1.py compared only moving against fixed parts; c4.py compared moving against moving.
Fix: arm start 119 as in F3 gives 12.12 (DERIVED); add `roller_carrier_{x}` to the bottom_bracket clear list.

F5 MED. Suite blind spot: pose offsets for park and top_stop are the pre-ruling Quinn values.
Value: `POSE_DZ` park 125, top_stop 130 (step8col.py:15, tests/test_step8_parts.py:107, probe asserts them against Quinn's ring, probe_step8_parts.py:187-189); the build rides park at +130.16 and top_stop at +135.16 (DERIVED from upper.park_z 953 and the 5.16 raise). The probe translates moving parts by 125 / 130 while the top guide, tower and rails are built at the raised z, so every park and top_stop gap is off by 5.16 (ring to top guide reads 16.16 not 11.00; R2 reads lift margin 10.16 not 5.00 at top_stop, tests:1469).
Expected: poses = Quinn offset + `step8lib.park_dz(p)` for park and top_stop.
Consequence: no clash today (section 1, true-pose sweep, minimum 10.11), but the suite cannot see a regression in that band.
Fix: build the pose table from params: park = 125 + park_dz, top_stop = 130 + park_dz; keep the Quinn-ring assertion against the unshifted 125 / 130. Load stays 125 unless Sean rules the load pose rises with the park (DN 63 (h) names park only).

F6 LOW. Text: params.yaml:42 `upper.bore_feed` source (and DN 63 (h)): "core top 725.16 above the tip, 74.84 under the ceiling". Measured chain: core top is 24.84 above the tip; 725.16 is the core length below the tip; margin to the 800 ceiling is 775.16 (DERIVED). Number 24.84 is correct. Fix the sentence.

F7 LOW. Test and text: `tie_chord_errors` (tests:1406) and the T2 test (:1516) assume nine equal 40 deg arcs (chord 237.4); params.yaml:688 says "arc about 34 deg, outer chord about 205". Built: three shapes (outer arcs include the wing tongue: bbox diagonal up to 260.24; middle arcs 222.5 to 242.2). Still under 300. Fix: have the test read the built bbox diagonal, and correct the text.

F8 LOW. Parts that are not identical copies: bottom_bracket_a 139 265 mm3 against b, c 122 255 (flange is 90 wide on a, 60 on b and c because the arm side flips against a fixed rail side); foot_saddle_c 772 108 against a and b 780 930, with a and b mirror images of each other (30 deg versus -30 deg socket); top_guide_c 206 282 against a, b 201 845 (clip plane). The meta text of foot_saddle says "one identical part x3" (frame_t.py:~150). Print list and BOM must show 2 + 1 (mirror a/b) and 2 + 1; print time impact small.

F9 LOW. Saddle bar ribs touch the washers: bolt rows at |t| 15 with an 18 OD M6 fender washer reach t 6.00; the bar ribs are 12 thick (t +-6.00), gap 0.00 at rows 95 and 115 (rib height 26.7 and 13.3 there) (DERIVED from params). frame_t.py `brt` from `base.t_foot_saddle[7]`. Fix: bar rib 10 thick (re-rate the saddle, SF 2.14 on skin arithmetic) or washers 16 OD.

F10 LOW. Hand-coded numbers that should read params (file:line):
- ring_brackets.py:19 `T_TOP, T_BOT = -15, 15` should read `guide.lift_rail_t` and `guide.stab_rail_t` (both exist).
- ring_brackets.py:15 `HW = 59.698...` should read `top_bracket.foot_t[1]` (the key exists; `top_bracket.half_width` is VOID).
- ring_brackets.py:14 `FACE_S = 253.0` = R - profile.width / 2 - 28 (needs a new key `guide.block_height` 28 DECLARED HGH15CA H).
- ring_brackets.py:41, 73 take block z and ring z from Quinn's solids, not from params (values equal today; a change to `guide.ring_bracket_offset` or `guide.stab_stand_offset` would not move the part, only test R4 would fire).
- Column azimuths 150 / 30 / 270 hand-coded four times: step8col.py:9 `COL`, frame_t.py:15 `COL_DEG`, tie_ring.py:14-15 `BAY_C`, `TOWER_AZ`. No params key; add `frame_upper.azimuth` DECLARED.
- tie_ring.py:52-53 half-bay 15 and 61.0; link.py:14-15 socket `SOCK_S`, `SOCK_HW` (90 x 50 only in the key text); frame_upper.py:15-16 `HALF` 30 (profile.width / 2) and `RAIL_W` 15; frame_upper.py:52-54 counterbore D7.5 x 5.3; lift_stack.py:131 `frame_upper.radius - 290.0` and :17 `ARM_END = 19` (valid only at R 311); tower.py:60 nut pocket D16, :72 insert D6.4; tower_cfg.py `CAP_S`, `CAP_T`.
- ring_brackets.py:56 `sb = 206.0`, :50 `pad_h = 8`, :81 `pad = 10`, :85 leg 40 to 50, :87 gusset 100 are working values with no key.
No built placement differs from params by more than 0.05 mm (largest: 0.02 top guide c, 0.01 hole mates).

F11 LOW. Stale text: ring_brackets.py:112 says top-bracket flange "s 222 to 232" (built 243 to 253); frame_t.py feature text "face ribs 8 thick", "bar ribs 10 thick, 30 high" (params 12 thick, 50 high); params.yaml:682 `tie_ring_thickness` source "S355 laser cut ... z_S 2056.45" (void); params `top_guide.column_bolts` and `spacer_sleeve` describe the tube era; `ring.nut_housing_height` 30 still feeds `guide.ring_bracket_offset` 55.7 though the housings are void (value unchanged, 55.7 is Quinn's).

F12 LOW. PVC pipe has zero slack both ends (722.00 pipe against 722.00 floor to floor). A hacksaw cut 1 mm long cannot seat; 1 mm short is fine only if the cross pin takes it. Fix: cut 721.0 +0 / -1 (0.5 nominal gap) or state the tolerance in the 8.7 cut list.

F13 LOW. Crossbar 952 overhangs the 914.4 plywood by 18.8 mm at each end (DERIVED, plywood x +-457.2). The bolt rows end at x +-419.33, so nothing is lost; the tipping footprint uses the sheet, so stays conservative. State it in the base notes.

F14 LOW. Tie ring rim notch at each tower, 6 mm or less (section 2).

## 7 Items checked and clean

- Rails 6 x 1200 uncut, 20 holes each, ends 20 / 40, on the slot lines, all columns.
- Tower inserts at the rail holes above the column top, both rails.
- Column-frame identity across a, b, c for column, rails, tower, top bracket, anchor, screw, motor.
- Lift and stabilizer blocks on their rails at five poses; stroke 630.16 and capture 500 reproduce from the solids.
- T frame lengths, saddle centres, window clearance 0.3, bolt lines on slot centres, 30 deg rotation.
- Tie ring closure 360.000, lap positions, hole alignment to the tower inserts, zero interference between arcs.
- PVC spacing constant at 742.00, pipe 722.00, socket depth 35, bores and pipes concentric.
- Collet stack from the stem to collar top 308.89, bore feed 24.84.

## 8 Notes for the cross-review partner

- The top-bracket and bottom-bracket print placement (Rz -az, Ry +90) puts the flange face on the bed; bottom bracket bbox after placement 230.7 x 138 x about 90 (DERIVED), inside 300.
- The tower prints at exactly 300.0 (envelope_max 300): no margin for brim or first-layer compensation.

## 9 Counts

HIGH 2 (F1, F2). MED 3 (F3, F4, F5). LOW 9 (F6 to F14).

## Gameplan lines to change

none
