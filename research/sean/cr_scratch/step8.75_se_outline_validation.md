RETURNED (15 gaps)

## Corrections to the brief

Tags: MEASURED (read from a file or a run at this step), DERIVED (arithmetic on those), DECLARED (ruling, Design Note, standard). Files read: `research/sean/jig_test_plan.md` (plan, 160 rows), `step8.75_se_plan_revision.md`, `step8.75_engineer_outline.md` (mtime 2026-12-09 17:45:01), `release/*.md`, `params.yaml` (mtime 18:07:17), gameplan DN 63 (o). Scan script and log: `D:/Unleashed Robotics/_scratch/cutjig/m875_w4_outline_val/scan.py`.

| # | Brief or outline statement | Reading | Tag |
|---|---|---|---|
| 1 | Rows O-01 to O-27 and T-01 to T-14 | Revised plan has no row O-03 (merged into O-01) and no row T-10 (merged into T-09). It adds O-28 and K-17. Verdict count: 39 O and T rows plus O-28 plus K-17 | MEASURED |
| 2 | OPEN-1 to OPEN-7 | The outline defines OPEN-1, 2, 3, 4, 6, 7. OPEN-5 has no entry. The unnumbered bullet "Other" (R1 product wording) is the only item unlisted by number | MEASURED |
| 3 | "[PENDING S-4] lines now get capture 505.00, rail-end gap 10.00" | Plan pins S-03 505.00, S-04 10.00, S-11 5 (`guide.capture_margin`). Live params has none of it yet: `jackscrew.anchor_z` 1042.94, `jackscrew.bar_length` 836.72, `tower.rail_overrun` 244.50, no `guide.capture_margin`. S-3 landed: `tower.skirt` 17.5, `tower.height_total` 299.0 | MEASURED |
| 4 | Outline correction 5: "print_list.md tower row reads 300.0 until the rebuild" | `release/print_list.md` was regenerated 18:30:08 and the tower row reads 299.0. The same regeneration set the printer total to 297.7 h (`print_list.md` line 21; `basement_hours.md` line 145). Outline R4, T3 and the Q1 row say 297.1 | MEASURED |
| 5 | Plan Appendix B Q1 key and T-12 baseline "297.1" | Stale against the regenerated tables (297.7). The plan Pinned values row already says 297.7. Plan edit is outside my file set; reported here | MEASURED |
| 6 | Outline GL17 and correction 3: lead screw cut to 836.72 | DN 63 (o) sets `jackscrew.bar_length` 841.72 (plan Pinned values, S-11, R-16) | DECLARED |
| 7 | OPEN-1 "ring group rests on the stop sleeves" | No release table, no params part and no parts_cache part is named "stop sleeve". `lift_stack.py` line 139 names `stop_sleeve_{x}` only as a layout envelope box; Quinn's gameplan (12.4 manager open) gives it OD 50 and 11.68 mm to the drill bevel; gameplan header finding F20: "ruling 19's stop sleeve has no bom.md row or part". Where it sits and when it is fitted is stated nowhere | MEASURED |
| 8 | Outline GL30: "The mesh is the zone under the drill ring and around the lead screws" | Gameplan 8.7.2 line 165 and DN 55 (8) ("Gear guard deleted") name the mesh as the thing the lockout protects; Quinn's gameplan 12.1a item 4 sizes a down-facing bevel ring and pinions. Reading: the mesh is the bevel-gear mesh of the drill ring with the drive pinions. No file defines it as a zone around the lead screws | DERIVED |
| 9 | Outline GL31: the hood is "the cover over a motor" | `params.yaml` `frame_upper.tie_bridge` names "Quinn's hood_23c", a layout envelope at the drive motors. No hood is a built part in the 31 | MEASURED |

## 1. Row verdicts (O-01 to O-28, T-01 to T-14, K-17)

Outline line ids as in the outline file (R, GL, G, L, U, T, X). "Line to change" ids refer to section 3 below.

