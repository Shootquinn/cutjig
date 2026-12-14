# Build layout at 1540 columns: one rail line, side-face jackscrews, top frame (The Engineer, 2026-12-13)

**Answer.** Usable travel from capture_end to top_stop goes from 635.16 to 914.02 (+278.86); guide.stroke goes from 630.16 to 909.02. The columns stay 1540, and each carries one HGR15 line (a 340 piece plus a 1200 rail) from foot to top. Both carriages ride that line and hang from the stabilizer ring. The jackscrew moves to the +t side face and lifts the stabilizer ring.
The top tee cannot sit on the column tops. The link pipes, the drill and the top end pass through that plane at every pose from start to top_stop (MEASURED). To clear, top_stop would have to drop 537.37, down to dz -123.35, which is below the start pose.
The top frame that fits is a triangle of 3 whole 980s, one lying tangentially across each column top, held by 2 of Quinn's printed brackets per column, with printed gusset plates at the 3 outboard corners. The top end and the drill lift straight out through it. All extrusion is on hand and no extrusion is cut. One spare rail is cut into 3 x 340. The jackscrews are the one new metal item: 3 x Tr14x3 bars of 1120.58.

Files:
- `concept.py`: layout solids.
- `tee_check.py` -> `tee_check.txt`: tee against the moving cage, plus the bracket STEP bounding boxes.
- `tri_check.py` -> `tri_check.txt`: triangle bars against the moving cage.
- `render.py` -> `top_frame_iso_top_stop.png` (log in `render_log.txt`).

Frame: z_S (floor 0), column foot 81.05, column top 1621.05. s is radial and t tangential in the column frame; +t points to azimuth + 90. Columns a / b / c are at 150 / 30 / 270.

## 1. Why the lift carriage leaves the drill ring (DERIVED from params / model)

- Today the lift block top sits 1725.39 at start and 1860.55 at top_stop, so it is above the column top at every pose from start up. The drill ring itself runs 1244.4 (capture_end) to 1891.55 (top_stop).
- A rail that ends at 1621.05 cannot carry a carriage on the drill ring. The only alternative is a drop bracket of 300 mm or more, which ruling 27 rejected.
- Both carriages and the jackscrew nuts therefore go to the stabilizer ring. Its top is at 502.4 at capture_end (MEASURED, stabilizer_ring 982.4 to 1002.4 at start).
- The drill ring and top end ride on the link pipes above it, as they do today between the two rings.

## 2. Rail line and stroke

| Item | Value | Tag |
|---|---|---|
| Line | inboard face, slot t -15, same slot on all three columns | DECLARED |
| Line extent | z_S 81.05 to 1621.05, 1540 long | DECLARED (Quinn) |
| Lower piece | 340 (cut), z_S 81.05 to 421.05 | DECLARED |
| Upper piece | 1200 (whole), z_S 421.05 to 1621.05, factory end at the column top | DECLARED |
| Butt joint | z_S 421.05 (340 above the foot). Only the lower block crosses it | DERIVED |
| Carriage span (lower block bottom to upper block top) | 553.70, the same as today's stab-to-lift span | DERIVED |
| Lower block | bottom at 147.19 at capture_end (66.14 above the rail end); travels to 1061.21 | DERIVED |
| Upper block | top at 1614.91 at top_stop (6.14 under the rail end); 700.89 at capture_end | DERIVED |
| Travel capture_end to top_stop | 914.02 (was 635.16) | DERIVED |
| guide.stroke (park to capture_end) | 909.02 (was 630.16) | DERIVED |
| Poses | capture_end -500 (unchanged), top_stop +414.02, park +409.02 | DERIVED |
| Rail-only limit | 974.02 at 6.14 end margins at both ends | DERIVED |

- The 60 below the rail-only limit pays for the top guide clearing Quinn's bracket on the +t face (section 3).
- Each mm of carriage span given up adds 1 mm of stroke.

Rail fixing:
- M4 x 16 into drop-in T-nuts in slot t -15. No column drilling.
- Rail holes measured from the column foot: 340 piece at 20, 80 ... 320 (6 holes); 1200 rail at 360, 420 ... 1520 (20 holes). Bolt 20 each side of the joint.
- Joint method: square and deburr the cut end, put it against the factory end of the 1200, and clamp a straightedge on the reference side across the joint before torquing.

Brackets:
- Upper block: on a standing bracket off the stabilizer ring top, block bottom 137.09 above the ring top (bottom_bracket today stands 230.7).
- Lower block: on a hanging bracket, block bottom 335.2 below the ring bottom.
- Both blocks sit at t -15, so the stabilizer bracket moves from t +15 to t -15.
- **Base saddle:** the rail starts at the column foot. The saddle socket's inboard wall (s 268.7 to 281, up to 201.05) has to be open over the rail at s 266 to 281, t -22.5 to -7.5. The lower block reaches down to 147.19 and needs s 253 to 281 open as well. This is for the saddle agent.

