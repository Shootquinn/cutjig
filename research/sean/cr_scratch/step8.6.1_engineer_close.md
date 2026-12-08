## 1 Corrections to the brief

1. Foot moment at R 311 is 285.7 N m (DERIVED: 230.7 radial + 168.5 tangential, F 1852.9 N), not 255.3. Cleat moment at R 311 is 266.7 N m (was 233.9). Both written to params.
2. The round-1 report has no link load cases. Defined here in section 2 (MEASURED absence; DECLARED cases).
3. A 1200 rail has its last hole 40 from the far end (20 + 19 x 60 = 1160). Rail bolting follows the factory holes.
4. Tie ring: 6 printed arcs (arc 303, chord 291.7, 2 per bay), not 9. 3 mid-bay splices.
5. Crossbar is the single 952 on hand, not 728. A 728 is too short for the foot saddle (half-length 414.3 plus margin).
6. Collar top moves from z_S 228.9 to 308.89 at L 112 (+80). q_max falls 81 to 65. Margin +23.66 holds at q 0.
7. Wing arm at L 112 is 17.4 mm (was 31.5). Flag to Sean. D7 governs; the tommy bar sets the torque.
8. Plywood overhang: the crossbar (952) overhangs the 914.4 sheet by 19 mm at each end (DERIVED).
9. Link mass: PVC double links about 2.38 kg against 0.737 (ASSUMED socket and fastener masses). W +1.64 kg, N5 +16 N. `w.moving_mass` not re-rolled.
10. Link pipe cut length is 722 (sockets sit inside the 742 gap), not 812.

## 2 1 T frame

Stock (MEASURED, `stock.on_hand`): crossbar 952 x1, stem 644 x1, columns 3 x 1540. No cuts (ruling 17).
Left over: 1540 x1, 980 x4, 728 x2, 644 x1, 488 x2, 468 x2.

- Crossbar 952 along x at y +155.5 (DERIVED, R sin 30); columns a, b at x -269.33, +269.33 (538.67 apart).
- Stem 644 along y at x 0, from the crossbar -y face (y 125.5) to y -518.5. Clears the c foot plate (y -166 to -456). Rejected alternatives: 488 ends at -362.5 (short of the plate); 980 would work but wastes a long length.
- Stem to crossbar: 2 printed Qmod v2 inside-corner brackets, width trimmed 60.6 to 60.0, 6 M6 per leg. Moment 46.7 N m, 389 N per bracket, SF 15.4 (T-nut pull-out 2045 N ASSUMED, DN 61 (b)).
- Foot saddle, one identical printed part x3: plate 290 x 112 x 14, closed socket wall 14 depth 120, 4 corner ribs, socket rotated 30 deg on a and b. 12 top M6 into roll-in T-nuts at |u| 55, 95, 135 on both slot lines (outside the column footprint); 12 bottom M6 through the plywood.
- Foot rating (resultant 285.7 N m): SF 1.93 with M only, 2.40 with N5 axial credit. In the bar frame, a and b see 261.3 N m: SF 2.11 / 2.68. Column c needs about 4 bolts per line (carried by the 6-per-line pattern). Along-bar tilt T_max 227 N. Socket rim force 2597 N, tube sigma 3.16 MPa, SF_z 5.8, bearing 4.29 MPa.
  The M-only SF is below 2 on the sideways line (1.93). The N5 credit and the 6-per-line pattern carry the rule; if Sean wants M-only SF 2, add a fourth row at |u| 175 (saddle 350, above print limit 300, so not possible) so the fix is M8 T-nuts or a second bolt line. Flagged, not applied.
- Stand on the stem: pad retired; flange 6 to 14 (`stand.flange_thickness`), `base.stand_node_size[2]` 8 to 0, floor_top stays 109.05. Stand moment 97.8 N m; 8 bolts (+-15, +-25 and +-15, +-65) give 543 N per bolt, SF 3.76 (4 bolts gave 1.88).
- Plywood: rot 0, centre (0, -70), y -527.2 to 387.2. About 42 bolts. Load-cell box unchanged [130, 210, -300, -260].
- Tipping (DERIVED): mass 108.2 kg, overturn 105.9 N m (100 N at the core top 1.059 m), nearest edge 387.2, SF 3.88.
- Retires: star members, node wedges, foot gussets, stand node pad, steel foot plates, welds, `base.node_*`, `base.foot_gusset*`, `base.member_end_r`, `base.node_member_back`, `frame_upper.foot_*`, `frame_upper.weld_sequence`. 8.5 tests that judge them (not edited): `test_W1_placement_against_layout[star_member_ab, star_member_c, stand_node_pad, tie_ring]`, `test_W4_hole_callouts[stand_node_pad-0]`, the foot-gusset and node-wedge rows in the W3/W9 parametrisations, `test_W9_rating_capacity_covers_the_load[column_foot]`.

