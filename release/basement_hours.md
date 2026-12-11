# Basement hours (Step 8.7.2)

Every operation with minutes. All minutes are ASSUMED working rates (stated once below); counts are DERIVED from the hole tables, the cut list and the assembly order. Printer machine hours are separate: they run unattended and are not Sean's hours.

## Rates

| Operation | Rate (ASSUMED) |
|---|---|
| hacksaw cut, small section (<= 40 x 12, rod, pipe, strip) | 4 min per cut |
| hacksaw cut, medium (110 x 35, 90 x 35, 70 x 20, 60 x 60, 60 x 50, 40 x 15, 6061 bar) | 10 min per cut; 14 mm Tr bar 10 |
| jigsaw in 6061: 12 mm | 5 min per 100 mm of cut |
| jigsaw in 6061: 20 mm | 8 min per 100 mm of cut |
| drill press hole up to D9 | 2 min each including mark, clamp and chamfer |
| drill press hole D10 to D29, or reamed | 4 min each |
| hand tap M2.5 to M6 / M8 | 3 / 4 min each |
| deburr and file per part | 3 min |
| layout (scribe, punch) per part type | 15 min first, 5 min each further piece |
| column holes through clamped guides | 6 min per hole plus 10 min set-up per column |
| mill, as stated per operation | set-up 15 min plus cutting |
| lathe, turn ends of a Tr14x3 bar | 40 min per bar |
| heat-set insert | 1.5 min each |
| print set-up and removal | 20 min per print job |
| assembly | per step, minutes in the Operations table |
| Sean's hours | 4 h per weekday, 8 h per weekend day (ASSUMED); printer 20 h per day (ASSUMED) |

## Operations

