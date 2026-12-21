# Step 19.2 Editor revision log

Date 2026-12-21. Input `report_draft_editor.md` (312 lines), copied to `report_draft_final.md` (414 lines, LF). Fix texts: `step19/step19_manager_findings.md` section 2. "Old" is the `report_draft_editor.md` line; "new" is the `report_draft_final.md` line.

## 1. Editor FIX rows

| id | old line | new line | before | after |
|---|---|---|---|---|
| SE-8 | 28 | 28 | The accurate lengths are 1540 mm for the columns and 980 mm for the top bars. The three columns are 120 degrees apart around the drill. The base is a T of two lengths of 30-6060 extrusion, 952 mm and 644 mm long. The T is on a plywood sheet of 914 mm by 914 mm. | The accurate lengths are 1540 mm for the columns and 980 mm for the top bars. The three columns are 120 degrees apart around the drill. The base is a T of two lengths of 30-6060 extrusion, 952 mm and 644 mm long. The T is on a plywood sheet of 914 mm by 914 mm. M6 screws from below attach the plywood sheet to the T. |
| SE-8 | 34 | 34 | A printed bracket attaches the bottom of each column to the base. A second printed bracket attaches the top of each column to its top bar. Two printed T brackets attach the two extrusions of the base to each other. M6 screws in roll-in T-nuts attach each bracket to the slots of the extrusion. | A printed bracket attaches the bottom of each column to the base. A second printed bracket attaches the top of each column to its top bar. A printed corner bracket attaches the ends of two top bars to each other at each corner of the top triangle. Two printed T brackets attach the two extrusions of the base to each other. M6 screws in roll-in T-nuts attach each bracket to the slots of the base or of a top bar. The bracket at the bottom of each column has no screw into the column. |
| SE-3 | 59 | 59 | A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. Each leadscrew is a Tr10x8 leadscrew. One turn of the leadscrew moves the lead nut 8 mm. Thus, one motor turn moves the sled 0.08 mm through the 100-to-1 gearbox. | A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. One turn of the Tr10x8 leadscrew moves the lead nut 8 mm. Thus, one motor turn moves the sled 0.08 mm through the 100-to-1 gearbox. A shaft collar on each leadscrew is on the ball bearing in a printed top guide. Four M6 screws attach each top guide near the top of its column. Thus, the weight of the sled goes from each lead nut through its leadscrew and top guide to its column. |
| SE-2, SE-5 | 73 | 73 | The sled base is 599 mm by 587 mm, and the six PVC pipes are 722 mm long. The stabilizer collar has two printed PLA parts that attach near the bottom end of the outer barrel. Three V-wheels on the sled base turn in a V groove on the stabilizer collar. | The sled base is 599 mm by 587 mm, and the six PVC pipes are 722 mm long. Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring. The stabilizer collar has two printed PLA parts that attach near the bottom end of the outer barrel. Four M5 screws attach the two parts of the stabilizer collar to the outer barrel. Three V-wheels on the sled base turn in a V groove on the stabilizer collar. |
| D-F4 | 79 | 79 | Each of the three pinion shafts turns in two bronze bushings with flanges in a printed support box. Each support box attaches to the drill mounting ring with four M6 screws. Thus, the drill weight goes from the bevel ring gear through the pinions, the shafts and the support boxes to the drill mounting ring. | Each of the three pinion shafts turns in two bronze bushings with flanges in a printed support box. Each support box attaches to the drill mounting ring with four M6 screws. Thus, most of the drill weight goes from the bevel ring gear through the pinions, shafts and support boxes to the drill mounting ring. |
| SE-4 | 93 | 93 | The back cap is one printed PLA part with an outer diameter of 236 mm. | The back cap is one printed PLA part with an outer diameter of 236 mm. The flange of the drill bevel attaches to the wall of the back cap with 12 M6 screws. |
| D-F5 | 137 | 137 | Each collet holds cores from 1.5 mm under to 1.0 mm over its size. Each collet is a printed PLA part with slots and a length of 112 mm. A script makes the CAD model of a collet for a new diameter. | The collet holder attaches to the 644 mm extrusion of the base T. Each collet holds cores from 1.5 mm under to 1.0 mm over its size. Each collet is a printed PLA part with slots and a length of 112 mm. A script makes the CAD model of a collet for a new diameter. |
| D-F2 | 143 | 143 | The wing nut turns on a threaded part of the collet holder. The wing nut is 230 mm across. A PTFE washer is between the wing nut and the clamp sleeve. | The wing nut turns on a threaded part of the collet holder. The wing nut is 230.5 mm across. A PTFE washer is between the wing nut and the clamp sleeve. |
| D-F6 | 156 | 234 | The drill mounting ring is 12 mm 6061-T6 aluminum plate. A jigsaw cuts the drill mounting ring and the sled base to full-size templates. | The drill mounting ring is 12 mm 6061-T6 aluminum plate. A jigsaw cuts the drill mounting ring and the sled base to full-size templates. The bill of materials puts each part in one of five classes. The five classes are whole extrusions, plates that a jigsaw cuts, cut sheet, printed parts and supplied parts. |
| SE-7 | 175 | 253 | The drill drivers are set to 2.1 A, and the iris drivers are set to 2.7 A. All six drivers use 1/8 microsteps. Thus, each motor turn is 1,600 steps. | The maximum current is 2.1 A for the drill drivers and 2.7 A for the iris drivers. All six drivers use 1/8 microsteps. Thus, each motor turn is 1,600 steps. |
| D-F8 | 241 | 336 | The G-code goes from the logger to the Arduino Mega through Universal Serial Bus (USB). The logger records all channels of a sample at the same times, in one data set. | The logger connects to the Arduino Mega through Universal Serial Bus (USB). The logger records all channels of a sample at the same times, in one data set. |
| FC-5 | 265 | 360 | A DM556 keeps the full current in its motor when the motor does not turn (Leadshine, 2009). Thus, the trunk baseline does not decrease between movements, and the air close energy includes the same baseline. The electrical cut energy multiplied by one constant gives an estimate of the load-cell cut energy. The constant comes from a fit to all samples (Table B1). | A DM556 keeps the full current in its motor when the motor does not turn and its switch 4 is on (Leadshine, 2009). All six DM556 drivers have switch 4 on. Thus, the trunk baseline does not decrease between movements, and the air close energy includes the same baseline. The electrical cut energy multiplied by one constant gives an estimate of the load-cell cut energy. The constant comes from a fit to all samples (Table B1). |

