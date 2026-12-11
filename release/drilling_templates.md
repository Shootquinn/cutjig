# Drilling templates

This file gives the holes, machining and turning for every shop-made part that is drilled, machined or turned. Members has one row per part, and Holes has one row per hole or feature. The 1:1 paper templates are in release/templates/.

## How to read the positions

Hole positions are measured on the model, and the three columns are one part with one drilling pattern: the seat holes and the cleat holes go through each column along t, and on every column the seat and the cleat block sit on the same face (the -t face of the column frame, DN 63 (z)), so one paper template serves a, b and c. D9 means a hole of 9 mm diameter. In the column frame, s runs outward from the jig axis, t runs across the column face from its centreline, and z runs up. A large z in a Datum cell (for example z 969.99) is the height of that face above the floor. The column's own z starts at its bottom end, which sits 81.05 above the floor. World x and y are floor-plan positions with the origin on the jig axis.

The hole labels (K1, B1, A1, R1 and so on) name the holes in this file, and the ring and arm templates print the same labels. Member is the model file name.

Column holes are drilled through the clamped cleat block and seat leg, which serve as the guides. The paper templates are 1:1 PNGs: print at 100 %, check the 100 mm bar, and tile them on sheets for the rings.

## Members

| Member | Qty | Datum | Method | Template | Name |
|---|---|---|---|---|---|
| column | 3 | bottom end face, z 0 (81.05 above the floor); inboard face (toward the jig axis) marked s 281; centreline of the 60 face is s 311 | Lay the column flat on the bench. Clamp the finished cleat block (D9 guide holes) and the seat leg (D6.8 pilot) to the column. Drill through the guides: D9 straight through the block and both skins; seat holes pilot D6.8 through the leg, open the skins to D9 with a step drill. All three columns take the same pattern (a, b, c are mirrored in the part, not in the column). Tap the two rod bores from the top end. | none; the blocks are the guides | column |
| cleat_block | 3 | bottom face (z 0), inboard edge (s 288), column face (t 30) | Mill the 42 cut piece to 110 x 42 x 32.5, mill the pocket, drill B1 to B4 D9 on the drill press, drill and tap the keeper. Deburr every edge. | dimensions on the hole table; the block is the guide for the column | cleat block |
| descent_arm | 3 | edge A = outboard tongue end (s 330), edge B = tongue inner edge (t 45); all three arms are the same part (DN 63 (z)); the template is the plate turned over, so t reads positive | Scribe from release/templates/descent_arm_template.png (1:1 paper, glued to the blank). Saw outline, mill to line (plate 20, no post), drill A1, A2, A3 D6.6 through. | release/templates/descent_arm_template.png | arm |
| descent_post | 3 | post centre; 40 x 15 bar, long centreline, bottom face = the face that sits on the plate | Saw 99 from the 40 x 15 bar, face both ends square to 96.86 on the mill (bottom to top, length from the bottom face). Mark the long centreline and the 20 pitch on both end faces, drill P1 to P4 D5.0 on the drill press with the post stood on a square, tap M6 by hand. Fit to the plate: bottom P1, P2 line up with A2, A3. | pitch 20 on the centreline, both ends | arm post |
| descent_pad | 3 | pad centre; 40 x 15 x 12 piece, long centreline | Drill both holes at 20 pitch on the drill press, counterbore, file the contact face flat. The steel shim set (0.1, 0.2 and 0.5 mm) goes under the pad at fitting. | pitch 20 on the centreline | descent pad |
| loadcell_seat | 3 | bottom face (z 969.99), inboard edge (s 288), leg face against the column (t 30) | Mill the L from the blank, drill the leg holes D6.8, clamp to the column and use L1 and L2 as the pilot guide for the column skins; tap M8 after the column is open to D9. | hole table | load-cell seat |
| loadcell_carrier | 3 | bottom face (z 1093.99), inboard edge (s 174), wall face against the anchor flank (t 21) | Drill C1 to C4 and use them as the guide for the anchor flank taps (M4, D3.3, 13 deep). | hole table | load-cell carrier |
| anchor_block | 3 | bottom face (z 1118.99), inboard edge (s 177), centreline t 0 | Mill outline, bore N4 and N5 in one setup, drill and tap N1 to N3. Cover 56 x 42 x 7 is cut and drilled to the N1 pattern. | hole table | anchor block |
| top_guide | 3 | bottom face (z 1902.55), inboard edge (s 180), centreline t 0 | Mill the block to 101 x 50.8 x 47.2, bore T3 to T5 from one side in one setup, drill T2 on the drill press, tap T1. | hole table | top guide |
| roller_carrier | 3 | bottom face (z 1002.39), inboard edge (s 82), centreline t 0 | Drill D14.5 and ream D15 H7 on the drill press, drill and tap Q1. | hole table | roller carrier |
| jackscrew | 3 | bar length 841.72 between the end faces | Cut the 1000 bar to 841.72, centre drill, and turn both ends between centres, steadying the long bar. The Tr14 thread is bought as supplied; leave it alone. | turned dimensions | lead screw |
| cleat_strip | 3 | S235 flat 25 x 3 sawn to 110; end face, centreline | Saw 110 from the 25 x 3 bar, scribe the centreline and the four positions, drill D9 on the drill press, deburr. The strip goes on the far flank under the four cleat nuts. | hole table | cleat_strip |
| seat_strip | 3 | S235 flat 25 x 3 sawn to 90; end face, centreline | Saw 90 from the 25 x 3 bar, drill both D9 holes on the drill press, deburr. The strip goes on the far flank under the two seat clamp heads. | hole table | seat_strip |
| ring_top_strip | 3 | S235 flat 25 x 3 sawn to 110; one end face, centreline | Saw 110 from the 25 x 3 bar, drill four D5.5 on the drill press on the foot pattern, deburr. The strip lies on the top of the drill ring under the four M5 heads of one top bracket. | hole table | ring_top_strip |
| washer_plate | 6 | S235 flat 40 x 3 sawn to 40; plate centre | Saw 40 from the 40 x 3 bar, scribe the centre and the 26 x 26 pattern, drill four D4.5 on the drill press, deburr. The plate sits in the bracket flange pocket under the four M4 heads of one rail block. | hole table | washer_plate |
| washer | 1 | centre of the sheet | Cut OD and bore with a circle cutter or knife on a paper template ring (OD 172.1, bore as listed). | dimensions | PTFE washer |
| drill_ring | 1 | bore centre; column c azimuth 270 deg is the -y direction of the template; r and angle from the bore centre | Glue the 1:1 template (tiled) to the 12 plate. Centre-punch every hole, drill on the drill press, then jigsaw the outline and the D260 bore (drill a pilot hole inside the line), file to the line, deburr. | release/templates/drill_ring_template.png | drill ring |
| stabilizer_ring | 1 | bore centre; column c azimuth 270 deg is the -y direction of the template | Glue the 1:1 template to the 20 plate. Punch and drill every hole, jigsaw the OD 330 and the chevron opening, file to the line, deburr. | release/templates/stabilizer_ring_template.png | stabilizer ring |
| plywood | 1 | sheet corner at world (-457.2, -527.2), edges on the world axes (no rotation), sheet centre (0, -70); the stem end at y -518.5 is 8.7 from the edge | Match-drill: assemble the base without the saddles, turn it bottom up on the bench, lay the sheet on it with the stem end 8.7 from the sheet edge, and transfer the 42 marks. A D3 pilot through each mark must land inside the 8 mm slot opening of the bar below; move the mark when it does not. Open each hole to D6.6, then counterbore D20 x 8 from the underside with a Forstner bit. | positions in the hole table | plywood |

