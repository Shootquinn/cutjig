# Assembly order

The frame build for Monday first, then the order the rest of the jig goes together.

## Frame build (Monday 2026-12-14)

Directions: column frame s runs outward from the jig axis, t across the side faces; the +t face of every column is the side face that faces counterclockwise seen from above (the lead-screw side, same hand on a, b, c). Heights on a column are measured up from its bottom end (the bar top, z_S 81.05). All M6 T-nuts are roll-in spring-ball (PZRT 3030 Series Roll-in Spring M6 T Nut); they drop in anywhere along an open slot, but load each slot before a bracket, saddle or the plywood covers it. Rail T-nuts are M4 drop-in.

### Members

| Member | Stock | Qty | Note |
|---|---|---|---|
| column | 30-6060 1540 whole | 3 | stands in a foot saddle, no holes |
| t_crossbar | 30-6060 952 whole | 1 | along x through columns a and b |
| t_stem | 30-6060 644 whole | 1 | butts the crossbar -y face at its centre, runs under column c |
| top_bar | 30-6060 980 whole | 3 | one across each column top along its t axis, shifted 5 toward +t (pinwheel); centrelines an equilateral triangle |
| rail | HGR15 | 6 | per column: lower 200 + upper 1200 |

### Cut list (rails only)

| Stock | Cut | Qty | Note |
|---|---|---|---|
| one HGR15 1200 | 200 | 3 | mark the cuts off the rail's own holes, numbered from the end whose first hole is nearer the end: 20 past hole 1, 20 short of hole 5, 20 past hole 5, 20 short of hole 9, 20 past hole 9, 20 short of hole 13 (E+20, E+220, E+260, E+460, E+500, E+700 on the 60 pitch); abrasive cut-off wheel, deburr; holes 40 / 100 / 160 from either end of each piece |
| HGR15 1200 | none (whole) | 3 | upper pieces; factory end up |

### Brackets per joint

| Joint | Brackets | Screws | Where |
|---|---|---|---|
| stem to crossbar (base T) | 2 x Quinn's printed corner bracket (t_joint) | 24 x M6 x 16 (12 per bracket) | one each side of the stem: leg on the stem side face, leg on the crossbar -y face |
| column top to top bar | 1 per column, 3 x Quinn's foot saddle C inverted (foot_saddle_top) | 24 x M6 x 22 (8 per saddle, up into the top bar bottom slots) | socket down over the column top (0.3 clear each side), plate under the top bar along the bar; notch in the inboard socket wall clears the upper rail and the carriage block (Quinn's test fit 2026-12-13) |
| top bar to top bar (3 vertices) | 2 per vertex (top + bottom), 6 x printed gusset plate (top_gusset) | 24 x M6 x 16 (2 per bar per plate) | holes on both slot lines, 100 back from each bar end |
| column to bar (foot) | 3 x Quinn's foot saddle | 24 x M6 x 22 (8 per saddle) | column drops into the socket (0.3 clear each side); no bolt in the column |

### M6 roll-in T-nuts per face (192 total: frame 96, base 96)

| Face | Slot 1 | Slot 2 | Per face | Positions (mm) |
|---|---|---|---|---|
| each column, +t face (screw side) | 6 | 6 | 12 | each slot (s 296 and s 326), up from the column foot: rail stop 147.95, 167.95; screw support 303.95, 338.95; top guide 1304.78, 1316.78 |
| each column, -t face | 2 | 2 | 4 | each slot: rail stop 147.95, 167.95 |
| each top bar, bottom face | 6 | 6 | 12 | each slot, from the bar -t end: gusset 100; top saddle 385, 420, 550, 585; gusset 880 |
| each top bar, top face | 2 | 2 | 4 | each slot: gusset 100 from each end |
| crossbar, top face | 8 | 8 | 16 | each slot, from the -x end (column a side): saddle a 101.67, 131.67, 281.67, 311.67; saddle b 640.33, 670.33, 820.33, 850.33 |
| crossbar, -y face (stem side) | 6 | 6 | 12 | each slot, from the -x end: 324, 363.7, 403.4, 548.6, 588.3, 628 |
| crossbar, bottom face | - | - | 26 | plywood bolts: positions in drilling_templates.md (P1..P24, P41, P42); load before the base goes on the sheet |
| stem, top face | 4 | 4 | 8 | each slot, from the crossbar end: saddle c 336.5, 371.5, 501.5, 536.5 |
| stem, each side face | upper 3 | lower 6 | 9 | from the crossbar end: T bracket 42.6, 82.3, 122 (both slots); stand saddle 193.5, 170.5, 147.5 (lower slot only) |
| stem, bottom face | - | - | 16 | plywood bolts P25..P40; load before the base goes on the sheet |

Frame: 3 columns x (12 + 4) + 3 bars x (12 + 4) = 96. Base: 96. Quinn's stock (16 packs of 12 = 192); not a purchase. Foot-saddle nut rows are from Quinn's saddle STEP (foot_saddle_engineer.md): set them by the printed saddle holes.

### Rail installation

| Item | Value |
|---|---|
| slot | column inboard face, the clockwise-side slot (t -15), same on a, b, c |
| upper piece | 1200 whole, factory end flush with the column top; bottom end 340 above the column foot |
| lower piece | 200, bottom end 140 above the column foot, butted to the upper piece |
| hole positions from the column foot | lower 180, 240, 300; upper 360 to 1500 at 60 (20 holes); one pitch across the butt |
| fasteners | 23 x M4 drop-in T-nut + M4 x 16 per column, 69 total |
| alignment | snug all screws, run an HGH15CA block across the butt, tighten from the butt outward |