| Row | Verdict | Outline line that satisfies it, or what is missing |
|---|---|---|
| O-01 | PASS | G1 to G26 name all 31 parts (checked part by part: crossbar G2, stem G2, corner brackets G3, saddles G5, stand receiver G5, cell box G5, column G6, tower G7, rails G9, tie arcs G11, rings G12, roller carriers G12, brackets G12, link sockets and pipes G12, arm post G16, arm G16, cleat block G17, load-cell seat and carrier G18, anchor block G19, motor G19, lead screw G19, top guide G19, pad G21, holder, collet, PTFE washer, wingnut G22). Step numbering is a script check in `release_check.py` C6 |
| O-02 | GAP | Floor strips are named in no line. The coverage table claims "floor strips: G4"; G4 reads "Match-drill the plywood from below ... bolt it on with 42 M6 x 25 and fender washers" and has no floor strip (`bom.md` Stock to buy: 60 x 2 flat, 952 and 644 under the bars). Anchor cover G19, washer plates G12, strips G17 and G18, plywood G4 pass |
| O-03 | N/A | Merged into O-01 (revision merge map) |
| O-04 | GAP | G2 and G3 carry the order ("Put the T-nuts into the crossbar slots ... before anything covers a slot"; "Set the stem ... only after both bars carry their nuts") and the counts agree with `bom.md` (58 + 44 + 6 = 108). Missing: the line that commits the Covers and Needs column or ledger table that `test_O04` reads. R7 lists tool, access, fastener count and table only |
| O-05 | PASS | G4 before G10 (plywood before columns stand); G9 before G13 (rails before blocks); G12, G13 before G16, G17 (ring group before arms: "The ring group goes up the rails before the arms ..."); G17 "in that order because the heads must be under the arm before the keeper locks it"; G7 ("nuts and washers in the pockets under the cap before the cap goes on") before G19; G13 "stabilizer blocks before lift blocks" |
| O-06 | GAP | G15 states 262 mm and 170.99 mm. The row requires both radii (262 on the lobe axis, 265.04 at the lobe corners) in the release text. Add 265.04 |
| O-07 | PASS | G13 "Feed the ring group up the rails from the bottom end". The clearance probe is a test item and needs no further outline line |
| O-08 | GAP | G14 says "the release names how the group is held from sliding down" and names none. Sean ruled it (stop sleeves). Line G14 must change (section 3, C1). Order position passes: G14 sits between G13 and G19 |
| O-09 | PASS | R7 "lists steps with the tool, the access, the fastener count and size, and the table"; tools and keys appear in G3, G5, G9, G11 and R2. The hex key list in T7 is short one size (see O-13) |
| O-10 | GAP | Counts match `bom.md` on G2 to G5, G9, G11, G17 to G19. Missing: G12 states no counts for the M5 screws (12 x M5 x 20 sockets to drill ring, 12 x M5 x 30 sockets to stabilizer ring, 12 x M5 x 25 top brackets, 18 x M5 x 30 bottom brackets, 12 x M5 x 50 cross pins with nylock nuts) or the 9 shoulder screws; G13 states no M4 x 16 for the block flanges (24; `bom.md` M4 x 16 = 96 + 24 + 24 = 144, the outline carries 120); G7 and the tower step state no heat-set insert count (24 M4, 60 M5, 12 M6) or where they go in; G22 states no count for the holder screws (4 M6 x 16); fender washer counts (86) appear in no step beyond G4 |
| O-11 | GAP | R7 commits a table cell per step. Numbers that have no release-table home as written: 58 and 44 (G2: `bom.md` carries only the 108 total), 262 and 170.99 (G15: assembly header only), 8 N m (G16), 0.05 mm (G21: `drilling_templates.md` hit is unrelated), 150 mm clip pitch (G23), 340 mm drop line (in `bom.md` and `basement_hours.md`; G23 cites params). The outline must name the table that takes each |
| O-12 | PASS | G17 "snug 2 N m", G18 "snug 2 N m", GL34 |
| O-13 | GAP | T7 lists hex keys, torque wrench, tommy bar, trestles, straightedge, feeler set, heat-set iron, tap set, grease, isolator, lockout tag. Missing: 2 mm hex key (M2.5 x 8 home-switch screws, G19; T7 starts at 2.5 mm), shim set 0.1 / 0.2 / 0.5 (G21), cable clips and strain relief (G23), open-end wrench for the M10 locknut (G19), the supply and drivers (OPEN-2, now ruled into the BOM). Isolator and tag move to BOM Bought rows (K-17) |
| O-14 | GAP | "coplanar" G21, "enable lamp" G25 and G26, "box beside foot c" G23, "bottom end" G9 and G13 pass. "before the stem" appears in no line: G2 and G3 say "before anything covers a slot" and "only after both bars carry their nuts", and `release_check.py` C6 matches the literal phrase. "locked out" appears in R10 only; L1 and U1 say "lock out" |
| O-15 | PASS | L1 "lock out the drivers at the isolator, tag it, and confirm the enable lamp is OFF"; L3 then L4 "Only after the hands are clear, restore power"; U1 before U2. L0 wording defect in section 3 (C7) |
| O-16 | PASS | R10 "There is no park pin, block, flag or gear guard in this build, and the rule that the drivers are locked out ... takes their place"; L0 |
| O-17 | GAP | G25 mounts and wires the lamp before the dry run (passes). Isolator, lockout tag, drivers and supply are tagged [OPEN-2] in G25, GL28 and T7; they must become BOM Bought rows with a standard or model (K-17) |
| O-18 | PASS | G23 "drop line 340 mm out with a strain relief, down the outboard column flank to the saddle, and along the base slots to the cell box beside foot c, clipped every 150 mm, through one M20 gland, 3 leads and 1 supply"; G24 flags the a and b route as a working value [OPEN-7] |
| O-19 | PASS | G5 "screw the cell box to the plywood beside foot c with 4 wood screws and the cable gland on the +x wall" |
| O-20 | PASS | G21 "coplanar to 0.05 mm, checking with a straightedge across the three and a feeler set ... as a fitting step" |
| O-21 | PASS | G26 "The dry run comes after the lift stack, the pads, the cable route and the lamp ... confirm the enable lamp is dark when the drivers are off". Numbers added under C3 |
| O-22 | PASS | X1; section 7 covers all nine Appendix A classes (phase, DN and ruling, step and gate, params keys, status words, coordinates, pose letters, personas, part ids). Scan of the 101 outline lines outside brackets and backticks: 0 hits in all nine patterns, 0 number-without-bracket lines (`scan.py`) |
| O-23 | GAP | Present: park, start, capture end (GL32), ring group, tie ring, cleat block, keeper, Dold nut, lift stack, directions (R12). Missing plain-name entries: top bracket, bottom bracket, roller carrier, link socket, link pipe (listed inside GL03, not defined), arm post (G16, no entry), corner bracket (G3), spreader strip, floor strip, stop sleeve, drop line (G23), bridge arc (G11). GL30 (mesh) and GL31 (hood) define the terms in ways no file supports (Corrections 8, 9; OPEN-4) |
| O-24 | GAP | Q3 has no line (question table below). X4 states the pass rule and Q8 |
| O-25 | GAP | X4 states reader A and the answers-removed copy. The third control (cut_list 1540 changed to 1450, reader reports 1450) is absent from X4 |
| O-26 | GAP | The outline has 26 step sentences (G1 to G26), 8 table sentences, 7 load and unload sentences: the count threshold passes. The row asks for one topic sentence per step group in plain names. R6 and R7 promise named stages and a stage-opening sentence; section 2 has no stage lines and no stage grouping (the eight names exist only in section 7: Lay out, Base, Columns, Ring group, Arms and load cells, Lift stack, Core stand, Cables and dry run). Add the eight stage sentences and group G1 to G26 under them |
| O-27 | PASS | X3 "The outline is validated against every O row before the prose, and the prose is written only after that validation is signed". This file is that validation; it returns, so the signature moves to the re-check (section 5) |
| O-28 | GAP | Same line as O-08. G14 must state that the ring group rests on the stop sleeves and no step lifts it off before the screws engage, and the line must carry the phrase "stop sleeve" (`test_O28`). Plus the stop-sleeve placement question (Corrections 7; section 4, OPEN-1) |
| T-01 | PASS | R9 "The tables are generated from the design and checked by a script" |
| T-02 | PASS | T4 "answer where every hole and feature goes on each shop-made part" |
| T-03 | PASS | T4 "agree with the model's holes in count, diameter and position" |
| T-04 | PASS | T4 same sentence; the agreement is two-way |
| T-05 | PASS | G4 "42 M6 x 25"; T4 "the plywood match-drilled" |
| T-06 | PASS | T4 "three parts marked out from a 1:1 paper template (drill ring, stabilizer ring, descent arm)". The 100 mm bar check on the printed template is a manual step in T-06 and needs no outline line |
| T-07 | PASS | T4 "in count, diameter and position" |
| T-08 | PASS | R3 "no welding"; T5 "it states no welds" |
| T-09 | PASS | T6 "agrees with the assembly stages one for one"; R5 "110.4 hours". The hours sum line is a script check |
| T-10 | N/A | Merged into T-09 (revision merge map) |
| T-11 | PASS | R5 "110.4 hours over 25 days of a 30 day month" |
| T-12 | PASS | R4, R5, R6 ("the printer column shows which printed group is ready for it"). Value 297.1 in R4 and T3 changes to 297.7 (C4) |
| T-13 | PASS | T1 and T2 "agrees with the cut list on stock lengths" |
| T-14 | PASS | R3 "no outside service"; T8 "the lead screw bar is bought plain and turned in your shop". `bom.md` line 52 "buy with machined ends if offered" is a release fix, not an outline fix |
| K-17 | GAP | The outline carries isolator, tag, drivers and supply as tags (GL28, G25, T7 with [OPEN-2]). The line must say the four items are BOM Bought rows with qty, model or standard and an owned-or-buy cell. The model or standard itself is unanswered (plan question 3) |

