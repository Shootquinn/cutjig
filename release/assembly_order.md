# Assembly order (Step 8.7.2)

From Designer 8.6.5 section 6 and the model: T-nuts in before anything covers a slot; the crossbar nuts before the stem; plywood bolted and base before columns; HGH15CA blocks from the bottom end of the rails, stabilizer first; cleat block and bolts, nuts on the far flank, then the arm along t, then the keeper from the top; rods and nuts under the tower cap before the cap; snug only on every bolt through the column skin.
Order of the ring group before the arms (DERIVED): the drill ring reaches r 262 and the arm starts at s 170.99 (MEASURED bbox, z_S 1115 to 1232), so the ring cannot pass an installed arm. The ring group goes up the rails first and the arms, anchors, motors and cells go on after it. Columns are not fixed to the floor; the plywood carries the base.

## Steps

| No | Operation | Parts | Phase |
|---|---|---|---|
| 1 | Lay out the parts against bom.md, print_list.md and the shop tables; mark columns a, b, c and the plywood corner (-457.2, -527.2). Slicer pass on foot_saddle, tower and collet happens before this (print_list.md, order 0). |  | A0 |
| 2 | T-nuts into the crossbar slots from its two ends BEFORE anything covers a slot: top lines 24 (saddles a, b), bottom lines 26 (plywood), -y face 8 (t_joint). Crossbar nuts go in before the stem is set against it. | t_crossbar | A1 |
| 3 | T-nuts into the stem from its free end y -518.5: top lines 12 (saddle c) + 8 (stand), bottom lines 16 (plywood), side faces 8 (t_joint). The crossbar end is covered by the joints, so the nuts go in before the stem is set. | t_stem | A1 |
| 4 | Set the stem against the crossbar centre and fit the two bought t_joint corner brackets (8020-14089), 16 M6 x 16; square the T with a 3-4-5 on the bar faces. | t_stem, t_joint | A1 |
| 5 | Match-drill the plywood (drilling_templates.md, 42 holes) with the base turned bottom up on trestles; lay the 60 x 2 floor strips on the sheet. |  | A1 |
| 6 | Bolt the base to the plywood from below: 42 M6 x 25 with fender washers, snug. | t_crossbar | A1 |
| 7 | Bolt the three foot saddles on their rows (12 M6 x 22 each, fender washers): a and b on the crossbar, c on the stem end. Saddles a and b are mirror images; c is square to the stem. | foot_saddle | A1 |
| 8 | Bolt stand_receiver to the stem top (8 M6 x 22); screw the loadcell_box to the plywood beside foot c (4 wood screws), cable gland on the +x wall. | stand_receiver, loadcell_box | A1 |
| 9 | Column prep on trestles: M4 drop-in T-nuts into the inboard rail slots (16 per rail, 32 per column) and 2 M6 roll-in T-nuts into the outboard slot for the tower skirt, all from the top end. | column | A2 |
| 10 | Tower on each column top: skirt bolts into the roll-in T-nuts, two M8 rods into the column cell bores (taps cut in the shop), nuts and washers in the D16 pockets under the cap; heat-set inserts are in. | tower | A2 |
| 11 | Rails: lift rail at t -15 and stabilizer rail at t +15, 16 M4 x 16 each into the drop-in T-nuts and 4 into the tower inserts; rails uncut, factory bottom end down (hole 20 from the bottom end). | rail | A2 |
| 12 | Stand the three columns in the saddles (60.6 socket on the 60 column; the socket gives no retention, so hold each column plumb until the tie ring is on). | column | A3 |
| 13 | Tie ring: nine printed arcs lapped on the towers, 6 laps M5 x 20 with nut under the lower tongue, 6 M5 into the tower wing inserts; bridge arcs 2, 5, 8 outboard of the motors and hood. | tie_segment | A3 |
| 14 | Ring group on trestles (before it goes on the columns): Dold nuts floated on 3 shoulder screws each under the drill ring; roller carriers with KRE32 studs on the stabilizer ring (22 N m); top brackets and bottom brackets on their rings with the washer plates; link sockets and PVC pipes with M5 cross pins joining the rings. | drill_ring, stabilizer_ring, roller_carrier, top_bracket, bottom_bracket, link_socket, link_pipe | A4 |
| 15 | Feed the ring group onto the rails from the bottom end: the six HGH15CA blocks go on the rails from the bottom end of the mounted rails, stabilizer blocks first, then the lift blocks, all three columns together; park at the start pose. | rail | A4 |
| 16 | Arm post on the bench, before the arm goes on the column: set the post bottom face on the plate top over A2 and A3, two M6 x 30 from under the plate into the post taps P1, P2, snug 8 N m (ASSUMED); the pad goes on after the post (step 20). | descent_post, descent_arm | A5 |
| 17 | Cleat block on each column (shop-drilled through the block): four M8 x 110 with heads on the block face, 25 x 3 x 110 strip, D16 washer and nut on the far flank, nuts snug 2 N m; then the arm slid in along t over the heads; then the keeper M6 x 100 from the top. | cleat_block, descent_arm | A5 |
| 18 | Load-cell seat on the column flank (2 M8 x 80, strip 25 x 3 x 90, snug 2 N m), load-cell carrier on the anchor flank (4 M4 x 20) with the cell unbolted, cells fitted after. | loadcell_seat, loadcell_carrier | A5 |
| 19 | Lift stack per column: anchor block and cover on the carrier, motor on 4 M3 x 36 standoffs, coupling, jackscrew up through the ring nut with its journals in the anchor and top-guide bearings, locknut M10x0.75, top guide on the tower cap (4 M6 x 55). | anchor_block, liftmotor, jackscrew, top_guide | A5 |
| 20 | Descent pads on the arm posts, which are already bolted to the plates (2 M6 x 16 each); shim each pad with the 0.1 / 0.2 / 0.5 set until the three pad faces are coplanar at fitting (straightedge across the three, then feeler), then snug. | descent_pad | A5 |
| 21 | Core stand: stand_receiver is bolted (step 8); fit holder, one collet (d 100 first), PTFE washer and wingnut; the other collet sizes are fitted as they are printed. | holder, collet, washer, wingnut | A6 |
| 22 | Load-cell cable route: from each cell the lead runs outboard to the drop line at s 340 (strain relief), down the outboard flank of the column to the saddle, then along the base T-slot side faces to the cell box beside foot c; a and b ride the crossbar slot to the stem, then along the stem. Clip in the slots every 150 mm, one M20 gland, 3 leads + 1 supply. | loadcell_box | A6 |
| 23 | Dry run of the load and unload sequence below with no core, ring travelled park to capture end by hand command, enable lamp checked dark when the drivers are off. |  | A6 |

## Load and unload

Under the lead-only hold (self-locking Tr14x3, enable lamp, params upper.park_lock): drivers locked out and the enable lamp off before any reach under the ring or into the mesh.

| Step | Kind | Action |
|---|---|---|
| L1 | LOAD | Lock out the drivers at the isolator and tag it; confirm the enable lamp is OFF before any hand goes under the drill ring or into the mesh. The lead screws hold the ring; no pin, block or flag is fitted. |
| L2 | LOAD | Ring at park (+125). Collet for the core diameter on the stand, wingnut backed off (pose R), core slid in with zero interference, top fed up into the drill bore. |
| L3 | LOAD | Hand-tighten the wingnut with the tommy bar (pose K). Clear hands, tools and cables from the mesh and the ring. |
| L4 | LOAD | Restore power, enable lamp ON, then command the lift. The lamp is the permission to reach nothing. |
| U1 | UNLOAD | Park the ring, command stop, drivers locked out, enable lamp OFF before any reach under the ring or into the mesh. |
| U2 | UNLOAD | Back the wingnut off, lift the core out, remove or swap the collet. Restore power only with hands clear. |

The drivers-locked-out rule replaces the gear guards (Design Note 55 (8)).
