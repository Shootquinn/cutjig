# Step 15.5 Engineer copy record

## Corrections to the brief

| # | Brief value | Run result | Tag |
|---|---|---|---|
| 1 | Prompt line 5 and READ FIRST 5: approved list is `step15_engineer_support_facts.md`, 1 of 1 item approved | Superseded by the AMENDED header: the list is `step15_engineer_support_sentences.md`, 87 sentences, 41 ids (P0.1 and P3.1 none). All 87 are in the copy, in STE wording | DECLARED |
| 2 | 87 support sentences | The copy carries 94 sentences: 7 items are split in 2 for STE length or one claim per sentence (P2.1 item 3, P2.2 item 1, P4.3 item 1, PA.1 item 1, PB.1 item 2, PB.6 item 1, PB.8 item 1) | MEASURED |
| 3 | Openers pass "NOTSAME, MISSING, EXTRA, DIFFERS 0" | All 0; the script exits 1 on the 1 PUNCT row (Prusa URL colon, standing ruling) | MEASURED |
| 4 | Number check zero control "the outline against itself reads 0" | Reads 0 tokens: the outline has no number outside LOCKED spans, comments and headings. Heading lines are skipped in every run (build_copy.py copies them unchanged); without the skip, the heading numbers 4, 5 and 7 fire (not in locked text) | MEASURED |
| 5 | Pass "check_ste FLAG rows outside locked text fixed or squawked" | Run 1: 74 FLAG rows, all under 37 squawk rows; no row fixed by reorder. Two scratchpad check_ste runs came before run 1 (89, then 74 FLAG rows); both are in the pilot table | MEASURED |
| 6 | P5.18 item 3 and P4.2 item 1 | QMOD values used: inner barrel 732.4 mm; sled base 20 mm marine-grade plywood (Quinn's locked L24). params.yaml and release/bom.md 736.91 mm not used | DECLARED |
| 7 | Bracketed sources in the support-sentence file | Not in the copy. External facts cite APA entries that exist in References: Prusa Research (n.d.) in P7.3, Leadshine (2009) in PA.4, PA.6, PB.6, Texas Instruments (2022) in PB.5 | MEASURED |

## Run table

| # | Command | Exit | Result |
|---|---|---|---|
| 1 | `python -X utf8 research/quinn/cr_scratch/step15/build_copy.py` | 0 | `report_reporting_copy.md`: 39 ids with support text, 94 sentences (MEASURED) |
| 2 | `check_copy_numbers.py report_reporting_copy.md report_outline.md step15_engineer_support_sentences.md` | 0 | 132 tokens: LOCKED 65, APPROVED 67, SOURCE 0, FAIL 0 (MEASURED) |
| 3 | same, control known-bad: attempt-1 copy (`git show 7555912:report_reporting_copy.md`) | 1 | 237 tokens, FAIL 8: 101.5 (cut P5.14), 94 (cut PB.9), 9, 49, 26, 1/4, 10.1, 58 (MEASURED) |
| 4 | same, control zero: `report_outline.md` as the copy | 0 | 0 tokens, FAIL 0 (MEASURED) |
| 5 | `lockspans.py report_reporting_copy.md --step 15 --report .../step15_engineer_lockspans_reporting_copy.md` | 0 | PASS, 51 spans (MEASURED) |
| 6 | `lockspans.py report_outline.md` (report to scratchpad) | 0 | PASS, 51 spans (MEASURED) |
| 7 | sha256 per span, outline against copy (`step15_engineer_locked_compare.txt`) | 0 | 51 of 51 identical (MEASURED) |
| 8 | `lockspans.py --strip report_outline.md .../outline_stripped_15.5.md` | 0 | written |
| 9 | `lockspans.py --strip report_reporting_copy.md .../copy_stripped.md` | 0 | written |
| 10 | `check_outline_openers.py --identical outline_stripped_15.5.md copy_stripped.md` | 1 | 51 of 51 matched; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0, PUNCT 1 (Prusa URL colon, standing ruling) (MEASURED) |
| 11 | `check_ste.py report_reporting_copy.md --step 15 --project ste_project.json --report .../step15_engineer_check_ste_reporting_copy_run1.md` | 0 | FLAG 74 outside locked text (UNLISTED 64, NOTAPPROVED 4, ING 6); locked-span flags 31; all 74 squawked in 37 rows (MEASURED) |
| 12 | `check_plain_order.py report_reporting_copy.md --step 15 --report .../step15_engineer_check_plain_order_reporting_copy.md` | 0 | FLAG 6 outside locked text: FRONTED 1, PASSIVE 1, RIDDLE 1, LEFT 3; COLON 0, SEMI 0, PUNCT 0, PERSON 0; locked-span flags 6 (MEASURED) |
| 13 | `citation_watch.py report_reporting_copy.md` | 0 | 4 controls PASS; citations 9 in 9 paragraphs; flags 0; internal-file citations 0 (MEASURED) |
| 14 | `step15/tally_report_tests.py report_test_plan.md` (no `--write`) | 0 | Suite checks PASS (0 problems) (MEASURED) |

No `cr_scratch/` folder at the repo root after the runs (MEASURED).

## Kept plain-order rows

| Line | Rule | Sentence (start) | Reason |
|---|---|---|---|
| 59 | FRONTED | With the 100-to-1 gearbox, one motor turn... | The gearbox is known data from Quinn's L9 and goes first (STE Rule 6.1); no reorder to clear a flag |
| 79 | PASSIVE | The three support boxes are printed parts. | "printed" is an adjective (project adj), no passive verb |
| 248 | RIDDLE | The data of a sample is correct only when... | Plain condition; the condition is the claim |
| 254 | LEFT | Before each set of core cuts, the calibration... | Condition before the statement (STE Rule 5.4) |
| 260 | LEFT | At the 9.7 A supply limit, the shunt gives 97 mV... | Condition before the statement (STE Rule 5.4) |
| 266 | LEFT | When a motor does not turn, its DM556 keeps... | Condition before the statement (STE Rule 5.4) |

## Approved items placed

Item = number in `step15_engineer_support_sentences.md`. A repeated item number is one item split in 2 sentences. 94 sentences, 39 ids (MEASURED).

| Id | Item | Sentence in the copy |
|---|---|---|
| P1.1 | 1 | The jig measures the specific energy of the iris cut for each core sample. |
| P2.1 | 1 | The columns are 1540 mm long, and the top bars are 980 mm long. |
| P2.1 | 2 | The three columns are 120 degrees apart around the drill. |
| P2.1 | 3 | The base is a T of two lengths of 30-6060 extrusion, 952 mm and 644 mm long. |
| P2.1 | 3 | The T is on a plywood sheet of 914 mm by 914 mm. |
| P2.2 | 1 | A printed bracket attaches the bottom of each column to the base. |
| P2.2 | 1 | A second printed bracket attaches the top of the column to its top bar. |
| P2.2 | 2 | Two printed T brackets attach the two extrusions of the base to each other. |
| P2.2 | 3 | M6 screws in roll-in T-nuts attach each bracket to the slots of the extrusion. |
| P2.3 | 1 | The bracket at the top of each column fits over the column with 0.3 mm clearance and has no screw into the column. |
| P2.3 | 2 | Thus, the top triangle lifts off the columns as one unit. |
| P3.2 | 1 | On each column, a 1200 mm HIWIN HGR15 rail is above a 200 mm length of the same rail. |
| P3.2 | 2 | Two HIWIN HGH15CA bearing blocks move on the rails of each column. |
| P3.2 | 3 | M4 screws in drop-in T-nuts attach each rail to the inboard face of its column. |
| P3.3 | 1 | Each leadscrew is a Tr10x8 leadscrew, and one turn moves its lead nut 8 mm. |
| P3.3 | 2 | With the 100-to-1 gearbox, one motor turn moves the sled 0.08 mm. |
| P3.3 | 3 | A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. |
| P4.1 | 1 | A printed rail stop at the bottom of the rails on each column sets the bottom end of the travel. |
| P4.2 | 1 | The sled base is 599 mm by 587 mm. |
| P4.2 | 2 | The six PVC pipes are 722 mm long. |
| P4.2 | 3 | Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring. |
| P4.2 | 4 | The stabilizer collar has two printed PLA parts that attach to the outer barrel near its bottom end. |
| P4.2 | 5 | Three V-wheels on the sled base turn in a V groove on the stabilizer collar. |
| P4.3 | 1 | The three support boxes are printed parts. |
| P4.3 | 1 | Each support box attaches to the drill mounting ring with four M6 screws. |
| P4.3 | 2 | Each pinion shaft turns in two bronze bushings with flanges in a support box. |
| P4.3 | 3 | The drill weight goes from the bevel ring gear through the pinions, the shafts and the support boxes to the drill mounting ring. |
| P5.1 | 1 | One NEMA 23 drill motor and one NEMA 17 iris motor attach to each support box. (15.6b, D1; 15.5 read "Each support box holds ...") |
| P5.2 | 1 | The back cap is one printed PLA part with an outer diameter of 236 mm. |
| P5.3 | 1 | The drill bevel has an outer diameter of 336.5 mm and a module of 3.5 mm. |
| P5.4 | 1 | The three pinions are 120 degrees apart around the drill bevel. |
| P5.4 | 2 | A flexible coupling connects each motor shaft to its 12 mm pinion shaft. |
| P5.4 | 3 | The 16-tooth pinions on the 96-tooth ring give the 6-to-1 reduction ratio. |
| P5.5 | 1 | The ball bearing is a full ring of 74 steel balls, 12.7 mm in diameter, on a pitch diameter of 302 mm. |
| P5.5 | 2 | The balls move in 90-degree V grooves in the back face of the drill bevel and the bottom face of the iris bevel. |
| P5.6 | 1 | The input stage gives 2.667 to 1, the output stage gives 6 to 1, and 2.667 multiplied by 6 is 16. |
| P5.13 | 1 | The output spider is the planet carrier of the output stage in the gearbox. |
| P5.13 | 2 | The iris has four leaves. |
| P5.18 | 1 | The PTFE sleeve is 3.0 mm sheet, bonded with epoxy to the inner surface of the outer barrel. |
| P5.18 | 2 | The radial clearance from the sleeve to the inner barrel is 0.175 mm. |
| P5.18 | 3 | The outer barrel is 790.5 mm long, and the inner barrel is 732.4 mm long. |
| P6.2 | 1 | Each collet holds cores from 1.5 mm under to 1.0 mm over its size. |
| P6.2 | 2 | Each collet is a printed PLA part with slots, 112 mm long. |
| P6.2 | 3 | A script makes the CAD model of a collet for a new diameter. |
| P6.3 | 1 | The wing nut turns on a threaded part of the collet holder. |
| P6.3 | 2 | The wing nut is 230 mm across. |
| P6.3 | 3 | A PTFE washer is between the wing nut and the clamp sleeve. |
| P7.2 | 1 | The drill mounting ring is 12 mm 6061-T6 aluminum plate. |
| P7.2 | 2 | A jigsaw cuts the drill mounting ring and the sled base to full-size templates. |
| P7.3 | 1 | The two bevel gears have an outer diameter of 336.5 mm and fit in the 360 mm build cube (Prusa Research, n.d.). |
| PA.1 | 1 | The drill group uses the X driver position on the RAMPS board, and the iris group uses the Y position. |
| PA.1 | 1 | The motors that lift the sled use the Z, E0 and E1 positions. |
| PA.1 | 2 | Marlin firmware operates on the Arduino Mega. |
| PA.2 | 1 | The maximum current of the drill drivers is 2.1 A, and the maximum current of the iris drivers is 2.7 A. |
| PA.2 | 2 | All six drivers use 1/8 microsteps, 1,600 steps for each motor turn. |
| PA.3 | 1 | Thus, Marlin operates the three motors in a group as one motor. |
| PA.3 | 2 | All three drivers in a group have the same current and the same microstep adjustment. |
| PA.4 | 1 | Each DM556 opto input draws 7 to 16 mA, and thus three inputs on one line draw a maximum of 48 mA (Leadshine, 2009). |
| PA.4 | 2 | The ULN2803A uses six of its eight channels, one for each step, direction and enable line. |
| PA.5 | 1 | The current is (12 V - 0.9 V - 5 V) / 680 ohm = 9.0 mA, in the 7 to 16 mA input range. |
| PA.5 | 2 | The power in each resistor is 55 mW. |
| PA.6 | 1 | The DM556 must have a minimum of 20 V, and thus the 12 V supply cannot operate the drivers (Leadshine, 2009). |
| PA.6 | 2 | The supply gives 9.7 A and 349 W, and the six drivers draw a maximum of approximately 255 W. |
| PA.6 | 3 | Each drill driver has a 5 A fuse, and each iris driver has a 3 A fuse. |
| PA.7 | 1 | Each lift stepstick draws approximately 1 A, in the limit of the 5 A motor input of the RAMPS board. |
| PA.8 | 1 | Each column has one endstop. |
| PA.8 | 2 | Each lift motor stops at its own endstop, and thus the three lead nuts stop at the same height. |
| PA.9 | 1 | The ground wire of each DM556 goes to the -V terminal of PSU1. |
| PA.9 | 2 | A wire connects the -V terminal of PSU1 to the -V terminal of the 12 V supply, PSU2. |
| PB.1 | 1 | The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm. |
| PB.1 | 2 | Marlin sends a marker to the logger when the iris starts to close and when it stops. |
| PB.1 | 2 | The logger integrates the reaction torque between the two markers. |
| PB.1 | 3 | Marlin does not send the drill position, and thus the logger calculates the rotation angle of the drill from the G-code that it sends. |
| PB.2 | 1 | The logger also sends the G-code to the Arduino Mega through USB. |
| PB.2 | 2 | The logger records all channels of a sample at the same times, in one data set. |
| PB.3 | 1 | An air close occurs before and after each core cut, at the same drill speed of 30 rpm. |
| PB.3 | 2 | The air close before the core cut and the air close after it show changes in the zero of the load cell. |
| PB.3 | 3 | The data of a sample is correct only when the load-cell energies of the air close operations are not more than 2.2 J different. |
| PB.4 | 1 | Before each set of core cuts, the calibration uses masses of 0.2, 1, 2, 4 and 8 kg. |
| PB.4 | 2 | The calibration calculates the slope and the zero of the HX711 data from the five points. |
| PB.5 | 1 | At the 9.7 A supply limit, the shunt gives 97 mV, in the 163.84 mV input range of the INA228 (Texas Instruments, 2022). |
| PB.5 | 2 | The trunk energy includes the work that closes the iris, and the load cell does not measure this work. |
| PB.5 | 3 | The INA228 connects to the logger on I2C at address 0x40. |
| PB.6 | 1 | When a motor does not turn, its DM556 keeps the full current in the motor (Leadshine, 2009). |
| PB.6 | 1 | Thus, the trunk baseline does not decrease between movements. |
| PB.6 | 2 | The electrical cut energy, multiplied by one constant calculated from all samples, gives the load-cell cut energy. |
| PB.7 | 1 | The logger stops the motors at a force of 180 N on the 50 mm arm. |
| PB.7 | 2 | The logger tells the Marlin firmware to stop at the first load-cell value that is 180 N or more. |
| PB.8 | 1 | The inner face of each leaf has a radius of 67.58 mm, and the outer face has a radius of 70.75 mm. |
| PB.8 | 1 | Thus, each leaf is 3.175 mm thick. |
| PB.8 | 2 | The 29,500 mm3 value is for a core diameter of 100 mm. |
| PB.8 | 3 | The logger calculates the kerf volume of each sample from the measured radius of its core. |
| PB.10 | 1 | Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa. |
| PB.10 | 2 | Each sample comes with a UCS value from a laboratory, and the result table shows this value adjacent to the specific energy. |

## Run 2 (15.6b revision, D1)

Revision: one sentence. `report_reporting_copy.md` line 87, P5.1, "Each support box holds one NEMA 23 drill motor and one NEMA 17 iris motor." is now "One NEMA 23 drill motor and one NEMA 17 iris motor attach to each support box." Source change: `build_copy.py` SUPPORT entry P5.1; the rebuilt copy differs from ff7179f on line 87 only (`git diff`, 1 line) (MEASURED). The 15.6 ruling has 0 approved alternatives, so D1 is the only change (DECLARED).

| # | Command | Exit | Result |
|---|---|---|---|
| 1 | `build_copy.py` | 0 | 39 ids with support text, 94 sentences (MEASURED) |
| 2 | `check_ste.py report_reporting_copy.md --step 15 --project ste_project.json --report .../step15_engineer_check_ste_reporting_copy_run2.md` | 0 | FLAG 0 outside locked text; locked-span flags 27; project words 228 (MEASURED) |
| 3 | `check_plain_order.py report_reporting_copy.md --step 15 --report .../step15_engineer_check_plain_order_reporting_copy_run2.md` | 0 | FLAG 6 outside locked text: FRONTED 1, PASSIVE 1, RIDDLE 1, LEFT 3 (lines 59, 79, 248, 254, 260, 266, same rows and reasons as run 1); COLON 0, SEMI 0, PUNCT 0, PERSON 0; locked-span flags 6 (MEASURED) |
| 4 | `check_copy_numbers.py report_reporting_copy.md report_outline.md step15_engineer_support_sentences.md --out .../step15_engineer_copy_numbers_run2.txt` | 0 | 132 tokens, FAIL 0 (MEASURED) |
| 5 | `lockspans.py report_reporting_copy.md --step 15 --report .../step15_engineer_lockspans_reporting_copy_run2.md` | 0 | PASS, 51 spans (MEASURED) |
| 6 | sha256 per span, outline against copy (`step15_engineer_locked_compare_run2.txt`) | 0 | 51 of 51 identical (MEASURED) |
| 7 | `lockspans.py --strip` on outline and copy (`outline_stripped_run2.md`, `copy_stripped_run2.md`) | 0, 0 | written |
| 8 | `check_outline_openers.py --identical outline_stripped_run2.md copy_stripped_run2.md > .../step15_engineer_check_outline_openers_reporting_copy_run2.md` | 1 | 51 of 51 matched; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0, PUNCT 1 (Prusa URL colon, standing ruling) (MEASURED) |

FLAG rows outside locked text left by check_ste run 2: 0. Plain-order rows kept: the 6 rows in "Kept plain-order rows" above. No `cr_scratch/` folder at the repo root after the runs (MEASURED).
