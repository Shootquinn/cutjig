# Assembly order

This file gives the order in which the jig goes together, the fasteners each step places, and the load and unload sequence. Read the three order constraints first, then work down the Steps table.

## Order constraints

1. Before any hand goes under the drill ring or into the mesh, the drivers are locked out at the isolator and the enable lamp reads OFF. This holds from the first powered check (step 24) on.
2. The T-nuts go into each slot before the part that covers it. The 102 roll-in nuts go into the crossbar and the stem before the stem is set, and before any saddle, plywood, corner bracket or stand receiver. The 6 roll-in and 96 drop-in nuts go into the column slots before the tower skirts and rails. The Covers and Needs column lists, for each step, the slots it fills and the steps that cover them.
3. From the step that puts the rail blocks on the rails (step 15) until the lead screws engage (step 19), the ring group rests on three wood blocks, one per column, and no step lifts it off them. The wood blocks come out when the lead screws carry the ring group.

## Terms

The ring group is the drill ring, stabilizer ring, top brackets, bottom brackets, roller carriers, link sockets and link pipes joined as one unit. A wood block is a cut block of wood that carries the ring group while the lead screws are not engaged. A rail block is an HGH15CA carriage on a rail. The two are never interchanged.

The mesh is the place where the bevel gear of the drill ring meshes with its drive pinions.

The drivers are the 3 step-stick motor drivers that run the lift motors. The supply is the 24 V DC source for them, the isolator is the 2-pole switch that cuts that supply, and the lockout tag hangs on the hasp of the isolator. The enable lamp is the 16 mm lamp in the cell box that lights while the drivers are powered. To lock out is to open the isolator, hang the tag on its hasp and see the enable lamp OFF.

The start position is the ring height from which travel is counted. The parking position is 130.16 mm above it, where cores are loaded. The capture end is 500 mm below the start position.

Outboard is away from the jig axis. The bottom end of a rail is its factory end at the column foot. In the column frame, s runs outward from the jig axis, t runs across the column face from its centreline and z runs up; drilling_templates.md uses the same letters.

## Order and access

The ring group goes up the rails before the arms. The drill ring reaches 262 mm from the jig axis along its lobe axis and 265.04 mm at the lobe corners, and the arms start 170.99 mm out at heights of 1115 to 1232 mm above the floor, so the ring cannot pass an installed arm. The arms, anchors, motors and cells go on after the ring group. The other order rules: the base is bolted to the plywood before the columns stand; the rail blocks go on from the bottom end of the rails; at each cleat block the bolts go in first with the nuts on the far flank, then the arm slides in along t, then the keeper goes in from the top; the rods and nuts go in under the tower cap before the cap; every bolt through the column skin is snug only.

Two people handle the heavy pieces by hand. The columns are not fixed to the floor, and the plywood carries the base.

## Steps

The Parts column holds the file names of the parts' models, and bom.md gives their plain names. The Phase column repeats the stage as a short code, which the day plan in basement_hours.md also uses.

