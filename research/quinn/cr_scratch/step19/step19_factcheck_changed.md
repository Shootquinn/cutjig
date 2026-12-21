# Step 19.3b Fact-Check: changed sentences and tables

Date 2026-12-21. Target `report_draft_final.md` (414 lines). List: `step19_editor_revision_log.md` section 5. Sources: `release/bom.md` (bom.md), `release/topend/bom.md` (topend/bom.md), `release/electrical.md` (el), `release/instrumentation_plan.md` (ip), `release/assembly_order.md` (AO), `ASSEMBLY.md` (ASM), `step19_engineer_qmod_release.md` (19.1b record), `step19_number_sources_addendum.md` (addendum), `step13_fact_check.md`, `step18/sources/dm556_manual_v1.pdf`.

## 1. Changed sentences

| line | sentence | claim | source and line | result | corrected text | owner |
|---|---|---|---|---|---|---|
| 28 | M6 screws from below attach the plywood sheet to the T. | M6, from below, plywood to T | bom.md 111 (42 x M6 x 25, "plywood to the bar bottom slots, from below"); AO 87 | VERIFIED | | |
| 34 | A printed bracket attaches the bottom of each column to the base. | printed foot bracket per column | bom.md 18 (foot_saddle, 6, PLA), 110; AO 33 | VERIFIED | | |
| 34 | A second printed bracket attaches the top of each column to its top bar. | printed top bracket per column | bom.md 110 ("3 top C up into the top bar bottom slots"); step13_fact_check.md 16 (QMOD FRAME foot_saddle_top_a to c) | VERIFIED | | |
| 34 | A printed corner bracket attaches the ends of two top bars to each other at each corner of the top triangle. | printed bracket at each of 3 corners | gameplan.md 1385 (Carlos elbow x3 replaces the 6 top gussets); step13_fact_check.md 16 (QMOD FRAME, Carlos) | VERIFIED | | |
| 34 | Two printed T brackets attach the two extrusions of the base to each other. | 2 T brackets | bom.md 34 (t_joint, 2), 102 | VERIFIED | | |
| 34 | M6 screws in roll-in T-nuts attach each bracket to the slots of the base or of a top bar. | "each": M6 in roll-in T-nuts for every bracket of the paragraph | bom.md 102 (base T, M6 x 16), 110 (foot and top saddles, M6 x 22, bar slots), 114 (192 roll-in T-nuts: frame 96 + base 96). The frame 96 counts the release top_gusset screws (bom.md 103, 24 x M6 x 16; AO 32). Carlos's elbow has no fastener row in bom.md 96 to 134 or any named source. | UNVERIFIED (corner bracket only; the other three brackets VERIFIED) | Source needed: the screw holes of the Carlos elbow body in the QMOD (hole size and the slot each hole faces), 19.1b-type read | Engineer |
| 34 | The bracket at the bottom of each column has no screw into the column. | "no" screw into the column | ASM 40 ("no bolt in the column"); AO 33; bom.md 110 (all 48 saddle screws go into bar slots) | VERIFIED | | |
| 59 | A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. | brass, 4 x M3 | bom.md 62 ("4 x M3 into the stabilizer ring"), 121 (12 x M3 x 8, 4 per nut) | VERIFIED | | |
| 59 | One turn of the Tr10x8 leadscrew moves the lead nut 8 mm. | Tr10x8, lead 8 | bom.md 20, 61 | VERIFIED | | |
| 59 | Thus, one motor turn moves the sled 0.08 mm through the 100-to-1 gearbox. | 8 / 100 = 0.08 | bom.md 63 (100:1); arithmetic | VERIFIED | | |
| 59 | A shaft collar on each leadscrew is on the ball bearing in a printed top guide. | collar on the 6000-2RS in the top guide | ASM 46; bom.md 49, 124 | VERIFIED | | |
| 59 | Four M6 screws attach each top guide near the top of its column. | 4 x M6 per top guide, on the column | ASM 30 ("column +t face, 4 x M6 x 16"); bom.md 105; AO 106 | VERIFIED | | |
| 59 | Thus, the weight of the sled goes from each lead nut through its leadscrew and top guide to its column. | load path | ASM 56 | VERIFIED | | |
| 73 | Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring. | M5, both pipe ends | bom.md 24 (link_socket, 6), 129 to 132 | VERIFIED | | |
| 73 | Four M5 screws attach the two parts of the stabilizer collar to the outer barrel. | 4 x M5 | bom.md 133 (4 x M5 x 35 + nut, te_barrel_collar) | VERIFIED | | |
| 79 | Thus, most of the drill weight goes from the bevel ring gear through the pinions, shafts and support boxes to the drill mounting ring. | "most" | report line 77 (L12, locked: "most of the drill weight") | VERIFIED | | |
| 93 | The flange of the drill bevel attaches to the wall of the back cap with 12 M6 screws. | 12 x M6, flange to back cap wall | topend/bom.md 56 (TB-31, 12 x M6 x 16, "drill flange skirt to back cap wall") | VERIFIED | | |
| 137 | The collet holder attaches to the 644 mm extrusion of the base T. | location, 644 mm | 19.1b record lines 20, 26, 28, 37 (collet holder bottom z 81.05 = stem top z 81.05; stem 644.00 MEASURED); bom.md 35, 108 | VERIFIED | | |
| 143 | The wing nut is 230.5 mm across. | 230.5 mm | 19.1b record line 41 (230.43 mm MEASURED, to 0.5 mm); addendum item 1 | VERIFIED | | |
| 234 | The bill of materials puts each part in one of five classes. | "each", five | bom.md 13 to 41, Class column: five values (whole-8020, plate-jigsaw, sheet, printed, bought); Table 1 lines 155 to 229: 75 rows, every row in one of the five | VERIFIED | | |
| 234 | The five classes are whole extrusions, plates that a jigsaw cuts, cut sheet, printed parts and supplied parts. | class names | bom.md 13 to 41 (whole-8020, plate-jigsaw, sheet, printed, bought) | VERIFIED | | |
| 247 | The drill group uses the X driver position on the RAMPS board, and the iris group uses the Y position (Figure A1, Table A1). | X drill, Y iris | report line 311 (Table A1); el 27, 28 | VERIFIED (Table A1). Figure A1 placement is 19.4 (findings FC-1); `output/electrical/wiring_schematic.png` exists | | |
| 253 | The maximum current is 2.1 A for the drill drivers and 2.7 A for the iris drivers. | 2.1 A peak, 2.7 A peak | el 52, 53 | VERIFIED | | |
| 336 | The logger connects to the Arduino Mega through Universal Serial Bus (USB). | USB | bom.md 74 ("G-code host over USB"); ip 77 | VERIFIED | | |
| 360 | A DM556 keeps the full current in its motor when the motor does not turn and its switch 4 is on (Leadshine, 2009). | SW4 ON: standstill = dynamic current | DM556 manual p.10, Standstill current setting ("ON meaning that standstill current is set to be the same as the selected dynamic current") | VERIFIED | | |
| 360 | All six DM556 drivers have switch 4 on. | "all six" | el 20 ("DM556 SW4 ON on all six drivers"); ip 17; bom.md 65 (6 drivers) | VERIFIED | | |
| 360 | The constant comes from a fit to all samples (Table B1). | one constant, all samples | report line 390 (Table B1 calibration row); ip 115, 117, 120 | VERIFIED | | |