Tally: 39 O and T rows (O-03, T-10 N/A): 25 PASS, 14 GAP (O-02, O-04, O-06, O-08, O-10, O-11, O-13, O-14, O-17, O-23, O-24, O-25, O-26, O-28), plus K-17 GAP = 15 gaps.

## 2. Cold-read questions (Appendix B)

| Q | Outline line(s) | Every listed fact has a line? |
|---|---|---|
| 1 | R4, R5 | 110.4 (R5) yes; day 25 (R5, "over 25 days") yes; 297.1 sits in R4, not R5 (the coverage table maps R5 only) and is stale: 297.7 live. Plan Appendix B key also needs 297.7 |
| 2 | T2 | Yes: 3 x 1540, 952, 644, whole, none cut or bought |
| 3 | none | No. T1 (the mapped line) says nothing about rails or blocks. Facts without a line: 6 rails of 1200 mm, 6 blocks plus 2 spare (the 2 spare is inside a bracket in G13, not in the sentence), none bought. GL14, GL15 and G9 name rails and blocks without counts or ownership |
| 4 | R3, T5, T8 | Yes: no welding, no outside service, plain bar turned in the shop |
| 5 | T4, G4, GL44 | Yes: drill ring, stabilizer ring, descent arm; plywood match-drilled |
| 6 | G2, G3 | Yes: nuts before stem ("Put the T-nuts ... before anything covers a slot", "only after both bars carry their nuts"); joints cover the slots ("because the brackets cover the nut ends") |
| 7 | G15 | Yes: "the ring cannot pass an installed arm" |
| 8 | L1, R10, U1 | Yes: locked out at the isolator, tagged, enable lamp OFF. The isolator and tag need BOM rows (K-17) so the reader can find them |
| 9 | G21, GL35, GL36 | Yes: shim set 0.1 / 0.2 / 0.5, straightedge and feeler set, 0.05 mm |
| 10 | G23 | Yes: box beside foot c, 3 leads and 1 supply, M20, 150 mm |

