## Corrections to the brief

Tags: MEASURED (read from a file or a run at this step, 2026-12-10), DERIVED (arithmetic on those), DECLARED (ruling, Design Note, standard, brief). Sources: `release/*.md` as the consolidation left them, `research/sean/jig_test_plan.md` (plan, 148 rows), `step8.75_se_plan_revision2.md`, `step8.75_se_outline_validation.md`, gameplan Design Notes 63 (n) to (s), `params.yaml`.

| # | Statement in the brief or the previous outline | Reading | Tag |
|---|---|---|---|
| 1 | Brief: rows "O, T and K"; previous outline: O-01 to O-27, T-01 to T-14 | The revised plan has 12 live O rows (O-01, 04, 08, 10, 13, 14, 15, 16, 17, 21, 24, 25), 11 live T rows (T-01 to T-05, 08, 09, 11 to 14) and 13 K rows. Retired under DN 63 (q): O-02, 05, 06, 07, 09, 11, 12, 18, 19, 20, 22, 23, 26, 27, T-06, T-07. Merged: O-03 into O-01, T-10 into T-09, O-28 into O-08. K-07 and K-08 test `bom_stock_allocation.md` and `bom_purchased.md`, which are not release text, so they carry no outline line | MEASURED |
| 2 | Brief: "S-1 to S-5 and OPEN-1, OPEN-2 are ruled", with the five questions numbered (3) capture margin, (4) tower height | DN 63 (n) numbers them S-3 tower, S-4 capture. Every item is ruled: anchor gap and jackscrew gaps accepted as built, tower 299.0, capture room 505.00, N5 re-rolled to 1832.41; OPEN-1 resolved to the wood blocks by DN 63 (p), OPEN-2 to the BOM electrics by DN 63 (p). No PENDING tag remains. OPEN-A, OPEN-B and OPEN-6 are answered (section 10); no tag remains | DECLARED |
| 3 | Previous outline correction 5 and G8: tower table reads 300.0 until the rebuild | `print_list.md` line 18 reads 299.0; `tower.height_total` 299.0 (`params.yaml` line 937). The re-read clause is deleted | MEASURED |
| 4 | Previous outline: print plan 297.1; validation: 297.7 | `print_list.md` lines 21 and 41, `basement_hours.md` lines 145 and 147 and `step8_print_time.json` read 297.0 h, margin 3.0 h. `print_list.md` lines 3 and 25 still read "plan 297.6 h" and "compare the running total with 297.6" (release text the writing wave corrects) | MEASURED |
| 5 | Previous outline: lead screw cut to 836.72 | `jackscrew.bar_length` 841.72 (`params.yaml` line 755; `cut_list.md` line 29; `basement_hours.md` line 44). `bom.md` line 52 still reads "buy with machined ends if offered", which T-14 fires on | MEASURED |
| 6 | Previous outline: isolator, lockout tag, drivers and supply "[OPEN-2]", trestles and tommy bar in a tools table | `bom.md` holds none of the four electrics (grep isolator, lockout, driver: 0 hits; 'supply' 1 hit (line 58, the supply lead in the cell box note, not a 24 V supply row); the cell box row holds the D16 lamp only). DN 63 (p) puts three bought items in the BOM (24 V supply for 3 x 2.0 A, 2-pole isolator with lockout hasp, lockout tag) and lists Sean's three step-stick drivers as on hand, Vref 0.75 V, buy 0. DN 63 (q) retires the tool list (O-09, O-13 tools) and says no special tool appears; no outline line names trestles, a tommy bar, a feeler set or a straightedge | DECLARED |
| 7 | Previous outline GL30: "the mesh is the zone under the drill ring and around the lead screws"; GL31: "the hood is the cover over a motor" | The mesh is the drill ring's bevel gear meshing with the drive pinions (validation Corrections 8; DN 55 (8)). The hood is a layout envelope in the top-end design that is dropped (gameplan note, 2026-12-10); no built part is a hood. TM3 defines the mesh; the tie ring line says "bridge arcs outboard of the drive motors" | DERIVED |
| 8 | Brief: "the ring group set down on three wood blocks while it is assembled"; plan O-08: blocks from the six blocks going onto the rails until the lead screws engage | Both windows are stated (ST4, CN3), with "wood block" for the three blocks the ring group rests on and "rail block" for the HGH15CA carriage. DN 63 (q) requires no assembly fixture or prop design, so no height is specified; the release feeds the group up the rails from their bottom end (`assembly_order.md` header), so it is built on the bench and set down on the wood blocks | DECLARED, MEASURED |
| 9 | Brief: both lobe radii (262 and 265.04) | The plan carries both (plan Corrections row 8: 262 on the lobe axis, 265.04 at the corners, bbox 493.8 x 492.0). `ring.lobe_r_out` and `ring.lobe_half_width` are not leaves of `params.yaml` (grep lobe: 0 hits under ring); the tie plate source text states "lobes to r 262" (`frame_upper.tie_plate_r_in`). 265.04 is derived, 262 is measured from the bbox | DERIVED |
| 10 | Brief: ring-to-boss 11.0 | No leaf holds it. `top_guide.stop_face_z` 1821.50 and the sweep give 11.00 at top_stop; Detail 8.6.2 reads 10.00 (older figure; DN 63 (p)) | DERIVED |
| 11 | Previous outline L2 and OPEN-6: "ring at park (+125)" in `assembly_order.md` | The plan pins load at +125 and park at +130.16 (`step8_sweep.json` `dz_range`; DN 63 (h)). Loading is at the parking position: `upper.park_z` (params line 36, install rule collar top + core length - `upper.bore_feed`) and `upper.bore_feed` (line 42, "core top inside the drill bore at park") feed the core into the bore at park, 130.16 above the start position (`upper.park_stroke` 630.16 less `upper.travel_max` 500). The +125 is Quinn's load-pose label; `assembly_order.md` line 41 (L2) still prints '(+125)', and the writing wave replaces it with the parking position; L2 and TM8 say parking position. `step8_sweep.json` `dz_range` reads [-500, 135.16] (135.16 is the top stop) | MEASURED, DERIVED |
| 12 | Brief: the top end (support boxes, shafts, bushings, couplings) is "in Quinn's release" | Appendix A bans persona names in release text, so the outline sentence says "the top-end release" and names Quinn in the bracket only. `bom.md` also carries 3 lift-motor shaft couplings (5 to 8 mm, 20 long); the 6 jaw couplings in Quinn's note belong to the drill-ring drive. The writer keeps the two sets apart | DECLARED |
| 13 | Previous outline: hours 110.4, day 25 | Unchanged and re-read: `basement_hours.md` lines 147 and 185 read 110.4 h hands finishing on day 25, printer 297.0 h finishing on day 15, 0 days waiting on prints | MEASURED |
| 14 | Previous outline: 41 plan rows, 10 cold-read questions | 34 live rows in scope (12 O, 11 T, 11 K) and the 7 questions of Appendix B after DN 63 (q). The pad, cable-route, template and ring-derivation questions retired with their rows | MEASURED |
| 15 | Brief: "`release/workorder.md`" | The file is `workorder.md` at the repo root; `release/` holds no such file (ls release; find: one hit, `./workorder.md`). It is one paragraph, the product statement; R1 words that statement and carries no SBIR term | MEASURED |
| 16 | Brief: "T-nut count 108 total, of which 6 go in the column slots; give the split with its source line" | `bom.md` line 108 holds the split: 36 saddle + 42 plywood + 8 stand + 16 t_joint + 6 tower skirt = 108; the previous "58 in the crossbar, 44 in the stem" is in no file and is deleted. FC2 and CN2 carry 102 (36 + 42 + 8 + 16) and 6 | MEASURED, DERIVED |
| 17 | Re-check: `bom.md` has a shim row | `bom.md` has none (grep shim: 0 hits); `params.yaml` line 663 `descent.shim_set` [0.1, 0.2, 0.5] DECLARED. FC5 names the shim set and states that the writing wave adds a shim stock row | MEASURED |
| 18 | Fact-Checker Job 3 UNVERIFIED items | FC2 to FC7 counts, TM8, ST4 170.99, T10 1000 mm, correction row 10 and the line count graded in `step8.75_engineer_outline_r3.md` section 2; one FC6 defect fixed (3 lift nuts counted at FC4 and FC6) | MEASURED |

