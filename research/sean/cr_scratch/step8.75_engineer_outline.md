## Corrections to the brief

Tags: MEASURED (read from a file or a run at this step), DERIVED (arithmetic on those), DECLARED (ruling, Design Note, standard). Source for each: `release/*.md` as they stand, `research/sean/jig_test_plan.md` (plan), `research/sean/gameplan.md` Design Note 63 (n) (Sean 2026-12-09), `params.yaml`.

| # | Statement in the brief or the current release text | Reading | Tag |
|---|---|---|---|
| 1 | Brief: five pending questions, numbered (1) anchor gap, (2) jackscrew gaps, (3) capture margin, (4) tower height, (5) N5 | Sean answered them in Design Note 63 (n) with different numbers: S-1 anchor gap accepted as a named exception; S-2 jackscrew gaps accepted as built; S-3 tower skirt 18.5 to 17.5, tower prints 299.0; S-4 capture room and lift-block rail-end margin get a positive margin, options with numbers to come from a study; S-5 N5 descendants re-roll to 1832.41. Only S-4 stays pending, and S-4 means capture and rail-end margin. This outline uses the Design Note numbering | DECLARED |
| 2 | `assembly_order.md` L2: "Ring at park (+125)" | The plan pins park at +130.16 and load at +125 (`step8_sweep.json` `dz_range`, Design Note 63 (h), plan Registry row 2). The text gives the load offset to the park pose. L2 needs the Designer to say which position the loader means; the outline states "loading position" with no offset [OPEN-6] | MEASURED |
| 3 | `bom.md` Bought, Lead screw bar: "buy with machined ends if offered" | Vendor machining. Design Note 62 (a) and the build constraint bar outside services; plan row T-14 fires on this text. The release cuts the bar to 836.72 and turns the ends on the lathe (`cut_list.md`, `drilling_templates.md`) | MEASURED |
| 4 | `print_list.md` Printed share: "See the line printed by `python release/release_check.py`" | The reader-facing file points to script output. The figure sits in `bom.md`: 37 of 73 shop-made pieces = 50.7 % (plan B-5, P-10) | MEASURED |
| 5 | `print_list.md` tower row, Bbox z 300.0 | Design Note 63 (n) S-3 sets the tower to 299.0 after the skirt change. The table reads 300.0 until the rebuild. The outline states the tower height as a working figure to re-read from the rebuilt table, and cites both | DECLARED |
| 6 | `assembly_order.md` step 22: cables for columns a and b "ride the crossbar slot to the stem" stated as fact | The route is a working value (`step8.7_engineer_release.md` open item 5; plan O-18 asks for the open-item flag). The outline carries the flag [OPEN-7] | MEASURED |
| 7 | `assembly_order.md` step 20: shim "until the three pad faces are coplanar", no tolerance | Tolerance 0.05 mm sits in `params.yaml` `descent.shim_set` source text and work order row 27 (plan O-20, B-11). The outline states 0.05 mm | MEASURED |
| 8 | `assembly_order.md` has no step that holds the ring group between the blocks going on the rails (step 15) and the lead screws engaging the ring nut (step 19) | Plan O-08, B-7: the lead-only hold exists only once the screws are in. The outline gives the gap its own line and tags it [OPEN-1] | DERIVED |
| 9 | `bom.md` fasteners with no assembly step: M4 x 12 anchor cover screws (12), M3 x 8 standoff-end screws (24), M2.5 x 8 home-switch screws (6) and the home switches (3); load-cell bolts (12) | Step 19 names the anchor cover and the standoffs with no count and no screw size; no step mounts a home switch; step 18 says "cells fitted after" and no step fits them. Plan O-10 requires a count x size per fastener step and a sum that agrees with `bom.md`. Each gets a named place in the outline (lines G17, G18) | MEASURED |
| 10 | `bom.md` and `assembly_order.md`: no isolator, lockout tag, tommy bar, trestles, motor drivers or supply | Plan B-8, O-13, O-17. `bom.md` holds only the cell box with its D16 lamp. The outline adds a tools and supplies table (line T7) and tags the isolator, tag and drivers [OPEN-2] | MEASURED |
| 11 | `step8.7_engineer_release.md`: hands 119.9 h, hands finish day 28, printed share 52.9 % (37 of 70), 30 built parts | The release tables read 110.4 h, day 25, 50.7 % (37 of 73), 31 built parts (`basement_hours.md` Totals and Day plan, `bom.md`, plan B-2). The 8.7 report text is stale; the outline takes every figure from the tables | MEASURED |
| 12 | `assembly_order.md` step 13 and `drilling_templates.md`: "hood" and "mesh" used with no definition | No glossary exists (plan O-23). "Mesh" names the zone the lockout rule protects. Neither term has a plain definition in any file read. The glossary lines for both carry [OPEN-4] | MEASURED |
| 13 | Brief: "the assembly order's source" is `step8.6.5_designer_gate.md` section 6 | Section 6 lists six order constraints. `assembly_order.md` adds the ring-group-before-arms derivation (drill ring reaches 262 from the axis, arm starts 170.99 out, `assembly_order.md` header) and the crossbar-nuts-before-stem rule. The outline carries all eight | MEASURED |
| 14 | `assembly_order.md` step 1: "mark columns a, b, c" | The column hole pattern is not the same sign on all three: seat side a +1, b -1, c -1; arm side a -1, b +1, c +1 (`build_parts/step8col.py`, plan A-13). The columns are not interchangeable, and the outline says so | MEASURED |