All 12 Editor FIX rows applied with the Manager fix text word for word (D-F2, D-F4, D-F5, D-F6, D-F8, FC-5, SE-2, SE-3, SE-4, SE-5, SE-7, SE-8). No word-order or word changes were needed for STE or plain order.

D-F2 value: 230.5 mm, from `step19/step19_engineer_qmod_release.md` section 1b (230.43 mm tip to tip, MEASURED, to the nearest 0.5 mm per the D-F2 fix text); `step19/step19_approved_numbers.md` line 205.

## 2. RESULT used for D-F5

RESULT B (`step19/step19_engineer_qmod_release.md` line 20: no rotary mount under the collet holder; the collet holder bottom z 81.05 equals the 644 mm stem top z 81.05). D-F5 result B text at line 137. D-F7 and SE-1: no text change (LOCKED to the Step 20 list, G4). L37, Table A1 row "Beam load cell" and Table B1 still state the 50 mm arm under the core holder (19.1b record item 4); these go with G4.

## 3. Tables placed

| Table | comment line | table lines | rows (body) | source |
|---|---|---|---|---|
| Table 1 | 151 | 153 to 229 | 75 | `step19/step19_engineer_tables.md` Table 1 |
| Table A1 | 306 | 308 to 323 | 14 | `step19/step19_engineer_tables.md` Table A1 |
| Table B1 | 384 | 386 to 391 | 4 | `step19/step19_engineer_tables.md` Table B1 |

Cell text placed as written; no STE change needed (check_ste FLAG 0 with the 237-entry project list). Comments kept. Table 1 class names match the five classes of line 234.

## 4. Echo search (A.4 step 6)

Search: case-insensitive fixed-string grep of `report_draft_final.md` (sections, captions, tables, appendices, tables from 19.1b included).

