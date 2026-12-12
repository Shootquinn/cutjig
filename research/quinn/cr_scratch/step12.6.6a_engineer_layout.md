# 12.6.6a order item 2: Engineer layout (B1, B2, B3 + C2, C0, C1, D)

Concept solids, FreeCAD Part kernel, frame z_F. Script `research/quinn/cr_scratch/step12.6.6a_layout/layout.py` (freecadcmd, stage sentinels `L6A_STAGE`, final `L6A_LAYOUT_OK`). Document `layout_stack.FCStd` (groups stack, section, detail_c2, detail_c1, exploded); STEP of the stack group `layout_stack.step`; numbers `layout_results.json`; renders `renders/` from the FreeCAD GUI (`render_layout.py`). Nothing under parts_cache, build_parts, params.yaml or research/sean/ was touched.

## Results

| Item | Result |
|---|---|
| B2 | Recommend the candidate (aft wall into the drill flange) with one change: the flange-to-cup joint goes radial (12 x M6, C0) through a flange skirt. The 12 axial M6 at PCD 221 cannot stay (see B2). |
| C2 head clearance | 7.05 mm MEASURED (head envelope to the cup tube-end lip); ≥ te_join.min_gap_moving 7.0 DECLARED |
| C1 skirt depth | 79.0 mm over the tube, tube end z_F -138.0 to skirt foot -217.0 DERIVED; 85.0 below the floor underside DERIVED |
| B3 | Does not merge. Spiders turn at different speeds (B3 section). C2 folds into te_spider_out only. |

## C0 thread form (Quinn's reference)

`CD Bearing Outer Race.step` MEASURED: one solid, bore r 68.33, OD r 77.04. 12 radial holes at 30 deg (the file has 12, the gameplan text says 6), axis z 918.57 (the same z as the DRILL GUIDE hole row). Each hole runs the full wall. Per hole: 10 crest cylinder strips at r 3.05968, 10 root strips at r 2.46662, two helical B-spline flank faces; strip pitch 1.0. The thread is a modelled ISO M6 x 1 internal: major D6.119, minor D4.933 MEASURED.

Layout tool (DECLARED): a core cylinder at the minor radius plus a helical groove (pitch 1.0, 60 deg flanks, crest flat 0.125) swept out to the major radius. Both are cut in one boolean. Cutting them one after the other drops the groove (test: block volume 11453.9 sequential vs 11390.6 single cut, MEASURED). Threads are modelled on all 36 printed holes: housing 6, cup C1 12, cup flange joint 12, spider C2 6.

## B1 PSRU housing (CF-PC, one print)

te_ring_spacer_lower + te_ring_out + te_ring_spacer_mid + te_ring_in fused. The rings come from the `teeth` features of their FCStds, before the ring-pin holes. z_F -116.5 to -40.2, OD 220, one valid solid, volume 467 839 mm3 MEASURED (0.56 kg at 1.2 g/cm3 DERIVED). Fits the XL.

- Ring-pin dowels: deleted. The rings are co-registered in one print. Anti-rotation to the cup is 6 radial ISO 7380 M6 x 16 at z_F -64.9, theta 0 + 60n DECLARED. Each screw passes a D6.6 clearance hole in the cup wall, with its head in a D11.5 counterbore (bearing r 114.2, head top r 117.5, inside the cup OD r 118). It threads into the housing from r 110 to its tip at r 98.2 (11.8 engagement DERIVED). The threads sit in an inner thickening of the mid band, r 97 to 103, z_F -71.6 to -58.2 DECLARED.
- Install path, output stage, from the open bottom end: the output carrier sub-assembly (te_spider_out with spigot, pins, te_planet_out, te_carrier_out_top, M5 screws, te_sun_shaft lowered through the carrier ring bore, tie screw) sits on the floor PTFE. The housing goes down over it. The lower band (r 103) clears the planet reach r 101.16 (60 + 41.16 DERIVED) by 1.84 DERIVED. The thickening r 97 clears the carrier ring r 92 by 5.0 DERIVED. ring_out screws onto the helical output planets.
- Install path, input stage, from the open top end: te_spider_in with its 5 pins, te_planet_in and retainers goes down. The planets (reach r 101.35 MEASURED) screw into ring_in and the input sun. The retainers (r 91 DERIVED) pass the ring tips r 97.5 DECLARED. The input planet teeth stop at z_F -56.2, 2.0 above the thickening top -58.2 DERIVED.
- Cup bore r 110, housing OD r 110: line to line, as the old rings were in the D220 bore (te_psru.ring_od DECLARED).