## Outline

Lines are topic sentences. Brackets hold the table or params key a number comes from, for the Fact-Checker, and come out in the prose. A part is written by its plain name. Terms with no plain name yet go to the glossary (lines GL01 to GL44). [PENDING S-4] marks a line that depends on Sean's unanswered capture and rail-end margin question and states no number from it. [OPEN-n] marks a gap outside Sean's five questions (list at the end).

### 1. Read this first

R1. This release builds a vertical test jig that holds a core upright while a drill ring and a stabilizer ring ride up and down three columns on three lead screws over it [workorder.md; `bom.md` Built parts].
R2. You need a metal shop and a 3D-printing shop in one basement: a hacksaw, a drill press, a hand drill, a jigsaw, a mill and a lathe, taps, a heat-set insert iron, a straightedge and a feeler set, trestles, and the hex keys, wrenches and torque wrench in the tools table [`bom.md`; tools and supplies table, line T7].
R3. The jig needs no welding and no outside service: every cut, hole, thread and turned end is yours, and every part you do not make is bought or already on hand as listed in the bill of materials [weld_list.md; `bom.md` Bought; Design Note 62 (a)].
R4. The printer needs one CF-PC printer with a 300 mm bed per axis, 37 printed parts in 10 groups, and 297.1 machine hours planned against a 300 hour cap, so a slicer pass on the three largest printed parts comes before the first print [`print_list.md` Plan total; `params.yaml` printed.envelope_max].
R5. Your hands need 110.4 hours over 25 days of a 30 day month, and the printer finishes on day 15, so the printer never holds your hands up [`basement_hours.md` Totals and Day plan].
R6. The hours are organized by day and by stage: the day plan names the stage worked each day in the same stage names as the assembly order, and the printer column shows which printed group is ready for it [`basement_hours.md` Day plan].
R7. The assembly order is split into named stages, and each stage opens with one sentence that says what is done and why it comes at this point in the order, then lists steps with the tool, the access, the fastener count and size, and the table that holds the numbers [`assembly_order.md`].
R8. Every number in the steps is either worked out from the model or a working value you confirm at the bench, and a plain gloss says which, so no reader meets a status word without its meaning [`bom.md` status words; plan Appendix A].
R9. The tables are generated from the design and checked by a script, so a table that disagrees with another table is a defect to report and not a choice for you to make [`release_check.py`; plan T-01].
R10. There is no park pin, block, flag or gear guard in this build, and the rule that the drivers are locked out before any hand reaches into the mesh takes their place [`params.yaml` upper.park_lock; Design Note 55 (7), (8)].
R11. A "Parts and terms" glossary in its own file defines every part, direction, height, pose and place name the steps use, and each name is defined before its first use or listed there [plan O-23].
R12. The glossary uses three directions on a column: out from the jig axis, across the column, and up from the base, and it states the datum for up, so a reader never needs the letters s, t or z [`drilling_templates.md` Members datums].

### 1a. Glossary terms (one line each, from the steps)