## 2. Table 1 (report lines 155 to 229, 75 rows)

| line | row | claim | source and line | result | corrected text | owner |
|---|---|---|---|---|---|---|
| 155 | Table 1: Column / 3 / 30-6060, 1540 mm | count, size, material | bom.md 16 | VERIFIED | | |
| 156 | Table 1: Top bar / 3 / 30-6060, 980 mm | count, size, material | bom.md 36 | VERIFIED | | |
| 157 | Table 1: Base extrusion / 1 / 952 mm | count, size, material | bom.md 33 | VERIFIED | | |
| 158 | Table 1: Base extrusion / 1 / 644 mm | count, size, material | bom.md 35; 19.1b record line 26 | VERIFIED | | |
| 159 | Table 1: Sled base / 1 / marine-grade plywood, 20 mm | count, size, material | bom.md 30, 59 | VERIFIED | | |
| 160 | Table 1: Drill mounting ring / 1 / 6061-T6, 12 mm | count, size, material | bom.md 17 | VERIFIED | | |
| 161 | Table 1: PTFE washer / 1 / 1.3 mm | count, size, material | bom.md 40 | VERIFIED | | |
| 162 | Table 1: PTFE sleeve / 1 / 3.0 mm | count, size, material | bom.md 82; params.yaml 901 (t 3.0) | VERIFIED | | |
| 163 | Table 1: Planet washer / 16 / PTFE 1.0 mm | count, size, material | topend/bom.md 27 (TB-23) | VERIFIED | | |
| 164 | Table 1: Gearbox washer / 3 / PTFE 2.0 and 1.0 mm | count, size, material | topend/bom.md 28 (TB-24) | VERIFIED | | |
| 165 | Table 1: Planet plate / 5 / steel 2.0 mm | count, size, material | topend/bom.md 29 (TB-25), 77 (TB-47) | VERIFIED | | |
| 166 | Table 1: Column bracket / 6 / PLA | count, size, material | bom.md 18 | VERIFIED | | |
| 167 | Table 1: Base T bracket / 2 / PLA | count, size, material | bom.md 34 | VERIFIED | | |
| 168 | Table 1: Corner bracket / 3 / PLA | count, material | gameplan.md 1385 (Carlos elbow x3; addendum item 15 cites 1383); gameplan.md 497 (PLA default) | VERIFIED (citation repair) | Addendum item 15: "gameplan.md line 1383" to "gameplan.md line 1385" | Engineer |
| 169 | Table 1: Rail stop / 3 / PLA | count, size, material | bom.md 27 | VERIFIED | | |
| 170 | Table 1: Top guide / 3 / CF-PC | count, size, material | bom.md 37 | VERIFIED | | |
| 171 | Table 1: Screw support / 3 / CF-PC | count, size, material | bom.md 29 | VERIFIED | | |
| 172 | Table 1: Bearing block bracket / 6 / PLA | count, size, material | bom.md 14 | VERIFIED | | |
| 173 | Table 1: Pipe socket / 6 / PLA | count, size, material | bom.md 24 | VERIFIED | | |
| 174 | Table 1: Stabilizer collar part / 2 / PLA | count, size, material | QMOD te_barrel_collar_a, two bodies (addendum 21); report line 73 | VERIFIED | | |
| 175 | Table 1: Support box / 3 / CF-PC | count, size, material | topend/bom.md 17 | VERIFIED | | |
| 176 | Table 1: Drill bevel / 1 / CF-PC | count, size, material | topend/bom.md 11 | VERIFIED | | |
| 177 | Table 1: Iris bevel / 1 / CF-PC | count, size, material | topend/bom.md 12 | VERIFIED | | |
| 178 | Table 1: Iris flange / 1 / PLA | count, size, material | topend/bom.md 13 | VERIFIED | | |
| 179 | Table 1: Drill pinion / 3 / CF-PC | count, size, material | topend/bom.md 14 | VERIFIED | | |
| 180 | Table 1: Iris pinion / 3 / CF-PC | count, size, material | topend/bom.md 15 | VERIFIED | | |
| 181 | Table 1: Back cap / 1 / PLA | count, size, material | topend/bom.md 18 | VERIFIED | | |
| 182 | Table 1: Gearbox ring gears, 1 part / 1 / CF-PC | count, size, material | topend/bom.md 19 | VERIFIED | | |
| 183 | Table 1: Input planet / 5 / CF-PC | count, size, material | topend/bom.md 20 | VERIFIED | | |
| 184 | Table 1: Output planet / 3 / CF-PC | count, size, material | topend/bom.md 21 | VERIFIED | | |
| 185 | Table 1: Input spider / 1 / PLA | count, size, material | topend/bom.md 22 | VERIFIED | | |
| 186 | Table 1: Output spider / 1 / PLA | count, size, material | topend/bom.md 23 | VERIFIED | | |
| 187 | Table 1: Planet carrier ring / 1 / PLA | count, size, material | topend/bom.md 24 | VERIFIED | | |
| 188 | Table 1: Sun shaft / 1 / CF-PC | count, size, material | topend/bom.md 25 | VERIFIED | | |
| 189 | Table 1: Collet / 7 / PLA | count, size, material | bom.md 15 | VERIFIED | | |
| 190 | Table 1: Collet holder / 1 / PLA | count, size, material | bom.md 31 | VERIFIED | | |
| 191 | Table 1: Clamp sleeve / 1 / PLA | count, size, material | bom.md 19 | VERIFIED | | |
| 192 | Table 1: Wing nut / 1 / PLA | count, size, material | bom.md 41 | VERIFIED | | |
| 193 | Table 1: Core holder bracket / 2 / PLA | count, size, material | bom.md 32 | VERIFIED | | |
| 194 | Table 1: Bracket plate, core holder / 2 / PLA | count, size, material | bom.md 28 | VERIFIED | | |
| 195 | Table 1: Linear rail, 1200 mm / 3 / HGR15 | count, size, material | bom.md 26, 77 | VERIFIED | | |
| 196 | Table 1: Linear rail, 200 mm / 3 / cut from 1 rail of 1200 mm | count, size, material | bom.md 26, 77 | VERIFIED | | |
| 197 | Table 1: Bearing block / 6 / HGH15CA | count, size, material | bom.md 13, 78 | VERIFIED | | |
| 198 | Table 1: Leadscrew / 3 / Tr10x8, 1000 mm | count, size, material | bom.md 20, 61 | VERIFIED | | |
| 199 | Table 1: Lead nut / 3 / brass | count, size, material | bom.md 21, 62 | VERIFIED | | |
| 200 | Table 1: Lift motor / 3 / NEMA 17, 100-to-1 | count, size, material | bom.md 22, 63 | VERIFIED | | |
| 201 | Table 1: Lift motor bracket / 3 / steel | count, size, material | bom.md 25, 50 | VERIFIED | | |
| 202 | Table 1: Flexible coupling, lift motor / 3 / 5 mm and 10 mm | count, size, material | bom.md 51 | VERIFIED | | |
| 203 | Table 1: Ball bearing, 6000-2RS / 6 / 10 by 26 by 8 mm | count, size, material | bom.md 49 | VERIFIED | | |
| 204 | Table 1: V-wheel / 3 | count, size, material | bom.md 39, 79 | VERIFIED | | |
| 205 | Table 1: PVC pipe / 6 / 3/4 in Sch 40, 722 mm | count, size, material | bom.md 23, 84 | VERIFIED | | |
| 206 | Table 1: Plywood sheet / 1 / 914 by 914 mm | count, size, material | bom.md 94 (914.4 x 914.4) | VERIFIED | | |
| 207 | Table 1: Outer barrel / 1 / 6061-T6, 790.5 mm | count, size, material | bom.md 80 | VERIFIED | | |
| 208 | Table 1: Inner barrel / 1 / 6061-T6 | count, size, material | bom.md 81 | VERIFIED | | |
| 209 | Table 1: Steel ball / 74 / 12.7 mm | count, size, material | topend/bom.md 35 | VERIFIED | | |
| 210 | Table 1: Bronze bushing / 12 | count, size, material | topend/bom.md 36; bom.md 52, 53 | VERIFIED | | |
| 211 | Table 1: Sun shaft bushing / 1 | count, size, material | topend/bom.md 40; bom.md 54 | VERIFIED | | |
| 212 | Table 1: Flexible coupling, drill motor / 3 / aluminum | count, size, material | topend/bom.md 37; bom.md 55 | VERIFIED | | |
| 213 | Table 1: Flexible coupling, iris motor / 3 / aluminum | count, size, material | topend/bom.md 37; bom.md 56 | VERIFIED | | |
| 214 | Table 1: Drill pinion shaft / 3 / steel, 12 mm | count, size, material | topend/bom.md 16 | VERIFIED | | |
| 215 | Table 1: Iris pinion shaft / 3 / steel, 8 mm | count, size, material | topend/bom.md 16 | VERIFIED | | |
| 216 | Table 1: Iris drive shaft / 1 / aluminum | count, size, material | topend/bom.md 26 | VERIFIED | | |
| 217 | Table 1: Drill motor / 3 / NEMA 23 | count, size, material | bom.md 64 | VERIFIED | | |
| 218 | Table 1: Iris motor / 3 / NEMA 17 | count, size, material | topend/bom.md 48 | VERIFIED | | |
| 219 | Table 1: Driver, DM556 / 6 | count, size, material | bom.md 65 | VERIFIED | | |
| 220 | Table 1: Stepstick adapter / 2 | count, size, material | bom.md 66 | VERIFIED | | |
| 221 | Table 1: Darlington array, ULN2803A / 1 | count, size, material | bom.md 67 | VERIFIED | | |
| 222 | Table 1: Power monitor, INA228 / 1 | count, size, material | bom.md 69 | VERIFIED | | |
| 223 | Table 1: Shunt / 1 | count, size, material | bom.md 70 | VERIFIED | | |
| 224 | Table 1: Amplifier, HX711 / 1 | count, size, material | bom.md 71 | VERIFIED | | |
| 225 | Table 1: Beam load cell / 1 | count, size, material | bom.md 72 | VERIFIED | | |
| 226 | Table 1: Distribution block / 1 | count, size, material | bom.md 73 | VERIFIED | | |
| 227 | Table 1: Logger, Raspberry Pi 4 Model B / 1 | count, size, material | bom.md 74 | VERIFIED | | |
| 228 | Table 1: Power supply, 36 V / 1 | count, size, material | bom.md 75 | VERIFIED | | |
| 229 | Table 1: Power supply, 12 V / 1 | count, size, material | bom.md 76 | VERIFIED | | |
Every number in Table 1 matches its addendum item (2 to 76) and the source line. Item 15 cites gameplan.md line 1383; the Carlos elbow text is at line 1385.