Q3 is the only question with no answering line. Q1 holds one wrong value.

## 3. Outline lines to change

C1 OPEN-1 (G14, GL list, G13, O-08, O-28). Replace G14 with: "From the moment the six blocks are on the rails until the lead screws engage, the ring group rests on the three stop sleeves, and no step lifts it off them [DN 63 (o) OPEN-1; plan O-08, O-28]." Add a glossary entry for the stop sleeve once the Designer says what it is and where it sits. The order must also fit: the outline fits the lift stack at G19, after the hold must start (G13). If the sleeves belong to the lift stack, the Designer adds a step before G13 that fits them (plus a BOM row, a cut-list or print-list row and a hours row), or the ruling cannot hold the group. The section 6 OPEN-1 entry becomes "ruled".

C2 OPEN-2 (GL28, G25, T7, T1, section 6, correction 10). GL28: "The drivers are the three motor drivers with their supply, and the isolator is the switch that cuts them; the lockout tag is the tag hung on the open isolator [bom.md Bought; plan K-17]." G25 and T7: drop the [OPEN-2] tag; T7 keeps the tools and moves isolator and tag to the BOM. The model or standard for each is a Sean question (plan question 3).

C3 S-4 pins (GL32, G26, G9, correction 1, section 6 S-4 row, the [PENDING S-4] legend). Replacement text:
- GL32: "The start position, the loading position, the parking position and the capture end are four named ring heights measured from the start position: loading 125 mm above, parking 130.16 mm above, capture end 500 mm below [Pinned values; `step8_sweep.json` dz_range; DN 63 (h)]."
- New line after GL32: "The capture room is 505.00 mm, the 500 mm core capture plus a 5 mm margin, and the lift block ends 10.00 mm short of its rail end at the top stop [plan S-03, S-04, S-11; `guide.capture_margin`, `guide.rail_end_margin_min`; DN 63 (o)]. Both read RED until the build lands."
- G26: "... command the ring from its parking position to the capture end, 630.16 mm of travel, by hand command and back ... [Pinned values; `guide.stroke`; plan O-21]."
- G9: add that the lift rail sits 5 mm higher on the column than the stabilizer rail (`guide.lift_rail_z` [589.5, 1789.5], `guide.rail_z` [584.5, 1784.5]; DN 63 (o)); the builder positions the two rails differently.
- Correction 1 and section 6: S-4 is ruled; delete "[PENDING S-4]" and "options with numbers to come from a study".
The anchor stack also sits 5 mm lower, so the column hole rows for the load-cell seat and carrier in `drilling_templates.md` move on regeneration; no outline line carries those positions.