GL01. The drill ring is the 12 mm aluminium plate ring that carries the drill and rides the lift rails [`bom.md` drill_ring row].
GL02. The stabilizer ring is the 20 mm aluminium plate ring below the drill ring that steadies the group on the stabilizer rails [`bom.md`].
GL03. The ring group is the drill ring, stabilizer ring, brackets, roller carriers, link sockets and pipes built as one unit on trestles [assembly step "ring group"].
GL04. Columns a, b and c are the three 1540 mm 30-6060 uprights at 150, 30 and 270 degrees around the jig axis [`params.yaml` frame_upper.radius; plan Pinned values].
GL05. The crossbar and the stem are the 952 mm and 644 mm 30-6060 bars that form the T-shaped base [`cut_list.md`].
GL06. The plywood base is the 3/4 inch sheet the T bolts to, under the saddles [`bom.md`].
GL07. A foot saddle is a printed socket that holds a column foot on the base; saddles a and b are mirror images and c is square to the stem [assembly step "saddles"].
GL08. The stand receiver is the printed fitting on the stem top that takes the core stand [`bom.md`].
GL09. The core stand is the stand receiver, holder, collet, PTFE washer and wingnut that hold the core upright [assembly step "core stand"].
GL10. A collet is the printed sleeve sized to one core diameter, from 90 to 105 mm, seven in all [`bom.md`; plan Pinned values].
GL11. The wingnut is the large printed nut that clamps the holder and collet, tightened with the tommy bar [assembly L3].
GL12. A tower is the printed cap on a column top that carries rail tops, tie arcs and the top guide [`print_list.md` Print order].
GL13. The tie ring is the ring of nine printed arcs lapped across the three towers that holds the column tops in position [assembly step "tie ring"].
GL14. A rail pair is a lift rail and a stabilizer rail, 1200 mm HGR15, on each column face [`bom.md` Linear rail].
GL15. A lift block and a stabilizer block are the HGH15CA carriages that slide on the lift and stabilizer rails [`bom.md` Linear block].
GL16. The lift stack is the anchor block, anchor cover, motor, coupling, lead screw and top guide on one column [assembly step "lift stack"].
GL17. The lead screw is the Tr14x3 bar, cut to 836.72 mm, that raises and lowers the ring through its nut [`cut_list.md`].
GL18. The lift nut is the Dold flange nut floated under the drill ring that the lead screw turns through [`bom.md` Lift nut].
GL19. The anchor block and the anchor cover are the milled aluminium pair on the column flank that hold the lead screw bearings [`bom.md`].
GL20. The top guide is the milled aluminium block on the tower cap that holds the lead screw top bearing and the home switch [`bom.md`].
GL21. The cleat block is the milled steel block bolted through the column that carries the descent arm [`bom.md`].
GL22. The keeper is the M6 x 100 screw that locks the arm tongue into the cleat block from the top [`bom.md` Fasteners].
GL23. The descent arm is the steel plate that reaches in from the cleat block and carries the descent pad on its post [`bom.md`].
GL24. The descent pad is the steel pad on the arm post that the descending drill sets down on [`bom.md`].
GL25. The load-cell seat and the load-cell carrier are the two steel brackets that hold a load cell between the column and the anchor [`bom.md`].
GL26. The cell box is the enclosure by foot c that takes the three load-cell leads and the supply, and carries the enable lamp [`bom.md` Cell box].
GL27. The enable lamp is the 16 mm lamp on the cell box that shows the drivers are powered [`bom.md`; Design Note 61 (c)].
GL28. The drivers are the three motor drivers with their supply, and the isolator is the switch that cuts them [OPEN-2].
GL29. Lock out means the isolator is open and tagged so nobody can restore power while hands are in the mesh [plan O-15].
GL30. The mesh is the zone under the drill ring and around the lead screws where hands cannot go with power on [OPEN-4].
GL31. The hood is the cover over a motor that the bridge arcs of the tie ring pass outboard of [OPEN-4].
GL32. The start position, the loading position, the parking position and the capture end are the four named ring heights, each an offset from the start position [plan Pinned values; `step8_sweep.json`] [PENDING S-4].
GL33. Outboard is away from the jig axis and inboard is toward it, and the far flank is the column face away from the arm [`drilling_templates.md` Members].
GL34. Snug means tight by hand with a short key, to the N m value named, so a column wall is never crushed [`bom.md` Fasteners; Design Notes 62 (e)].
GL35. Coplanar means the three descent pad faces lie in one plane to 0.05 mm [`params.yaml` descent.shim_set].
GL36. A shim set is the 0.1, 0.2 and 0.5 mm steel shims placed under a pad to bring it level with the other two [`params.yaml` descent.shim_set].
GL37. Trestles are two sawhorses or equivalent that carry a long part or the ring group off the floor [OPEN-3].
GL38. A roll-in T-nut and a drop-in T-nut are the two nut types that slide into a 30-series slot, from the end or from the face [`bom.md`].
GL39. A heat-set insert is a brass threaded insert pressed into a printed part with the iron [`bom.md` Fasteners and inserts].
GL40. A fender washer is the 18 mm outside diameter M6 washer under saddle, stand and plywood bolt heads [`bom.md`].
GL41. A washer plate is a 40 x 40 x 3 mm or 25 x 3 mm steel strip that spreads a bolt load on a printed or plate part [`bom.md` Stock to buy].
GL42. The tommy bar is the hand bar put in the wingnut holes to tighten it by hand [assembly L3; OPEN-3].
GL43. The dry run is the first full travel of the ring with no core and hands clear [assembly step "dry run"].
GL44. Match-drilling means drilling the plywood through the assembled base from below so each hole lands on its slot nut [`drilling_templates.md` Members].