## 3 2 PVC links

Pipe 3/4 in Sch 40, ASTM D1785 (DECLARED): OD 26.67, wall 2.87, bore 20.93, A 214.6 mm2, I 15415 mm4.
PVC properties (DECLARED, ASTM D1784 cell class 12454 limits, as named in the Charlotte Pipe Sch 40 submittal): E 2482 MPa, strength 48.3 MPa; derate 0.9 at 30 C (ASSUMED) gives E_eff 2234, 43.5 MPa. A web search confirmed only the cell class; the numbers are the class limits.

Load cases (defined here, DECLARED): working = stabilizer group weight about 26 N per link; fault jam = 3 x `liftload.f_stall_up` shared by 3 links = 402.6 N per link position, axial.

| Check | Result |
|---|---|
| Tension | SF 23 |
| Euler buckling, L 742, K 1, one pipe | P_cr 617 N, SF 1.53 |
| Bending, 100 N at mid-span | sigma 16 MPa, SF 2.71 |
| M5 cross pin bearing / tear-out | 14 MPa SF 4.2 / SF 14.9 |

SF 2 fails on buckling by 23.6 % (needs 805 N, short 188 N). Simplest fix inside the rule: two pipes per link position, 40 pitch (6 pipes): SF 3.07. Rejected alternatives: rod inside the pipe, SF 2.47; K 0.7 gives SF 3.13 but cannot be proven.
Fittings: one printed double socket per position per end (6 prints, 35 pipe depth, 45 tall), M5 cross pin per pipe end, 4 x M5 with heat-set inserts to each ring face. Pipe cut length 722 (hacksaw).
VOID: `link.rod_d`, `link.ring_hole_drill`, `link.stab_hole`, `link.cut_length`.

## 4 3 brackets and machined parts

Qmod v2 measured in FreeCAD (MEASURED): 60.62 x 136.41 x 136.41, 203.06 cm3, holes D6.5 at 30 across, 39.7 along, 3 per line, 6 per leg; leg thickness about 14 (ASSUMED from hole centres).

Printed (Qmod or CF-PC):
- anchor block and cover: ledge 1.86 MPa, SF 9.9.
- top guide merged into the tower (no steel washer; stop face SF about 21).
- load-cell carrier: 12 thick gives SF 1.65 in xy; make it 16 to 20 thick.
- load-cell seat as Qmod v2, leg B 20 thick (SF 3.2; 14 thick gives 1.57).
- tie-ring brackets: 6 Qmod v2.
- tower U-socket, open on the inboard face: joint moment 62.7 N m, couple 895 N.
- coupling_sleeve deleted.

Stays machined or steel:
- roller_carrier, 12 flat bar drilled (clamp 9167 N, crush 28.7 MPa against printed 18.4: no printed boss).
- descent_pad (0.05 coplanar, 3.09 MPa).
- descent arm: steel flat 40 x 20, through-bolts and crush sleeves at R 311 (cleat moment 266.7).
- washer plates (M4 preload 3.9 kN, head bearing 174 MPa on printed).
- jack-screw ends (lathe).
- drill ring and stabilizer ring: bar-stock (DN 62 (b)); they carry the PVC socket holes.

## 5 4 collet 112

Set B (Loftsman F3, one atomic set): written values equal the Step 7 base plus the growth `derived()` added (dr 14.4588, dL 80), with `chain.H` = `collet.cone_length` = 112 and `slit_length` = 105. Verified on the written file: `derived()` returns dr 0.0, dL 0.0, r_reg 81.7488, r_maj 89.2488, holder_L 168, rim 168.5, register_depth 128 (MEASURED by run).

Keys: collet.length [112,112], cone_length 112, slit_length 105, thread.major/minor 178.4976/173.4976, receiver.register_bore_radius 81.7488, register_depth 128, rim_above_floor 168.5, holder.length 168, flange_od 172.9976, wingnut.body_od 195.1976, nut.* and washer.* set (see params), carrier.length 240, stand.envelope_r 103, stop.collar_top_z 227.84, collar_top_z_min 220.75.
Install-core rule: collar top z_S 308.89, core top 1058.89, tip at park 1028.89, so the core is 30 inside the bore (`upper.bore_feed` 30; ceiling 800 ASSUMED, passes). 500 mm core removal margin 109. Park stays 947.84 under the rewritten rule collar_top_z + install - bore_feed.
Print limits: collet OD 157.2 x 112, holder 176 tall x 173 OD, wingnut span 230 (body 195.2), stand 196.5 tall x 178 flange, washer 172.1. All at most 300. Grip pressure 0.0281 MPa; thinnest wall at top 12.85.