## B2 one-piece back cap (PLA) and loading opening

A top opening means the housing (OD 220) has to pass down the cup, so the cup bore becomes D220 full height. The wall left is r 110 to 118, 8.0 mm DERIVED. The flange's 12 axial M6 at PCD 221 have D6.6 holes spanning r 107.2 to 113.8 DERIVED, which break the bore. There is no room for the M6 nut pockets either (10.4 across flats). The candidate holds once the flange-to-cup joint turns radial.

Candidate as laid out (DECLARED numbers):
- Cup + floor + skirt are one PLA print, z_F 0 to -217.0. Wall r 110 to 118. Floor z_F -132.0 to -116.5, bore r 81. The old socket, plate, nut pockets, barrel dowels and ring-pin holes are deleted.
- Drill flange (CF-PC) carries the aft wall as a lid plug, r 10.25 to 109.0, z_F -12.0 to 0. The aft PTFE washer stays at z_F -14.2 to -12.2, now under the plug. The flange pilot skirt extends from z -4 to z_F -24.0, r 118 to 126.5, with an r 5 sketch fillet into the flange underside.
- Flange joint: 12 ISO 7380 M6 x 16 radial at z_F -14.0, theta 15 + 30n. Each passes a D6.6 hole in the flange skirt (head on a D11.5 spot face at r 125.5, head top r 128.8) and threads into printed C0 threads in the cup wall r 110 to 118. The tip sits at r 109.5, 0.5 off the plug r 109.0 DERIVED. The old PCD 221 holes are filled.
- Flange print height grows from 16 to 36 DERIVED. The flange is one valid solid MEASURED.
- Torque path: flange, 12 radial M6, cup; then 6 radial M6 to the housing and 12 radial M6 (C1) to the outer barrel.
- Neighbour check (rotating flange skirt envelope r 128.8, z_F -24 to -4): te_pinion_drill 8.92 MEASURED, te_support_box 50.03 MEASURED.

Alternative if Quinn rejects the flange change: keep the cup above the old shoulder (z_F -40.2 to 0: bore D206, aft wall, PCD 221 nut pockets) as a separate PLA aft ring and leave the flange as it is. The one-piece print becomes lower cup + floor + skirt. The two join with 6 radial M6 (C0) at the seam, and the housing loads through the seam at z_F -40.2. It costs one more part and one more joint and leaves the flange untouched. It ranks second because it adds a joint that B2 set out to remove.

Loading order (render 14/15, exploded):
1. Outer barrel into the cup skirt, 12 C1 screws.
2. Inner barrel with PTFE sleeve.
3. Floor PTFE washer.
4. Output carrier sub-assembly with spigot into the inner barrel. 6 C2 screws through the 6 floor access ports, barrel turned to line up.
5. Housing down over the output stage. 6 housing screws.
6. Input stage.
7. Aft PTFE.
8. Flange lid. 12 flange-joint screws.

## B3 spider merge: no

With the ring fixed, carrier speed = z_sun / (z_sun + z_ring). Input carrier te_spider_in turns at 60 / 160 = 0.375 of the sun. Output carrier te_spider_out turns at 20 / 120 = 1/6 DERIVED (te_psru z counts MEASURED). One part would force equal speeds and lock the train. The sun and planet order does not change this. te_spider_in stays PLA and unchanged; the C2 aft plate merges into te_spider_out. Insertion list: B2 loading order above.

## C2 output spider + inner barrel joint (PLA)

te_spider_out with:
- rim grown from r 84 to r 92 for the new floor washer seat; the M5 carrier nut pockets are re-cut open to the rim;
- spigot r 56 to 66.575 (0.1 under the barrel ID r 66.675), z_F -133.0 to -114.3, r 5 sketch fillet at the inside junction, 0.5 lead-in;
- 6 internal triangular gussets, 4 thick;
- 6 radial C0 threads at z_F -124.0, theta 30 + 60n.