### 2. Assembly steps, in stage order

G1. Lay out first: sort every part against the bill of materials and print list, and mark columns a, b and c and the plywood corner, because the column hole patterns are not the same on all three [`bom.md`; `print_list.md` order 0; plan A-13].
G2. Put the T-nuts into the crossbar slots from both ends, and into the stem from its free end, before anything covers a slot: 58 on the crossbar and 44 on the stem, because the saddles, plywood, corner brackets and stand receiver all sit over the slot lines [`bom.md` Fasteners, roll-in T-nut 108, 6 for the tower skirts later; plan O-04].
G3. Set the stem against the crossbar centre only after both bars carry their nuts, fit the two corner brackets with 16 M6 x 16 using a 5 mm hex key, and square the T with a 3-4-5 on the bar faces, because the brackets cover the nut ends [`bom.md` t_joint; step 4].
G4. Match-drill the plywood from below with the base turned over on trestles, then bolt it on with 42 M6 x 25 and fender washers, snug, before any column stands, because the plywood carries the columns and the saddles [`drilling_templates.md` plywood rows; `params.yaml` base.plywood_bolts; plan O-05].
G5. Bolt the three foot saddles on their rows with 12 M6 x 22 each, the stand receiver to the stem top with 8 M6 x 22, and screw the cell box to the plywood beside foot c with 4 wood screws and the cable gland on the +x wall, all with a 5 mm hex key [`bom.md` Fasteners; `params.yaml` loadcell.box, loadcell.cable_entry; plan O-19].
G6. Prepare each column on trestles before it stands: drop 32 M4 drop-in T-nuts into the inboard rail slots from the top end, and 2 M6 roll-in T-nuts into the outboard slot for the tower skirt, because the rails and tower will cover those slots [`bom.md` M4 drop-in 96, roll-in 108; `params.yaml` frame_upper].
G7. Fit a printed tower on each column top with 2 M6 x 25 skirt bolts into the roll-in nuts and two M8 rods into the column cell bores, with nuts and washers in the pockets under the cap before the cap goes on, and tap the cell bores in your shop first [`bom.md` Fasteners tower rods 6; `params.yaml` tower.skirt_bolts, tower.rod].
G8. The tower is a working height of 299.0 mm after the skirt change, and its table reading is re-read from the rebuilt print list before the prose is written [Design Note 63 (n) S-3; `print_list.md` tower row].
G9. Fix a lift rail and a stabilizer rail on each column with 16 M4 x 16 into the drop-in nuts and 4 into the tower inserts, uncut, with the factory bottom end down, using a 3 mm hex key, because the rails are not cut and the first hole sits 20 mm from the bottom end [`bom.md` M4 x 16 144; `params.yaml` guide.rail_bolt_end].
G10. Stand the three columns in the saddles and hold each plumb by hand until the tie ring is on, because the socket gives no retention [assembly step "stand the columns"].
G11. Lap the nine tie arcs across the towers with 6 M5 x 20 bolts and nuts under the lower tongue, and 6 M5 into the tower wing inserts, using a 4 mm hex key, with the bridge arcs outboard of the motors and the hood [`bom.md` M5 x 20 12, M5 nut 6; `params.yaml` frame_upper.tie_lap].
G12. Build the ring group on trestles before it goes near the columns: float 3 Dold nuts on shoulder screws under the drill ring, set the roller carriers with their KRE32 studs to 22 N m on the stabilizer ring, and join the rings with the brackets, washer plates, link sockets and PVC pipes pinned with M5 cross pins [`bom.md` shoulder screw 9, KRE32, M5 rows 12 each; assembly step "ring group"].
G13. Feed the ring group up the rails from the bottom end: put the six HGH15CA blocks on the rails first, stabilizer blocks before lift blocks, all three columns together, and leave the group at its start height [`bom.md` Linear block 6, spare 2; Designer order constraint 3].
G14. Between feeding the ring group onto the rails and engaging the lead screws, the release names how the group is held from sliding down, because the self-locking screws that hold it do not exist yet [plan O-08, B-7] [OPEN-1].
G15. The ring group goes up the rails before the arms, anchors, motors and load cells are fitted, because the drill ring reaches 262 mm from the axis and the arm starts 170.99 mm out, so the ring cannot pass an installed arm [`assembly_order.md` header; plan O-06].
G16. Make up each arm post on the bench before the arm goes on the column: set the post bottom on the plate and fix it with two M6 x 30 screws from under the plate, snug at a working 8 N m that you confirm at the bench [`bom.md` M6 x 30; `params.yaml` descent.post_bolts].
G17. Bolt a cleat block through each column with four M8 x 110 screws, heads on the block face, a 25 x 3 x 110 strip, a D16 washer and a nut on the far flank, snug 2 N m, then slide the arm in along the column width over the heads, then drop the keeper M6 x 100 from the top, in that order because the heads must be under the arm before the keeper locks it [`bom.md` M8 x 110 12, M8 nut 12, M6 x 100 3; plan O-05, O-12].
G18. Bolt a load-cell seat to each column flank with 2 M8 x 80 and a 25 x 3 x 90 strip, snug 2 N m, and a load-cell carrier to the anchor flank with 4 M4 x 20, and leave the cell off the brackets until the cell is bolted with its 12 M6 bolts at the end of the stage [`bom.md` M8 x 80 6, M4 x 20 12, M6 cell bolts 12; plan O-10; the current text omits the cell fit step].
G19. Fit the lift stack on each column in one pass: the anchor block and its cover on the carrier with 4 M4 x 12 on the cover, the motor on 4 M3 x 36 standoffs with 8 M3 x 8 screws, the coupling, the lead screw up through the lift nut with its journals in the anchor and top guide bearings, the M10 x 0.75 locknut, the top guide on the tower cap with 4 M6 x 55, and the home switch on the top guide with 2 M2.5 x 8 [`bom.md` standoffs 12, M3 x 8 24, M4 x 12 12, M6 x 55 12, M2.5 x 8 6, locknut 3, switch 3; plan O-10].
G20. Three clearances in the lift stack are close by design and accepted as named exceptions: the bracket bolt heads pass 6.0 mm and 6.95 mm from the anchor block and cover, and the lead screw passes 7.5 mm from the ring hole and 8.0 mm from the lift nut shoulder screw heads [Design Note 63 (n) S-1, S-2; `step8_sweep.json`].
G21. Fit each descent pad to its arm post with 2 M6 x 16, shim the three pads with the 0.1, 0.2 and 0.5 mm set until the three faces are coplanar to 0.05 mm, checking with a straightedge across the three and a feeler set, then snug, as a fitting step and not a qualification test [`params.yaml` descent.shim_set; work order row 27; plan O-20].
G22. Fit the core stand last of the mechanical stages: the stand receiver is already bolted, so fit the holder, one collet (diameter 100 first), the PTFE washer and the wingnut, and fit each other collet when it is printed [`print_list.md` orders 7 to 10; assembly step "core stand"].
G23. Run the load cell leads from each cell outboard to the drop line 340 mm out with a strain relief, down the outboard column flank to the saddle, and along the base slots to the cell box beside foot c, clipped every 150 mm, through one M20 gland, 3 leads and 1 supply [`params.yaml` loadcell.cable_s, loadcell.cable_entry; plan O-18].
G24. The leads of columns a and b ride the crossbar slot to the stem and then along the stem, which is a working route you confirm at the bench [step8.7 open item 5] [OPEN-7].
G25. Mount the enable lamp in its D16 hole in the cell box and wire it, with the drivers and the isolator in place, before the dry run, because the dry run checks the lamp goes dark when the drivers are off [`params.yaml` loadcell.lamp_hole_d; plan O-17] [OPEN-2].
G26. The dry run comes after the lift stack, the pads, the cable route and the lamp: with no core, command the ring from its parking position to the capture end by hand command and back, and confirm the enable lamp is dark when the drivers are off [plan O-21] [PENDING S-4].