## Outline

Lines are topic sentences. Brackets hold the table, plan row or params key a number comes from, for the Fact-Checker, and come out in the prose. A part is written by its plain name. No tag marks an open item (section 10). Line ids: R read first, TM terms the kept rows use, ST stage topic sentence, FC count line for one stage, CN order constraint, L and U load and unload, T table, X maintainers.

### 1. Read this first

R1. This release builds a vertical test jig that holds a core upright while a drill ring and a stabilizer ring ride up and down three columns on three lead screws [`workorder.md` (repo root); `bom.md` Built parts].
R2. The drive top end (support boxes, stub shafts, bushings and couplings) is in the top-end release, and any extra holes on the drill ring will be listed in the top-end release's drilling templates once that file exists [Quinn's Step 12.6; gameplan note 2026-12-10; `release/topend/` holds no `drilling_templates.md` today].
R3. The shop is one basement with ordinary shop items (hacksaw, drill press, jigsaw, mill, lathe, hand taps and hand tools), and two people handle the heavy pieces by hand [`basement_hours.md` Rates; DN 62 (a); DN 63 (q)].
R4. The jig needs no welding and no outside service: every cut, hole, thread and turned end is made in the shop, and every other part is bought or on hand as the bill of materials lists it [`weld_list.md`; `bom.md`; DN 62 (a)].
R5. The build takes 110.4 hours of your own work, finishing on day 25 of a 30 day month, and 297.0 printer hours, 3.0 hours under the 300 hour cap, finishing on day 15 [`basement_hours.md` Totals and Day plan; `print_list.md` Plan total].
R6. The printer is one CF-PC machine with a 300 mm bed per axis that prints 37 parts in 10 jobs, and a slicer pass on the foot saddle, tower and collet comes before the first print [`print_list.md` Print order; `params.yaml` printed.envelope_max].
R7. The assembly order has eight named stages (Lay out, Base, Columns, Ring group, Arms and load cells, Lift stack, Core stand, Cables and dry run), and the day plan uses the same names [`basement_hours.md` Day plan].
R8. Each number in the steps is worked out from the model or is a working value to confirm at the bench, one gloss says which, and an Open items table lists each working value with what closes it [`bom.md`; plan K-12, K-13].
R9. The tables are generated from the design and checked by a script, and a disagreement between two tables is reported to the maintainers [`release_check.py`; plan T-01].
R10. No park pin, park block, flag, gear guard or floor anchor is fitted to the finished jig, and the rule that the drivers are locked out before any hand reaches into the mesh takes the place of the gear guards [`params.yaml` upper.park_lock; DN 55 (7), (8); plan O-16].

