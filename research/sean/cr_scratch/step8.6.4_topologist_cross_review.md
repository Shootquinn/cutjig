## Corrections to the brief

1. Rail count. The brief's BUILD CONSTRAINT says one uncut 1200 HGR15 per column carrying both carriages. The build, params.yaml (`guide.type`, `rail_count`) and gameplan ruling 4 carry TWO rails per column (rail_lift_x at t -15, rail_stab_x at t +15, six rails). Quinn's own gameplan row (research/quinn/gameplan.md line 756, 2026-12-08) says one per column. I reviewed the build as built. Finding F5 gives the arithmetic that one rail already fits and F2 shows why it matters.
2. Park pose offset. The brief's "park (953)" is a z_A height. The moving-group offset over start is +130.16 at park and +135.16 at top_stop (Design Note 63 (h): Quinn's 125 / 130 plus 5.16), capture_end -500, load 125 (DERIVED from solids_<pose>.json plus park_dz). `step8col.POSE_DZ` and the probe still use 125 / 130 for built moving parts (F8). My sweep uses 130.16 / 135.16.
3. "Sweep the moving group by the pose offsets": the five poses are not enough. The two worst findings (F1, F2) occur between poses, at offsets -60 to -300, where no suite row looks. I swept the offsets -500 to +135.16 in 50 mm steps plus the five poses, and refined F1 at 5 mm. Method and scripts: D:/Unleashed Robotics/_scratch/cutjig/open4/t864/ (validity.py, clash_lean.py, tieq.py, detail.py, bb.py, overhang.py, mesh.py).
4. The 30-6060 column is hollow. The section of output/step8/column.step (MEASURED, slice at z 1300) is a 2.26 mm skin with a 55.6 x 55.6 void and four 7.9 mm islands; area 916 mm2 matches the vendor STEP (results/profile_fidelity.json, 0.72 percent). params.yaml `descent.cleat_bolts`, `loadcell.hole_near` and `loadcell.clamp_bolt_s` say "solid 30-6060" and "solid ribs". They are not solid (F3).
5. The HGH15CA blocks have no solid anywhere. Quinn's `carriage_x` and `stab_carriage_x` are in SUPERSEDED_Q and the build exports none. I added catalogue envelopes 34 wide (t), 28 high (s 253 to 281), 61.4 long (z), block centres at the bracket values (lift 1694.69, stabilizer 1202.39 z_S), tags ASSUMED (catalogue class). Also absent as solids: the Dold flange nut, all T-nuts, spacer sleeves, the M8 rod, bolt shanks.
6. Quinn solids excluded as superseded by built parts: SUPERSEDED_Q of the suite plus anchor, bracket_anchor, coupling, liftmotor, screw, guide, bracket_guide, stop_sleeve, loadcell_clamp / foot / seat / seat_leg, descent_arm / stop / post, park_pin, core, collet, receiver, ring and lobes. Kept: loadcell_a/b/c, home_switch_a/b/c, plywood_base, and every Quinn moving solid with no built replacement (drive motors, pinions, support boxes, nut, nut_housing, rollers, iris, drill tube, camera). 55 moving and 7 fixed Quinn solids against 239 built instances plus 6 block envelopes.
7. Tags: MEASURED = read from a FreeCAD solid or section by my scripts; DERIVED = arithmetic on measured values; DECLARED = standard or catalogue; ASSUMED = working value.

## Verdict: FIX

Findings: 3 HIGH, 7 MEDIUM, 8 LOW. The suite is right about what it tests. The HIGH items sit outside it: poses between the five, hollow-section clamping, and carriage blocks that are not modelled.

## 1 Solid validity (task 1)

242 instances in 32 STEP files (MEASURED, validity.py).