C4 Values. R4, T3 and the Q1 row: 297.1 to 297.7 (margin 2.3 h of 300). G8: delete or restate as "The tower stands 299.0 mm tall [`print_list.md` tower row; DN 63 (n) S-3]"; the table already reads 299.0, so correction 5 and the "re-read" clause are stale. GL17 and correction 3: 836.72 to 841.72 [`jackscrew.bar_length`; DN 63 (o)]; stock is a 1000 mm bar, the cut still fits.

C5 O-02. G4: add "lay the 60 x 2 floor strips under the bars" with its table [bom.md Stock to buy].

C6 O-04, O-26. R7: add "and which slot lines it covers and which nuts it needs". Insert the eight stage sentences from section 7 ahead of G1, G2, G6, G12, G16, G19, G22, G23; one sentence per stage saying what is done and why it comes there.

C7 O-06, O-10, O-11, O-13, O-14 text edits.
- G15: add 265.04 mm at the lobe corners.
- G12: add the M5 counts above and the 9 shoulder screws; G13: add 24 M4 x 16 at the block flanges; G7: add the heat-set inserts (24 M4, 60 M5, 12 M6) pressed in before the parts that take them; G22: add 4 M6 x 16.
- G2, G15, G16, G21, G23: name the release table that carries 58 and 44, 262 and 170.99 and 265.04, 8 N m, 0.05 mm, 150 mm and 340 mm.
- T7: add 2 mm hex key, open-end wrench for the M10 locknut, shim set, cable clips, strain relief.
- G3 or G2: use the words "before the stem is set". L1 or U1: use "locked out".
- L0: "the self-locking lead screws and the enable lamp keep the ring where you leave it" credits a lamp with holding the ring. Say the self-locking lead screws hold the ring and the lamp shows the drivers are powered.

C8 O-23, O-24, O-25. Add glossary entries for top bracket, bottom bracket, roller carrier, link socket, link pipe, arm post, corner bracket, spreader strip, floor strip, drop line, bridge arc, stop sleeve. T1 or a new T line: 6 rails of 1200 mm and 6 blocks with 2 spare, on hand, none bought (Q3). X4: add the third reader (1540 changed to 1450). Replace GL30 and GL31 per OPEN-4 below.

C9 Style, CLAUDE.md directness rules. R9 "a defect to report and not a choice for you to make" and G21 "as a fitting step and not a qualification test" state a rejected alternative nobody proposed in the release text; state the claim (G21: "as a fitting step"). G14 as written describes the release instead of the building ("the release names how ..."); C1 fixes it. G17 and G19 run 80 to 100 words and list 10 to 14 items; the prose splits them. G20 carries a design-review fact (named exceptions to a 10 mm gap rule) with no builder action after it; keep only if the Designer wants the reader told not to file or shim those gaps.

Lines checked and unchanged: R1 to R3, R6 to R8, R10 to R12, GL01 to GL16, GL18 to GL29 (except GL28), GL33 to GL44, G1, G3, G5, G10, G11, G16 to G18, G20, G23, G24, L1 to L4, U1, U2, T1 to T6, T8, X1 to X4.

## 4. OPEN-1 to OPEN-7