### 2. Terms the kept rows use

TM1. The drill ring is the 12 mm aluminium plate ring that carries the drill drive and rides the lift rails, and the stabilizer ring is the 20 mm aluminium plate ring below it [`bom.md` drill_ring and stabilizer_ring rows].
TM2. The ring group is the drill ring, stabilizer ring, top brackets, bottom brackets, roller carriers, link sockets and link pipes joined as one unit [`bom.md` Built parts].
TM3. The mesh is the bevel gear of the drill ring meshing with its drive pinions, the place the lockout rule protects [DN 55 (8); validation Corrections 8].
TM4. The drivers are the three step-stick motor drivers that run the lift motors, the supply is the 24 V DC source for them, the isolator is the 2-pole switch that cuts that supply, and the lockout tag hangs on the isolator's hasp [DN 63 (p); plan K-17].
TM5. The enable lamp is the 16 mm lamp in the cell box that lights while the drivers are powered [`loadcell.lamp_hole_d` params line 804; DN 55 (7)].
TM6. To lock out is to open the isolator, hang the tag on its hasp and see the enable lamp OFF [plan O-15; DN 63 (p)].
TM7. A rail block is a HIWIN HGH15CA carriage on a rail, and a wood block is a cut block of wood that carries the ring group while the lead screws are not engaged, one per column [`bom.md` Bought; DN 63 (p); plan O-08].
TM8. The start position, parking position and capture end are three ring heights: parking is 130.16 mm above the start position, the capture end is 500 mm below it, and the capture room is 505.00 mm [`upper.park_z` params line 36; `upper.park_stroke` line 37; `upper.travel_max` line 32; `guide.capture_margin` line 723].
TM9. Coplanar means the three descent pad faces lie in one plane within 0.05 mm [`descent.pad_coplanar_tol`].
TM10. Outboard is away from the jig axis, the far flank is the column face away from the arm, and the bottom end of a rail is its factory end at the column foot [`assembly_order.md` step 11 and step 17; `bom.md` line 95; `drilling_templates.md` Members].