| Test | Result |
|---|---|
| single solid | 242 of 242 (collets 7, column 3, every printed part) |
| one shell, closed shell, volume > 0 | 242 of 242 |
| `isValid` | 242 of 242 true |
| faces under 0.05 mm2 | none |
| BOP `check(True)` | 224 clean; 18 report BOPAlgo_InvalidCurveOnSurface: 7 collets, column x3, loadcell_seat x3, stand_receiver, tower x3, wingnut |
| meshed (0.05 mm deflection) for the 17 part types of those and the printed set | watertight, no non-manifold edges, no self-intersection, mesh volume within 0.16 percent of B-rep (mesh.py) |

Reading: the 18 BOP flags are pcurve tolerance on the STEP round trip (max edge tolerance 6.6e-6, MEASURED), not self-intersection. A slicer sees closed meshes. Finding F16 (LOW).

Sliver edges (MEASURED, sliver.py): stand_receiver one BSpline edge 0.00125 mm at (86.75, 0, 228.8); top_guide x3 two edges 0.046 mm (the env_clip margin 0.02 at z 1902.55 and 1949.71); column and t_crossbar 0.0695 mm lines are vendor profile detail. None blocks printing or machining. F17 (LOW).

Not checked by anyone: the BOP check does not test wall thickness. Walls quoted in the reports as "1.0" (cleat holes beside the T-slot openings) are 1.0 mm of aluminium skin; see F3.

## 2 Clearance and interference, moving against fixed (task 2)

Method: every instance of the 32 STEP files plus the kept Quinn solids plus six block envelopes; moving group = every part whose record says "moves" plus Quinn moving solids. Offsets -500 to 135 in 50 mm steps plus 0, 125, 130.16, 135.16 (clash_lean.py). Column, crossbar and stem were replaced by their 60 x 60 envelopes for the sweep (distance can only be underestimated); every column pair was re-read against the true profile where it mattered. Pairs checked: 31 609; pairs under 3 mm at any offset: 185 rows; below, by design contacts are separated from findings.

### 2.1 Findings (not by design)

| # | Pair | Offset dz | Value | Tag |
|---|---|---|---|---|
| F1 | tie_seg_5 / 8 / 2 against Q:motor23_a / b / c | -216 to -151 | overlap 30 408 mm3 each at -200 | MEASURED |
| F1 | tie_seg_2 against Q:hood_23c | -221 to -146 | overlap 45 363 mm3 at -200 | MEASURED |
| F1 | tie_seg_5 / 8 / 2 against Q:motor17_a / b / c | -301 to -251 | overlap 2 994 mm3 each at -300 | MEASURED |
| F2 | bottom_bracket_a against Q:loadcell_a | -175 to -60 | overlap 1 734 mm3 at -125 (box x -238 to -228, y 88.6 to 98.8, z 1060 to 1094) | MEASURED |
| F2 | head_botbracket_a_2 / _3 against Q:loadcell_a | -100 / -150 | 0.5 mm | MEASURED |
| F2 | stab block envelope against Q:loadcell_a | -150 to -100 | 0.0 mm (t 32 against t 32) | ASSUMED block |
| F2 | stab block envelope against descent_arm_a and descent_arm_c | -100, -50 | 1.0 mm (block t 32, arm relief face t 33) | ASSUMED block |
| F2 | nut_cleat_b_0 against stab block b | -100, -50 | 0.0 mm with the s 281 envelope; 2.6 mm if the block body ends at s 276.7 (H1 4.3, catalogue) | ASSUMED block |

Bottom bracket t extent by column (MEASURED, bb.py, column frame): a -59.2 to +38.0, b and c -8.0 to +59.2. Load cell a occupies t 32 to 62 at s 190 to 320, z 1060 to 1094. The a bracket flange reaches t +38.0, so six mm of it sit inside the cell. The reason is the sign table: `ring_brackets.T_BOT = +15` for all three columns, while `SIDE_SEAT` is +1 for a and -1 for b, c. Column a is the unmirrored one. The stabilizer carriage passes z 1060 to 1094 at offsets -175 to -60, so none of the five poses sees it.