### 3. Load and unload

L0. Under the lead-only hold the self-locking lead screws and the enable lamp keep the ring where you leave it, so no pin, block, flag or guard is fitted and the lockout rule is the whole safeguard [`params.yaml` upper.park_lock; Design Note 55 (7), (8)].
L1. Before any hand goes under the drill ring or into the mesh, lock out the drivers at the isolator, tag it, and confirm the enable lamp is OFF [plan O-15; Q8].
L2. With the ring at its loading position and the wingnut backed off, set the collet for the core diameter on the stand, slide the core in with no interference, and feed its top up into the drill bore [OPEN-6].
L3. Tighten the wingnut by hand with the tommy bar, then clear hands, tools and cables from the mesh and the ring before anything else happens [assembly L3].
L4. Only after the hands are clear, restore power, confirm the enable lamp is ON, and then command the lift, because the lamp means power is on and no reach is allowed [assembly L4; plan O-15].
U1. To unload, park the ring, command stop, lock out the drivers and confirm the enable lamp is OFF before any reach under the ring or into the mesh [assembly U1].
U2. With the lockout in place, back the wingnut off, lift the core out and swap or remove the collet, and restore power only when your hands are clear [assembly U2].

### 4. Tables

T1. The bill of materials answers what to make, bring in or buy for 31 part designs, how many of each and which stock or standard, and it agrees with the cut list on stock lengths, the print list on printed counts and the assembly steps on every fastener count [`bom.md`; plan K rows, T-13, O-10].
T2. The cut list answers every saw cut, from which bar, how long and how many, and it agrees with the bill of materials on stock sizes, with the 30-6060 pieces on hand (three 1540 mm columns, one 952 mm crossbar, one 644 mm stem, all whole, none cut or bought) and with the hours table on the number of cuts [`cut_list.md`; plan T-13].
T3. The print list answers what to print, in what orientation and in what order, and it agrees with the bill of materials on counts, with the hours table on the 297.1 printer hours, and with the parts' real sizes, so a part that does not fit the bed shows up before printing [`print_list.md`; plan P rows, T-12].
T4. The drilling templates answer where every hole and feature goes on each shop-made part, with three parts marked out from a 1:1 paper template (drill ring, stabilizer ring, descent arm) and the plywood match-drilled, and they agree with the model's holes in count, diameter and position [`drilling_templates.md`; plan T-02 to T-07].
T5. The weld list answers whether anything is welded, and it states no welds, which agrees with the cut list, the bill of materials and the assembly order, none of which name a welded joint [`weld_list.md`; plan T-08].
T6. The basement hours table answers how many hours your hands and the printer need and on which day each stage is done, and it agrees with the assembly stages one for one, with the print list on printer hours, and with the 30 day limit [`basement_hours.md`; plan T-09 to T-12].
T7. A tools and supplies table, new in this release, answers what you need beyond the bill of materials (hex keys 2.5, 3, 4, 5 and 6 mm for M3 to M8 from the standard, torque wrench, tommy bar, trestles, straightedge, feeler set, heat-set iron, tap set, grease, isolator and lockout tag) and agrees with every tool a step names [plan O-13] [OPEN-2, OPEN-3].
T8. No table asks for vendor machining or any outside service, and the lead screw bar is bought plain and turned in your shop [plan T-14; correction 3].

