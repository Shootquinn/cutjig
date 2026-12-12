# Step 8.75 Designer: tie ring on the tower tops (ruling 22)

Pick: the nine printed CF-PC arcs keep their shapes and move up 281.5 mm, from z_S 1609.05 to 1621.05 onto z_S 1890.55 to 1902.55, flush with the tower stop face. Each tower gets two bolt pads at its top (|t| 30 to 80, 17.5 tall, one 6 mm underside rib at 50 degrees) in place of its base wings. The r 290 opening, r 347 outer edge, the three bridge arcs, the half-laps and the 12 M5 screws carry over. Nothing is added at the riser tops. The ring and pads rate at SF 3.0 or better against the lift stall load. Print time goes from 296.5 h to 298.7 h of 300. Least gap at any pose is 10.5 mm (bridge arcs to Quinn's n23 motors), at the 10.0 floor of probe_step8_sweep.py (G_MIN).

3D page: http://localhost:8765/cutjig_3d_8.75_tiering.html (file `_scratch/cutjig/view3d/cutjig_3d_8.75_tiering.html`; scenes: pick at top_stop, pick at start, present design).
Solids, scripts and data: `_scratch/cutjig/tiering/` (`tier_build.py`, `tiering_parts.step`, `measure_tier.py`, `measure_pads.py`, `sweep_tier.py`, `ratings_tier.py`, `clearance.json`, `clearance_pads.json`, `sweep.json`, `ratings_tier.json`, `export_3d.py`, `tiering_mk.py`).

## 1. The design

| Item | Value |
|---|---|
| Ring z_S | 1890.55 to 1902.55 (12 thick); `frame_upper.top_tie_z` 1528.0 becomes 1809.50 (z_A), expr `top_guide.stop_face_z - frame_upper.tie_ring_thickness` |
| Opening | r 290.0 kept (`frame_upper.tie_plate_r_in`); outer r 347.0 kept; drill ring r 246.9 (lobes 262) passes with 28 radial |
| Arcs | 9 printed CF-PC: 6 ring arcs and 3 bridge arcs (tie_seg_2, 5, 8). Same shapes and volumes as built (125.99 and 112.26 cm3). Largest bbox 233.9 mm, bridge arcs 211.0 x 112.1; all under 300 |
| Joints | 6 half-laps between arcs (30 long, 6 + 6, 1 x M5 x 20 ISO 4762 + nut under the lower tongue), 6 pad joints (arc tongue on the pad tongue, 1 x M5 x 12 ISO 4762 into an M5 heat-set insert D6.4). 12 screws, 6 nuts, 6 inserts, all DECLARED standard parts |
| Pads | per tower two blocks, s 281 to 341, |t| 30 to 80, z_S 1885.05 to 1902.55; tongue |t| 50 to 80 (top 6 relieved for the arc tongue), insert at |t| 65; one rib 6 thick at s 311, underside at 50 degrees to horizontal, so the tower prints upright with no new support |
| Tower | 299.0 tall (unchanged), width 160 over the pads; old base wings (|t| 44 to 80 at z_S 1603.55 to 1621.05) removed; rod pockets, cap inserts and rail inserts unchanged |
| Bridge arcs | span 10.0 outboard of the hood at its highest extent (`frame_upper.tie_bridge`), as built; same span and legs |
| Stroke, capture | unchanged: the ring is fixed, the stop face stays at z_S 1902.55, hook height 3154.96 stays (frame top is the guide cap, 1949.71) |

Parameter edits for Sean to apply (not made here): `frame_upper.top_tie_z` 1809.50; `tower.wing` [30.0, 80.0] with a new key for the pad height 17.5, rib angle 50, rib thickness 6, rib s 311; text of `frame_upper.tie_form`, `tie_plate_r_out` and the layout section 8.1 ring z range. `build_parts/tie_ring.py` reads `top_tie_z` and needs no other change; `build_parts/tower.py` swaps the wing block (scratch version `tier_build.py`).

Ring at tower top (not at the stop face above it) because the guide cap sits on z_S 1902.55 and the nut stand fixes that face; the ring top is flush with it, so the cap and the jack screw nut do not move.

## 2. Ratings (rating.sf_min 2.0, same arithmetic as `build_parts/step8_ratings.py`)

Load keys: `liftload.f_stall_up` 402.61 N per screw; `stop.rated_load` 1832.41 N (3 x 402.61 + 63.668 kg x 9.81); `tower.stall_moment` 42.7 N m at the stop boss (joint moment 62.7 N m with the 20 N m rail side load ASSUMED, as in that key); `icd.column_foot_moment` 282.5 N m. Printed allowables: yield_xy 45 x creep 0.8 = 36 MPa, yield_z 20 x 0.8 = 16 MPa.

Tie force at one tower top, taken at its upper bound (top pinned):
- Stall: F1 = 62.7 N m / 281.5 mm = 222.7 N (281.5 = tower body above the column top).
- N5 at one pad: F2 = 282.5 N m / (1821.5 - 1044.5) = 363.6 N (as `tie_segment_lap`, lever now 777.0 against 496).
- F = F1 + F2 = 586.3 N. Three towers at 120 degrees: each bay chord carries T = F / (2 cos 30) = 338.5 N.

| Rating | Load N | Capacity N | SF | Governing element |
|---|---|---|---|---|
| ring_lap (half-lap, M5 x 20) | 338.5 | 1188 | 3.51 | M5 bearing in the 6 thick tongue (D5.5 x 6 x 36 MPa); shear-out 3175, net tension 9270, M5 shear 5453 |
| ring_arc_bending (3 equal radial loads, R 318.5, M = 0.1887 F R = 35.2 N m) | 586.3 | 1945 | 3.32 | half-lap tongue 57 x 6 in-plane bending; full arc 3893 |
| ring_bridge_leg (arcs 2, 5, 8) | 338.5 | 1021 | 3.02 | leg 30 x 12 in-plane bending, T cos 15 x 65.7 eccentricity = 21.5 N m; span tension 12960 |
| pad_bolt (M5 x 12 into the D6.4 insert) | 338.5 | 1188 | 3.51 | arc tongue bearing under the head; insert bore bearing 2074, pad shear-out 4587, M5 shear 5453 |
| pad_web (pad to tower side face) | 338.5 | 1646 | 4.86 | pad rib bending (6 x 60, yield_z, lever 35); web tension 37800 |

All five pass SF 2.0 at the bound loads. The bound loads follow the old ring rating (570 N against 586 N now). The old ring used F / 2 per arc; this one uses F / (2 cos 30), 15 percent higher.

Tower root, shown because the ring puts its force 281.5 mm above the tower base (60 x 60 body, skin of 3 perimeters x 0.45, yield_z x creep, Z 6056 mm3, capacity 96.9 N m):
- At the pinned-foot bound (F2 x 0.2815 = 102.3 N m) SF is 0.95.
- Stiffness-compatible forces (column 30-6060 EI 2.514e10 N mm2 from the STEP slice, I 364324 mm4, E 69000 ASSUMED; tower skin EI 2.46e8; ring spring 50.3 N/mm radial from `tie_bridge`): F2 = 56 N, F1 = 109 N, tower root moment 47.8 N m, SF 2.03.
- With no ring the stall moment alone is 62.7 N m on the tower root, SF 1.55. The ring lifts it to 2.03. The tower root is Sean's detail (rod washers, perimeters); the stiffness-compatible figures are the ones to carry into the 8.75 re-rating of the tower.

## 3. Clearance (FreeCAD, `output/step8/jig_assembly.FCStd` at its saved start pose, Quinn top end from `output/topend/jig_with_topend.FCStd`, POSE_DZ load 125, start 0, capture_end -500, park 130.16, top_stop 135.16; moving group per `results/step8_assembly_ledger.json`; lift blocks as Quinn's carriage_a/b/c boxes, s 232 to 255.7, t +-17, z 1663.99 to 1725.39 at start)

Least exact gap in mm, new ring arcs (all overlaps 0.000 mm3). ">60" means the nearest point is farther than 60.

| Pair | load | start | capture_end | park | top_stop |
|---|---|---|---|---|---|
| Quinn n23 / n17 motor envelopes | 10.5 | 17.5 | >60 | 10.5 | 11.4 |
| Quinn other top end (support box) | 33.5 | 36.3 | >60 | 33.5 | 33.5 |
| drill ring | 31.8 | >60 | >60 | 30.8 | 30.5 |
| lift blocks | 64.2 | >60 | >60 | 60.6 | 57.3 |
| top brackets | 51.8 | >60 | >60 | 48.0 | 44.4 |
| top guides | 20.5 | 20.5 | 20.5 | 20.5 | 20.5 |
| jack screws (r 205) | 87.9 | 87.9 | 87.9 | 87.9 | 87.9 |
| rails | 38.1 | 38.1 | 38.1 | 38.1 | 38.1 |
| tower rod-nut heads | 27.8 | 27.8 | 27.8 | 27.8 | 27.8 |
| link sockets and pipes | 108.6 | >60 | >60 | 107.8 | 107.1 |
| lift motors (z 1035 to 1107) | over 780 at every pose | | | | |

The 10.5 is the bridge span against the n23 envelope (y 347.8) in each bay: 10.0 to the old hood y 348.33 plus the 0.53 the new envelope is lower. The n17 envelope (y 340.8) is 17.5 from the span at start. These radial gaps hold at every dz where the parts overlap in z (the motors pass through the ring band between dz -23 and +131); the sweep in `sweep.json` repeats the arcs against the moving group from dz -30 to 135.16.

M5 screw heads (D8.5 x 5 above the ring top, z_S 1902.55 to 1907.55) and nuts (below, z_S 1886.55 to 1890.55): least 49.6 to the motors, 41.8 to the top guides, 57.7 to the drill ring, 76.8 to the lift blocks.

Pads (pad block and rib only), least gap: lift blocks 37.7 (top_stop), top brackets 37.2 (top_stop), drill ring 52.6, jack screws 74.9, Quinn top end 115.9 or more. The pad top is flush with the stop face; the top guide cap (s <= 281, |t| <= 30) stands on the tower body and ends at the pad's inner edge, overlap 0.000 mm3. Ring arcs against the new towers: face contact on the six pad tongues, overlap 0.000 mm3.

## 4. The old riser-top position (z_S 1621.05)

Nothing there needs a tie.
- The column foot carries the full one-pad N5 moment on its own: `column_foot` in `results/step8_ratings.json`, 282.5 N m, SF 2.07, no tie credited. Column wall stress at the foot 23.3 MPa from that moment.
- Stiffness at one pad under N5 (228.1 N radial at z 1125.5): riser top moves 5.9 mm with no tie, 2.44 mm with the ring on the tower tops (ring force 56 N), 1.72 mm with a ring at the riser top (86 N). The tie at the riser top buys 0.7 mm under the jam load.
- Euler load of a column under the 402.61 N stall: pi^2 E I / (2 L)^2 with L 1540 is 15.4 kN, 38 times the stall.
- The three risers are 1540 whole pieces with the tower socket on the top; no cut and no hole is added to them.

## 5. Print hours (`build_parts/print_plan.py` arithmetic: walls 3, infill 0.05, zone 55 cm3, rate 20 cm3/h)

| Part | Before | After |
|---|---|---|
| tower, one | V 1161.4 cm3, A 1266.3 cm2, 13.9 h | V 1208.7 cm3, A 1365.5 cm2, 14.65 h (1.511 kg) |
| tower, three | 41.7 h | 43.9 h |
| tie arcs, nine | 28.3 h | 28.3 h (same solids) |
| total | 296.5 h | 298.7 h, margin 1.3 h |

Without the rib the pad needs supports 264 mm tall from the bed (about 15.8 cm3 per tower more, 15.0 h each); with two ribs the tower is 15.04 h each and the total is 299.9 h. One rib is the lightest that prints. A full 50 degree gusset under each pad adds 142 cm3 per pad and about 4.3 h per tower, 307 h in all, which is over 300. No other part changes; no balancing is needed. The slicer pass at order 0 of release/print_list.md replaces these estimates.

## 6. Manufacturability

One CF-PC printer (all parts at most 300 mm per axis), drill press for nothing new, hand tools: a hex key, a 8 mm spanner for the 6 nuts, a soldering iron for the 6 heat-set inserts (the tower already takes the same D6.4 insert at its present wings). No welding, no outside service, no special assembly tool, no cutting of 8020 (ruling 17): the risers keep their 1540 length. Standard parts DECLARED: ISO 4762 M5 x 20 (6), ISO 4762 M5 x 12 (6), nut ISO 4032 M5 (6), M5 heat-set insert D6.4 (6, catalogue class, as `tower.lap_insert_hole`).

Assembly order for the ring: seat the pad inserts, set the three towers on the risers (existing step), lay the arcs on the pad tongues, bolt the pad joints, then close the six half-laps. The ring bolts from above at z_S 1902.55; the arc-to-arc nuts sit under the lower tongue.

## 7. Rejected alternatives

- Ring on top of the stop face, under the guide cap: moves the cap and nut stand up 12 mm and changes stroke and capture.
- Full 50 degree gusset under each pad: 307 h total, over the cap.
- Separate printed pads bolted to the tower flanks: six more parts, 12 more screws, no hours saved.
- Pad with no rib and supports from the bed: 264 mm tall supports, a tall thin support stack for 0.8 h more per tower, and 299.9 h total.
- A second tie at the riser tops: no load needs it (section 4).

## 8. Open items for Sean

- Tower root bending (section 2): SF 0.95 at the pinned-foot bound, 2.03 at stiffness-compatible forces, 1.55 with no ring. Tower rod washers (D16 on the printed pocket floor, 2199 N) carry the tilt about the outboard edge with a 15 mm lever; `tower_stall_up` rates them for axial force only.
- The single 6 mm rib bridges 27 mm each side of the rib on a 17.5 thick plate; confirm in the slicer pass.
- `k_ring` 50.3 N/mm is the old ring's value; the arcs and laps are the same, the pad block is stiffer than the old wing.

## 9. Repo state

Importing `build_parts/tower.py` and `build_parts/tie_ring.py` in the scratch builder ran their export() and rewrote `output/step8/tower.step` and `output/step8/tie_segment.step`. Both were restored with `git checkout -- output/step8/tower.step output/step8/tie_segment.step`; `git status` shows only the two untracked cr_scratch reports. The sweep (`sweep.json`, dz -30 to 135.16) gives the same minima as the poses: motors 10.5 at dz 120, drill ring 30.5, top brackets 44.4, lift blocks 57.3, support box 33.5.
