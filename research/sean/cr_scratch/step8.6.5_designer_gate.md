## Corrections to the brief

Tags: MEASURED = read from results/probes/step8_parts.json (03:44, after the last STEP build 03:26), params.yaml, build_parts source, the PNGs; DERIVED = my arithmetic on those; ASSUMED = working value. I ran no FreeCAD, no pytest, no build. The 464 / 464 suite figure is the Software Engineer's (step8.6.5_software_engineer_suite.md, follow-up 3).

1. Rails: the brief's build constraint says one uncut rail per column carries both carriages. The build has two per column (lift rail t -15, stabilizer rail t +15, six rails, MEASURED rail_lift_x, rail_stab_x) per ruling 4 and Sean's B2 call (DN 63 (i)). I gated what is built.
2. The rulings line "runs 3 x 701.4 and 3 x 762.8" is void; all six rails are 1200 uncut (MEASURED, bbox 665.55 to 1865.55).
3. t_joint: the brief says "bought 8020-14089". params `base.t_joint` says SKU unconfirmed, catalogue not on file, ASSUMED (MEASURED, params.yaml:549). The STEP is a 57.3 x 57.3 x 57 two-plate corner bracket, 8 x D6.6, 35.5 cm3 (MEASURED).
4. Keeper: params carries "M6 x 120"; the model's tapped hole ends 108.6 below the block top (DERIVED from lift_stack.py:202-203). See FIX 3.
5. Cleat bolt length: params carries "M8 x 110"; the built stack needs 112.9 to the nut face (DERIVED). See FIX 1.
6. R2f_cleat_block_col{a,c} have no generator in the repo (grep of every .py: no "R2f"). The brief says all renders regenerated; R2f cannot be.
7. print plan: results/step8_print_time.json is stamped 01:14, before the 03:26 builds. No printed part changed after 00:56 (tie_segment.step 00:56, MEASURED file times), so 297.1 h stands.

## Verdict: FIX

9 items (FIX 1 to 9). FIX 1 and 3 change a purchase length, FIX 2 changes the nut-side hardware and the clamp rule, FIX 4 is a suite row set, FIX 5 is the render set, FIX 6 to 9 are shop-release paper and two Sean calls. The geometry is complete; no part is missing a load-path feature. The new parts carry three concrete defects (bolt length, keeper length, an obsolete stand-off tube that also loads a 2.26 mm skin).

## 1 Completeness per part (LLM-PLM 7.6)

Source: probe holes (MEASURED), PNGs, params. "Mate" = the part the feature meets.