## 6 5 params write-back and test effects

Tag "[Step 8.6.1 close, Design Note 63]". 151 leaf edits (37 new, 50 void), plus 2 follow-ups (`link.pipe_cut_length` 722, new `link.socket_height` 45). CRLF kept. Voided keys keep their value and carry a "VOID 2026-12-08" source prefix. Backups: `_scratch/cutjig/open4/e862/params_before.yaml`.
Groups: round-3 layout (frame_upper.radius 311 pending Quinn, tie_plate_r_out 347, top_tie_z, tie_form), tower, guide (rail_length 1200, rail_length_low VOID, lift/stab rail t, stab_stand_offset 200), bottom_bracket, base T keys, frame.members/joints, icd, link PVC, collet Set B, upper.bore_feed.

Baselines: test_params_bom 6 red / 207 pass; test_step8_parts 11 red / 214 pass.
After: test_params_bom 20 red (14 new); test_step8_parts 24 red (13 new). 27 newly red, none edited.

Newly red, test_params_bom, one-line re-pin each:
- `P11_key_present[receiver.register_bore_radius, register_depth]`: pins 67.29 / 48.0 become 81.7488 / 128.0 (tests lines 525-526).
- `P12_key_present[nut.washer_pocket_od, arrow_length, tommy_bar_length]`: 143.8 / 21.86 / 122 become 172.7176 / 7.4 / 107.7512.
- `P17_key_present[stop.collar_top_z_min]`: 140.75 becomes 220.75.
- `P18_changed_value[stop.collar_top_z]`: pin becomes 227.84.
- `P18_collar_top_recomputed_from_params`: expected 119.84 becomes 199.84.
- `P18_start_z_and_park_arithmetic` and `P6d_park_clears_core_both_lengths`: park rule becomes collar_top_z + core.length_install - upper.bore_feed (947.84).
- `P7_every_assumed_or_declared_listed`, `P7_control_missing_row_fires`, `P7_control_wrong_label_fires`: add the new ASSUMED/DECLARED keys (frame.members etc.) to the bom_purchased listing.
- `P10_height_soft_recorded_reported_untested`: re-pin to `install.hook_height_min` 3154.96.
Already red before and still red: P10 frozen keys (also `icd.column_foot_moment` 255.3 becomes 285.7), P10 chain sums, P10 stroke, P22 x2 (hits on the word "crush" in params.yaml lines 659, 869, 871), P7 keys.

Newly red, test_step8_parts (re-pin to the new geometry at the 8.6 rebuild):
- `W1_placement_against_layout[collet, column, rail, stand_node_pad, stand_receiver, star_member_ab, star_member_c, tie_ring]`: collet length ge 112; column axis_r 311; rail 1200; stand datum 81.05 (pad retires); star members and tie ring r_out 347.
- `W4_hole_callouts[column-0, stand_node_pad-0, stand_receiver-0]`: column rail holes 20 per run, cleat bolts at R 311, stand 8 x M6.
- `W9_rating_capacity_covers_the_load[column_foot, descent_cleat_joint]`: loads 285.7 and 266.7; re-rate the saddle and the cleat.

## 7 6 rebuild plan

| Part | Status | Module | Make | Stock | Basement h | Suite rows |
|---|---|---|---|---|---|---|
| crossbar 952, stem 644 | new | frame module | whole, drill slots | 30-6060 | 2 | W1, W4 |
| foot saddle x3 | new | frame module | print | CF-PC | 18 | W1, W9 |
| T-joint Qmod x2 | new | frame module | print | CF-PC | 4 | W9 |
| star members, node wedges, gussets, pad | retired | - | - | - | 0 | W1, W4, W9 |
| columns x3 | changed | column | whole 1540, R 311 | 30-6060 | 3 | W1, W4 |
| tower + guide cap x3 | new | tower | print x2 | CF-PC | 24 | W1, W9 |
| tie ring arcs x6 | changed | tie_ring | print | CF-PC | 10 | W1 |
| rails x6 | changed | rail | uncut 1200 | HGR15 | 2 | W1 |
| bottom bracket x3 | changed | bottom_bracket | print | CF-PC | 12 | W1 |
| PVC links 6 pipes + 6 sockets | new | link | hacksaw, print | PVC | 6 | W1, W3 |
| collet/holder/wingnut/stand/washer | changed | step8lib | L 112 set | CF-PC | 16 | W1, W4 |
| roller_carrier, descent arm, jack screws | changed | existing | drill, lathe | steel | 8 | W3, W9 |

## 8 7 Gameplan lines to change

none

STEP: D:/Unleashed Robotics/_scratch/cutjig/view3d/layout862.step (103 solids, bbox x -476..476, y -527.2..387.2, z 0..1944.55).