| No | Stage | Operation | Parts | Covers and Needs | Phase |
|---|---|---|---|---|---|
| 1 | Lay out | Lay out the parts against bom.md, print_list.md and the shop tables; mark columns a, b, c and the plywood corner (-457.2, -527.2). The slicer pass on the foot saddle, tower and collet comes before this step (print_list.md, order 0). This step places no fastener. The counts to lay out equal the Qty column of the Fasteners table in bom.md, with spares bought on top. |  | none | A0 |
| 2 | Base | T-nuts into the crossbar slots from its two ends before anything covers a slot: top lines 24 (saddles a, b), bottom lines 26 (plywood), -y face 8 (corner brackets) = 58 roll-in nuts. Crossbar nuts go in before the stem is set against it. | t_crossbar | Fills the crossbar slots (top 24, bottom 26, -y face 8). Covered by steps 4, 6, 7. Needs: none. | A1 |
| 3 | Base | T-nuts into the stem from its free end y -518.5: top lines 12 (saddle c) + 8 (stand receiver), bottom lines 16 (plywood), side faces 8 (corner brackets) = 44 roll-in nuts. The crossbar end is covered by the joints, so the nuts go in before the stem is set. | t_stem | Fills the stem slots (top 20, bottom 16, side faces 8). Covered by steps 4, 6, 7, 8. Needs: none. | A1 |
| 4 | Base | Set the stem against the crossbar centre and fit the two bought corner brackets (8020-14089), 16 M6 x 16; square the T with a 3-4-5 on the bar faces. | t_stem, t_joint | Covers the crossbar -y face and the stem side faces. Needs: steps 2 and 3. | A1 |
| 5 | Base | Match-drill the plywood (drilling_templates.md, 42 holes) with the base turned bottom up on the bench; lay the 60 x 2 floor strips on the sheet. |  | Needs: steps 3 and 4. | A1 |
| 6 | Base | Bolt the base to the plywood from below: 42 M6 x 25 with fender washers, snug. | t_crossbar | Covers the bottom slot lines of the crossbar and stem. Needs: steps 2, 3, 5. | A1 |
| 7 | Base | Bolt the three foot saddles on their rows (12 M6 x 22 each = 36, fender washers): a and b on the crossbar, c on the stem end. Saddles a and b are mirror images; c is square to the stem. | foot_saddle | Covers the top slot lines of the crossbar and stem under the saddles. Needs: steps 2, 3, 4. | A1 |
| 8 | Base | Bolt the stand receiver to the stem top (8 M6 x 22); screw the cell box to the plywood beside foot c (4 wood screws), cable gland on the +x wall. | stand_receiver, loadcell_box | Covers the stem top slot lines under the stand receiver. Needs: step 3. | A1 |
| 9 | Columns | Column prep on the bench: M4 drop-in T-nuts into the inboard rail slots (16 per rail, 32 per column, 96 in all) and 2 M6 roll-in T-nuts into the outboard slot for the tower skirt (6 in all), all from the top end. | column | Fills the column slots (32 drop-in and 2 roll-in per column). Covered by steps 10 and 11. Needs: none. | A2 |
| 10 | Columns | Tower on each column top: skirt bolts (6 M6 x 25) into the roll-in T-nuts, two M8 rods per column into the column cell bores (taps cut in the shop; 6 rods, 6 nuts and washers in the 16 mm pockets under the cap); the heat-set inserts are already in the tower. | tower | Covers the outboard slot with the tower skirt. Needs: step 9. | A2 |
| 11 | Columns | Rails: lift rail at t -15 and stabilizer rail at t +15, 16 M4 x 16 each into the drop-in T-nuts and 4 into the tower inserts (96 + 24 = 120 M4 x 16 for the six rails); rails uncut, factory bottom end down (hole 20 from the bottom end). | rail | Covers the inboard slots with the rails. Needs: steps 9 and 10. | A2 |
| 12 | Columns | Stand the three columns in the saddles (60.6 socket on the 60 column; the socket gives no retention, so hold each column plumb until the tie ring is on). | column | Needs: steps 7, 10, 11. | A3 |
| 13 | Columns | Tie ring: nine printed arcs lapped on the towers, 6 laps M5 x 20 with nut under the lower tongue, 6 M5 into the tower wing inserts (12 M5 x 20 and 6 M5 nuts in all); bridge arcs 2, 5 and 8 outboard of the drive motors. | tie_segment | Needs: step 12. | A3 |
| 14 | Ring group | Ring group on the bench (before it goes on the columns): lift nuts floated on 3 shoulder screws each under the drill ring (9 shoulder screws); roller carriers with KRE32 studs on the stabilizer ring (22 N m); top brackets and bottom brackets on their rings with the washer plates; link sockets and link pipes with 12 M5 x 50 cross pins joining the rings; socket screws 12 M5 x 20 and 12 M5 x 30, bracket screws 12 M5 x 25 and 18 M5 x 30. | drill_ring, stabilizer_ring, roller_carrier, top_bracket, bottom_bracket, link_socket, link_pipe | Needs: none (bench). | A4 |
| 15 | Ring group | Feed the ring group onto the rails from the bottom end: the six rail blocks go on the rails from the bottom end of the mounted rails, all three columns together, and are bolted to the ring group (24 M4 x 16 in the rail block flanges); then set the ring group down on three wood blocks on the base, one per column. The ring group rests on the three wood blocks until the lead screws engage in step 19. | rail | Needs: steps 11, 13, 14. The three wood blocks go in. | A4 |
| 16 | Arms and load cells | Arm post on the bench, before the arm goes on the column: set the post bottom face on the plate top over the two post-bolt holes, and put two M6 x 30 per post from under the plate into the two taps in the post bottom (6 in all), snug 8 N m (a working value). The pad goes on after the post (step 20). The ring group stays on the three wood blocks. | descent_post, descent_arm | Needs: step 15. | A5 |
| 17 | Arms and load cells | Cleat block on each column (shop-drilled through the block): four M8 x 110 per column (12 in all) with heads on the block face, 25 x 3 x 110 strip, D16 washer and nut on the far flank, nuts snug 2 N m; then the arm slid in along t over the heads; then one M6 x 100 keeper per column from the top (3 in all). The ring group stays on the three wood blocks. | cleat_block, descent_arm | Needs: step 15. | A5 |
| 18 | Arms and load cells | Load-cell seat on the column flank (6 M8 x 80 in all, strip 25 x 3 x 90, snug 2 N m), load-cell carrier on the anchor flank (12 M4 x 20 in all) with the cell unbolted, cells fitted after (12 M6 cell bolts). The ring group stays on the three wood blocks. | loadcell_seat, loadcell_carrier | Needs: step 15. | A5 |
| 19 | Lift stack | Lift stack per column: anchor block and cover on the carrier (12 M4 x 12), motor on 12 M3 x 36 standoffs (4 per column) with 24 M3 x 8, coupling, lead screw up through the lift nut in the drill ring with its journals in the anchor and top-guide bearings, locknut M10x0.75, top guide on the tower cap (12 M6 x 55), home switch (6 M2.5 x 8). Turn each lead screw by hand until its lift nut carries the ring group; then take the three wood blocks out. | anchor_block, liftmotor, jackscrew, top_guide | Needs: steps 11, 14, 15, 18. The three wood blocks come out. | A6 |
| 20 | Arms and load cells | Descent pads on the arm posts, which are already bolted to the plates (6 M6 x 16 in all); shim each pad with the steel shim set (0.1, 0.2 and 0.5 mm) until the three pad faces lie in one plane within 0.05 mm (coplanar), then snug. | descent_pad | Needs: step 16. | A5 |
| 21 | Core stand | Core stand: the stand receiver is bolted (step 8); fit the holder (4 M6 x 16), one collet (100 mm first), the PTFE washer and the wingnut. Fit the other collet sizes as they are printed. | holder, collet, washer, wingnut | Needs: step 8. | A7 |
| 22 | Cables and dry run | Load-cell cable route: from each cell the lead runs outboard to the drop line at s 340 (strain relief), down the outboard flank of the column to the saddle, then along the base T-slot side faces to the cell box beside foot c; a and b ride the crossbar slot to the stem, then along the stem. Clip the leads in the slots every 150 mm. One M20 gland takes the 3 cell leads and 1 supply lead. | loadcell_box | Needs: steps 8, 18. | A8 |
| 23 | Cables and dry run | Mount the enable lamp (16 mm hole) in the cell box and the isolator beside it. Wire the 3 step-stick drivers (on hand), the 24 V supply, the isolator and the enable lamp: the supply feeds the drivers through the isolator, the lamp lights while the drivers are powered, and each driver feeds one lift motor. Set each driver to Vref 0.75 V. | loadcell_box, liftmotor | Needs: steps 19, 22. | A8 |
| 24 | Cables and dry run | First powered check of the three lift motors: from here on, before any hand goes under the drill ring or into the mesh, the drivers are locked out (isolator open, lockout tag on its hasp) and the enable lamp reads OFF. Close the isolator only with hands clear, confirm the enable lamp is ON, jog each lift motor a short way, then lock out again. | liftmotor | Needs: step 23. | A8 |
| 25 | Cables and dry run | Dry run of the load and unload sequence below with no core: travel the ring from the parking position (130.16 mm above the start position) to the capture end (630.16 mm of travel) by hand command, with the enable lamp checked dark when the drivers are off. |  | Needs: steps 19, 20, 22, 23, 24. | A8 |