Height: the top end reaches 2339.78 at top_stop (2060.92 + 278.86) and the drill ring top reaches 2170.41.

## 3. Jackscrew on the side face (DERIVED; nut offsets held from today)

| Item | Value |
|---|---|
| Axis | s 311, t +70 (40 off the +t face), the same hand on a / b / c; plan r 318.8 at column azimuth + 12.7 deg |
| Nut | Dold EBFM14x3 on a stabilizer-ring lug. Flange D48 spans t 46 to 94, 16 clear of the face; the lug edge is held at t >= 40 |
| Anchor (bottom bearing, thrust) | z_S 371.99 = stabilizer ring bottom at capture_end 482.40 - 110.41 (today's offset) |
| Lift stack (motor, coupling, load cell, anchor) | z_S 208.0 to 387, on the +t face, 4 x M6 into roll-in T-nuts in the side slots s 296 / 326; 7.0 above the model saddle rim (201.05) |
| Top guide (6061, 6000-2RS seat, stop face underneath) | z_S 1427.42 to 1474.58, 4 x M6 into the +t face slots. Stop face = ring top at top_stop 1416.42 + 11.0 nut stand. 10.06 under Quinn's bracket leg (1484.64) |
| Screw length | 1109.58 (was 830.72); bar 1120.58 (was 841.72); thread start 391.99 |
| Compression check (metal) | nut at top_stop to anchor 1055 long, Tr14 root d 10.5, pinned-pinned Euler 1058 N against W/3 = 208 N (63.67 kg / 3) |

## 4. Top frame

**Tee on the column tops: blocked (MEASURED, tee_check.txt).** Test geometry: crossbar 980 at y 125.5 to 185.5 and stem 644 on x 0, both at z 1621.05 to 1681.05.

| Pose | Hits |
|---|---|
| capture_end | none |
| start | link_pipe_90_0/1, top_bracket_a/b/c with heads, te_backcap (the drill, under the stem) |
| top_stop | link_pipe_90_0/1 |

- The crossbar runs on the a-b chord at r 155.5, right over the link pipes at azimuth 90 (r 137 to 163) and the motor lobe (r 349). The stem runs over the drill axis.
- Clearing at the column top means link pipe tops (1734.4 at start) at or below 1611.05 at the highest pose. That makes top_stop dz -123.35: a drop of 537.37 from the new +414.02, and below start.
- Raising the tee over the top end means a bottom at 2349.78 or higher: 728.7 above the column top, on posts, which are the towers again.
- A stem that misses the axis still crosses the cage. Any chord between two columns passes r 155.5.

**Triangle on the column tops (recommended, buildable).**
- 3 x 30-6060 980, whole, square ends, at z 1621.05 to 1681.05.
- Each bar lies across one column top along that column's t axis, centred on it, so it spans the column's s 281 to 341.
- The bar centrelines form an equilateral triangle with inradius 311 and vertices on the lobe azimuths 90 / 210 / 330 at r 622. Bar ends stop 48.6 short of each vertex.
- The bar inner edge is at r >= 281 everywhere and at r >= 437 in the lobe +-10 deg bands.
- Plan gap to the moving cage at any pose and any stroke (full-height prisms, MEASURED): at least 28.00, to the brackets that get redesigned; more than 38 to every top-end part and the link pipes.
- The top end (r 349 at the lobes) and the drill lift straight out through the triangle with it in place.

Joints:
- Column to bar: 2 of Quinn's printed brackets per column (8020_bracket_v2_good.step, MEASURED 60.62 x 136.41 x 136.41, 203 cm3). The vertical leg goes on the column side face (+t and -t, slots s 296 / 326, z 1484.64 to 1621.05) and the horizontal leg under the bar's bottom slots.
- The bar is 60 wide like the column, so the bracket sits square, exactly as at the base joint. That makes 6 brackets.
- Corners: printed 60 deg gusset plates, top and bottom, at each vertex, M6 into the bar slots. That makes 6 plates.
- Superseded 2026-12-13: Quinn test-fitted foot saddle C inverted at the column top; it fits. The model carries 3 top C saddles (build_parts/foot_saddle_top.py) in place of the 6 brackets: flip 180 deg about the radial axis, then 90 deg about the column axis, plate face on the top bar bottom z_S 1621.05, holes on the bar slot lines (s 296 / 326, t +-65 / +-100, 8 x M6 x 22), patterned 3x at 120 deg. The inboard socket wall carries a notch for the upper HGR15 rail (full height) and the upper HGH15CA block and carriage bracket at top_stop, each + 1 mm. Neighbour check: 0 overlaps at start, top_stop, park, capture_end.

Compared with the base:
- Same 30-6060 bars, same printed brackets, same no-drill T-nut joints.
- The column tops get tied in three directions.
- The rails run on aluminium full length, with no PLA rail run.
- Qualitative only; stiffness is closed.
- Frame top 1681.05, against today's cap top 1949.71: the hoist hook height falls by 268.66 (install.hook_height_min 2886.30, DERIVED).

## 5. Metal cut list and drilling (for Monday)

| Item | Qty | Length / size | Source | Work |
|---|---|---|---|---|
| 30-6060 column | 3 | 1540 whole | on hand (in use) | none; no end tapping (tower M8 rods gone) |
| 30-6060 base crossbar | 1 | 952 whole | on hand | unchanged |
| 30-6060 base stem | 1 | 644 whole | on hand | unchanged |
| 30-6060 top bar | 3 | 980 whole | on hand | none |
| HGR15 rail | 3 | 1200 whole | on hand | none |
| HGR15 rail, cut | 3 | 340 | cut all three from ONE 1200 (the end pieces keep the factory 20 end distance; middle piece holes at 40 / 100 ... 280); leaves 2 x 1200 spare | abrasive cut, square, deburr the butt end |
| HGH15CA block | 6 | 2 per column (one line) | on hand | none |
| Tr14x3 jackscrew | 3 | bar 1120.58 | the on-hand 841.72 screws are too short | Quinn: buy or turn ends as today's bar |
| M4 x 16 + drop-in T-nut | 78 | 26 per column | | |
| M6 + roll-in T-nut | 24 + 24 + 24 | brackets 6 x 4; top guides 3 x 4; lift stacks 3 x 4 (approx.); gussets 6 x 4 | | |

- Extrusion left over: 1540 x 1, 980 x 1, 728 x 2, 644 x 1, 488 x 2, 468 x 2.
- **Column drilling: none.** Rails, lift stack, top guide and brackets are all on T-nuts.
- The old through holes (load-cell seat D9 at z 984.99 / 1044.99, cleat block D9 at 1106 to 1196, s 311 along t) are not needed. Skip them if not yet drilled.

## 6. Changes to jig files (list)

- **Delete:**
  - tower.py / pd_tower.py, tower records and STEP
  - tie_ring.py / pd_tie_segment.py and tie_seg_1 to 9
  - pd_top_ring.py (already in superseded)
  - top_bracket (lift bracket on the drill ring) and its heads
  - params tower.*, frame_upper.tie_*, guide.rail_length_low
  - tests and probes on tie_segment / tower / QUINN_TOP_RING
  - release bom/print_list rows for towers and tie segments
- **params:**
  - guide.type (one line, 340 + 1200 at t -15), guide.rail_count 6 (3 x 1200 + 3 x 340 from one rail), guide.rail_z / lift_rail_z become one line_z [0, 1540] z_A, guide.lift_rail_t / stab_rail_t become -15
  - guide.stroke 909.02, Poses top_stop 414.02 and park 409.02
  - jackscrew.placement "side +t", pitch_radius 318.8, length 1109.58, bar_length 1120.58, anchor_bearing_z 290.94 z_A, thread_start_z 310.94 z_A, top_guide_z 1393.53 z_A, guide_bearing_z 1378.53 z_A (z_A = z_S - 81.05)
  - top_guide.stop_face_z 1346.37 z_A, top_guide side-face mount, tower.cap_bolts retire
  - install.hook_height_min 2886.30
  - new top_frame.* (3 x 980, brackets, gussets)
- **Builders:**
  - pd_rail / frame_upper.py: one line, two pieces
  - pd_drill_ring.py: nut seats and rail brackets out
  - pd_stabilizer_ring.py: three nut lugs to r ~350
  - pd_bottom_bracket.py: moves to t -15, standing bracket; new hanging bracket
  - lift_stack.py / pd_anchor_block / pd_liftmotor / pd_loadcell_* / pd_cleat_block / pd_motor_keepout: move to the +t side face at the new z
  - pd_descent_arm / post / pad: re-mount on the column (they hang off the anchor block today); pad z unchanged (stop at capture_end)
  - pd_top_guide.py: side-face block
  - pd_jackscrew.py: length
  - frame_t.py: top triangle and gussets
  - pd_foot_saddle.py / Quinn's saddles: inboard rail relief
- **Assembly:** jig_assembly.FCStd, jig_with_topend.FCStd, ASSEMBLY.md, bom_purchased.md (jackscrews; no 14089, Quinn's printed brackets), bom_stock_allocation.md (3 x 980 top bars).

## 7. Checks

- tee_check.txt: MEASURED, quoted in section 4.
- tri_check.txt (MEASURED, bars as full-height prisms, so the result holds at every z and any stroke): the smallest gap is 28.00, to today's top_bracket and bottom_bracket, whose block feet sit at s 253. Next is 38.00, to the top_bracket heads. Every te_ part, link pipe and ring is clear by more than 38.
- The redesigned carriage brackets stay below the column top in this layout, so these gaps are plan-only margins.
- Render: top_frame_iso_top_stop.png (TOPFRAME_RENDER_OK). Shown at the new top_stop dz 414.02, clipped at z 900. Colours: bars blue, brackets and gussets yellow, guides and anchors green, screws orange, rails black.
- The cable path and the redesigned brackets and lugs are not modelled. No other neighbour checks were run.