### 5. Outline and process lines (maintainers; not release text)

X1. The writing wave replaces every internal code in the release with its plain name from section 7, and the code scan finds none outside the allowlist [plan O-22, Appendix A].
X2. This outline holds one topic sentence per step stage and per table plus the load and unload lines, so the count check passes [plan O-26].
X3. The outline is validated against every O row before the prose, and the prose is written only after that validation is signed [plan O-27].
X4. Two cold readers with only the release answer ten questions, nine right and question 8 right, and a copy with the answers for questions 6 to 10 removed fails five or more [plan O-24, O-25].

## 5a. Coverage

### Plan rows

| Plan row | Outline line(s) | How |
|---|---|---|
| O-01 | G1 to G26 | each of the 31 parts is named in a step stage |
| O-02 | G12, G17, G18, G19 | anchor cover, washer plates, strips, floor strips named by plain name (floor strips: G4) |
| O-03 | R7 | numbered steps stay unique and ascending in the rewrite |
| O-04 | G2, G6 | slot nuts before covering parts |
| O-05 | G4, G13, G15, G17 | plywood before columns; blocks from the bottom; ring group before arms; cleat order |
| O-06 | G15 | derivation numbers cited |
| O-07 | G13 | feed path; sweep probe is a test item, line states the path |
| O-08 | G14 | OPEN-1 |
| O-09 | R2, G3, G5, G7, G9, G11, T7 | tool and access per step; hex key sizes from the standard |
| O-10 | G2 to G5, G9, G11, G12, G17 to G19, G21 | count x size on every fastener step |
| O-11 | R7, T1 to T6 | each step names its table |
| O-12 | G17, G18, GL34 | snug 2 N m on skin bolts |
| O-13 | R2, T7, GL37, GL42 | tool and consumable list |
| O-14 | G2, G13, G21, L1, L4, G5 | required phrases: locked out, enable lamp, coplanar, box beside foot c, before the stem, bottom end |
| O-15 | L0 to L4, U1, U2 | lockout state machine |
| O-16 | R10, L0 | no pin, block, flag or guard |
| O-17 | G25, T7 | lamp mounted and wired; isolator and drivers OPEN-2 |
| O-18 | G23, G24 | cable route; OPEN-7 |
| O-19 | G5 | cell box beside foot c, 4 screws, +x wall |
| O-20 | G21 | 0.05 mm, straightedge, feeler set |
| O-21 | G26 | dry run after stack, pads, cables, lamp |
| O-22 | X1, section 7 | code scan and replacement list |
| O-23 | R11, R12, GL01 to GL44 | glossary lines |
| O-24 | X4, Q table | cold read |
| O-25 | X4 | cold-read controls |
| O-26 | X2 | outline sentence count |
| O-27 | X3 | validation before prose |
| T-01 | R9, T1 to T6 | script check of the tables |
| T-02 | T4 | each drilled member has a row |
| T-03 | T4 | hole diameters in the table |
| T-04 | T4 | reverse diameter check |
| T-05 | G4, T4 | 42 plywood rows |
| T-06 | T4 | three 1:1 templates |
| T-07 | T4 | hole positions |
| T-08 | R3, T5 | no welds |
| T-09 | T6 | hours sum |
| T-10 | T6 | hours row per assembly stage |
| T-11 | R5, T6 | day plan within 30 days |
| T-12 | R4, R5, T3, T6 | printer days |
| T-13 | T1, T2 | stock covers cuts |
| T-14 | R3, T8 | no outside service |