## Fasteners by stage

Totals per stage; the quantities add up to the Qty column of the Fasteners table in bom.md (spares are bought on top).

| Stage | Fasteners placed | Count x size |
|---|---|---|
| Lay out | 0 | none |
| Base | 294 | 44 x M6 x 22 socket head cap screw; 42 x M6 x 25 socket head cap screw; 16 x M6 x 16 socket head cap screw; 86 x M6 fender washer 18 OD; 102 x M6 roll-in T-nut, spring ball; 4 x wood screw #6 x 3/4 |
| Columns | 300 | 6 x M6 x 25 socket head cap screw; 6 x M6 roll-in T-nut, spring ball; 96 x M4 drop-in T-nut, 30 series; 120 x M4 x 16 socket head cap screw; 12 x M5 x 20 socket head cap screw; 6 x M5 hex nut; 6 x M8 threaded rod x 300; 6 x M8 nut + washer; 24 x M4 heat-set insert; 6 x M5 heat-set insert; 12 x M6 heat-set insert |
| Ring group | 153 | 24 x M4 x 16 socket head cap screw; 9 x 5 x 12 shoulder screw, M4 thread; 12 x M5 x 20 socket head cap screw; 12 x M5 x 30 socket head cap screw; 12 x M5 x 25 socket head cap screw; 18 x M5 x 30 socket head cap screw; 12 x M5 x 50 screw with nylock nut; 54 x M5 heat-set insert |
| Arms and load cells | 87 | 12 x M8 x 110 socket head cap screw 10.9; 12 x M8 hex nut; 12 x M8 washer D16 x 1.6; 6 x M8 x 80 socket head cap screw 8.8; 6 x M8 washer 24 x 2 (fender); 3 x M6 x 100 socket head cap screw; 6 x M6 x 16 socket head cap screw; 6 x M6 x 30 socket head cap screw 8.8; 12 x M4 x 20 socket head cap screw; 12 x M6 bolt, length to suit the cell |
| Lift stack | 66 | 12 x M6 x 55 socket head cap screw; 12 x M4 x 12 socket head cap screw; 12 x M3 x 36 standoff; 24 x M3 x 8 socket head cap screw; 6 x M2.5 x 8 screw |
| Core stand | 4 | 4 x M6 x 16 screw (holder to stand) |
| Cables and dry run | 0 | none |