| phrase | row | hit lines | result |
|---|---|---|---|
| 230 mm | D-F2 | none | no echo of the old value |
| wing nut | D-F2 | 141, 143, 192 (Table 1) | 141 states no size; 192 states no size; no echo |
| full current | FC-5 | 360 | fix sentence only |
| switch | FC-5 | 360 | fix sentences only |
| most of the drill weight | D-F4 | 77 (L12, locked), 79 | 79 now agrees with L12 |
| drill weight | D-F4 | 77 (L12), 79 | same as above |
| maximum current | SE-7 | 253 | fix sentence only |
| 2.1 A | SE-7 | 253 | fix sentence only |
| 2.7 A | SE-7 | 253 | fix sentence only |
| G-code | D-F8 | 321 (Table A1, logger row), 330 (PB.1) | 330 states the G-code route once; Table A1 row is the parts list entry; line 336 no longer repeats it |
| USB | D-F8 | 336 | first and only use |
| rotary mount | D-F5 | none | result B: no use |
| collet holder | D-F5 | 13 (L2, locked), 137, 143, 190 (Table 1) | no location claim other than 137 |
| 644 mm | D-F5 | 28, 137, 158 (Table 1) | all agree: 644 mm base extrusion |
| class | D-F6 | 149 (L23 caption, locked), 151 (comment), 153 (Table 1 header), 234 | Table 1 class column uses the five classes of line 234 |

Echoes fixed: 0. No hit contradicts a fix.

## 5. Changed sentences and tables for 19.3

| new line | text |
|---|---|
| 28 | M6 screws from below attach the plywood sheet to the T. |
| 34 | Whole paragraph (6 sentences): see section 1, SE-8 row 2. |
| 59 | Whole paragraph (6 sentences): see section 1, SE-3. |
| 73 | Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring. |
| 73 | Four M5 screws attach the two parts of the stabilizer collar to the outer barrel. |
| 79 | Thus, most of the drill weight goes from the bevel ring gear through the pinions, shafts and support boxes to the drill mounting ring. |
| 93 | The flange of the drill bevel attaches to the wall of the back cap with 12 M6 screws. |
| 137 | The collet holder attaches to the 644 mm extrusion of the base T. |
| 143 | The wing nut is 230.5 mm across. |
| 234 | The bill of materials puts each part in one of five classes. The five classes are whole extrusions, plates that a jigsaw cuts, cut sheet, printed parts and supplied parts. |
| 253 | The maximum current is 2.1 A for the drill drivers and 2.7 A for the iris drivers. |
| 336 | The logger connects to the Arduino Mega through Universal Serial Bus (USB). |
| 360 | A DM556 keeps the full current in its motor when the motor does not turn and its switch 4 is on (Leadshine, 2009). All six DM556 drivers have switch 4 on. |
| 153 to 229 | Table 1 (75 rows) |
| 308 to 323 | Table A1 (14 rows) |
| 386 to 391 | Table B1 (4 rows) |

## 6. Self-check

| command | exit | result |
|---|---|---|
| `python -X utf8 research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_draft_final.md > research/quinn/cr_scratch/step19/step19_editor_locked_compare.txt` | 0 | spans 51 / 51; differ 0 |
| `python -X utf8 scripts/lockspans.py report_draft_final.md --step 19 --report research/quinn/cr_scratch/step19/step19_editor_lockspans.md` | 0 | PASS: 51 spans |
| `python -X utf8 research/quinn/cr_scratch/step15/check_copy_numbers.py report_draft_final.md report_outline.md research/quinn/cr_scratch/step19/step19_approved_numbers.md --out research/quinn/cr_scratch/step19/step19_editor_copy_numbers.txt` | 0 | tokens 351; FAIL 0 |
| `python -X utf8 scripts/check_plain_order.py report_draft_final.md --step 19 --report research/quinn/cr_scratch/step19/step19_editor_check_plain_order.md` | 0 | FLAG 0 outside locked text; locked-span flags 6 |
| `python -X utf8 scripts/check_ste.py report_draft_final.md --step 19 --project ste_project.json --report research/quinn/cr_scratch/step19/step19_editor_check_ste.md` | 0 | FLAG 0 outside locked text; locked-span flags 27; project words 237 |
| `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_final.md > research/quinn/cr_scratch/step19/step19_editor_citation_watch.txt` | 0 | controls PASS 4 of 4; citations 8 in 8 paragraphs; flags 0 |

## 7. Counts

Editor FIX rows 12 of 12 applied (13 sentence edits on 12 lines; SE-2 and SE-5 share line 73, SE-8 covers lines 28 and 34). Ruling 4 rows (D-F7, SE-1): result B, no text change. Tables placed 3 (93 body rows). Echo phrases searched 15, echoes fixed 0. New squawks 0. LOCKED spans 51, identical 51. `report_draft_final.md` 414 lines.

SIGNED, The Editor, 2026-12-21.