### Cold-read questions

| Q | Question (short) | Outline line | Answer facts |
|---|---|---|---|
| Q1 | hours and finish day | R5 | 110.4, 297.1, day 25 |
| Q2 | 30-6060 pieces | T2 | 3 x 1540, 952, 644, none cut or bought |
| Q3 | rails and blocks | T1 | 6 rails, 6 blocks plus 2 spare, none bought |
| Q4 | welding or outside machining | R3 | none; plain-bar fix in T8 |
| Q5 | paper templates and plywood | T4 | drill ring, stabilizer ring, descent arm; match-drill |
| Q6 | T-nuts, stem, crossbar order | G2, G3 | nuts before stem; joints cover slots |
| Q7 | ring group before arms | G15 | ring cannot pass an installed arm |
| Q8 | before hands under the ring | L1 | locked out; lamp OFF |
| Q9 | pad shimming and tolerance | G21 | shim set; straightedge and feeler; 0.05 mm |
| Q10 | cell lead route | G23 | box beside foot c; 3 + 1; M20; 150 |

Coverage check and zero control: `D:/Unleashed Robotics/_scratch/cutjig/m875_w3_outline/coverage.py`; result in section 8.

## 6. Open items

Sean's five questions, status at this step (Design Note 63 (n)):

| S-n | Item | Status | Lines it touches | Treatment in the outline |
|---|---|---|---|---|
| S-1 | bracket bolt heads to anchor block and cover | answered: named exception to g_min 10 | G20 | stated as accepted, with the two figures cited |
| S-2 | lead screw gaps to the ring hole and nut screw heads | answered: accepted as built | G20 | stated as accepted, with the two figures cited |
| S-3 | tower height | answered: skirt 17.5, tower prints 299.0 | G7, G8, GL12, T3 | stated as 299.0; table reads 300.0 until rebuilt (correction 5) |
| S-4 | capture room and lift-block rail-end margin | [PENDING S-4]: positive margin, numbers from a study | G26, GL32 (and any line that states the capture end or top stop height) | no capture room, rail-end or stroke number appears in these lines; they finish when the study returns |
| S-5 | N5 and its four descendants re-rolled to 1832.41 | answered | none | no release table or step carries N5, the foot moment, the cleat moment or the post tip moment (grep of `release/*.md`: 0 hits), so no outline line changes |

Gaps outside Sean's five, each needing a ruling before the prose:

- OPEN-1 (G14): how the ring group is held between the blocks on the rails and the lead screws engaging. Plan O-08 offers a prop, a strap or the stop sleeves. The Designer picks.
- OPEN-2 (G25, GL28, T7): isolator, lockout tag, drivers and supply are in no table and no step. Each goes into the bill of materials or is declared the user's.
- OPEN-3 (T7, GL37, GL42): trestles and tommy bar are in no table.
- OPEN-4 (GL30, GL31): plain definitions of "mesh" and "hood" exist in no file read.
- OPEN-6 (L2): loading position against parking position in the current text (correction 2).
- OPEN-7 (G24): crossbar-slot route for columns a and b is a working value.
- Other: the product statement in R1 comes from `workorder.md`; Sean confirms its wording for a reader who has never seen the SBIR context.

## 7. Internal codes found in the current release text, with the plain replacement

Scan: `D:/Unleashed Robotics/_scratch/cutjig/m875_w3_outline/scan.py` (Appendix A patterns, counts by file; counts before the allowlist; hole labels in `drilling_templates.md` stay by the allowlist).

| Code class | Found (file: count) | Plain replacement |
|---|---|---|
| Phase codes A0 to A6 | assembly_order 25, basement_hours 41, drilling_templates 10 | the stage names: Lay out, Base, Columns, Ring group, Arms and load cells, Lift stack, Core stand, Cables and dry run |
| Phase codes S1 to S6, P0, P1 | assembly_order 1, basement_hours 105, drilling_templates 10 | the shop-work names: saw cuts, small machined parts, rings, arms, plywood match-drill, column drilling, heat-set inserts, slicer pass |
| Step numbers in "(step 20)" back-references | assembly_order steps 16, 21 | the stage name: "after the arm post is on" |
| Design Note and ruling numbers | assembly_order 1, bom 6 DN and 6 ruling, cut_list 1 ruling, weld_list 1 DN and 1 ruling | delete; state the fact ("the columns stay whole"); the reason, if the reader needs it, in one plain clause |
| Step gate codes "Step 8.7", "Step 8.7.2" | every file title | delete from titles: "Bill of materials", "Cut list" and so on |
| Params keys | assembly_order 1 (upper.park_lock), bom 34, drilling_templates 1 (base.plywood_rot), print_list 1 (printed.density), weld_list 1 (frame_upper.weld_sequence) | delete the key; keep the value and a plain source ("the lead screw bar length") |
| Status words DERIVED, ASSUMED, MEASURED, DECLARED | assembly_order 3, basement_hours 6, bom 34, cut_list 1, drilling_templates 2, print_list 8, weld_list 1 | "worked out from the model", "a working value; confirm at the bench", "taken from the model", "set by the design"; one gloss in the "How to read this release" paragraph |
| Coordinate code z_S | assembly_order 1, drilling_templates 1 | "height above the base datum" with the datum defined once |
| Coordinate letters s, t in "s 340", "t -15" | assembly_order 12 steps | "340 mm out from the jig axis", "15 mm to one side of the column centreline" |
| Pose letters "pose R", "pose K" | assembly_order 2 | "with the wingnut backed off", "with the wingnut tightened" |
| Persona names (Designer, Quinn) | assembly_order 1, bom 4, drilling_templates 1, print_list 1, weld_list 1 | delete; if a source is needed, "the design review" |
| Part ids with underscores | assembly_order 22 distinct, basement_hours 22, bom 22, cut_list 12, drilling_templates 11, print_list 6 | the plain name in the glossary: the drill ring, the foot saddle, the cleat block and so on; the id stays only where the glossary defines it |

## 8. Coverage check result

Run at the end of this step; the output is pasted below.

Run: `coverage.py` on this file (log `D:/Unleashed Robotics/_scratch/cutjig/m875_w3_outline/run.log`).

- Outline lines: 101 (44 glossary lines, 57 others: 12 read-first, 26 assembly, 7 load and unload, 8 table, 4 process).
- Plan rows mapped: 41 of 41 (O-01 to O-27, T-01 to T-14); cold-read questions mapped: 10 of 10; referenced line ids absent from the outline: 0; uncovered rows with the full outline: 0.
- Line checks (full sentence, no Appendix A code outside brackets, a bracket on every line that holds a number): 0 problems.
- Zero control (deletion): deleting the one line that carries a question leaves that question uncovered, for all 10 (Q1 R5, Q2 T2, Q3 T1, Q4 R3, Q5 T4, Q6 G2 and G3, Q7 G15, Q8 L1, Q9 G21, Q10 G23). The same loop over all 101 lines strands a row in 19 cases (for example G14 strands O-08, T4 strands T-02, T-03, T-04, T-06, T-07 and Q5).
- Known limit: the script reads the mapping column of the coverage tables; it confirms a mapped line exists, and the SE (8.75.14) judges whether the line satisfies the row.