F1 mechanism: the nine tie arcs sit at r 290 to 347, z_S 1609.05 to 1621.05 (MEASURED, tie_segment.step). Quinn's drive motors ride the lift ring at r 233 to 359 (motor23_a bbox x -303 to -209, y -192 to -104, MEASURED) and are 1771.79 to 1828.99 z_S at start. In Quinn's layout the tie ring was above everything (top_tie_plate z 2056); the 8.6.1 layout moved it to the column top, which is inside the stroke. The three middle arcs of the bays at azimuth 90, 210, 330 (tie_seg_2, 5, 8) are in the way. The stack cannot descend below dz -146 (hood_23c first contact) against a 500 mm capture stroke.

### 2.2 Under 3 mm and by design or benign

| Pair | Pose | Gap | Why it is fine |
|---|---|---|---|
| descent_pad_x against drill_ring | capture_end | 0.0 | ring lands on the pad by design (DN 47 add. (d)) |
| head_pad_x_0/1 against drill_ring | capture_end | 0.5 | heads 0.5 below the contact face (O5) |
| column against foot_saddle | fixed | 0.3 | 0.3 per side window by design |
| stand_receiver against wingnut | fixed | 0.106 | thread fit; see F13 |
| holder against stand_receiver, wingnut | fixed | 0.22, 0.5 | register and thread fits |
| anchor_cover_x against jackscrew_x | fixed | 1.0 | journal clearance |
| jackscrew_x against liftmotor_x | fixed | 1.0 | shaft end gap, coupling not modelled |
| jackscrew_x against top_guide_x | fixed | 2.0 | D18 relief round the screw |
| column_x against Q:loadcell_x | fixed | 2.0 | Quinn layout |
| bars, t_joint against plywood | fixed | 2.0 | bars stand on a 2 mm strip |
| top_guide_x against Q:nut_x / nut_housing_x | top_stop | 2.0 | Quinn's nut envelope is 11.5 shorter than the Dold nut that lands on the stop; not a real gap (F10) |
| head_ringbracket_x_0 against Q:home_switch_x | top_stop | 2.47 | stale: the switch is Quinn's unraised solid; with the guide's +5.16 the gap is 7.63 (DERIVED) |
| washer against wingnut | fixed | overlap 1.33 mm3 | thread ridge intrusion into the PTFE washer; F17 |
| drill_ring against Q:nut_x / nut_housing_x | rigid | overlap 8 391 / 15 328 mm3 | Quinn's 50 x 50 x 30 nut envelope inside the plate; the real Dold nut hangs under the plate (F10) |
| roller_carrier_x and nut_rollerstud_c against Q:roller_stud_c | rigid | overlap 1 175 / 1 985 mm3 | stud envelope D19 against bore D15; see F18 |

Contacts at 0.0 mm with no volume (rails on columns and towers, brackets on rings and blocks, sockets on rings, pipes in sockets, tie arcs on towers, saddle on bars, receiver on stem) are the joints.

Other clearances measured with no finding: top_bracket to descent_arm 10.1, bottom_bracket to descent_arm 10.4, bottom_bracket to liftmotor 10.0, bottom_bracket to jackscrew 25.0, drill_ring to tower 14.9, top_bracket to jackscrew 10.5, motor keep-out solids against every moving part (clash_keep.json, 900 pairs, only each motor inside its own keep-out), lift block top at top_stop to rail top 5.0 and to the tower head chamfer (z 1866) 5.45, stabilizer block bottom at capture_end to rail bottom 6.14 (all DERIVED from the built bracket centres).

Quinn moving against Quinn fixed (the kept set) at dz 0, 125, 130, 130.16, 135.16, -500: no pair under 3 mm (qq.py).

## 3 Fastener sense (task 3)

Column section facts used (MEASURED, slot.py): T-slot opening 8.0 wide; lip 2.26 thick (z / s 281.0 to 283.26); cavity beneath 7.4 deep, 16.5 wide; slot floor 9.7 below the face; skin 2.26; void 55.6 x 55.6; no centre web (material on the centre line only at s 281 to 283.2 and 338.8 to 341).