| Part (count) | Load path / location | Fasteners and mates | Retention, nut access, print | Result |
|---|---|---|---|---|
| t_crossbar, t_stem (2) | whole 30-6060, 952 / 644 | 4 cell bores each; saddle and receiver rows ride the T-slots | none cut | pass |
| t_joint (2) bought | corner of crossbar -y face and stem side face, z 22.6 to 79.5 (1.55 under the receiver flange, MEASURED) | 8 x D6.6 into roll-in T-nuts | T-nuts in before the part covers the slot (order, section 6) | pass, SKU open (FIX 8) |
| foot_saddle (3) | socket 60.6 on the column, plate 14 on the bar | 12 x D6.6 each, M6 x 22 | printed on its side, supports 14.3 h in plan | pass; column has no retention in the socket (LOW, section 4 item 6) |
| stand_receiver, holder, wingnut, collet x7, washer | collet stack stem to collar 308.9 | 8 x D6.6 flange, holder 4 x D6.6 + 4 x D5.0, wingnut thread | R5 section reads | pass |
| column (3) | 1540 whole, z_S 81.05 to 1621.05 | 12 x D9 (4 cleat, 2 seat, both skins), 4 cell bores D7.06 | holes drilled by hand (section 8) | pass |
| rail_lift, rail_stab (6) | 1200 uncut, 20 holes D4.5 / D7.5 cbore, 60 pitch | M4 into 16 T-nuts per rail | block from the bottom end | pass |
| tower (3) | column top, 2 skirt bolts D6.6, 2 rod bores D9 with D16 pockets, 4 cap inserts D8, 8 rail inserts D5.6 | rods into the s 326 cell bores | prints 142 x 169 x 300.0 upright, zero Z margin (LOW) | pass |
| tie_seg 1 to 9 | r 290 to 347, 12 thick, laps and tower tongues | 1 x D5.5 per lap, 1 per tongue | flat | pass; bridge arcs 2, 5, 8 section 3.1 |
| top_bracket (3) | ring to lift block | 4 x D4.5 block, 4 x D6.4 ring inserts | flange on bed | pass |
| bottom_bracket (3) | ring top to stabilizer block | 4 x D4.5 block, 6 x D6.4 ring inserts, rim walls 9.1 / 12.6 on the ring (MEASURED) | flange on bed | pass |
| drill_ring, stabilizer_ring | plates 12 / 20 | link holes D5.8 (wall 9.14 to the rim, MEASURED), bracket rows, jack screw D29 x 3 | plate work (section 8) | pass |
| link_socket (6), link_pipe (6) | pipe 722.0 in two sockets, seats on the floors | 4 x D6.4 inserts per socket at t +-44 | native | pass |
| roller_carrier (3) | D15 bore, 2 x D3.3 | stabilizer ring D5.0 taps | | pass |
| anchor_block, cover, jackscrew, liftmotor | anchor z_S 1124 to 1147 | carrier wall t 21 to 33 bolts to the anchor flank (M4: D4.5 clearance, D3.3 tap, same s and z, MEASURED) | | pass |
| loadcell_seat (3) | shelf z 1040 to 1060, cell at t 88 | 2 x D6.8 M8 taps at s 311, 2 x D6.6 to the cell at s 295 / 308; carrier holes D6.6 at s 202 / 215 (beam cell, one end each) | far-flank heads at z 985 / 1045 reachable | pass |
| loadcell_carrier (3) | wall t 21 to 33 on the anchor, arm to t 88 | 4 x D4.5, 2 x D6.6 | | pass |
| descent_arm (3) | 20 plate, tongue |t| 45 to 62.5 in the block pocket | keeper D6.6, pad 2 x D5.0 (M6 x 16, 12 deep) | inserted along t after the block is on | pass, keeper length FIX 3 |
| cleat_block (3) | 110 tall, |t| 30 to 62.5, s 288 to 330, 124.3 cm3 (pocket present: 150.2 less 4 holes less pocket 14.8 less keeper, DERIVED) | 4 x D9 on s 311, keeper D6.6 / D5.0 tap 18 | S235 bar | pass |
| descent_pad (3) | 2 x D6.6 with D11 x 6.5 cbore | to the arm taps | | pass |
| fastener heads and nut stacks | head k 8 on the block face; nuts on the far flank | | no bolt, keeper or rod shank is a solid (MEASURED: no such instance) | pass; renders cannot show the shanks |
| loadcell_box (1) | on the plywood beside foot c | 4 x D4.5, D16, D20.5 | | pass |

No part fails the completeness test. Open completeness notes: bolt shanks, the keeper screw, the M8 rods and every T-nut are absent as solids, so the renders show nuts and heads with nothing between them.

## 2 The 8.6.4 cross-review findings

Loftsman (F1 to F14), Topologist (F1 to F18), against the build at 172da87.