### Foot saddles

| Saddle | Bar | Bolts | Rows from the column centre |
|---|---|---|---|
| A (column a, az 150) | crossbar top | 8 x M6 x 22 | +-75, +-105 along the bar, both slot lines |
| B (column b, az 30) = A mirrored | crossbar top | 8 x M6 x 22 | +-75, +-105 |
| C (column c, az 270) | stem top | 8 x M6 x 22 | +-65, +-100 |

### Rail stops

| Item | Value |
|---|---|
| part | rail_stop x 3, printed PLA U block |
| position | bottom 138 above the column foot, wraps the lower rail end; slides on along +s from the jig-axis side after the lower rail piece is in |
| fasteners | 8 x M6 x 16 per stop, heads on the leg outer faces, into the side-face T-nuts at 147.95 / 167.95 |
| job | the lower carriage bracket lands on the boss at capture_end; the Tr10x8 back-drives, so on power loss the moving group descends onto these stops |

### Frame sequence

| No | Do |
|---|---|
| 1 | Cut the 3 lower rail pieces from one HGR15 1200: mark the cuts off the rail's own holes, numbered from the end whose first hole is nearer the end: 20 past hole 1, 20 short of hole 5, 20 past hole 5, 20 short of hole 9, 20 past hole 9, 20 short of hole 13 (E+20, E+220, E+260, E+460, E+500, E+700 on the 60 pitch). |
| 2 | Crossbar and stem: load the top, -y, side and bottom face T-nuts (table above). |
| 3 | Base T: butt the stem to the crossbar -y face at x 0; 2 T brackets, 12 x M6 x 16 each. Square it. |
| 4 | Floor strips under the bars; base onto the plywood; 42 x M6 x 25 from below. |
| 5 | Foot saddles A, B on the crossbar, C on the stem: 8 x M6 x 22 each. |
| 6 | Columns flat on the bench: load the +t (12) and -t (4) face T-nuts (table above); fit the rails on M4 drop-in T-nuts; fit the rail stops. |
| 7 | Slide the 6 HGH15CA blocks onto the rails from the top end (lower block first) now: the top bars and rail stops close both rail ends. |
| 8 | Stand the columns in the saddles. |
| 9 | Top bars: load the bottom (12) and top (4) face T-nuts; set the bars on the column tops; 3 top saddles (Quinn's foot saddle C inverted, socket down over each column top), 8 x M6 x 22 each up into the bar bottom slots; 6 gussets (top and bottom at each vertex). |

Ring group access: the stabilizer ring model envelope (599 x 587) is wider than the gap between the top-bar inner faces (inscribed D562, DERIVED: inradius 311 - 30). Fit the ring group before the top bars, or take one bar off later (its 8 top-saddle screws and 8 gusset screws).

## Steps

| No | Step | Parts | Min |
|---|---|---|---|
| 1 | Frame build: crossbar, stem, base T brackets, plywood (Frame build section). | t_crossbar, t_stem, t_joint | 60 |
| 2 | Foot saddles on the bars. | foot_saddle | 20 |
| 3 | Columns: side-face T-nuts, rails on M4 drop-in T-nuts, rail stops; blocks onto the rails. | column, rail, rail_stop, cage_block | 120 |
| 4 | Columns into the foot saddles; top saddles (C inverted, notch to the rail) down over the column tops; top bars on the saddles (8 x M6 x 22 each), gussets. | top_bar, top_gusset | 60 |
| 5 | Screw supports on the +t face (2 x M6 x 16 at z 385), motor brackets under them (2 x M6 x 25 at z 420 through the base leg); 6000-2RS from below, 3 retainers. | screw_support, motor_bracket | 45 |
| 6 | Motors under the bracket legs (4 x M3 x 6), couplings on the shafts. | liftmotor | 30 |
| 7 | Top guides on the +t face (4 x M6 x 16), 6000-2RS in the top seat. | top_guide | 30 |
| 8 | Ring group on the bench: lead nuts into the stabilizer-ring recesses (4 x M3 x 8 from below); carriage brackets on the ring tongue (6 x M5 x 55); link sockets with inserts on both rings; link pipes; drill ring. | stabilizer_ring, lift_nut, cage_bracket, link_socket, link_pipe, drill_ring | 120 |
| 9 | Ring group into the frame; carriage brackets to the blocks (4 x M4 x 16 + washer plate per block); lower brackets on the rail stops. | cage_block, cage_bracket | 60 |
| 10 | Lead screws down through the top guides and nuts into the couplings; shim + collar on each 6000-2RS (top: on the inner race; bottom: 0.1 to 0.2 under it). Power loss: the Tr10x8 back-drives and the moving group descends onto the rail stops. | jackscrew | 45 |
| 11 | V-wheels on the stabilizer ring top (eccentric spacer, M5 x 45, nylock below) after the drill tubes and collar are lowered in; set preload with the spacer. | vwheel | 30 |
| 12 | Core stand: stand receiver on the stem, saddle halves (3 x M6 x 16 + washer each), saddle bars, holder, PTFE washer, wingnut, collet. | stand_receiver, stand_saddle, saddle_bar, holder, washer, wingnut, collet | 45 |

Minutes are planning estimates. Top-end assembly: release/topend/assembly_order.md.