## 3. Table A1 (report lines 310 to 323, 14 rows)

| line | row | claim | source and line | result | corrected text | owner |
|---|---|---|---|---|---|---|
| 310 | Drill motor, NEMA 23 / 3 / flexible coupling | 3, NEMA 23 | bom.md 64; el 27; topend/bom.md 37 | VERIFIED | | |
| 311 | Driver, DM556 / 6 / 1 motor each; 3 drill on X; 3 iris on Y | 6, X, Y | bom.md 65; el 27, 28 | VERIFIED | | |
| 312 | Lift driver, stepstick / 3 / Z, E0, E1 | 3, sockets | el 11, 14, 29 | VERIFIED | | |
| 313 | Stepstick adapter / 2 / X or Y socket to the Darlington array | 2 | bom.md 66; el 27, 28, 33 | VERIFIED | | |
| 314 | Darlington array, ULN2803A / 1 / 2 adapters to 6 DM556 opto inputs | 1, 2, 6 | bom.md 67; el 33, 34, 36 | VERIFIED | | |
| 315 | Resistor, 680 ohm / 18 / +12 V to each opto input | 680, 18, 12 V | bom.md 68; el 35 | VERIFIED | | |
| 316 | Power monitor, INA228 / 1 / 36 V trunk | 1, 36 V | bom.md 69; ip 15, 17 | VERIFIED | | |
| 317 | Shunt, 10 mOhm / 1 | 10 mOhm | bom.md 70; el 17 | VERIFIED | | |
| 318 | Amplifier, HX711 / 1 / 80 samples/s | 80 samples/s | bom.md 71; ip 113 | VERIFIED | | |
| 319 | Beam load cell / 1 / 50 mm arm under the core holder | 50 mm | bom.md 72; ip 67, 113 | VERIFIED (number). The QMOD has no arm (19.1b record line 10); G4, Step 20 list, out of scope | | |
| 320 | Distribution block / 1 / shunt to 6 fuses | 6 fuses | bom.md 73; el 16 | VERIFIED | | |
| 321 | Logger, Raspberry Pi 4 Model B / 1 / G-code to the Mega, all channels | 1 | bom.md 74; ip 77, 79 | VERIFIED | | |
| 322 | Power supply, 36 V, LRS-350-36 / 1 / 6 DM556 | 36 V, 6 | bom.md 75; el 12 | VERIFIED | | |
| 323 | Power supply, 12 V / 1 / RAMPS and 3 lift drivers | 12 V, 3 | bom.md 76; el 11, 14 | VERIFIED | | |