| Joint | Passes through | Ends in | Engagement | Verdict |
|---|---|---|---|---|
| Saddle to bar, 12 x M6 x 20 | D6.6 in 14 plate, 1.6 fender washer | PZRT roll-in T-nut, lip 2.26 | 20 - 14 - 1.6 - 2.26 = 2.14 mm (0.36 d) DERIVED | F4, FIX to M6 x 22 (4.14, as the stand bolts) |
| Stand receiver, 8 x M6 x 22 (`stand.bolt_length`) | D6.6, flange 14, washer 1.6 | T-nut | 4.14 mm, tip 2.77 above the slot floor | pass (0.69 d) |
| Rail on column, 16 x M4 x 16 | rail D4.5 / cbore D7.5 x 5.3, lip 2.26 | M4 drop-in T-nut | 16 - 9.7 - 2.26 = 4.04 mm DERIVED, tip 3.4 above the slot floor | pass, but the M4 T-nut is not on the declared list (F9) |
| Rail on tower, 4 x M4 | D4.5 | heat-set insert D5.6 x 12 deep | 6.3 mm | pass |
| Tower skirt, 2 x M6 | D6.6 in the 14 outer wall (s 341 to 355) | outboard-slot T-nut | length not stated; x 25 gives 8.7 mm, x 20 gives 3.7 | F9 |
| Top guide cap, 4 x M6 | D6.6 in 47.16 cap (coaxial with tower inserts, MEASURED) | insert D8 x 12 | length not stated; M6 x 55 gives 7.8 mm | F9 |
| Cleat, 2 x M8 10.9 at s 286.5 / 316.5, z 1125.53 | arm D9 (50 long), column skin pair | nut on the far flank | thread length depends on bolt length (not stated; x 120 leaves 1.2 past the nut) | F3 |
| Load-cell seat, 2 x M8 at s 311 | far skin D9, 55.6 void, near skin D9 | M8 tap (D6.8) in the steel leg, 20 / 21 mm | 20 mm (2.5 d) | F3 |
| Pad on arm post, 2 x M6 | D6.6, cbore D11 x 6.5 | D5.0 tap 12 deep | M6 x 16 gives 10.5; x 20 bottoms | F9 (length not stated) |
| Block, 4 x M4 DIN 7984 | washer plate 3 + flange 7 = 10 to the block face | HGH15CA M4 holes (T 6, catalogue class) | M4 x 16 gives 6.0, flush with a 6 deep tap | F9 |
| Tower rod M8 x 300 | tower bore D9 x 273.5 | "M8 tap, 20 deep in the column centre bore" | none: there is no centre bore | F6 |

T-nut sense: all slots are 8 mm 30-series. The declared nut (`tnut_type`) is PZRT roll-in spring M6, which clips in anywhere along the slot; a roll-in nut therefore fits every slot used, from the end or mid-length. M4 nuts for the rails are called "drop-in" in `rail_bolt_end` and have no declared source.

Bolt through a T-slot opening: none found. Cleat holes D9 at s 286.5 span 282 to 291 (opening 292 to 300) and at 316.5 span 312 to 321 (opening 322 to 330): 1.0 mm of skin each. Seat holes at 311 span 306.5 to 315.5 in the 300 to 322 skin. Saddle holes sit on the slot lines t 140.5 / 170.5 (bar centre 155.5 minus and plus 15, MEASURED). Tower holes at t +-15, s 348.

## 4 Printed parts (task 4)

Build volume 300 per axis. Print bounding boxes after the recorded placement (MEASURED, probe and overhang.py):