| Item | Status | Options the outline gives | Blocks a plan row? |
|---|---|---|---|
| OPEN-1 | Ruled (DN 63 (o): stop sleeves) | Prop, strap or stop sleeves (plan O-08) | Not the text test: `test_O28` needs only the phrase. The truth of the line is blocked: the stop sleeve is no part, no BOM row (F20) and no step; its fit time must precede G13. Designer and Sean: what it is, where it sits, which step fits it |
| OPEN-2 | Ruled into the BOM (DN 63 (o)) | BOM row or declared the user's (DN 63 (o) picks the BOM row) | O-13, O-17, K-17 stay RED until a model or standard per item exists (plan question 3, unanswered) |
| OPEN-3 | Open, goes to Designer and Writer | Trestles and tommy bar in the T7 tools table (the outline's choice), or BOM rows | No: O-13 accepts "bom.md or a Tools and supplies table". GL42 gives the tommy bar by use (hand bar in the wingnut holes); `params.yaml` line 243 carries `tommy_bar_length` 107.7512, so the bar has a length to state |
| OPEN-4 | Open, goes to Designer and Writer | Define "mesh" and "hood", or delete them | O-23 text only. Evidence for the Designer: mesh = the drill ring's bevel gear mesh with the drive pinions (Corrections 8), hood = Quinn's motor envelope, not a built part (Corrections 9). Recommended: define mesh as the gear mesh; drop "hood" from the tie ring line (bridge arcs outboard of the motors, clearance 10.0 per `frame_upper.tie_bridge`) |
| OPEN-5 | No entry in the outline | none | The Manager names it or strikes it; the "Other" bullet (R1 product wording, Sean confirms) is the only unnumbered item |
| OPEN-6 | Open, goes to Designer and Writer | L2 says "loading position" with no offset | No. The plan pins load +125 and park +130.16 (DN 63 (h)); the Designer confirms the loader means load. GL32 carries both numbers (C3) |
| OPEN-7 | Open, goes to Designer and Writer | G24 flags the a and b crossbar-slot route as a working value | No: O-18 asks for that flag and G24 has it |

## 5. Order check (O-04 to O-08)

| Constraint | Outline order | Verdict |
|---|---|---|
| T-nuts before any covering part | G2 (crossbar, stem) and G6 (columns) before G3, G4, G5, G7, G9 | PASS |
| Stem set after both bars carry nuts | G2 then G3 | PASS |
| Plywood and base before columns stand | G4, G5 before G10 | PASS |
| Rails before blocks; stabilizer blocks before lift blocks | G9 before G13; G13 states the order | PASS |
| Ring group before arms, anchors, motors, load cells | G12, G13 before G16 to G19 | PASS |
| Cleat sequence | G17 (bolts, nuts far flank, arm along the column width, keeper) | PASS |
| Hold between blocks-on-rails and screws-engaged | G14 sits between G13 and G19; the hold must also cover G15 to G18 and the sleeves must exist at G13 | order PASS; content GAP (C1) |
| Dry run after stack, pads, cables, lamp | G26 after G19, G21, G23, G25 | PASS |

Order beyond the rows: no outline step connects the lift motors (9 on the ring, 3 lift) to the drivers and supply; gameplan header finding F21 lists the same gap. G26 commands a hand run, which needs that wiring. This is outside O-01 to O-28; it goes to the Designer with OPEN-2.

## 6. mtime ordering fact

- Outline `step8.75_engineer_outline.md`: last edit 2026-12-09 17:45:01.
- Plan revision `step8.75_se_plan_revision.md`: 18:35:13; plan `jig_test_plan.md`: 18:34:26.
- Release files today: `assembly_order.md`, `bom.md`, `cut_list.md`, `drilling_templates.md`, `weld_list.md` 14:21:41 (unrewritten); `basement_hours.md` and `print_list.md` 18:30:08 (script regeneration of tables, not prose).
- This file is written after 17:45:01 and after every release file listed. `test_O27` (validation mtime earlier than the rewritten `assembly_order.md`) reads red now and reads green only after the Writer rewrites that file.
- The outline changes in section 3 are edits after this file, so the outline's last-edit mtime will exceed this file's mtime. The re-check file must be written after the last outline edit and before the first prose write. Plan O-27 says the file "ends SIGNED"; the brief puts the verdict on the first line. The verdict is on line 1 and repeats on the last line here; `test_O27` reads both.
- Regenerating `basement_hours.md` or `print_list.md` after the re-sign is table output; it does not count as release prose and `test_O27` compares `assembly_order.md` only.

RETURNED (15 gaps)