All DECLARED.

- Inner barrel top at z_F -114.3, butting the spider underside, 9.7 above the screw axis (1.6 d) DECLARED.
- Screws: ISO 7380 M6 x 12, from outside through D6.6 holes in the barrel wall. Head bearing on the barrel OD r 69.85, tip r 57.85, engagement 8.7 DERIVED.
- Head envelope swept 360 deg: r 69.55 to 73.34, z_F -129.25 to -118.75 DERIVED.
- Clearance to the parts that turn against the inner barrel, MEASURED (distToShape): cup 7.05 (tube-end lip), PTFE bottom washer 7.99, outer barrel 8.75, PTFE sleeve 8.75, housing 29.75. Minimum 7.05 ≥ 7.0.
- The heads sit above the floor bottom (z_F -132.0), inside the floor bore r 81, in the cup's clear zone. Six D11 radial ports through the floor ring at z_F -124.0 give the hex key a path.
- Floor PTFE washer: ID 162, OD 184 (r 81 to 92), was 152.6 / 168 DECLARED.

## C1 back cap skirt on the outer barrel

- Tube end at z_F -138.0 DECLARED. The C2 rule sets it: the end and its lip must sit 7 below the head envelope bottom -129.25. The outer barrel top drops 19.5 from the old socket floor -118.5 DERIVED. The PTFE sleeve top is flush with the tube end.
- Hole row at z_F -207.93 = tube end - 69.93 (DRILL GUIDE MEASURED: stop face z 988.5, hole axis 918.57, guide bore D153.0, 12 x D4.2 at 30 deg).
- Skirt foot -217.0 (9.07 edge distance DECLARED). Skirt depth over the tube 79.0 DERIVED.
- Skirt bore D152.6 (r 76.3). The tube end bears on a 1.7 lip, inner r 73.2.
- 12 lobes, r 7.5, on a base r 86, with r 5 concave fillets in the sketch.
- 12 ISO 7380 M6 x 16 thread into printed C0 threads, r 76.3 to 89.025 (12.7 engagement). Head on a D11.5 spot face at r 89.025, head top r 92.3 inside the lobe r 93.5. Tip at r 73.025 = tube ID + 0.000 DERIVED, short of the PTFE sleeve.
- Screw length tolerance js15 (±0.35) is wider than the test band +0 / -0.3. Proposal: spot face at r 88.875, nominal tip -0.15.
- Tube holes: D4.2 pilot from the template, opened to D6.4 DECLARED.
- Local neighbour check: rotating cup envelope (r 93.5 skirt to -217, r 118 above -132) against ring-borne parts at the start pose. Sean placements reproduce the recorded bboxes to 0.000 MEASURED.

  | Neighbour | Gap (MEASURED) |
  |---|---|
  | drill_ring | 12.0 |
  | link_socket_90/210/330_top | 7.0 (= min_gap_moving; the cup OD r 118 now runs to -132, the link sockets end at -133) |
  | link_pipe x4 | 19.99 |
  | te_support_box | 60.83 |

  The stabilizer ring sits at z_F -850 to -830, 613 below the skirt foot DERIVED. The nearest fixed Sean part near the axis is at z_F ≤ -1523 at start; capture_end moves the drill 500 DERIVED.

## D style

- PLA parts (cup, spider): lobed outlines and the r 5 junctions are drawn in the sketch (lobed face, revolve profiles with r 5 / r 1 arcs). The r 1 edge breaks on revolve corners are also in the sketch.
- 3D fillets, small groups, each with a sentinel and validity check (layout_results.json `fillets`):
  - lobe-to-floor junction r 3, 6 groups OK;
  - gusset edge breaks r 1, 6 groups OK;
  - spider rim r 1 OK;
  - skirt foot r 1, 1 of 4 groups OK. The other 3 found no filletable edges after the first group; the production build re-selects them.
- Gussets: 12 under the floor (24 x 35 x 4), 6 inside the spigot (16 x 14 x 4).
- No stress math. FBD read: the printed joints add no cantilevered tabs. The flange skirt screws, housing screws and C1 screws all load in shear across the skirt and wall thickness.

## Proposed params keys (not written; one writer)