## 4. Table B1 (report lines 388 to 391, 4 rows)

| line | row | claim | source and line | result | corrected text | owner |
|---|---|---|---|---|---|---|
| 388 | Signal | force x 0.050 m arm; INA228 through the shunt | ip 113, 129; ip 15, 17 | VERIFIED | | |
| 389 | Baseline | zero in an air close; mean of the air closes before and after | ip 111; ip 127 | VERIFIED | | |
| 390 | Calibration | 0.2, 1, 2, 4, 8 kg on the 50 mm arm before each series; one constant fitted over all samples | ip 113; ip 115, 117, 120 | VERIFIED | | |
| 391 | Hardware | load cell, HX711, logger; INA228, 10 mOhm shunt, logger | ip 183 to 188 | VERIFIED | | |

## 5. Step 18.2 rows re-checked

| 18.2 row | old result | sentence (final line) | new result | source |
|---|---|---|---|---|
| 1 | UNVERIFIED | 247, X and Y positions | VERIFIED against Table A1 (line 311, 312) | el 27 to 29. Figure A1 is placed at 19.4 |
| 5 | WRONG | 360, full current with switch 4 on | VERIFIED | DM556 manual p.10; el 20 |
| 6 | UNVERIFIED | 360, fit to all samples (Table B1) | VERIFIED against Table B1 line 390 | ip 115, 117, 120 |