| Finding | Status | Basis |
|---|---|---|
| L-F1 link-bolt rim wall 1.18 | CLOSED | link holes now r 144.4 / 153.0, wall 17.73 / 9.14 (MEASURED) |
| L-F2, T-F6 tower rod ends in no material | CLOSED | 2 rods into the s 326 cell bores; tower D9 + D16 pocket x2 (MEASURED) |
| L-F3, L-F4 bracket rim wall 2.55, arm to carrier 8.3 | CLOSED | rows 125/135/145, walls 9.19 / 12.6 (MEASURED); arm starts s 118 |
| L-F5, T-F8 pose table 125 / 130 | CLOSED | probe offsets 130.16 / 135.16 (MEASURED, probe notes) |
| L-F6 bore-feed text | CLOSED per 8.6.4 close | not re-read |
| L-F7 tie chord test, 9 equal arcs | CLOSED | T2 per arc (SE section 2) |
| L-F8 mirror copies listed as identical | OPEN, LOW | print plan counts 3 saddles, 3 brackets, 3 guides as one each; a/b are mirrors, c differs |
| L-F9 saddle rib touches washers | CLOSED | rib 10, M6 x 22 (8.6.4 close) |
| L-F10 hand-coded values | PART | T_TOP, T_BOT, HW read params; FACE_S 253, sb 206, ARM_W 28, leg 40 to 50 still literal (MEASURED, ring_brackets.py). LOW |
| L-F11 stale text | PART | `cleat_standoff` text is stale again (FIX 2) |
| L-F12 PVC zero slack | CLOSED | cut 721 +0 / -1 |
| L-F13, L-F14 crossbar overhang, tie rim notch | OPEN, cosmetic | notch visible in R3b at each tower |
| T-F1 tie arcs through motors and hood | CLOSED in the build; suite sees five poses only | bridge arcs hold 10.0 at dz -210 (Engineer sweep). T2c checks load / start / capture_end / park / top_stop. FIX 4 |
| T-F2 stabilizer path | CLOSED in the build; same blind spot | clearances 10.0, 10.1, 11.3 are scratch sweeps. FIX 4 |
| T-F3 hollow section clamps | PART | cleat block and ratings in; clamp load on the 2.26 mm skin not rated (FIX 2, section 3.3) |
| T-F4 saddle bolts 2.14 engagement | CLOSED | M6 x 22 |
| T-F5 one rail fits | CLOSED by Sean's B2 call | six rails as built |
| T-F7 print time without supports | CLOSED | supports and brim in the plan (foot_saddle 14.3 h, receiver 2.2, tower 1.7, wingnut 3.5) |
| T-F9 fastener lengths | PART | lengths now in params for most; the two new ones are wrong (FIX 1, 3) |
| T-F10 Dold nut not a solid | OPEN, LOW | head_nutscrew proxy only |
| T-F11 wingnut nub | CLOSED as artifact | Engineer: 0 vertices below the plane |
| T-F12 to F18 | OPEN, LOW | thread fit 0.106 (Quinn's number), stale meta text, tower height 300.0, pcurve tolerance |

## 3 New parts since the cross-review

### 3.1 Bridge arcs 2, 5, 8

Intent: three printed U arcs, outboard of the motors and hood (MEASURED: 211 x 112 x 12, bbox y 276 to 388, legs |x| 75 to 105, lap holes D5.5 at (+-82.4, 307.6), r 318.5). Joined to arcs 1 and 3 by one half-lap M5 each, same pattern as the other arcs. Assembly: bolts from above, nut under the lower tongue; nothing new in the way. Against the hollow section: not involved (the arcs sit above the column tops at z_S 1609 to 1621, bearing on the printed towers only at arcs 1, 3).
Check: tie force 288 N (rating basis) acts across a 50 to 70 mm leg, 20 N m on a 12 x 30 section (Z 1800 mm3), 11 MPa (DERIVED). Fine for CF-PC. The rating list has no row for the U corner; my arithmetic stands in for it. Clearance 10.0 at dz -210 (Engineer) is not in the suite (FIX 4). The arcs reach y 388, 41 mm past the r 347 ring: nothing hangs there at z 1.6 m.
Result: PASS.

### 3.2 The 110 tall cleat block

Intent reads: a steel block clamps both skins of the column on the s 311 line (web between the T-slot cavities, 6.5 mm of face to each slot opening, MEASURED hole span 306.5 to 315.5 against openings at 300 and 322); a pocket 20.2 x 17.5 takes the arm tongue; one vertical keeper keeps the tongue in the pocket. Bolts 1106 / 1146 / 1176 / 1196. The load path (N5 at the pad, 266.7 N m in the s-z plane) goes tongue to pocket faces to block to bolt shear and skin bearing: rated 2.286 (DERIVED).
Assembly order, checked against the model: 1) block on the column, four bolts with the heads on the block face; 2) arm slides in along t after the block, over the heads (plate underside z 1115.5; bolt 1106 head top 1112.5, 3.0 gap; bolt 1146 head bottom 1139.5, plate top 1135.5, 4.0 gap, MEASURED); 3) keeper from the top. The arm post is at s 156 to 204, 107 mm inboard of the bolt line, so the three upper heads have free air above the plate. Tool access: the three upper heads take a 6 mm key or a socket along t (socket OD 19 centred on 1146 reaches 1136.5, 0.8 over the plate: key preferred); the 1106 head is 3.0 under the plate, so a socket (radius 9.5 reaches 1115.5, zero margin) does not fit and a thin open-end 13 slid in along s from outside (s > 341, free) does.
Nuts: 4 per column on the far flank, z pitch 40 / 30 / 20. A 13 open-end head is about 22 wide: at the 20 pitch it clears the neighbouring nut by 1 mm. Marginal; with the washers D16 the gap between stacks is 4 mm (MEASURED in the Engineer's table). If the wrench on hand is wider, the 1176 / 1196 pair needs a box wrench ground thin; I rank it LOW.
Against the hollow section: bolt line between the cavity side walls (304.25, 317.75); the vertical cell bores at s 296 / 326 stay 7 mm from the D9 holes (DERIVED, 322.5 - 315.5); tower rods end at z 1598.55, far above 1106 to 1196.
Defects: FIX 1 (bolt length), FIX 2 (stand-off tubes), FIX 3 (keeper length). Edge distance: bolt centre to the slot opening 11 mm = 1.22 d; the SE test rule counts end distance in z only. Shear-out toward one opening (two planes of 6.5 mm x 2.26, 95 MPa yield shear ASSUMED) is 2.8 kN per skin, 5.6 kN for two, against the worst bolt 2.94 kN: SF 1.9 on yield (DERIVED, ASSUMED). The rating counts bearing (6712 N) and not shear-out. LOW: accept, because it is yield-basis on an ASSUMED shear value and 1.2 d meets the usual minimum; add one line to the rating.
Result: FIX.

### 3.3 Load cell, seat, carrier shift 41

Intent: cell moved outboard so the stabilizer block, bottom bracket and cleat block clear by 10 or more. Checked in the column frame (MEASURED holes): carrier wall t 21 to 33 sits on the anchor flank, same s and z as the anchor taps (181.5 / 228.5, 1129 / 1142), so the anchor did not move and the carrier grew an arm to t 88; seat M8 taps at t 40 on the column flank; seat shelf and carrier meet the beam cell at t 88 with the holes at opposite ends (s 295 / 308 and s 202 / 215), as a beam cell needs. Completeness holds on all three columns. Assembly: seat heads at z 985 / 1045 on the far flank, below every nut stack (lowest 1098). Quinn's cell box moves with it (one line to Quinn is on file, DN 63 (j)).
Open: the seat clamp is rated on bearing and tension (SF 9.437, tension 711 N, "torque limited to 10 N m"). Ten N m on M8 gives about 6.25 kN preload (T = 0.2 F d, DERIVED). A 2.26 mm skin over the 13.5 mm between cavity walls collapses near 0.5 to 1.5 kN as a clamped strip (DERIVED, yield 150 MPa and span 13.5 ASSUMED). The rating has no skin-bending element. Both the seat bolts and the cleat nut stacks load a 2.26 mm skin; the cleat text says snug only, the seat text says 10 N m. See FIX 2.
Result: PASS on form, FIX 2 on the clamp load.

### 3.4 OD 10 nut stand-off tubes

Intent (params `cleat_standoff` text): keep the nut 12 off the flank, 10 clear of the stabilizer block, tube edge 12.8 from the block end. That reason belongs to the old bolt line at s 294.5. The bolts now sit at s 311: nut stack s 303 to 319, block body ends s 276.7 (HGH15CA H 28, H1 4.3), so the s gap is 26.3 (DERIVED) at any t and any pose. The tube has no remaining job. It costs 12 tube cuts, and it carries the snug-tight clamp on a 23 mm2 annulus (OD 10, ID 8.4) pressing the 2.26 mm skin. Result: FIX 2.

### 3.5 Bought t_joints

Intent right: two 57 mm inside-corner brackets on the crossbar -y face and the stem side faces; 1.55 mm under the receiver flange (z 79.5 against 81.05). Tool access: bolts sit in roll-in T-nuts that must be in the slots first: crossbar -y face nuts enter from the crossbar ends before the stem is set; stem nuts from the free end y -518.5. Order is not written anywhere (T-F15). No rating covers the joint (the plywood bolted to both bars carries most of it, ASSUMED). SKU and hole pattern unconfirmed: if the part cannot be bought the plan is 297.1 + 17.0 = 314 h (DERIVED from the 8.6.4 figure). Result: PASS, FIX 8.

### 3.6 M6 x 120 keeper

D6.6 clear from the block top (z 1206) to the pocket, through the plate (20), D5.0 tap 18 deep ending z 1097.4, floor 1.4 over the block underside. Stack from the block top to the tap floor is 108.6 (DERIVED). An M6 x 120 bottoms 11.4 short of seating its head. M6 x 100 seats with the tip at z 1106 and 9.4 mm in the thread (1.6 d in S235): enough for a keeper that sees no axial load. FIX 3.

## 4 Margins

| Item | Value | Verdict |
|---|---|---|
| column_foot / foot_saddle 2.049 | 2.5 % over sf_min 2.0 (DERIVED); rated on printed skin 4 x 0.45, infill 0, yield 36 MPa with creep (ASSUMED) | Thin on paper, conservative on input. Accept. Do not take the saddle infill below 10 %. No cheap print-hour fix: 4 to 6 perimeters adds about 9 h and the plan has 2.9. |
| bottom bracket to carrier a, 10.0 at dz -95 | exactly g_min, mid-stroke, no hard stop | Accept. g_min is the cushion; a printed bracket 230 long warps 1 to 2 mm at most. Trim the printed flange at fit-up if a feeler shows under 8. |
| top bracket to arm, 10.1 at dz -500 | at the capture_end hard stop (ring lands on the pads) | Accept. Position is fixed by the stop. |
| rail ends, 5.0 above the lift block at top_stop, 6.14 below the stabilizer block at capture_end | stops set the block position | Accept; HGH15CA balls stay in. |
| print plan 297.1 h of 300 | 2.9 h, 1 %; model 20 cm3 per h on extruded volume (ASSUMED) with no travel or layer-time term | Too thin as a promise. Reliefs used: saddle infill 0.10, holder 0.05, link_socket 0.05. The real cushion is the collets: 64.7 h for seven sizes, 241.6 h with one (MEASURED). Print one collet size first, the rest only for cores on hand. Slice the three heavy parts (saddle, tower, collet) in the slicer before 8.7 and rescale; a software step, no hardware test. |
| edge distance, cleat bolt to slot opening 11 mm | 1.22 d | LOW, section 3.2 |
| column in saddle | no retention; stall-up is self-balancing on the column, so nothing pulls it out in use | LOW; one M6 through the socket wall into a T-nut stops it walking off while the jig is moved |
| tower 300.0 tall | zero Z margin | LOW; fine on a printer taller than 300 |

## 5 Renders for Sean's gate

All 16 PNGs read. Each states view direction and up axis in the title (MEASURED). Sean must judge: layout (R1, R2 set, R6, R6b), tie ring (R3b), arm and cleat (R2e, R2f), links (R4), collets (R5), stop (R3).

| Panel | Judge | Problem | Walkthrough needed |
|---|---|---|---|
| R1 | T frame, saddles | bars cut at z_S 60 draw as hairlines (hollow skins only), the stem and crossbar look like four lines each; the bought joints are thin L outlines | yes: re-cut at z 80 or fill the bar sections |
| R1b | saddle section | column and stem drawn as vertical and horizontal hairlines; label crosses the axis | yes |
| R2, R2b, R2c | rail, carriage, bracket | "Q carriage_a" (Quinn's superseded box, s 232 to 256) is drawn 10 mm off the rail (s 266 to 281) and overlapped by the top bracket; the built HGH15CA (s 253 to 276.7) is absent; the rail shows as broken pieces because the cut at t -15 runs along the hole axes. Misleading. | yes: draw the block envelope, drop the Quinn box, cut the rail between holes |
| R2d | bracket to ring | clean; legend lists tower_a, not in view | no |
| R2e | arm, bracket | no cleat block and no bolts: the arm tongue starts at |t| 45 and floats 15 mm off the column | yes: add cleat_block_c, heads, nut stacks (render list at step86_render.py:192) |
| R2f a, c | block, nuts, clearance | block, nut stacks, cell and carrier read well; no bolt shanks or heads, so the nuts hang in air; carrier and block overlap in projection although 60+ mm apart in s; no generator in the repo | yes; commit the script |
| R3 | stop face | tower and top_guide share one green; rail absent; Quinn carriage box floats | yes |
| R3b | tie ring | clear; bridge arcs visible at 90, 210, 330; the tower notch (F14) shows | no |
| R4 | PVC link | clear | no |
| R4b | link socket | title promises 4 x M5; the cut at z 1720 is below the insert holes, none drawn | yes: cut at z 1735 |
| R5 | collet stack | clear; dimensions absent | no |
| R6, R6b | rings | R6 holes unlabelled; R6b bracket arms a / b rotated, readable with the title | R6 yes (one callout per hole group) |

Edit set in FIX 5.

## 6 Assembly order the shop release must carry (not written anywhere today)

1. T-nuts into every slot a part will cover (saddle rows, receiver rows, joint rows, tower skirt). 2. Plywood bolts and base before columns. 3. HGH15CA blocks from the bottom rail end, stabilizer first. 4. Cleat block and bolts, nuts on the far flank, then the arm along t, then the keeper from the top. 5. Rods and nuts under the tower cap before the cap. 6. Torque rule: snug only on every bolt through the column skin.

## 7 Manufacturability

Shop list against the rule (basement, one printer, drill press and hand tools, a mill or lathe, no welding, no outside services). Counts MEASURED from the probe and print plan.

| Process | Parts | Rule check |
|---|---|---|
| Printed CF-PC, 37 instances, 297.1 h | foot_saddle 3, stand_receiver, holder, wingnut, collet 7, tower 3, tie_seg 9, top and bottom bracket 6, link_socket 6 | within 300 h only with the collet and slicer cushion (section 4) |
| Bought | rails 6, HGH15CA 6 (+2), motors, jack screw bar, PVC pipe 6 cuts, t_joint 2, fasteners | t_joint SKU open |
| Sawn and drilled | steel arm plate x3 (20 thick, stepped outline), pad x3, cleat block x3, rings x2 (12 and 20 thick plate), tube stand-offs 12 | arms and rings are the heavy hand work |
| Milled or lathed | cleat block pocket 20.2 x 17.5 x 42 (x3), seat, carrier, anchor block and cover, top_guide (one planar clip), roller_carrier, jackscrew ends | needs a mill |
| Welded | none (MEASURED, no weld key left) | meets |

Simpler another way:
1. Stand-off tubes: delete (FIX 2). 12 cuts gone.
2. Column holes: a 1.54 m profile does not stand on a drill press. Clamp the finished cleat block, and the seat leg, to the column and drill through them with a 9 mm bit (block holes D9, column holes D9). The blocks are the drill guides; no jig print needed.
3. Cleat block pocket: if the mill is a lathe-only shop, make the block as two bars (lower 110 x 42 x 19, upper 110 x 42 x 70, plate between) tied by the existing keeper; every cut is saw and drill press. Sean's call; the milled single block is stronger in the pocket faces (6350 N across 42 mm of tongue, DERIVED).
4. Rings: DN 62 (b) says bar-stock spiders or triangles, no profile-cut plate. Built: two full annular plates (OD 460 with D260 bore at 12 thick; OD 330 with D200 bore at 20 thick). A jigsaw through 20 mm 6061 and a 260 mm round bore is slow and rough. This departs from DN 62 (b); the build reports (8.6.3 table row, 8.6.4 table row) record the process as jigsaw and drill press. It needs Sean's yes or a redraw. Not a FIX of the 8.6 build; a ruling.
5. Arms: 20 plate with a stepped outline is the most work per part (1.6 kg, MEASURED mass). Acceptable.

## 8 FIX list

1. M8 cleat bolt length. Basis: head underside t 62.5 to nut outer face t -50.4 = block 32.5 + column 60 + tube 12 + washer 1.6 + nut 6.8 = 112.9 (DERIVED from step8_heads.py:53-59); M8 x 110 leaves 3.9 mm of thread past the washer, 3 threads in a 6.8 nut. Edit: if the tubes stay, M8 x 120; if FIX 2 lands with a 3 mm strip, 32.5 + 60 + 3 + 1.6 + 6.8 = 103.9 and M8 x 110 stands (6.1 past the nut). Change `descent.cleat_bolts` text and the BOM line.
2. Replace the 12 stand-off tubes with three spreader strips (one per column, S235 flat 25 x 3 x 110, 4 x D9, saw and drill press) or with plain washer and nut on the flank. Basis: s gap nut stack to block 26.3 (DERIVED); tube load on the skin; stale text. Edit: `descent.cleat_standoff` to [3, 0] (strip) or [0, 0]; rebuild nut stacks; re-run the clearance sweep nut stack to every block and bracket (expect at least 26); add an element "skin bending under bolt tension" to the cleat and seat ratings (collapse estimate 0.5 to 1.5 kN against 6.25 kN at 10 N m); set the seat clamp rule to snug, 2 N m (about 1.2 kN), with a D24 fender washer under the head, or a strip as for the cleat.
3. Keeper M6 x 100. Basis: tap floor 108.6 below the block top, M6 x 120 cannot seat (DERIVED). Edit: lift_stack.py lines 295, 303 strings, `descent.cleat_block` source text, BOM, and the "M6 keeper lengthened to M6 x 120" sentence in step8.6.5_engineer_build.md (tall cleat block section).
4. Guard the margins that sit outside the suite. Basis: T2c checks five poses; the bridge-arc 10.0 (dz -210), bottom bracket to carrier 10.0 (dz -95), top bracket to arm 10.1 are scratch sweeps; SE open item 1 still open. Edit (Software Engineer): a swept row, 5 mm steps over dz -500 to +135, for bridge arcs to hood and motors, bottom bracket to carrier, top bracket to arm and pad, stab block to cleat block.
5. Renders. Edit step86_render.py: R2 / R2b / R2c draw the 34 x 28 x 61.4 block envelope at s 253 to 276.7 and drop the Quinn carriage; cut the rails between holes; R2e add cleat_block_c, heads and nuts; R1 and R1b cut or fill the hollow sections so bars read as bars; R4b cut at z 1735 to show the inserts; R3 give top_guide its own colour; commit the R2f generator; draw bolt shanks in R2f as cylinders on the bolt axes (render only).
6. Print cushion. Edit the shop release (8.7): collets printed on demand, one size first; slicer pass on saddle, tower and collet before the first print; record the real hours against 297.1.
7. Assembly order. Edit ASSEMBLY.md and the 8.7 list with section 6.
8. t_joint SKU. Sean confirms the 57 mm inside-corner bracket, hole pattern and source before the order list; fallback is the printed Qmod joint (plan 314 h) or two bought 30-series corner brackets.
9. Ruling on the rings (section 7 item 4): Sean accepts annular plates cut with a jigsaw, or the rings are redrawn as saw-cut bar.

## Gameplan lines to change

none