- te_backcap:
  - delete plate_*, socket_*, dowel_barrel_*, dowel_ring_pin_*, ring_pin_*, nut_*, bolt_*, bolt_csk;
  - add one_piece true, wall_r [110.0, 118.0] full height, floor_z [-132.0, -116.5], floor_ir 81.0, skirt_r 86.0, skirt_bot_z -217.0, lobe [7.5, 5.0], tube_end_z -138.0, lip [73.2, 1.7];
  - add c1 {n 12, theta0 0, z -207.93, bear_r 88.875, screw ISO 7380 M6 x 16, tube_hole_d 6.4}, c2_port_d 11.0, gusset [24.0, 35.0, 4.0], ptfe_bottom_d [162.0, 184.0].
- te_psru:
  - add housing_z [-116.5, -40.2], housing_band_r 103.0, housing_thick [97.0, -71.6, -58.2], housing_screw {n 6, theta0 0, z -64.9, bear_r 114.2, tip_r 98.2, ISO 7380 M6 x 16, cbore_d 11.5};
  - change spider_out [184.0, 12.0];
  - add spigot_r [56.0, 66.575], spigot_bot_z -133.0, c2 {n 6, theta0 30, z -124.0, tip_r 57.85, ISO 7380 M6 x 12}, ib_top_z -114.3.
- te_flange:
  - delete bolt_hole_d, bolt_cbore;
  - add plug [10.25, 109.0, -12.0, 0.0], skirt [118.0, 126.5, -24.0], joint {n 12, theta0 15, z -14.0, bear_r 125.5, ISO 7380 M6 x 16}.
- te_c0 (new): rmin 2.46662, rmaj 3.05968, pitch 1.0, flank 60 deg, crest_flat 0.125, source CD Bearing Outer Race.step MEASURED.
- te_fast: m6_button [10.5, 3.3] (ISO 7380 dk, k).

## For the Loftsman / Topologist cross-review

- The housing thickening r 97 is the tightest pass: 5.0 over the carrier ring.
- Planet reach to the lower band is 1.84 radial while the housing goes down over the output stage.
- The flange plug-to-cup bore gap is 1.0 radial (r 109 / 110). The flange-joint screw tips sit 0.5 off the plug.
- Spider rim r 92 to housing band r 103: 11.0.
- The spider_out thread cut left the removed hole material as islands. The script retries fuzzy, then keeps the main solid (`thread_cuts` in layout_results.json).

## Run record

- `layout.py` pass 3: `L6A_LAYOUT_OK`, 642.7 s MEASURED.
- Four changed parts are one valid solid each and fit the XL 360 MEASURED:

  | Part | Size |
  |---|---|
  | housing | 220 x 76.3 |
  | cup | 236 x 217.0 |
  | flange | 338.7 x 36 |
  | spider | 184 x 61.9 |

- Thread cuts, removed volume MEASURED:

  | Part | Removed (mm3) | Note |
  |---|---|---|
  | housing | 1853.2 | 6 holes |
  | cup | 35 036.1 | includes spot faces, counterbores and ports |
  | spider | 1510.3 | 6 holes; minor core alone 1212 DERIVED, the rest is the groove |

- `layout_stack.step` 120.3 MB MEASURED (stack group only).

## Renders (FreeCAD GUI, `render_layout.py`, `L6A_RENDER_OK`)

`research/quinn/cr_scratch/step12.6.6a_layout/renders/`:

| File | View |
|---|---|
| 01_stack_iso, 02_stack_front, 03_stack_bottom_iso | full stack |
| 04_cup_iso, 05_cup_rear | one-piece cup with skirt lobes and gussets |
| 06_housing_iso | B1 |
| 07_spider_spigot_iso, 08_spider_spigot_front | C2 |
| 09_flange_lid_front | B2 lid |
| 10_section_front, 11_section_iso | half section y ≥ 0 through the back-cap stack |
| 12_detail_c2_front | floor, port, barrels, spigot, at the theta-0 section plane. The C2 screws sit at 30 + 60n, off this plane. |
| 13_detail_c1_front | C1 skirt, screw, tube, lip |
| 14_loading_order_front, 15_loading_order_iso | exploded B2 loading order |