### 3. Assembly stages

ST1. The Lay out stage sorts every part against the bill of materials and the print list and marks columns a, b and c and the plywood corner, because the hole patterns differ in sign on the three columns and the columns are not interchangeable [`bom.md`; `print_list.md` order 0; plan A-13].
ST2. The Base stage builds the T from the crossbar and stem with its two corner brackets, match-drills the 42 plywood holes through the assembled base, bolts the plywood on, and then sets the three foot saddles, the stand receiver and the cell box beside foot c, because every later stage stands on the plywood and the saddles [`drilling_templates.md` Members; `params.yaml` base.plywood_bolts].
ST3. The Columns stage preps each column with its drop-in T-nuts, fits a 299.0 mm tower on each column top and a lift rail and a stabilizer rail on each column face, stands the three columns in the saddles and ties the towers together with the nine arcs of the tie ring, with the bridge arcs outboard of the drive motors, because the rails and towers cover those slots and the tie ring holds the column tops in position [`tower.height_total`; `print_list.md` tower row; `bom.md`].
ST4. The Ring group stage builds the ring group (drill ring, stabilizer ring, top and bottom brackets, roller carriers, link sockets and link pipes) on the bench, feeds it up the rails from their bottom end and lowers it onto three wood blocks, one per column, because the drill ring reaches 262 mm from the jig axis on its lobe axis and 265.04 mm at the lobe corners while the arms start 170.99 mm out, so the group goes on the rails before any arm is fitted [plan Corrections row 8; `parts_cache/step8/drill_ring.json` bbox y max 262.0; `parts_cache/step8/descent_post.json` instance c bbox y max -170.99; `assembly_order.md` header and steps 15 to 18; DN 63 (p), (q)].
ST5. The Arms and load cells stage fits on each column the arm post, cleat block, arm and keeper, the descent pad shimmed coplanar to 0.05 mm with the other two, and the load-cell seat, carrier and cell, because the arms and cells stand clear of the ring group only after it is on the rails [`descent.pad_coplanar_tol`; DN 63 (r); `bom.md`].
ST6. The Lift stack stage fits on each column the anchor block and its cover, the lift motor on standoffs, the coupling, the lead screw cut to 841.72 mm through the lift nut with its locknut, the top guide and the home switch, so that the lead screws engage the ring and the self-locking screws take over from the wood blocks [`jackscrew.bar_length`; `guide.capture_margin`; DN 55 (7); DN 63 (o)].
ST7. The Core stand stage fits the holder, one collet at diameter 100 mm, the PTFE washer and the wingnut on the stand receiver and fits the other six collets as they are printed, each collet keeping a top wall of at least 2.0 mm [`collet.top_wall_floor`; `print_list.md` orders 7 to 10].
ST8. The Cables and dry run stage runs the three cell leads and the supply to the cell box through one gland, wires the three drivers, the supply, the isolator and the enable lamp, and then runs the ring with no core from the parking position to the capture end, because the dry run needs the lift stack, pads, cable route and lamp in place and checks that the lamp is dark with the drivers off [plan O-17, O-21; DN 63 (p)].

### 4. Fastener counts per stage