## Load and unload

The self-locking lead screws hold the ring where it is left, and the enable lamp shows that the drivers are powered. No park pin, park block, flag or gear guard is fitted. So the drivers are locked out and the enable lamp reads OFF before any hand reaches under the ring or into the mesh.

| Step | Kind | Action |
|---|---|---|
| L1 | LOAD | Lock out the drivers at the isolator and tag it (isolator open, lockout tag on the hasp); confirm the enable lamp is OFF before any hand goes under the drill ring or into the mesh. The lead screws hold the ring; no pin, block or flag is fitted. |
| L2 | LOAD | With the ring at its parking position (130.16 mm above the start position) and the wingnut backed off, set the collet for the core diameter on the stand, slide the core in with zero interference and feed its top up into the drill bore. |
| L3 | LOAD | Hand-tighten the wingnut. Clear hands, tools and cables from the mesh and the ring. |
| L4 | LOAD | Only after hands are clear, restore power (close the isolator), confirm the enable lamp is ON, then command the lift. |
| U1 | UNLOAD | Park the ring, command stop, lock out the drivers and confirm the enable lamp is OFF before any reach under the ring or into the mesh. |
| U2 | UNLOAD | With the lockout in place, back the wingnut off, lift the core out, remove or swap the collet. Restore power only with hands clear. |

The drivers-locked-out rule replaces the gear guards.