## 6. Counts

Sentences 27 (26 changed, plus line 247 for 18.2 row 1): VERIFIED 26, UNVERIFIED 1 (line 34, sentence 5), WRONG 0. Table rows 93 (Table 1 75, Table A1 14, Table B1 4): VERIFIED 93, one with a citation repair in the addendum (item 15). Step 18.2 rows 1, 5, 6: VERIFIED 3.

## 7. Status

SIGNED (2026-12-21, addenda 8 and 9). Line 34 sentence 5 VERIFIED against the MEASURED elbow read (addendum 8); line 73 socket sentences VERIFIED against the CS-06 QMOD read and bom.md 129 to 131 (addendum 9); line 378 sentence 3 cut (addendum 9). 27 of 27 sentences and 93 of 93 table rows VERIFIED, plus 2 of 2 at 19.8. Non-blocking: addendum item 15 gameplan citation (addendum 8).

The Fact-Checker, 2026-12-21.

## 8. Addendum 2026-12-21: line 34 re-check

| line | sentence | claim | source and line | result | corrected text | owner |
|---|---|---|---|---|---|---|
| 34 | M6 screws in roll-in T-nuts attach each bracket to the slots of the base or of a top bar. | corner bracket (Carlos elbow): M6, into top-bar slots | `step19_engineer_elbow_read.md` lines 7, 13 to 15, 18, 22 to 24 (MEASURED, QMOD `FRAME/Carlos' Elbow`): 24 through holes, all 6.600 mm (M6 clearance); 8 per face on the top, bottom and inner side faces of top_bar_a and top_bar_b, 4 per bar per face; side holes at bar centre +/-15.0 mm, top and bottom pairs 30.0 mm apart across the bar normal (30-6060 slot pitch). Other three brackets: bom.md 102, 110, 114 (19.3b section 1). | VERIFIED | none | |