| Part | Print bbox | Margin to 300 | Layer direction against the rating |
|---|---|---|---|
| tower x3 | 142.5 x 168.6 x 300.0 | 0.0 in Z | upright; insert pull-out rated on yield_z; consistent |
| foot_saddle a, b, c | 290 x 120 x 130 / 120 x 290 x 130 | 10 | printer Z = across-bar axis; socket axis in the layer plane; matches "printed on its side" |
| tie_seg 1 to 9 | up to 211 x 153 x 12 (74.6 x 233.9) | 66 | flat, laps in plane |
| bottom_bracket | 230.7 x 97.2 x 138 | 69 | flange on the bed |
| top_bracket | 75.7 x 119.4 x 63 | 180 | flange on the bed |
| collet 7 sizes | 157.2 x 157.2 x 112 | 143 | native |
| stand_receiver | 196 x 196 x 200.1 | 100 | large end down |
| holder | 173 x 173 x 190.8 (Rx 180) | 109 | flipped |
| wingnut | 225.5 x 225.5 x 60.2 | 74 | see F11 |
| t_joint x2 | 136.4 x 136.4 x 60 | 164 | side face on the bed |
| link_socket x6 | 90 x 50 x 45 / 88.3 x 102.9 x 45 | 197 | native |

All fit. Orientation against overhang (down-facing area above the bed, normal below -45 degrees, bed contact area; overhang.py, MEASURED):

| Part | Bed contact | Flat down-facing above the bed | Steep or curved down-facing | Reading |
|---|---|---|---|---|
| foot_saddle a, b | 1 820 mm2 | 7 106 mm2 | 18 487 mm2 | the 30 degree twist of the socket on the bar makes two walls near-flat from below |
| foot_saddle c | 1 820 mm2 | 23 265 mm2 (7 985 at z 22.7 under the socket, 7 272 at z 95.3 bore roof) | 2 173 mm2 | supports under the socket and in the bore |
| t_joint | 3 623 mm2 | 7 491 mm2 at z 25 | 1 161 mm2 | gusset underside, supports |
| stand_receiver | 29 591 mm2 | 5 258 mm2 | 11 597 mm2 | thread and cavity overhangs |
| tower | 7 208 mm2 | 3 536 mm2 at z 18.5 | 4 010 mm2 | 60.6 bridge across the column pocket roof |
| wingnut | 0 mm2 | 15 722 mm2 | 14 723 mm2 | F11 |

F7 covers the saddle and the print-time cap.

## 5 Assembly order (task 5)

Checked against the tools named (hex keys, socket wrench, drill press, hand tools) and the basement.

1. Roll-in T-nuts first. Every T-nut that sits under a printed or bought part (saddle rows, receiver rows, t_joint rows, tower skirt) must be in the slot before the part covers it. The stem's end at y 125.5 is butted to the crossbar, so stem-slot nuts enter from the free end at y -518.5 only; the crossbar -y face nuts enter from the crossbar ends before the stem is set. No part closes a slot end in the stated order. The order is not written in params or ASSEMBLY.md; it belongs in the 8.7 assembly list (F15, LOW).
2. Plywood bolts (12, M6 x 25 from below, cbore D20 x 8, `base.plywood_bolt`): heads are recessed, so the sheet sits flat; they need the frame tipped or the sheet lifted, which is only possible before the columns go on. Same list entry.
3. HGH15CA blocks. The rails end at z_S 665.55 (bottom) and 1865.55 (top); the tower head (z 1872.55 to 1902.55, chamfer from 1866) is above the top end, so a block cannot be slid on from the top once the tower is on. Blocks go on from the bottom end after the rails are fixed, in the order stabilizer block first, and each has to pass the cleat zone: 1.0 mm to the arm relief at columns a and c (F2). Write this order down.
4. Cleat: nuts on the far flank at s 286.5 / 316.5, z 1125.53, with a 13 AF socket; the lift block never reaches z 1125 (lowest block bottom 1164), the stabilizer block does (F2, column b: nut 0 to 2.6 mm from the block path). Installable, but only with the blocks off.
5. Seat clamp: head on the far flank, tapped steel leg on the near flank; no spacer sleeve is drawn. If sleeves are added (F3) they cannot be placed afterwards: the void is reachable only from the column ends or through the 8 mm slot opening.
6. Top bracket M4 heads at s 240.2 to 243, z 1681.7 and 1707.7, t -28 and -2: below the 10 mm bar halves (z 1715 to 1725.4) and outside the ring r 235; reachable with a short key from the inboard side with the ring up. Pass.
7. Bottom bracket M5 heads under the stabilizer ring and link-socket heads under the ring: reachable from below. Pass.
8. Tie arcs: M5 x 20 with the nut under the lower tongue (half-lap 30), accessible from below the ring plane. Pass, subject to F1 (the middle arcs may go).
9. Tower rod, nut under the cap: see F6; the nut is trapped under a cap that is bolted on after the rod, so the rod and nut go first.