FC1. The Lay out stage places no fastener, and the counts to lay out equal the bill of materials fastener Qty column; spares are bought on top [`bom.md` Fasteners; plan O-10].
FC2. The Base stage places 102 roll-in T-nuts first (36 for the foot saddles, 42 for the plywood, 8 for the stand receiver, 16 for the corner brackets), 16 M6 x 16 in the two corner brackets, 42 M6 x 25 plywood bolts, 44 M6 x 22 bolts (36 in the foot saddles, 8 in the stand receiver), 86 M6 fender washers under the saddle, plywood and stand bolt heads, and 4 wood screws #6 x 3/4 on the cell box [`bom.md` Fasteners, roll-in T-nut row line 108: 36 + 42 + 8 + 16 + 6 = 108, less the 6 tower skirt nuts placed at the Columns stage].
FC3. The Columns stage places 96 M4 drop-in T-nuts (32 per column) and 6 M6 roll-in T-nuts (2 per column) first, then 6 M6 x 25 tower skirt bolts, 6 M8 rods with 6 M8 nuts and washers, 24 M4, 6 M5 and 12 M6 heat-set inserts, 120 M4 x 16 rail screws (96 into drop-in nuts, 24 into tower inserts), 12 M5 x 20 tie-arc screws and 6 M5 nuts [`bom.md` Fasteners and inserts; plan K-10, K-11].
FC4. The Ring group stage presses in 24 M5 heat-set inserts in the link sockets, 12 in the top brackets and 18 in the bottom brackets, then places 9 shoulder screws 5 x 12 (M4 thread) holding 3 lift nuts, 3 track rollers tightened to 22 N m, 12 M5 x 20 and 12 M5 x 30 on the link sockets, 12 M5 x 25 on the top brackets, 18 M5 x 30 on the bottom brackets, 12 M5 x 50 cross pins with nylock nuts, and 24 M4 x 16 in the rail block flanges [`bom.md` Fasteners; plan K-10].
FC5. The Arms and load cells stage places 6 M6 x 30 in the arm posts, 6 M6 x 16 in the pads with the 0.1, 0.2 and 0.5 mm steel shim set, 12 M8 x 110 with 12 M8 nuts and 12 D16 washers on the cleat blocks, 3 M6 x 100 keepers, 6 M8 x 80 with 6 fender washers 24 x 2 on the seat clamps, 12 M4 x 20 on the carriers and 12 M6 cell bolts cut to the cell at the bench [`bom.md` Fasteners; `params.yaml` descent.shim_set; `bom.md` has no shim row (grep shim: 0 hits), so the writing wave adds a shim stock row].
FC6. The Lift stack stage places 12 M4 x 12 on the anchor covers, 12 M3 x 36 standoffs with 24 M3 x 8 screws, 3 couplings, 3 M10 x 0.75 locknuts, 9 bearings (2 per anchor block, 1 per top guide), grease, 12 M6 x 55 on the top guides and 6 M2.5 x 8 on the 3 home switches, the 3 lift nuts having gone on at the Ring group stage [`bom.md` Fasteners and Bought, bearing row working value].
FC7. The Core stand stage places 4 M6 x 16 holding the holder to the stand receiver [`bom.md` Fasteners].
FC8. The Cables and dry run stage places 1 M20 gland with 3 cell leads and 1 supply lead, the 3 on-hand drivers set to Vref 0.75 V, the 24 V supply sized for 3 x 2.0 A, 1 isolator and 1 lockout tag, and the dry run travels 630.16 mm from the parking position to the capture end [DN 63 (p); `guide.stroke` params line 726; plan K-17, O-21].

### 5. Order constraints

CN1. From the first powered check of the lift stack on, before any hand goes under the drill ring or into the mesh, the drivers are locked out at the isolator and tagged and the enable lamp reads OFF [plan O-15; DN 55 (7); DN 63 (q)].
CN2. The T-nuts go into each slot before the part that covers it: 102 roll-in nuts in the crossbar and stem before the stem is set and before any saddle, plywood, corner bracket or stand receiver, and 6 roll-in and 96 drop-in nuts in the column slots before the tower skirts and rails; the step table carries a Covers and Needs column that lists each slot line, the step that fills it and the steps that cover it [`bom.md` roll-in T-nut 108 (line 108 split), M4 drop-in T-nut 96; plan O-04, K-11; DN 63 (q)].
CN3. From the moment the six rail blocks are on the rails until the lead screws engage, the ring group rests on three wood blocks, one per column, no step lifts it off them, and the wood blocks come out when the lead screws carry the ring [DN 63 (p), (q); plan O-08].

### 6. Load and unload