Citation: the Carlos elbow gameplan text ("Carlos elbow x3 replaces the 6 top gussets") is at `research/quinn/gameplan.md` line 1390 at this check; the elbow read (line 28) gives 1387, 19.3b rows 34 and Table 1 line 168 give 1385. The text moves as the gameplan grows; the content matches at line 1390.

Counts after addendum: sentences 27, VERIFIED 27, UNVERIFIED 0, WRONG 0. Table rows 93, VERIFIED 93.

The Fact-Checker, 2026-12-21.

## 9. Addendum 2026-12-21: Step 19.8 (A.4 step 6)

| line | sentence | claim | source and line | result | corrected text | owner |
|---|---|---|---|---|---|---|
| 73 | Their lower ends are in three printed sockets on the sled base, and their top ends are in three sockets under the drill mounting ring. | 3 bottom sockets on the sled base, 3 top sockets under the drill ring | `step19_engineer_figures_r2.md` lines 42 to 47 (MEASURED, QMOD: link_socket_90/210/330_bot z 1002.39 to 1047.39, contact SOLID001 sled base at 0.000; link_socket_90/210/330_top z 1699.39 to 1744.39, contact drill_ring z 1744.39 at 0.000); bom.md 24 (link_socket, 6, PLA) | VERIFIED | none | |
| 73 | Two pipes are in each socket, and four M5 screws attach each socket to the sled base or to the drill mounting ring. | 2 pipes per socket; 4 x M5 per socket, both ends | `step19_engineer_figures_r2.md` lines 42 to 47 (2 pipe ends per socket), 49 (4 cylinder faces of 6.4 mm per socket); bom.md 129 (M5 heat-set insert, D6.4 bore, 24, 4 per socket), 130 (12 x M5 x 25, sockets to the stabilizer ring, 4 per socket), 131 (12 x M5 x 16, sockets to the drill ring, 4 per socket). The 6.4 mm QMOD holes are the insert bores (19.8a open item 3 closed). | VERIFIED | none | |

Line 378 sentence 3, "The result table shows the UCS value adjacent to the specific energy." (`report_draft_final_pre_fix.md` line 378): cut, not rewritten. `report_draft_final.md` line 378 ends at "...(UCS) value from a laboratory."; grep for "result table shows" returns 0 hits in `report_draft_final.md`.

The Fact-Checker, 2026-12-21.