## 6 Findings

Severity: HIGH = a collision or an unsupported load path in the stated build; MEDIUM = fails a stated rule, repairs without redesign; LOW = text, margin or tolerance.

### F1 HIGH Tie arcs against the drive motors

Parts: tie_seg_2, tie_seg_5, tie_seg_8 against Q:motor23_a/b/c, Q:hood_23c, Q:motor17_a/b/c. Value: overlap 30 408 mm3 (motor23) and 45 363 mm3 (hood) at dz -200, 2 994 mm3 (motor17) at dz -300; stack stops at dz -146. Expected: no overlap over dz -500 to +135.16. Evidence: tieq.json (5 mm steps): hood_23c -221 to -146 against tie_seg_2; motor23 -216 to -151; motor17 -301 to -251; arcs at r 290 to 347, z 1609.05 to 1621.05; motor23_a spans r 233 to 359 at z 1771.79 to 1828.99. Why no test saw it: the poses are 0, 125, 130.16, 135.16, -500; at -500 the motors are at z 1272 to 1329, below the arcs. Fix (needs one line to Quinn, the tie ring is his stiffness item): (a) delete the three middle arcs and tie the towers through the wing arcs only (also saves 27.0 / 9 x 3 = 9 h of print); (b) if the ring must close, raise it above the motor tops at top_stop (z 2048 plus margin), which breaks the 300 print height of the tower; (c) shorten the capture stroke to 146, which breaks capture 500. Pick (a).

### F2 HIGH Stabilizer carriage path at t +15 in all three columns