L0. The self-locking lead screws hold the ring where it is left, the enable lamp shows that the drivers are powered, and no park pin, park block, flag or gear guard is fitted to the finished jig [`params.yaml` upper.park_lock; DN 55 (7)].
L1. Before any hand goes under the drill ring or into the mesh, the drivers are locked out at the isolator and tagged, and the enable lamp reads OFF [plan O-15; Appendix B Q6].
L2. With the ring at its parking position and the wingnut backed off, set the collet for the core diameter on the stand, slide the core in with no interference, and feed its top up into the drill bore [`upper.park_z` params line 36; `upper.bore_feed` line 42; plan C-08].
L3. Tighten the wingnut by hand, then clear hands, tools and cables from the mesh and the ring before anything else happens [plan O-15].
L4. Only after hands are clear, restore power, confirm the enable lamp is ON, and then command the lift [plan O-15].
U1. To unload, park the ring, command stop, lock out the drivers and confirm the enable lamp is OFF before any reach under the ring or into the mesh [plan O-15].
U2. With the lockout in place, back the wingnut off, lift the core out and swap or remove the collet, and restore power only when hands are clear [plan O-15].

### 7. Tables

T1. The bill of materials lists 31 built parts with a count and a stock or standard for each, and its fastener rows, filament, T-nut packs and stock agree with the cut list, the print list and the stage counts, with no extrusion, floor anchor or steel plate under the core bought [`bom.md`; plan K-06, K-09, K-10, K-11, K-15].
T2. The bill of materials lists the 24 V DC supply sized for 3 x 2.0 A, the 2-pole DC isolator with a lockout hasp and the lockout tag as bought rows, each with a model or standard and a buy count, and lists the three step-stick drivers (Vref 0.75 V) as on hand with buy 0 [DN 63 (p); plan K-17, O-13].
T3. Six HGR15 rails of 1200 mm uncut and six HGH15CA rail blocks with two spare are all owned (two rails ordered 2026-12-08), none left to buy [`bom.md` Bought, lines 48 and 49; plan K-04; Appendix B Q3].
T4. Every Bought row names its status (a declared standard or SKU, a working value with its open item named, or the user's own), and an Open items table says what closes each working value and where [plan K-12, K-13].
T5. The cut list gives every saw cut and uses the 30-6060 pieces on hand whole (three 1540 mm columns, one 952 mm crossbar, one 644 mm stem) with none cut, mitred or bought, covers every other cut with the stock to buy, and cuts the lead screw bar to 841.72 mm [`cut_list.md`; plan K-01, K-03, T-13].
T6. The print list gives orientation and order for 37 printed parts and agrees with the bill of materials on counts, with the hours table on 297.0 hours and with the 300 mm bed on part size, and the printed share reads 50.7 % (37 of 73 shop-made pieces) in the release text [`print_list.md`; `bom.md`; plan T-12].
T7. The drilling templates give a row with datum and method for every drilled or machined shop-made part, agree with the model's hole diameters in both directions, and list 42 plywood holes [`drilling_templates.md`; plan T-02, T-03, T-04, T-05].
T8. The weld list states no welds [`weld_list.md`; plan T-08].
T9. The hours table sums its operations to 110.4 hours, has an hours row for every assembly step, and its day plan ends on day 25 with the printer done on day 15 and no day spent waiting on a print [`basement_hours.md`; plan T-09, T-11, T-12].
T10. No table asks for vendor machining or any outside service, and the lead screw bar is bought plain at 1000 mm and turned in the shop [plan T-14; `bom.md` Bought].

### 8. Maintainer lines (not release text)

X1. The writing wave replaces each internal code in the release with its plain name, and the scan finds no Appendix A code outside the allowlist [plan Appendix A; section 11].
X2. Two cold readers with only the release answer the seven questions of Appendix B, six right with the lockout question right, the copy without the answers to Q5 to Q7 fails those three, and the copy with 1450 for 1540 is reported as 1450 [plan O-24, O-25, Appendix B].

## 9. Coverage

Live rows the release text must satisfy: 12 O, 11 T, 11 K (K-07 and K-08 test other files). Plan rows retired under DN 63 (q) are listed in the r2 file, not here.

### Plan rows

| Plan row | Outline line(s) | How |
|---|---|---|
| O-01 | ST1 to ST8, FC1 to FC8, R7 | each of the 31 built parts is named in a stage line (part table in the check log); step numbers stay unique in the rewrite |
| O-04 | CN2, FC2, FC3 | slot ledger, nuts before covering parts (102 crossbar and stem, 6 + 96 column), the Covers and Needs column |
| O-08 | CN3, ST4, TM7 | wood blocks (not the rail blocks), one per column, until the lead screws engage |
| O-10 | FC1 to FC8 | count x size per stage, equal to the bill of materials Qty; spares are bought on top |
| O-13 | T2, TM4 | isolator, tag, supply in the bill of materials, drivers on hand |
| O-14 | CN2, CN1, L1, ST5, ST2, TM9, TM10 | required phrases: before the stem is set, locked out, enable lamp, coplanar, box beside foot c, bottom end |
| O-15 | CN1, L0 to L4, U1, U2, TM6 | lockout state machine |
| O-16 | R10, L0 | no park pin, park block, flag, gear guard or floor anchor |
| O-17 | ST8, TM5, T2 | lamp mounted and wired before the dry run |
| O-21 | ST8, FC8 | dry run after the lift stack, pads, cable route and lamp |
| O-24 | X2 | cold read, 7 questions |
| O-25 | X2 | cold-read controls |
| T-01 | R9, T1 | script check of the tables |
| T-02 | T7 | each drilled member has a row |
| T-03 | T7 | hole diameters in the table |
| T-04 | T7 | reverse diameter check |
| T-05 | ST2, T7 | 42 plywood rows |
| T-08 | R4, T8 | no welds |
| T-09 | T9 | hours sum and an hours row per step |
| T-11 | R5, T9 | day plan within 30 days |
| T-12 | R5, R6, T6, T9 | printer days |
| T-13 | T5 | stock covers cuts |
| T-14 | R4, T10 | no outside service |
| K-01 | T5 | 30-6060 whole and within stock |
| K-03 | T5 | no mitre or cut-to on 30-6060 |
| K-04 | T3 | rails 6, spares 0 |
| K-06 | T1 | no extrusion, floor anchor or plate bought |
| K-09 | T1 | every built part has a bill of materials row |
| K-10 | FC2 to FC6, T1 | fastener counts equal the bill of materials rows |
| K-11 | CN2, FC2, FC3, T1 | 108 T-nuts, 10 packs of 12 |
| K-12 | R8, T4 | status on every Bought row |
| K-13 | R8, T4 | open items table |
| K-15 | T1 | filament 10 spools of 0.8 kg cover 7.43 kg |
| K-17 | T2, TM4, FC8 | the four electrics |

### Cold-read questions (Appendix B)

| Q | Question (short) | Outline line | Answer facts |
|---|---|---|---|
| Q1 | hours and finish day | R5 | 110.4, 297.0, day 25 |
| Q2 | 30-6060 pieces | T5 | 3 x 1540, 952, 644, none cut or bought |
| Q3 | rails and rail blocks | T3 | 6; 6 and 2; none bought |
| Q4 | welding or outside machining | R4, T10 | none; no outside service |
| Q5 | T-nuts, stem, crossbar order | CN2 | nuts before stem; joints cover slots |
| Q6 | before hands under the ring | L1 | locked out; lamp OFF |
| Q7 | what holds the ring group | CN3 | three wood blocks; one per column; until the lead screws engage |

Coverage check and zero control: `D:/Unleashed Robotics/_scratch/cutjig/m875_w8_outline/coverage.py`; result in section 12.

## 10. Open items

Ruled and closed (no tag): S-1 anchor gap and S-2 jackscrew gaps (accepted as built; no builder action, no outline line), S-3 tower 299.0 (ST3), S-4 capture room 505.00 and lift rails 5 mm above the stabilizer rails (TM8, ST6), S-5 N5 1832.41 (no release text carries it; grep of `release/*.md`: 0 hits), OPEN-1 (wood blocks, CN3), OPEN-2 (electrics in the bill of materials, T2), OPEN-3 (tool list retired, DN 63 (q)), OPEN-4 (mesh defined in TM3, hood dropped), OPEN-5 (no entry existed), OPEN-7 (cable route retired with O-18).

Answered at this round (tag removed):

- OPEN-A (R1): `workorder.md` (repo root) is one paragraph, the product statement; R1 carries no SBIR term and no kept plan row tests R1. The writer words R1 from that paragraph.
- OPEN-B (ST4, CN3): DN 63 (q) requires no assembly fixture, prop design or special tool, and Appendix B Q7 asks for three wood blocks, one per column, until the lead screws engage, with no height. The release feeds the ring group up the rails from the bottom end (`assembly_order.md` header), so it is built on the bench and set down on the wood blocks (ST4).
- OPEN-6 (L2, TM8): the loader sets the ring at the parking position. `upper.park_z` (params line 36) and `upper.bore_feed` (line 42) feed the core into the bore at park, 130.16 mm above the start position. The +125 is Quinn's load-pose label; `assembly_order.md` line 41 (L2) still prints '(+125)', and the writing wave replaces it with the parking position.

Still open: none.

Carried to the writing wave: the list is in `step8.75_engineer_outline_r3.md` section 4.

## 11. Internal codes found in the current release text, with the plain replacement

Scan: `D:/Unleashed Robotics/_scratch/cutjig/m875_w8_outline/scan.py` (Appendix A patterns, counts by file, before the allowlist; hole labels in `drilling_templates.md` stay by the allowlist). Counts re-read at this step.

| Code class | Found (file: count) | Plain replacement |
|---|---|---|
| Phase codes A0 to A6 | assembly_order 25, basement_hours 41, drilling_templates 10 | the eight stage names of R7 |
| Phase codes S1 to S6, P0, P1 | assembly_order 1, basement_hours 105, drilling_templates 10 | the shop-work names: saw cuts, small machined parts, rings, arms, plywood match-drill, column drilling, heat-set inserts, slicer pass |
| Design Note and ruling numbers | assembly_order 1, bom 6 DN and 6 ruling, cut_list 1 ruling, weld_list 1 DN and 1 ruling | delete; state the fact in one plain clause |
| Step gate codes "Step 8.7" | every file title | delete from titles |
| Params keys | assembly_order 1, bom 34, drilling_templates 1, print_list 1, weld_list 1 | delete the key; keep the value and a plain source |
| Status words DERIVED, ASSUMED, MEASURED, DECLARED | assembly_order 3, basement_hours 6, bom 34, cut_list 1, drilling_templates 2, print_list 8, weld_list 1 | "worked out from the model", "a working value; confirm at the bench", "set by the design"; one gloss (R8) |
| Coordinate code z_S | assembly_order 1, drilling_templates 1 | "height above the base" with the datum defined once |
| Pose letters | assembly_order 2 | "with the wingnut backed off", "with the wingnut tightened" |
| Persona names | assembly_order 1, bom 4, drilling_templates 1, print_list 1, weld_list 1 | delete; "the design review" where a source is needed |
| Part ids with underscores | assembly_order 22 distinct, basement_hours 22, bom 22, cut_list 12, drilling_templates 11, print_list 6 | the plain names used in ST1 to ST8 |

## 12. Coverage check result

Run: `coverage.py` on this file (log `D:/Unleashed Robotics/_scratch/cutjig/m875_w10_outline_fix/cov.log`; script `D:/Unleashed Robotics/_scratch/cutjig/m875_w8_outline/coverage.py`).

- Outline lines: 58 (10 read-first, 10 terms, 8 stage, 8 count, 3 constraint, 7 load and unload, 10 table, 2 maintainer); the file has 208 lines.
- Live plan rows read from `jig_test_plan.md`: 36 (O 12, T 11, K 13); in scope 34 (K-07 and K-08 test other files); mapped 34 of 34; cold-read questions mapped 7 of 7; mapped rows that are not live: 0; referenced line ids absent from the outline: 0; uncovered rows with the full outline: 0.
- Line checks (full sentence, no Appendix A code outside brackets, a bracket on every line that holds a number, no tag marking an open item, no negative-parallelism phrase): 0 problems. The 32 plain part names each appear in a stage or count line. Tags OPEN-A, OPEN-B, OPEN-6 in the outline lines: 0 (grep OPEN- hits only the correction rows and section 10).
- Zero control (deletion): deleting the line that carries a question leaves it uncovered, for all 7 (Q1 R5, Q2 T5, Q3 T3, Q4 R4 and T10, Q5 CN2, Q6 L1, Q7 CN3); deleting CN3, ST4 and TM7 uncovers O-08, the L and U lines uncover O-15, FC8, T2 and TM4 uncover K-17, ST2 and T7 uncover T-05. The loop over all 58 lines strands a row in 10 cases (R5, CN2, CN3, L1, T1, T3, T5, T7, T9, X2).
- Known limit: the script reads the mapping column; it confirms a mapped line exists, and the Software Engineer judges whether the line satisfies the row.