## Holes

| Member | Hole | Position | Diameter mm | Kind | Depth |
|---|---|---|---|---|---|
| column | K1 | s 311.0 (centre of the 60 face), z 903.94 above the bottom end, along t (seat 1) | 9 | clearance M8 (ISO 273 medium) | through both skins |
| column | K2 | s 311.0 (centre of the 60 face), z 963.94 above the bottom end, along t (seat 2) | 9 | clearance M8 (ISO 273 medium) | through both skins |
| column | K3 | s 311.0 (centre of the 60 face), z 1024.95 above the bottom end, along t (cleat 1) | 9 | clearance M8 (ISO 273 medium) | through both skins |
| column | K4 | s 311.0 (centre of the 60 face), z 1064.95 above the bottom end, along t (cleat 2) | 9 | clearance M8 (ISO 273 medium) | through both skins |
| column | K5 | s 311.0 (centre of the 60 face), z 1094.95 above the bottom end, along t (cleat 3) | 9 | clearance M8 (ISO 273 medium) | through both skins |
| column | K6 | s 311.0 (centre of the 60 face), z 1114.95 above the bottom end, along t (cleat 4) | 9 | clearance M8 (ISO 273 medium) | through both skins |
| column | K7 | top end, outboard cell bore at s 326, t +15, depth 20 from the top end face | 7.06 | tap M8 x 1.25 in the extrusion's own cell bore (tower rod) | blind 20 |
| column | K8 | top end, outboard cell bore at s 326, t -15, depth 20 from the top end face | 7.06 | tap M8 x 1.25 in the extrusion's own cell bore (tower rod) | blind 20 |
| cleat_block | B1 | s 23.0 from the inboard edge, z 10.0 from the bottom, along t | 9 | clearance M8 | through 32.5 |
| cleat_block | B2 | s 23.0 from the inboard edge, z 50.0 from the bottom, along t | 9 | clearance M8 | through 32.5 |
| cleat_block | B3 | s 23.0 from the inboard edge, z 80.0 from the bottom, along t | 9 | clearance M8 | through 32.5 |
| cleat_block | B4 | s 23.0 from the inboard edge, z 100.0 from the bottom, along t | 9 | clearance M8 | through 32.5 |
| cleat_block | B5 | keeper, s 9.0 from the inboard edge, 23.75 from the column face, from the top face down to the pocket | 6.6 | clearance M6 | blind 70.4 to the pocket |
| cleat_block | B6 | keeper tap, same axis, from the pocket floor down 18 | 5 | tap M6 x 1 (tap drill) | blind 18 |
| cleat_block | B7 | pocket 20.2 (z) x 17.5 (t) in the outboard face, full s length, z 19.33 to 39.53 above the bottom | - | mill pocket | blind 17.5 |
| descent_arm | A1 | keeper, 33.0 from edge A (s 330), 8.75 from edge B (t 45) | 6.6 | clearance M6 | through 20 |
| descent_arm | A2 | post joint bolt, 147.88 from edge A, 54.95 from edge B (on the post long centreline, 10 from the post centre) | 6.6 | clearance M6 | through 20 |
| descent_arm | A3 | post joint bolt, 139.12 from edge A, 36.98 from edge B (same line, 10 the other side of the post centre) | 6.6 | clearance M6 | through 20 |
| descent_post | P1 | bottom face, on the long centreline, 10 from the centre toward one end (coaxial with A2) | 5 | tap M6 x 1 (tap drill), joint bolt from under the plate | blind 14 |
| descent_post | P2 | bottom face, on the long centreline, 10 from the centre toward the other end (coaxial with A3) | 5 | tap M6 x 1 (tap drill), joint bolt from under the plate | blind 14 |
| descent_post | P3 | top face, on the long centreline, 10 from the centre toward one end (pad bolt) | 5 | tap M6 x 1 (tap drill) | blind 12 |
| descent_post | P4 | top face, on the long centreline, 10 from the centre toward the other end (pad bolt) | 5 | tap M6 x 1 (tap drill) | blind 12 |
| descent_pad | D1 | on the long centreline, 10 from the centre toward one end | 6.6 | clearance M6, counterbore D11 x 6.5 | through 12 |
| descent_pad | D2 | on the long centreline, 10 from the centre toward the other end | 6.6 | clearance M6, counterbore D11 x 6.5 | through 12 |
| descent_pad | D3 | counterbore for D1 and D2, from the contact face's opposite side | 11 | counterbore D11 x 6.5 | blind 6.5 |
| loadcell_seat | L1 | leg, s 23.0 from the inboard edge, z 15.0 from the bottom, along t | 6.8 | tap M8 x 1.25 (tap drill) | through the 20 leg |
| loadcell_seat | L2 | leg, s 23.0, z 75.0 from the bottom, along t | 6.8 | tap M8 x 1.25 (tap drill) | blind 21 (the 20 leg plus 1.0; Design Note 63 (s)) |
| loadcell_seat | L3 | shelf, s 7.0 from the inboard edge, 58 out from the column face, vertical | 6.6 | clearance M6 (cell bolt) | through 20 |
| loadcell_seat | L4 | shelf, s 20.0 from the inboard edge, 58 out from the column face, vertical | 6.6 | clearance M6 (cell bolt) | through 20 |
| loadcell_carrier | C1 | wall, s 7.5 from the inboard edge, z 30 from the bottom, along t | 4.5 | clearance M4 | through 12 |
| loadcell_carrier | C2 | wall, s 7.5, z 43 | 4.5 | clearance M4 | through 12 |
| loadcell_carrier | C3 | wall, s 54.5, z 30 | 4.5 | clearance M4 | through 12 |
| loadcell_carrier | C4 | wall, s 54.5, z 43 | 4.5 | clearance M4 | through 12 |
| loadcell_carrier | C5 | foot, s 28, 67 out from the wall face, vertical | 6.6 | clearance M6 (cell bolt) | through 10 |
| loadcell_carrier | C6 | foot, s 41, 67 out from the wall face, vertical | 6.6 | clearance M6 (cell bolt) | through 10 |
| anchor_block | N1 | top face, s 13 and 43 from the inboard edge, t +-14, 10 deep (4 holes) | 3.3 | tap M4 (cover) | blind 10 |
| anchor_block | N2 | bottom face, s 12.5 and 43.5, t +-15.5, 8 deep (4 holes) | 2.5 | tap M3 (motor standoffs) | blind 8 |
| anchor_block | N3 | flank face t +21, s 4.5 and 51.5, z 5 and 18 from the bottom, 13 deep (4 holes) | 3.3 | tap M4 (carrier) | blind 13 |
| anchor_block | N4 | bearing seat, s 28, t 0, from the bottom face 7 deep | 20 | bore (lathe or mill) | blind 7 |
| anchor_block | N5 | bearing seat, s 28, t 0, from the top face 16 deep | 26 | bore (lathe or mill) | blind 16 |
| anchor_block | N6 | cover, s 13 and 43 from the inboard edge, t +-14 (4 holes) | 4.5 | clearance M4 (cover screws) | through 7 |
| anchor_block | N7 | cover, s 28, t 0 (screw end pass) | 16 | clearance | through 7 |
| top_guide | T1 | face t -20.8, s 11 and 22 from the inboard edge, z 10.6 above the bottom (2 holes) | 2.1 | tap M2.5 (switch) | blind 8 |
| top_guide | T2 | vertical, s 75 and 96 from the inboard edge, t +-15 (4 holes) | 6.6 | clearance M6 (cap bolts to the tower) | through 47.2 |
| top_guide | T3 | bearing bore, s 25, t 0, from the bottom face 28.2 deep | 18 | bore (journal) | blind 28.2 |
| top_guide | T4 | bearing seat, s 25, t 0, next 8 deep | 26 | bore (bearing seat) | blind 8 |
| top_guide | T5 | relief bore, s 25, t 0, top 11 deep | 28 | bore | blind 11 |
| roller_carrier | Q1 | s 22 from the inboard edge, t +-23, vertical (2 holes) | 3.3 | tap M4 | blind 10 |
| roller_carrier | Q2 | stud bore, s 10.2 from the inboard edge, t 0 | 15 | ream H7 (KRE32 collar), chamfer 0.5 x 45 max | through 11 |
| jackscrew | J1 | each end: D8 x 11 end | 8 | turned | end |
| jackscrew | J2 | each end: D10 journal x 30 | 10 | turned | end |
| cleat_strip | CS1 | on the centreline of the 25 width, 10 from one end (100 from the other) | 9 | clearance M8 (cleat nut line) | through 3 |
| cleat_strip | CS2 | on the centreline of the 25 width, 50 from one end (60 from the other) | 9 | clearance M8 (cleat nut line) | through 3 |
| cleat_strip | CS3 | on the centreline of the 25 width, 80 from one end (30 from the other) | 9 | clearance M8 (cleat nut line) | through 3 |
| cleat_strip | CS4 | on the centreline of the 25 width, 100 from one end (10 from the other) | 9 | clearance M8 (cleat nut line) | through 3 |
| seat_strip | SS1 | on the centreline of the 25 width, 15 from one end (75 from the other; the pair is centred, pitch 60) | 9 | clearance M8 (seat clamp) | through 3 |
| seat_strip | SS2 | on the centreline of the 25 width, 75 from one end (15 from the other; the pair is centred, pitch 60) | 9 | clearance M8 (seat clamp) | through 3 |
| ring_top_strip | RS1 | 7.65 from one end along the 110 length, 4.50 from one edge across the 25 width (top bracket foot pattern: pitch 94.7 along the strip, 16 across) | 5.5 | clearance M5 (top bracket feet, from the ring top) | through 3 |
| ring_top_strip | RS2 | 102.35 from one end along the 110 length, 4.50 from one edge across the 25 width (top bracket foot pattern: pitch 94.7 along the strip, 16 across) | 5.5 | clearance M5 (top bracket feet, from the ring top) | through 3 |
| ring_top_strip | RS3 | 7.65 from one end along the 110 length, 20.50 from one edge across the 25 width (top bracket foot pattern: pitch 94.7 along the strip, 16 across) | 5.5 | clearance M5 (top bracket feet, from the ring top) | through 3 |
| ring_top_strip | RS4 | 102.35 from one end along the 110 length, 20.50 from one edge across the 25 width (top bracket foot pattern: pitch 94.7 along the strip, 16 across) | 5.5 | clearance M5 (top bracket feet, from the ring top) | through 3 |
| washer_plate | WP1 | x -13, y -13 from the plate centre (4 holes on 26 x 26, the rail block pattern) | 4.5 | clearance M4 | through 3 |
| washer_plate | WP2 | x +13, y -13 from the plate centre (4 holes on 26 x 26, the rail block pattern) | 4.5 | clearance M4 | through 3 |
| washer_plate | WP3 | x -13, y +13 from the plate centre (4 holes on 26 x 26, the rail block pattern) | 4.5 | clearance M4 | through 3 |
| washer_plate | WP4 | x +13, y +13 from the plate centre (4 holes on 26 x 26, the rail block pattern) | 4.5 | clearance M4 | through 3 |
| washer | W1 | centre, 1.30 thick | 165.718 | cut | through |
| drill_ring | R1 | x 193.99, y 93.00 (r 215.13, 25.61 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R2 | x 161.08, y 93.00 (r 186.00, 30.00 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R3 | x 177.54, y 121.50 (r 215.13, 34.39 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R4 | x -177.54, y 121.50 (r 215.13, 145.61 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R5 | x -161.08, y 93.00 (r 186.00, 150.00 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R6 | x -193.99, y 93.00 (r 215.13, 154.39 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R7 | x -16.45, y -214.50 (r 215.13, 265.61 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R8 | x -0.00, y -186.00 (r 186.00, 270.00 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R9 | x 16.45, y -214.50 (r 215.13, 274.39 deg) | 3.3 | tap M4 (nut shoulder screw) | through |
| drill_ring | R10 | x 195.15, y 57.99 (r 203.58, 16.55 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R11 | x 209.00, y 65.99 (r 219.18, 17.52 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R12 | x 161.65, y 148.01 (r 219.18, 42.48 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R13 | x 147.80, y 140.01 (r 203.58, 43.45 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R14 | x -147.80, y 140.01 (r 203.58, 136.55 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R15 | x -161.65, y 148.01 (r 219.18, 137.52 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R16 | x -209.00, y 65.99 (r 219.18, 162.48 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R17 | x -195.15, y 57.99 (r 203.58, 163.45 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R18 | x -47.35, y -198.00 (r 203.58, 256.55 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R19 | x -47.35, y -214.00 (r 219.18, 257.52 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R20 | x 47.35, y -214.00 (r 219.18, 282.48 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R21 | x 47.35, y -198.00 (r 203.58, 283.45 deg) | 5.5 | clearance M5 (top bracket) | through |
| drill_ring | R22 | x 44.00, y 137.50 (r 144.37, 72.26 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R23 | x 44.00, y 146.50 (r 152.96, 73.28 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R24 | x -44.00, y 146.50 (r 152.96, 106.72 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R25 | x -44.00, y 137.50 (r 144.37, 107.74 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R26 | x -141.08, y -30.64 (r 144.37, 192.26 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R27 | x -148.87, y -35.14 (r 152.96, 193.28 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R28 | x -104.87, y -111.36 (r 152.96, 226.72 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R29 | x -97.08, y -106.86 (r 144.37, 227.74 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R30 | x 97.08, y -106.86 (r 144.37, 312.26 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R31 | x 104.87, y -111.36 (r 152.96, 313.28 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R32 | x 148.87, y -35.14 (r 152.96, 346.72 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R33 | x 141.08, y -30.64 (r 144.37, 347.74 deg) | 5.8 | clearance M5 (link socket) | through |
| drill_ring | R34 | x 25.00, y 238.00 (r 239.31, 84.00 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R35 | x 25.00, y 252.00 (r 253.24, 84.33 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R36 | x -25.00, y 252.00 (r 253.24, 95.67 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R37 | x -25.00, y 238.00 (r 239.31, 96.00 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R38 | x -218.61, y -97.35 (r 239.31, 204.00 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R39 | x -230.74, y -104.35 (r 253.24, 204.33 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R40 | x -205.74, y -147.65 (r 253.24, 215.67 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R41 | x -193.61, y -140.65 (r 239.31, 216.00 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R42 | x 193.61, y -140.65 (r 239.31, 324.00 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R43 | x 205.74, y -147.65 (r 253.24, 324.33 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R44 | x 230.74, y -104.35 (r 253.24, 335.67 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R45 | x 218.61, y -97.35 (r 239.31, 336.00 deg) | 6.6 | clearance M6 (support box, working value) | through |
| drill_ring | R46 | x 177.54, y 102.50 (r 205.00, 30.00 deg) | 29 | clearance (jack screw pass) | through |
| drill_ring | R47 | x -177.54, y 102.50 (r 205.00, 150.00 deg) | 29 | clearance (jack screw pass) | through |
| drill_ring | R48 | x -0.00, y -205.00 (r 205.00, 270.00 deg) | 29 | clearance (jack screw pass) | through |
| drill_ring | R49 | x 0.00, y 0.00 (r 0.00, 0.00 deg) | 260 | bore, jigsaw | through |
| stabilizer_ring | S1 | x 101.57, y 32.08 (r 106.51, 17.53 deg) | 5 | ream D5 H7 (drill 4.8 first), ISO 7379 shoulder screw to the roller carrier | through |
| stabilizer_ring | S2 | x 78.57, y 71.92 (r 106.51, 42.47 deg) | 5 | ream D5 H7 (drill 4.8 first), ISO 7379 shoulder screw to the roller carrier | through |
| stabilizer_ring | S3 | x -78.57, y 71.92 (r 106.51, 137.53 deg) | 5 | ream D5 H7 (drill 4.8 first), ISO 7379 shoulder screw to the roller carrier | through |
| stabilizer_ring | S4 | x -101.57, y 32.08 (r 106.51, 162.47 deg) | 5 | ream D5 H7 (drill 4.8 first), ISO 7379 shoulder screw to the roller carrier | through |
| stabilizer_ring | S5 | x -23.00, y -104.00 (r 106.51, 257.53 deg) | 5 | ream D5 H7 (drill 4.8 first), ISO 7379 shoulder screw to the roller carrier | through |
| stabilizer_ring | S6 | x 23.00, y -104.00 (r 106.51, 282.47 deg) | 5 | ream D5 H7 (drill 4.8 first), ISO 7379 shoulder screw to the roller carrier | through |
| stabilizer_ring | S7 | x 107.07, y 104.54 (r 149.65, 44.31 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S8 | x 98.41, y 99.54 (r 139.98, 45.33 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S9 | x 89.75, y 94.54 (r 130.36, 46.49 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S10 | x 101.07, y 114.94 (r 153.06, 48.67 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S11 | x 92.41, y 109.94 (r 143.62, 49.95 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S12 | x 83.75, y 104.94 (r 134.26, 51.41 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S13 | x -144.07, y 40.46 (r 149.65, 164.31 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S14 | x -135.41, y 35.46 (r 139.98, 165.33 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S15 | x -126.75, y 30.46 (r 130.36, 166.49 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S16 | x -150.07, y 30.06 (r 153.06, 168.67 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S17 | x -141.41, y 25.06 (r 143.62, 169.95 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S18 | x -132.75, y 20.06 (r 134.26, 171.41 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S19 | x 37.00, y -145.00 (r 149.65, 284.31 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S20 | x 37.00, y -135.00 (r 139.98, 285.33 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S21 | x 37.00, y -125.00 (r 130.36, 286.49 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S22 | x 49.00, y -145.00 (r 153.06, 288.67 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S23 | x 49.00, y -135.00 (r 143.62, 289.95 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S24 | x 49.00, y -125.00 (r 134.26, 291.41 deg) | 5.5 | clearance M5 (bottom bracket) | through |
| stabilizer_ring | S25 | x 44.00, y 137.50 (r 144.37, 72.26 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S26 | x 44.00, y 146.50 (r 152.96, 73.28 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S27 | x -44.00, y 146.50 (r 152.96, 106.72 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S28 | x -44.00, y 137.50 (r 144.37, 107.74 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S29 | x -141.08, y -30.64 (r 144.37, 192.26 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S30 | x -148.87, y -35.14 (r 152.96, 193.28 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S31 | x -104.87, y -111.36 (r 152.96, 226.72 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S32 | x -97.08, y -106.86 (r 144.37, 227.74 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S33 | x 97.08, y -106.86 (r 144.37, 312.26 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S34 | x 104.87, y -111.36 (r 152.96, 313.28 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S35 | x 148.87, y -35.14 (r 152.96, 346.72 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S36 | x 141.08, y -30.64 (r 144.37, 347.74 deg) | 5.8 | clearance M5 (link socket) | through |
| stabilizer_ring | S37 | x 0.00, y 0.00 (r 0.00, 0.00 deg) | 200 | opening, jigsaw to the outline | through |
| plywood | P1 | world x -419.33, y 140.5; sheet frame x 37.9, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P2 | world x -419.33, y 170.5; sheet frame x 37.9, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P3 | world x -359.33, y 140.5; sheet frame x 97.9, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P4 | world x -359.33, y 170.5; sheet frame x 97.9, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P5 | world x -299.33, y 140.5; sheet frame x 157.9, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P6 | world x -299.33, y 170.5; sheet frame x 157.9, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P7 | world x -239.33, y 140.5; sheet frame x 217.9, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P8 | world x -239.33, y 170.5; sheet frame x 217.9, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P9 | world x -179.33, y 140.5; sheet frame x 277.9, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P10 | world x -179.33, y 170.5; sheet frame x 277.9, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P11 | world x -119.33, y 140.5; sheet frame x 337.9, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P12 | world x -119.33, y 170.5; sheet frame x 337.9, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P13 | world x 119.33, y 140.5; sheet frame x 576.5, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P14 | world x 119.33, y 170.5; sheet frame x 576.5, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P15 | world x 179.33, y 140.5; sheet frame x 636.5, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P16 | world x 179.33, y 170.5; sheet frame x 636.5, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P17 | world x 239.33, y 140.5; sheet frame x 696.5, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P18 | world x 239.33, y 170.5; sheet frame x 696.5, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P19 | world x 299.33, y 140.5; sheet frame x 756.5, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P20 | world x 299.33, y 170.5; sheet frame x 756.5, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P21 | world x 359.33, y 140.5; sheet frame x 816.5, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P22 | world x 359.33, y 170.5; sheet frame x 816.5, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P23 | world x 419.33, y 140.5; sheet frame x 876.5, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P24 | world x 419.33, y 170.5; sheet frame x 876.5, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P25 | world x -15, y -461; sheet frame x 442.2, y 66.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P26 | world x 15, y -461; sheet frame x 472.2, y 66.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P27 | world x -15, y -401; sheet frame x 442.2, y 126.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P28 | world x 15, y -401; sheet frame x 472.2, y 126.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P29 | world x -15, y -341; sheet frame x 442.2, y 186.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P30 | world x 15, y -341; sheet frame x 472.2, y 186.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P31 | world x -15, y -281; sheet frame x 442.2, y 246.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P32 | world x 15, y -281; sheet frame x 472.2, y 246.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P33 | world x -15, y -221; sheet frame x 442.2, y 306.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P34 | world x 15, y -221; sheet frame x 472.2, y 306.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P35 | world x -15, y -161; sheet frame x 442.2, y 366.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P36 | world x 15, y -161; sheet frame x 472.2, y 366.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P37 | world x -15, y -60; sheet frame x 442.2, y 467.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P38 | world x 15, y -60; sheet frame x 472.2, y 467.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P39 | world x -15, y 60; sheet frame x 442.2, y 587.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P40 | world x 15, y 60; sheet frame x 472.2, y 587.2 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P41 | world x -100, y 170.5; sheet frame x 357.2, y 697.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
| plywood | P42 | world x 100, y 140.5; sheet frame x 557.2, y 667.7 from the corner (-457.2, -527.2) | 6.6 | clearance M6, counterbore D20 x 8 from the underside | through 19.05 |
