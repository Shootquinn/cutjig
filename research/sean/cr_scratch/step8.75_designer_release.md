## Corrections to the brief

| # | Brief statement | Reading | Tag |
|---|---|---|---|
| C-1 | Release Wave 2 checks values "against the Echo Site Registry in gameplan.md" | The registry rows are stale against params.yaml and the release on 9 values (table E2). The release matches params in every case. The registry is wrong, not the release | MEASURED |
| C-2 | Isolator "has no mount in the model" | The model (output/step8/jig_assembly.FCStd, 267 links) holds the cell box (x 130 to 210, y -300 to -260, z 19.1 to 69.0) and nothing else electrical: no isolator, supply, drivers, lamp or controller | MEASURED |
| C-3 | "Parking position 130.16 mm above start" | Matches params (`upper.park_stroke` 630.16 less 500 capture). The registry still reads park +125 (pose "load" is +125, "park" 130.16) | MEASURED |
| C-4 | Wood blocks "one per column" with no height anywhere | Height is fixed by the model: drill ring underside at capture end is z 1244.4 and descent_pad_c top is z 1232.4 to 1244.4, so the blocks are a clearance dimension (BLOCK-1) | MEASURED / DERIVED |
| C-5 | "Terms used one way everywhere (wood blocks vs rail blocks)" | Four "block" nouns appear: wood block, rail block, cleat block, anchor block. Only the first two are defined | MEASURED |
| C-6 | Hands 111.9 h, day 26 | basement_hours.md Totals 111.90 and Day plan last row day 26 agree. research/sean/jig_test_plan.md Appendix B Q1 (line 761) and T-09 (line 404) still read 110.4 / day 25 / 110.40 | MEASURED |
| C-7 | "Read every release/*.md and the templates" | Read: assembly_order, basement_hours, bom, cut_list, drilling_templates, print_list, weld_list (7 files), the 3 template PNGs (viewed), release/topend/_dryrun (Quinn's, read for interface only), gen_release.py lines cited below, bom_purchased.md, bom_stock_allocation.md. There is no release/renders.md | MEASURED |
| C-8 | DN 63 (u) "open items OI-3 and OI-4 closed" | bom.md still lists OI-3 (driver model, open at step 23) and OI-4 (blank sizes). The DN numbers do not match the bom's OI numbering | MEASURED |

Model reads (freecadcmd, read-only, saved start pose; log D:/Unleashed Robotics/_scratch/cutjig/m875_w15_designer/probe.log): stabilizer ring z 982.4 to 1002.4; drill ring z 1744.4 to 1756.4; capture end is 500 below start, so drill ring underside 1244.4 and stabilizer ring underside 482.4; descent_pad_c z 1232.4 to 1244.4; descent_arm_c z 1115.5 to 1135.5; rails z 665.6 (stabilizer) and 670.6 (lift) to 1865.6 / 1870.6; plywood top 19.05; crossbar and stem top 81.1; cell box clear of everything to x 330.

## Findings

Severity: BLOCK = shop cannot build or is unsafe as written; FIX = wrong or missing; NOTE. Line numbers are in the generated file; gen_release.py (g) lines are where the change goes.

### BLOCK

**BLOCK-1. Wood blocks have no height, position or order.** assembly_order.md lines 9, 15, 49; g 817, 820, 722, 752.
- Wrong: "three wood blocks, one per column" with no dimension. Two clearances depend on it. Ring group lower than capture end: the drill ring lobes (underside 1244.4 at capture end) land on the descent pad tops (1244.4) and the arm posts, so step 17 (arm slid in along t, arm top 1135.5, post top 1232.4) hits the ring. Ring group higher: harmless to clearance, the lift nuts meet thread (thread starts z 1154).
- Source read: probe.log (rings, pads, arms); params `upper.park_stroke`, `guide.capture_margin`; drilling_templates.md line 7 (floor datum).
- Change, step 15 text (g 722): "Set three wood blocks on the plywood, each 470 mm tall, under the stabilizer ring annulus (r 100 to 165) clear of the crossbar, stem and saddles, for example at azimuths 210, 330 and 250 deg. Block height puts the stabilizer ring underside 489 mm above the floor; the minimum is 463 (stabilizer ring underside 482.4 = capture end), and the ring group must not sit lower." Add the same height to the Terms line for "wood block" (g 820). 470 is DERIVED (463.4 plus 6.6 over the pads); the shop trims to the ring group in place. Mark the block count and sizes in bom.md as stock to find (one row: "Wood blocks, 3 x about 470 mm, on hand or scrap lumber").
- Appendix B Q7 key gains "470 mm".

**BLOCK-2. Step 23 cannot be done from the text: the electrics have no location, mount or signal source.** assembly_order.md lines 57, 58; bom.md lines 64 to 70, 77; g 730.
- Missing: (a) the isolator mount (the DN 63 (u) gap): no location, enclosure, screw rows or wire route; (b) the 24 V supply and the 3 drivers: the cell box is 80 x 50 x 40 with a gland and a 16 mm lamp, which holds neither a 6 A supply nor three drivers, and no step or BOM row says where they sit; (c) the step/direction source: step-stick drivers take STEP, DIR and EN inputs and a logic supply. Steps 24 and 25 say "jog each lift motor" and "by hand command"; nothing in the BOM or steps names what sends those signals; (d) motor cable and home-switch routes: step 22 routes load-cell leads only. Step 19 mounts the home switches and no step wires them. The three motor cables run from the column (z 1035 to 1107) to the drivers.
- Least change: one shop-made panel and one new BOM block. Panel: a 300 x 200 piece of the 19.05 plywood offcut (or any 12 mm board), 4 wood screws #6 x 3/4 to the base plywood at x 225 to 440, y -330 to -250 (free on the model, r from axis over 340, outside the drill ring reach 265), 15 mm from the cell box. The isolator (its own enclosure or panel-mount), supply and the three drivers are screwed to the panel (M4 or wood screws, ordinary shop items, no fixture). BOM: add rows "Wood screw #6 x 3/4, +4 (panel)", "Panel 300 x 200 board, on hand", "Step/direction controller: user's (Sean's own; model named at the bench)" with Status user's and an OI row (OI-19). Step 23 text (g 730): "Screw the panel to the plywood 15 mm outboard of the cell box (+x). Mount the isolator, supply and drivers on it. With the supply unplugged from the wall and the isolator open, wire: supply to isolator to drivers, lamp (cell box, load side of the isolator), each driver to its lift motor, home switches to the controller. Run the motor cables up the outboard flank with the load-cell leads, clip every 150 mm. Set Vref 0.75 V before closing the isolator."
- Hours: 60 min for step 23 holds supply, three drivers, lamp, isolator, three motor runs and three switches. Set 120 min (g STEPS minute column for step 23); day 26 holds (A8 3.0 h plus 1.0 h on a 4 h weekday).

### FIX

**FIX-1. Step 15 order contradicts the wood-block rule.** assembly_order.md line 49; g 722.
Text: blocks onto the rails, bolt to the ring group, then set the group down on the wood blocks. The group cannot be bolted until the group sits where the blocks are. Change: "Set the three wood blocks on the plywood. Lift the ring group onto them. Slide the six rail blocks up onto the rails from the bottom end until each meets its bracket flange, a 40 x 40 x 3 washer plate in each flange pocket (6 in all), and bolt them (24 M4 x 16)." This also places the 6 washer plates, which no step places today (cut_list.md line 26, bom.md Stock row washer plates; the plates sit in the bracket flange pockets under the M4 heads per build_parts/ring_brackets.py line 114 and 124). Step 14 "with the washer plates" (g 721) refers to the 25 x 3 x 110 ring-top strips; say "ring-top strips" there.

**FIX-2. Steps 18 and 19 each assume the anchor block is already there.** assembly_order.md lines 52, 53; g 725, 726.
Step 18 bolts the carrier "on the anchor flank" with 12 M4 x 20 (BOM: threads into the anchor block flank, drilling_templates.md N3). Step 19 then places "anchor block and cover on the carrier". The chain is column, seat, cell, carrier, anchor block. Change step 18: add part anchor_block; text "Bench: bolt each anchor block to its carrier wall (4 M4 x 20 per column, 12 in all). Column: seat (6 M8 x 80, strip 25 x 3 x 90, snug 2 N m), the cell on the seat shelf (6 cell bolts), the carrier-and-anchor unit on the cell (6 cell bolts)." Step 19: "cover on the anchor block (12 M4 x 12)". Fastener stage counts do not change.

**FIX-3. Day plan puts the plywood match-drill before the base exists.** basement_hours.md lines 173 to 175; g 996 to 1010 (PHASES: S6 before A0/A1) and 1052 (the A1/S6 line is `pass`).
Step 5 says Needs steps 3 and 4 (T-frame assembled, no saddles, turned bottom up). Days 15 and 16 do 3.8 h of Plywood match-drill before steps 2 to 4 on day 16/17. Step 5 (60 min, A1) and the 231 min row are the same job counted once as set-up and once as drilling. Change: split A1 into A1a (steps 1 to 4, A0 included) and A1b (steps 5 to 8); order PHASES A0, A1a, S6, A1b; S6 not before A1a is done. Rename step 5 operation "Set the base bottom up, lay the sheet, transfer the 42 marks (drilling is in the plywood row)" so 60 + 231 min reads as two jobs.

**FIX-4. Column drilling and taps straddle column prep.** basement_hours.md lines 175, 177; g 953 to 955, 1004, 1055.
Day 19 does 1.4 h of Column drilling after A2 (steps 9 to 11) has run on days 18 and 19. Step 10 needs the 6 M8 taps (S5 row, 24 min). Quinn's buildability finding F9 is unfixed. Change: `if k == "A2" and remaining["S5"] > 1e-6: continue` in schedule(); S5 finishes before A2 starts. Finish day does not move (day 20 and 21 carry 8.0 h with 2.2 h and 5.0 h used).

**FIX-5. The lamp check proves nothing if the lamp is dead.** assembly_order.md lines 9, 58, 82, 89; g 731 and the L1 row.
"Lamp reads OFF" is also the reading of a burnt-out lamp, and the isolator is the only barrier. Change L1 and step 24: "With the lamp ON, open the isolator, hang the tag and padlock, and watch the lamp go OFF." The transition proves the lamp works; the padlock is already in the BOM (line 69).

**FIX-6. Step 12: two people cannot hold three 1540 columns plumb while arcs go on.** assembly_order.md line 46; g 719 (step 12).
Saddle socket gives no retention. DN 63 (q) allows ordinary shop items. Change: "Strap each column to its saddle with a ratchet strap or two spring clamps (ordinary shop items) until the tie ring is on; two people fit the arcs." Add one BOM row "Ratchet strap or clamps, on hand".

**FIX-7. Phase codes cannot be decoded and A2/A3, A5/A6 order is not shown.** assembly_order.md line 31 and the Phase column; basement_hours.md Day plan.
The Stage column repeats "Columns" for A2 and A3; the day plan prints only the code. Step 19 (A6) comes before step 20 (A5) in the table while the day plan runs A5 (days 22 and 23) then A6 (day 24). Change (keeps tests that index the Phase cell): add under "Steps" a 9-row legend: A0 Lay out (1); A1 Base (2 to 8); A2 Column prep, towers, rails (9 to 11); A3 Stand columns, tie ring (12, 13); A4 Ring group (14, 15); A5 Arms and load cells (16 to 18, 20); A6 Lift stack (19); A7 Core stand (21); A8 Cables and dry run (22 to 25). State "steps 19 and 20 may be done in either order; step 20 needs step 16 only".

**FIX-8. Terms the cold reader lacks.** assembly_order.md lines 11 to 23; g 817 to 829.
Add: jig axis ("the vertical line through the plywood point 70 mm from the sheet centre toward the crossbar; sheet corner (-457.2, -527.2) in the world frame x right, y toward the crossbar", from drilling_templates.md line 31); column a/b/c ("with the stem toward you, a is the left crossbar column, b the right, c the stem column"; azimuths 150, 30, 270 deg); cleat block ("steel block bolted through the column, carries the arm"); anchor block ("6061 block under the lead screw carrying its bearing"); tower cap ("the printed top of the tower that holds the 16 mm rod pockets, the top guide on 12 M6 x 55"); lift nut ("bronze flange nut on the lead screw, floated under the drill ring"); mesh gains "(Quinn's drive top end, release/topend/)". Add "Rail blocks, cleat blocks, anchor blocks and wood blocks are four different things."

**FIX-9. cut_list.md still calls the profile "30 x 60".** cut_list.md lines 11 to 13; g 448 to 450.
It is 60 x 60 (Quinn's review, bom step 12 "60.6 socket on the 60 column"). Change the Stock size cell to "60 x 60 profile".

**FIX-10. Plywood cut count and washer-plate note disagree.** cut_list.md lines 26 and 32; g 463, 469, basement_hours.md line 47.
cut_list: plywood Qty 2, hours: 1 cut; washer plates row Note "3 x 40 x 40" against Qty 6 and bom "6 plates". Change: plywood Qty to 1 (or hours to 2 cuts, 60 min; pick one, the sheet is 3 ft x 3 ft so Qty 0 if bought to size); note "6 plates 40 x 40 x 3".

**FIX-11. Roll-in T-nut spares read 12 and 11.** bom.md lines 74 (12) and 130 (11); bom_purchased.md T-nuts row "120, 12 spare".
Change line 130 spares to 12 (10 packs of 12 = 120 less 108). g 391 uses N["spares"]; the Fasteners row uses the 10 % rule. Use N["spares"] in both.

**FIX-12. Rail row reads owned and ordered at once.** bom.md line 62; g 379.
Status vocabulary (bom.md line 13) allows one word per row. Change Status to "owned 4, ordered 2" and add the status to the key: "owned or ordered" (Appendix B Q3 key text follows).

**FIX-13. Duplicate rows risk double purchase.** bom.md lines 71 and 106 (Tr14x3 bar in Bought and Stock to buy), 74 and 130 (T-nut in Bought and Fasteners). Quinn's F3 and F4 asked for one row each.
Change: keep Bought as the buy row; in Stock to buy and Fasteners add "bought on the Bought row, not an extra purchase" in the Note cell.

**FIX-14. Appendix B Q1 key and T-09 pinned value.** jig_test_plan.md lines 761 and 404.
Key must read 111.9 h, 297.0 h, day 26; T-09 111.90. Owner: SE (plan is not a Wave 2 file).

### NOTE

- N-1 The day plan idles hands on days 20, 21 and 23 (5.8 h, 3.0 h, 2.2 h) because an A phase waits for the previous phase to finish before it starts (g 1047 to 1050). Allowing the next A phase to start the same day gives finish day 24. Day 26 is a conservative figure; keep or change, but say which in the file ("phases do not overlap within a day").
- N-2 Step 19 does not order the lead screw install against the top guide; the 842 mm screw goes up through the nut and anchor bearing before the top guide goes on the cap. Add "before the top guide".
- N-3 Fastener-by-stage table counts the 42 heat-set inserts as placed in Columns and Ring group; no step places them (step 10 says "already in the tower"; hours put the heat-setting in P1 shop work). Add a line "Heat-set inserts are set in the shop (basement_hours.md, Heat-set inserts) before step 10 and step 14."
- N-4 Cold readers will meet "KRE32 studs" (step 14) and "KRE32" appears in no BOM Name; bom.md names "Track roller Schaeffler KRE32-PP-A". Say "track roller studs".
- N-5 print_list.md does not show jobs per row; basement_hours.md counts 29 jobs (3, 3, 5, 6, 2, 1, 1, 1, 1, 6). Add a Jobs column to the Print order table.
- N-6 drilling_templates.md labels R34 to R45 "working value". Quinn's release/topend/_dryrun/drilling_templates.md TD-01 to TD-04 treats them as existing holes. Relabel "per Quinn 12.6.7" when his step closes.
- N-7 Templates: drill-ring template carries hole labels and no diameters; the diameter is in drilling_templates.md. A reader at the drill press needs a diameter table beside each label or a size key in the template header. The arm template edge A label is clipped at the image edge.
- N-8 DN 63 (q) scope holds: no fixture or special tool is named. The 3-4-5 square, the feeler/straightedge on the pads (step 20 says "coplanar" and no tool) and the strap in FIX-6 are ordinary shop items. The release carries more detail (torque, counts) than the three order constraints; the extra detail is consistent and does not conflict.
- N-9 DN 63 (u) numbering (OI-3, OI-4 "closed") does not match bom.md; the gameplan line should name the items ("home switches" and "padlock").
- N-10 "Enable lamp" lights when the drivers are powered. The name suggests the opposite. Rename "power lamp" in the same pass as FIX-5 (term appears in 9 places; tests index it, so re-key together).

## Echo-site table

Release value across files, with the Echo Site Registry (gameplan.md lines 334 to 372) and params.

| # | Value | assembly_order | basement_hours | bom | print_list / cut_list / other | Registry | Verdict |
|---|---|---|---|---|---|---|---|
| E1 | Hands hours, finish day | n/a | 111.90 h, day 26 | n/a | jig_test_plan App. B Q1 and T-09: 110.4, day 25 | not listed | FIX-14 (plan stale) |
| E2 | Print hours | n/a | 297.0 | per-part hours sum to 297.0 | print_list 297.0, margin 3.0 | print 297.1 in 8.6 close | release agrees; DN 63 (l) text 297.1 stale |
| E3 | Printed pieces | n/a | 29 jobs | 37 printed, 73 shop-made, 96 pieces, 50.7 % / 38.5 % | print_list 37 of 73, 50.7 % | not listed | agree |
| E4 | Fastener counts | stage table sums 294, 300, 153, 87, 66, 4 = 904 | n/a | Qty column matches each stage sum (rechecked M6, M4, M5, M8) | bom_purchased 16/44/42/86 | not listed | agree |
| E5 | Roll-in T-nuts | 58 + 44 + 6 = 108 | n/a | 108; spares 12 (Bought) vs 11 (Fasteners) | bom_purchased 108, 120, 12 spare | not listed | FIX-11 |
| E6 | T-nut split | crossbar 58, stem 44, column skins 6 | n/a | 36 saddle, 42 plywood, 8 stand, 16 bracket, 6 skirt | bom_purchased same | not listed | agree |
| E7 | Rails | 6 | n/a | 6, owned 4 + ordered 2; Status "owned" | cut_list: not cut | 6 used, 0 spare | FIX-12 |
| E8 | Rail blocks | 6, 24 M4 x 16 | n/a | 6, spares 2, 8 owned | n/a | 6 used, 2 spare | agree |
| E9 | Parking height | 130.16 above start (lines 19, 59, 83) | n/a | n/a | n/a | Pose park +125 | registry stale; release matches params |
| E10 | Capture end, travel | 500 below start; 630.16 travel | n/a | n/a | n/a | capture 500, travel 625 | travel 625 stale (params `park_stroke` 630.16) |
| E11 | Lead screw bar length | n/a | cut to 841.72 | 841.72 | cut_list 841.72 | 831.56 | registry stale (S-4: 841.72) |
| E12 | N5 rated load | n/a | n/a | 1832.41 N (3 rows); 402.61 N stall | n/a | N5 1852.90 | [PENDING S-5] release uses 1832.41, registry 1852.90 |
| E13 | Plywood | corner (-457.2, -527.2), 42 holes, 42 M6 x 25 | 42 holes, 1 cut | 914.4 square, 42 M6 x 25 | cut_list Qty 2 cuts; templates 42 holes | turned 15 deg, 19 x M6 x 25 | registry stale (T frame, no rotation); cut count FIX-10 |
| E14 | Base frame | crossbar 952, stem 644 | n/a | 952 and 644, 30-6060 | cut_list 952 and 644; stock_allocation same | Star C 559.96, A/B 377.68 | registry stale (DN 63 (c)); cut_list profile name FIX-9 |
| E15 | Columns | R 311, 1540, a 150, b 30, c 270 | n/a | 1540 x 3 of 4 | stock_allocation 1540 x 4 on hand | R 290, top z_S 2056.45 | registry stale (DN 63 (a)) |
| E16 | Link members | pipes | n/a | 6 pipes, 722.0 | cut_list 6 x 722 | rods, gap 742, cut 791.5 | registry stale (DN 63 (d)) |
| E17 | Collet length | n/a | n/a | n/a | print_list z 112.0 | L 96 | registry stale (DN 63 (b)) |
| E18 | Wood blocks | 3, no height (lines 9, 49) | step 15 and 19 rows | none | n/a | not listed | BLOCK-1 |
| E19 | Electrics counts | 3 drivers, 1 supply, 1 isolator, 1 lamp | step 23, 24 | 3 drivers, 1 supply, 1 isolator, 1 padlock, 1 tag, 1 box | n/a | n/a | counts agree; mount missing (BLOCK-2) |
| E20 | Plywood trim | n/a | 1 cut, 30 min | 1 sheet 914.4 | cut_list Qty 2 | 914.4 | FIX-10 |

Registry rows that need an orchestrator edit (the file is outside Wave 2): jack screw bar 841.72; capture travel 630.16; park +130.16 and top_stop +135.16 (built); N5 per S-5; plywood and bolt count; star replaced by T frame; column R 311 and top; link pipes; collet L 112.

## Arc and cold-read summary

- assembly_order.md: purpose line, order constraints, terms, access, steps, fasteners, load/unload. The arc is right; tables carry the content. A reader can do steps 2 to 14, 16, 17, 20, 21 from text and tables. Steps 15, 18, 19, 23 need the changes above.
- basement_hours.md: purpose, rates, operations, totals, day plan. Reads in order; the day plan carries FIX-3 and FIX-4.
- bom.md: purpose, how to read, five tables. Reads in order; statuses and spares need FIX-11 to FIX-13.
- cut_list.md, print_list.md, weld_list.md: short and clear after FIX-9, FIX-10 and N-5.
- drilling_templates.md: hole data for 12 parts; positions need the "jig axis" definition (FIX-8). Templates print at 100 % with a check bar; hole diameters are not on the paper (N-7).
- DN 63 (q) scope: three order constraints (lockout and lamp, T-nuts before covers, wood blocks) are all present; the wood-block rule is the one that lacks a dimension.