Parts: bottom_bracket_a, stab block, Q:loadcell_a, descent_arm_a / _c, nut_cleat_b_0. Values: bracket a overlaps the load cell by 1 734 mm3 (dz -125), block touches the cell (0.0 mm), block to arm relief 1.0 mm at a and c, block to cleat nut 0 to 2.6 mm at b. Expected: at least the 3 mm of this review, and no solid overlap. Evidence: bb.py extents above; every column has a conflict because the one tangential side the stabilizer rail uses (t +15) is taken at a by the cell, at c by the arm (SIDE_ARM c = +1) and at b by the nut; flipping to t -15 puts the block on the cell at c (cell t -62 to -32, block t -32 to +2). Why unseen: no block solid exists, and the bracket overlap lies between poses. Fix: one rail per column at t 0 for both blocks (the brief's constraint): block t -17 to +17 clears the arm face (33) by 16, the cell face (32) by 15, the nut (32) by 15; bracket flanges become symmetric and the three brackets become identical in t. See F5 for the z arithmetic. If two rails stay, T_BOT needs a per-column sign and column c has no free side.

### F3 HIGH Cleat and seat bolts clamp a hollow section the ratings treat as solid

Parts: column x3, descent_arm x3, loadcell_seat x3. Value: two 2.26 mm skins across a 55.6 mm void at every through bolt (MEASURED: material on the line s 311 is t 27.8 to 30 on each side only; at s 286.5 7.3 mm each side including the 4.2 corner island, at s 316.5 7.3 mm). Expected: a rib a nut can be torqued on. The text says "no sleeve, on the solid ribs" (`descent.cleat_bolts`) and "through the solid 30-6060" (`loadcell.hole_near`); the cleat rating (SF 2.157, shear plus prying) never checks skin dimpling or pull-through; the old sleeve (`top_guide.spacer_sleeve`, D14.2 holes) was dropped at 8.6.4 with the D14.2 holes. Bearing of an M8 nut and washer on 2.26 mm of aluminium over a 55.6 void is the unrated path. The skin beside the hole is 1.0 mm. Fix: restore a spacer tube for the seat, which fits the 22 wide rib (D14.2 hole, 4.0 each side, sleeve OD 14, ID 8.4, length 55.6, turned from bar on the lathe); and move the cleat to the same rib at s 311, two bolts stacked vertically at pitch 30 (arm plate 50 tall) with the same sleeves, which also gives the joint a true lever about the tangent axis. Sleeves must be in before the tower and before any later part covers the column end (assembly note 5). Re-rate both joints on the real section.

### F4 MEDIUM Saddle bolts engage 2.14 mm

12 x M6 x 20 per saddle (36 total). Stack 14 + 1.6 + 2.26 = 17.86; tip 2.14 into the T-nut (0.36 d). Expected at least 4 mm as the stand bolts get. The saddle carries the 285.7 N m column moment through these bolts (worst bolt 767 N, T-nut pull-out only ASSUMED 2045 N). Fix: M6 x 22 (4.14 mm, tip 2.77 above the slot floor, as `stand.bolt_length`); not x 25 (bottoms 0.24).

### F5 MEDIUM Rail count against the brief; one rail fits

Build: 6 rails (two per column, same z range 665.55 to 1865.55). Brief: one rail per column. Arithmetic (DERIVED): lift block centre 1694.69 z_S at start, stabilizer block centre 1202.39, fixed offset 492.30; block travel -500 to +135.16; lift block top at top_stop 1860.55 (5.0 under the rail top), stabilizer block bottom at capture_end 671.69 (6.14 over the rail bottom). Both carriages already sit inside one 1200 rail with those margins. A single rail at t 0 removes three rails (the 2 kit rails spare) and fixes F2. Ruling needed from Quinn or Sean.

### F6 MEDIUM Tower tie-down rod ends in no thread

`tower.rod` "M8 threaded rod 300 long from the column centre bore (M8 tap, 20 deep)". The column has no centre bore (MEASURED, F3 facts: nothing on the centre line); rod end at z_S 1598.55 is in the void 22.5 below the column top. The tower is bored D9 x 273.5 for it and the rating `tower_stall_up` 2199 N "washer bearing on the pocket floor" is a path that does not close. The skirt bolts (2 x M6 into T-nuts, ASSUMED 2045 N each against 402.61 N) carry the stall-up without it. Fix: delete the rod, the bore and the nut pocket (one fewer part, one fewer print feature), or add a cross plate if a tie is wanted. Delete.

### F7 MEDIUM Printed saddle and the 300 h cap

Saddle in its stated orientation stands on 1 820 mm2 with 130 mm height and 120 mm of socket cantilevered sideways; 7 106 to 23 265 mm2 flat plus 2 173 to 18 487 mm2 steep down-facing area need supports (table 4). The 294.1 h plan (results/step8_print_time.json) has no support or brim time and a 5.9 h margin (2 percent). Three saddles are 59.1 h of it. Fix: add brim and support time to the plan before the gate; a flat 5 percent on 294 h is 14.7 h and the cap fails. Cheapest relief in the report's own order: buy the two t_joints, or print the nine arcs only after F1 (three fewer, 9 h). Keep the saddle orientation; do not change layer direction.

### F8 MEDIUM Pose offsets stale in step8col, the probe and the suite

`POSE_DZ` park 125.0 and top_stop 130.0 (step8col.py line 15, tests/test_step8_parts.py line 107, probe `bdz`) against 130.16 and 135.16 after Design Note 63 (h). The render script adds PARK_DZ; the suite patches O3 and the W3 envelope only. Moving built parts are 5.16 low against the raised top_guide, jackscrew and home switch at park and top_stop in every other row. Quinn's fixed home_switch_x is also not raised (F-LOW, 2.47 against 7.63). Fix: one table `POSE_DZ[ps] + park_dz(p)` for park and top_stop in step8col, imported by suite and probe. The 448 tests stay green by arithmetic; the margins they report at park are optimistic.

### F9 MEDIUM Fasteners with no stated length or source

Rail M4 T-nut (not in `tnut_type`, which declares PZRT M6 only), tower skirt M6, top guide cap M6, block M4, pad M6, cleat M8 and seat M8 have no length in params; engagement cannot be checked or ordered. Recommended from the stacks above: skirt M6 x 25, cap M6 x 55, block M4 x 16 (verify the HGH15CA tap depth on arrival: 6 mm is catalogue class, ASSUMED), pad M6 x 16, saddle M6 x 22 (F4), M4 rail x 16 with a declared M4 T-nut. Write them into `bom_stock_allocation.md`.

### F10 MEDIUM The Dold nut, flange and spacer sleeves are not solids

The stop set (nut top lands on z_S 1902.55) is checked against Quinn's unraised nut envelope and arithmetic, not a solid; the 15.3 cm3 overlap of the Quinn housing with the built ring plate shows the envelope is not the part that is bought. Expected: the built nut as an instance. Fix: export `ring.build_nut` (already used by the render) as a part with the three screws; same for the sleeves of F3.

### F11 MEDIUM Wingnut thread start 4.19 mm below the skirt plane

Two BSpline faces (36.8 and 10.3 mm2, z 241.95 to 247.0) project 4.19 mm under the flat skirt face at z 246.14 (MEASURED, wing.py). With the skirt on the bed as `nut.print_orientation` says, the nub is in the bed; in its native orientation the part has no flat bed face (contact 0 mm2). The S6 trim was not applied. Fix: one planar cut at the skirt plane.

### F12 LOW Quinn's roller stud envelope against the built bore

Quinn roller_stud_c D19 against the built carrier bore D15 and shoulder: overlap 1 175 mm3 (rigid pose). The suite lists it as a seat. If the envelope is the KRE32 collar, state it; otherwise the bore is under the part.

### F13 LOW Printed thread fit 0.106 mm

stand_receiver to wingnut radial clearance 0.106 (MEASURED, fixed). 0.1 to 0.2 on a printed CF-PC thread binds; typical 0.3 radial (ASSUMED). This is `fit.c_r`; Quinn's number, but the printer is Sean's.

### F14 LOW Stale feature text

parts_cache meta: loadcell_seat "leg s 264 to 288, taps at s 278" (built leg s 288 to 320, taps at 311, MEASURED); top_bracket "flange s 222 to 232" (built s 243 to 253); `top_guide.column_bolts` and `spacer_sleeve` still describe the tube-era column bolts; `loadcell.clamp_bolt_s` source says "central solid rib". Fix at the next params pass.

### F15 LOW Assembly order not written

Items 1, 2, 3 and 5 of section 5 (T-nuts first, plywood bolts before columns, blocks from the bottom end, sleeves before towers).

### F16 LOW STEP pcurve tolerance

18 instances report BOPAlgo_InvalidCurveOnSurface after the STEP round trip; meshes are watertight. No action for printing; re-run `check` after any boolean you do on a re-imported STEP.

### F17 LOW Slivers and a PTFE overlap

Edges 0.00125 mm (stand_receiver), 0.046 mm (top_guide, env_clip), washer against wingnut 1.33 mm3. None matters to the printer or the mill.

### F18 LOW Tower height 300.0

The tower prints 300.000 tall (`printed.envelope_max` 300); zero margin in Z. Fine if the machine's Z is 300 or more; reduce the head by 1 if not.

## 7 Gameplan lines to change

none