| Step | Process | Part | Operation | Qty | Min each | Total min | Phase |
|---|---|---|---|---|---|---|---|
|  | saw | cleat_block | cut 42 from 110 x 35 bar | 3 | 10 | 30 | S1 |
|  | saw | descent_arm | cut 160 from S235 flat 70 x 20 | 3 | 10 | 30 | S1 |
|  | saw | descent_post | cut 99 from 40 x 15 bar | 3 | 10 | 30 | S1 |
|  | saw | descent_pad | cut 15 from 40 x 12 bar | 3 | 4 | 12 | S1 |
|  | saw | loadcell_seat | cut 93 from S235 flat 80 x 35 | 3 | 10 | 30 | S1 |
|  | saw | loadcell_carrier | cut 85 from S235 flat 60 x 50 | 3 | 10 | 30 | S1 |
|  | saw | anchor_block | cut 59 from 6061 flat 50 x 25 | 3 | 10 | 30 | S1 |
|  | saw | top_guide | cut 104 from 6061 flat 60 x 50 | 3 | 10 | 30 | S1 |
|  | saw | anchor_cover | cut 59 from 6061 flat 50 x 8 | 3 | 5 | 15 | S1 |
|  | saw | roller_carrier | cut 59 | 3 | 4 | 12 | S1 |
|  | saw | strips and washer plates | 25 x 3 strips (9) and 40 x 3 plates (6) | 15 | 4 | 60 | S1 |
|  | saw | floor strip | 60 x 2 strips 952 and 644 | 2 | 5 | 10 | S1 |
|  | saw | link_pipe | cut 722, deburr the bore | 6 | 4 | 24 | S1 |
|  | saw | tower rods | M8 rod cut 300, file the ends | 6 | 4 | 24 | S1 |
|  | saw | jackscrew | cut Tr14x3 bar to 841.72 | 3 | 10 | 30 | S1 |
|  | saw | plywood | trim the panel to 914.4 square | 1 | 30 | 30 | S1 |
|  | layout | descent_arm | scribe and punch from the hole table | 1 | 25 | 25 | S2 |
|  | layout | descent_post | scribe and punch from the hole table | 1 | 25 | 25 | S2 |
|  | layout | loadcell_seat | scribe and punch from the hole table | 1 | 25 | 25 | S2 |
|  | layout | loadcell_carrier | scribe and punch from the hole table | 1 | 25 | 25 | S2 |
|  | layout | anchor_block | scribe and punch from the hole table | 1 | 25 | 25 | S2 |
|  | layout | top_guide | scribe and punch from the hole table | 1 | 25 | 25 | S2 |
|  | layout | cleat_block | scribe and punch from the hole table | 1 | 25 | 25 | S2 |
|  | layout | roller_carrier | scribe and punch from the hole table | 1 | 25 | 25 | S2 |
|  | layout | drill_ring | glue the tiled 1:1 template, punch 48 holes | 1 | 60 | 60 | S3 |
|  | layout | stabilizer_ring | glue the tiled 1:1 template, punch 36 holes | 1 | 50 | 50 | S3 |
|  | jigsaw | drill_ring | outline and opening, 2474 mm of cut (from the STEP outline) at 5 min per 100 mm | 1 | 124 | 124 | S3 |
|  | jigsaw | drill_ring | drill the pilot, change blades, finish to the line | 1 | 20 | 20 | S3 |
|  | deburr | drill_ring | file to the line, deburr the edges | 1 | 60 | 60 | S3 |
|  | jigsaw | stabilizer_ring | outline and opening, 1746 mm of cut (from the STEP outline) at 8 min per 100 mm | 1 | 140 | 140 | S3 |
|  | jigsaw | stabilizer_ring | drill the pilot, change blades, finish to the line | 1 | 20 | 20 | S3 |
|  | deburr | stabilizer_ring | file to the line, deburr the edges | 1 | 60 | 60 | S3 |
|  | drill | drill_ring | drill 48 holes D3.3 to D29 on the drill press | 48 | 2.5 | 120 | S3 |
|  | tap | drill_ring | tap M4 x 9 through 12 | 9 | 3 | 27 | S3 |
|  | drill | stabilizer_ring | drill 36 holes D5 to D5.8 | 36 | 2 | 72 | S3 |
|  | tap | stabilizer_ring | tap M6 x 6 through 20 | 6 | 3 | 18 | S3 |
|  | mill | descent_arm | mill the plate blank to the outline and the tongue (plate 20 only, no post), 3 plates | 3 | 90 | 270 | S4 |
|  | drill | descent_arm | drill keeper D6.6 and 2 x D6.6 post bolt holes | 9 | 2 | 18 | S4 |
|  | deburr | descent_arm | deburr | 3 | 10 | 30 | S4 |
|  | mill | descent_post | face both ends of the sawn bar square to 96.86 (set-up 15 plus cutting 5) | 3 | 20 | 60 | S4 |
|  | drill | descent_post | drill 4 x D5.0 on the drill press (2 bottom 14 deep, 2 top 12 deep) | 12 | 2 | 24 | S4 |
|  | tap | descent_post | tap 4 x M6 | 12 | 3 | 36 | S4 |
|  | deburr | descent_post | deburr | 3 | 5 | 15 | S4 |
|  | mill | cleat_block | face to 32.5, mill the pocket 20.2 x 17.5 x 42, square the ends | 3 | 45 | 135 | S2 |
|  | drill | cleat_block | 4 x D9 and the keeper D6.6 / D5.0 | 6 | 2.5 | 15 | S2 |
|  | tap | cleat_block | tap M6 keeper | 3 | 3 | 9 | S2 |
|  | deburr | cleat_block | deburr | 3 | 5 | 15 | S2 |
|  | drill | descent_pad | 2 x D6.6 and D11 counterbore | 6 | 3 | 18 | S2 |
|  | deburr | descent_pad | file the contact face flat | 3 | 8 | 24 | S2 |
|  | drill | strips and washer plates | 9 strips x 4 holes D9, 6 plates x 4 holes D4.5 (+ ring plates) | 60 | 1.5 | 90 | S2 |
|  | mill | loadcell_seat | mill the L from the blank | 3 | 60 | 180 | S2 |
|  | drill | loadcell_seat | 4 holes | 12 | 2.5 | 30 | S2 |
|  | mill | loadcell_carrier | mill the L-shaped carrier | 3 | 55 | 165 | S2 |
|  | drill | loadcell_carrier | 6 holes | 18 | 2 | 36 | S2 |
|  | mill | anchor_block | mill outline and cover | 3 | 50 | 150 | S2 |
|  | mill | anchor_block | bore D20 and D26 in one setup | 3 | 25 | 75 | S2 |
|  | drill | anchor_block | 12 small holes | 36 | 2 | 72 | S2 |
|  | tap | anchor_block | tap M3 x 4 and M4 x 8 per block | 36 | 2.5 | 90 | S2 |
|  | mill | top_guide | mill the block | 3 | 60 | 180 | S2 |
|  | mill | top_guide | bore D18 / D26 / D28 in one setup | 3 | 30 | 90 | S2 |
|  | drill | top_guide | 4 x D6.6 and 2 x D2.1 | 18 | 2 | 36 | S2 |
|  | tap | top_guide | tap M2.5 x 2 | 6 | 2 | 12 | S2 |
|  | drill | roller_carrier | D14.5, ream D15, 2 x D3.3 | 9 | 4 | 36 | S2 |
|  | tap | roller_carrier | tap M4 x 2 | 6 | 3 | 18 | S2 |
|  | deburr | small parts | deburr seat, carrier, anchor, guide, roller carrier | 15 | 3 | 45 | S2 |
|  | lathe | jackscrew | turn both ends D8 x 11 and D10 x 30 | 3 | 40 | 120 | S2 |
|  | drill | column | 6 holes D9 through the guides (cleat block, seat leg), a, b, c | 18 | 6 | 108 | S5 |
|  | drill | column | set-up and clamp per column, pilot pass | 3 | 10 | 30 | S5 |
|  | tap | column | tap M8 x 2 in the top cell bores | 6 | 4 | 24 | S5 |
|  | drill | plywood | match-drill 42 holes D6.6 with pilot check and D20 x 8 counterbore from the underside | 42 | 5.5 | 231 | S6 |
|  | insert | tower | heat-set 8 x M4, 4 x M6, 2 x M5 | 3 | 21 | 63 | P1 |
|  | insert | link_socket | heat-set 4 x M5 | 6 | 6 | 36 | P1 |
|  | insert | top_bracket, bottom_bracket | heat-set 4 + 6 M5 | 3 | 15 | 45 | P1 |
|  | print | all printed parts | set-up and removal per print job (jobs counted in print_list.md order: 3 saddles, 3 towers, 5 arc plates, 6 brackets, 2 socket plates, stand, holder, wingnut, 7 collets); taken from the day each job starts | 29 | 20 | 580 | PJ |
|  | print | slicer | slicer pass on foot_saddle, tower, collet before the first print | 1 | 180 | 180 | P0 |
| 1 | assembly | all | Lay out the parts against bom.md, print_list.md and the shop tables; mark columns a, b, c ... | 1 | 60 | 60 | A0 |
| 2 | assembly | t_crossbar | T-nuts into the crossbar slots from its two ends BEFORE anything covers a slot: top lines ... | 1 | 25 | 25 | A1 |
| 3 | assembly | t_stem | T-nuts into the stem from its free end y -518.5: top lines 12 (saddle c) + 8 (stand), bott... | 1 | 25 | 25 | A1 |
| 4 | assembly | t_stem | Set the stem against the crossbar centre and fit the two bought t_joint corner brackets (8... | 1 | 30 | 30 | A1 |
| 5 | assembly | all | Match-drill the plywood (drilling_templates.md, 42 holes) with the base turned bottom up o... | 1 | 60 | 60 | A1 |
| 6 | assembly | t_crossbar | Bolt the base to the plywood from below: 42 M6 x 25 with fender washers, snug. | 1 | 45 | 45 | A1 |
| 7 | assembly | foot_saddle | Bolt the three foot saddles on their rows (12 M6 x 22 each = 36, fender washers): a and b ... | 3 | 20 | 60 | A1 |
| 8 | assembly | stand_receiver | Bolt stand_receiver to the stem top (8 M6 x 22); screw the loadcell_box to the plywood bes... | 1 | 30 | 30 | A1 |
| 9 | assembly | column | Column prep on trestles: M4 drop-in T-nuts into the inboard rail slots (16 per rail, 32 pe... | 3 | 35 | 105 | A2 |
| 10 | assembly | tower | Tower on each column top: skirt bolts (6 M6 x 25) into the roll-in T-nuts, two M8 rods per... | 3 | 35 | 105 | A2 |
| 11 | assembly | rail | Rails: lift rail at t -15 and stabilizer rail at t +15, 16 M4 x 16 each into the drop-in T... | 6 | 25 | 150 | A2 |
| 12 | assembly | column | Stand the three columns in the saddles (60.6 socket on the 60 column; the socket gives no ... | 3 | 15 | 45 | A3 |
| 13 | assembly | tie_segment | Tie ring: nine printed arcs lapped on the towers, 6 laps M5 x 20 with nut under the lower ... | 1 | 90 | 90 | A3 |
| 14 | assembly | drill_ring | Ring group on trestles (before it goes on the columns): Dold nuts floated on 3 shoulder sc... | 1 | 240 | 240 | A4 |
| 15 | assembly | rail | Feed the ring group onto the rails from the bottom end: the six HGH15CA blocks go on the r... | 1 | 60 | 60 | A4 |
| 16 | assembly | descent_post | Arm post on the bench, before the arm goes on the column: set the post bottom face on the ... | 3 | 15 | 45 | A5 |
| 17 | assembly | cleat_block | Cleat block on each column (shop-drilled through the block): four M8 x 110 per column (12 ... | 3 | 40 | 120 | A5 |
| 18 | assembly | loadcell_seat | Load-cell seat on the column flank (6 M8 x 80 in all, strip 25 x 3 x 90, snug 2 N m), load... | 3 | 30 | 90 | A5 |
| 19 | assembly | anchor_block | Lift stack per column: anchor block and cover on the carrier (12 M4 x 12), motor on 12 M3 ... | 3 | 75 | 225 | A6 |
| 20 | assembly | descent_pad | Descent pads on the arm posts, which are already bolted to the plates (6 M6 x 16 in all); ... | 3 | 30 | 90 | A5 |
| 21 | assembly | holder | Core stand: stand_receiver is bolted (step 8); fit holder (4 M6 x 16), one collet (d 100 f... | 1 | 45 | 45 | A7 |
| 22 | assembly | loadcell_box | Load-cell cable route: from each cell the lead runs outboard to the drop line at s 340 (st... | 1 | 60 | 60 | A8 |
| 23 | assembly | loadcell_box | Mount the enable lamp (16 mm hole) in the cell box and the isolator beside it. Wire the 3 ... | 1 | 60 | 60 | A8 |
| 24 | assembly | liftmotor | First powered check of the three lift motors: from here on, before any hand goes under the... | 1 | 30 | 30 | A8 |
| 25 | assembly | all | Dry run of the load and unload sequence below with no core, ring travelled from the parkin... | 1 | 30 | 30 | A8 |

## Totals

| Process | Hours |
|---|---|
| assembly | 32.08 |
| deburr | 4.15 |
| drill | 15.60 |
| insert | 2.40 |
| jigsaw | 5.07 |
| lathe | 2.00 |
| layout | 5.17 |
| mill | 21.75 |
| print | 12.67 |
| saw | 7.12 |
| tap | 3.90 |
| grand total | 111.90 |
| printer machine hours (separate, not in the grand total) | 297.0 |

Sean's hands: 111.9 h. Printer: 297.0 h planned (242.1 h with one collet size).

Three longest hand jobs (by part, all processes): anchor_block 7.4 h; drill_ring 6.9 h; descent_arm 6.2 h.

## Day plan

Start on a Monday: day 1 to 5 weekdays at 4 h, days 6 and 7 at 8 h (ASSUMED). Print jobs run in the order of print_list.md at 20 h per day on the printer. A phase waits for the print group it needs (cumulative completion day in the Printer column).

| Day | Hours available | Sean's work (phase, hours) | Printer |
|---|---|---|---|
| 1 | 3.0 | P0 3.0 h; print set-up 1.0 h | foot_saddle x3 |
| 2 | 4.0 | S1 4.0 h | foot_saddle x3 |
| 3 | 4.0 | S1 3.1 h; S2 0.9 h | foot_saddle x3 |
| 4 | 3.0 | S2 3.0 h; print set-up 1.0 h | foot_saddle x3; tower x3 |
| 5 | 4.0 | S2 4.0 h | tower x3 |
| 6 | 6.3 | S2 6.3 h; print set-up 1.7 h | tower x3; tie_segment x9 |
| 7 | 6.0 | S2 6.0 h; print set-up 2.0 h | tie_segment x9; top_bracket x3, bottom_bracket x3 |
| 8 | 3.3 | S2 3.3 h; print set-up 0.7 h | top_bracket x3, bottom_bracket x3; link_socket x6 |
| 9 | 3.7 | S2 3.7 h; print set-up 0.3 h | link_socket x6; stand_receiver x1 |
| 10 | 4.0 | S2 3.5 h; S3 0.5 h | stand_receiver x1 |
| 11 | 3.3 | S3 3.3 h; print set-up 0.7 h | stand_receiver x1; holder x1; wingnut x1 |
| 12 | 3.7 | S3 3.7 h; print set-up 0.3 h | wingnut x1; collet x1 |
| 13 | 6.0 | S3 5.3 h; S4 0.7 h; print set-up 2.0 h | collet x1; collet x6 |
| 14 | 8.0 | S4 6.9 h; P1 1.1 h | collet x6 |
| 15 | 4.0 | P1 1.3 h; S6 2.7 h | collet x6 |
| 16 | 4.0 | S6 1.1 h; A0 1.0 h; A1 1.9 h | - |
| 17 | 4.0 | A1 2.7 h; S5 1.3 h | - |
| 18 | 4.0 | A2 4.0 h | - |
| 19 | 4.0 | A2 2.0 h; S5 1.4 h | - |
| 20 | 8.0 | A3 2.2 h | - |
| 21 | 8.0 | A4 5.0 h | - |
| 22 | 4.0 | A5 4.0 h | - |
| 23 | 4.0 | A5 1.8 h | - |
| 24 | 4.0 | A6 3.8 h | - |
| 25 | 4.0 | A7 0.8 h | - |
| 26 | 4.0 | A8 3.0 h | - |

Phases: P0 Slicer pass and print set-up; S1 Saw cuts; S2 Cleat blocks, pads, small machined parts, lathe; S3 Rings: jigsaw, drill, tap; S4 Arms (mill); P1 Heat-set inserts; S6 Plywood match-drill; A0 Lay out; A1 Base build; A2 Column prep, towers, rails; S5 Column drilling through guides; A3 Stand columns, tie ring; A4 Ring group, feed up the rails; A5 Arms, cleats, load-cell seats, pads; A6 Lift stack; A7 Core stand; A8 Cables, lamp and drivers, dry run.

Hands finish on day 26; the printer (all seven collets) finishes on day 15; one collet size on day 13. Days waiting on prints: 0.
