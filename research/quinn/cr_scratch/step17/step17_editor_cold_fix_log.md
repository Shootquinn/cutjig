# Step 17.7 Editor cold-read fix log: `report_draft_editor.md`

Run 2026-12-21. Backup before edits: `research/quinn/cr_scratch/step17/report_draft_editor_pre_coldfix.md`. Input line: `cold_read_input_17.txt`. Draft line: `report_draft_editor.md` after the edits (pre-edit line in brackets where it moved). Plan: `release/instrumentation_plan.md`.

## Marks

| # | Input line | Draft line | Mark | Before | After |
|---|---|---|---|---|---|
| 1 | 7 | 13 (L2) | V | The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. | locked, no action |
| 2 | 13 | 28 | R | The columns are 1540 mm long, and the top bars are 980 mm long. | The accurate lengths are 1540 mm for the columns and 980 mm for the top bars. |
| 3 | 17 | 40 | N | Thus, the top triangle lifts off the columns as one unit. | cut |
| 4 | 23 | 53 | R | On each column, a 1200 mm HIWIN HGR15 rail is above a 200 mm length of the same rail. | The rail on each column is a 1200 mm length of HIWIN HGR15 rail above a 200 mm length of HGR15 rail. (Source for the two pieces: `release/cut_list.md` lines 13 to 14. No source sentence gives a purpose for the 200 mm piece; none added.) |
| 5 | 29 | 65 (L10) | V | The sled carries the drill on the linear motion system through a 500 mm capture stroke. | locked, no action |
| 6 | 29 | 65 (L10) | R | Same sentence ("capture stroke" not defined). | locked, no action |
| 7 | 31 | 71 (L11) | V | The sled base also provides attachment locations ... and supports the stabilizer collar ... | locked, no action |
| 8 | 33 | 77 (L12) | R | The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load. | locked, no action |
| 9 | 37 | 85 (L13) | R | The top end is the drive assembly at the head of the drill ... | locked, no action |
| 10 | 39 | 91 (L14) | R | The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap. | locked, no action |
| 11 | 45 | 109 (L17) | R | The iris bevel gear is a second 96-tooth ring gear that faces up. | locked, no action (row 12 states the iris bevel above the drill bevel through the face names) |
| 12 | 45 | 111 | R | The balls move in 90-degree V grooves in the back face of the drill bevel and the bottom face of the iris bevel. | The balls move in 90-degree V grooves in the top face of the drill bevel and the bottom face of the iris bevel. (Drill bevel teeth face down, L15; the back face is the top face.) |
| 13 | 47 | 117 | R | The input stage gives 2.667 to 1, the output stage gives 6 to 1, and 2.667 multiplied by 6 is 16. | The sun is the input of each stage, the planet carrier is the output, and the ring attaches to the back cap. Thus, the input stage gives 2.667 to 1, and the output stage gives 6 to 1. (Source: support sentence 84 tooth counts 1 + 100/60 and 1 + 100/20, the ring-fixed formula; plan line 43 "cap ring".) |
| 14 | 47 | 117 | N | Same sentence: "and 2.667 multiplied by 6 is 16". | cut (clause) |
| 15 | 49 | 121 (L19) | R | The input sun turns relative to the back cap, and the output spider turns the inner barrel ... | locked, no action |
| 16 | 55 | 135 (L21) | R | Custom collets can easily be fabricated, while seven have been designed already ... | locked, no action |
| 17 | 65 | [162] | N | The two bevel gears have an outer diameter of 336.5 mm and fit in the 360 mm build cube (Prusa Research, n.d.). | cut (line removed; Prusa citation stays in L25) |
| 18 | 71 | 175 [176] | R | The maximum current of the drill drivers is 2.1 A, and the maximum current of the iris drivers is 2.7 A. | The drill drivers are set to 2.1 A, and the iris drivers are set to 2.7 A. (Source: support sentence 123; `release/electrical.md` line 52; plan lines 5 and 11.) |
| 19 | 77 | 193 [194] | R | The current is (12 V - 0.9 V - 5 V) / 680 ohm = 9.0 mA. | Kept, followed by: The 0.9 V is across a ULN2803A channel, and the 5 V is across a DM556 opto input. (Source: `release/electrical.md` line 35, 0.9 V ULN2803A saturation, 5 V opto drop.) |
| 20 | 77 | 193 [194] | N | The 9.0 mA is in the 7 to 16 mA input range. | cut |
| 21 | 79 | 199 [200] | R | Thus, the 12 V supply cannot operate the drivers. | Thus, the drivers cannot operate at 12 V. |
| 22 | 83 | 211 [212] | N | Each column has one endstop. | cut |
| 23 | 83 | 211 [212] | N | Each lift motor stops at its own endstop. | cut |
| 24 | 93 | 233 (L37) | R | A beam load cell on a 50 mm arm under the core holder measures the cut torque ... | locked, no action |
| 25 | 93 | 235 [236]; 241 [242] | R | Thus, the logger calculates the rotation angle of the drill from the G-code that the logger sends. | The logger sends the G-code to Marlin. Thus, the logger calculates the rotation angle of the drill from this G-code. Line 241: "The logger also sends the G-code to the Arduino Mega through Universal Serial Bus (USB)." to "The G-code goes from the logger to the Arduino Mega through Universal Serial Bus (USB)." |
| 26 | 99 | 253 [254] | R | The calibration before each set of core cuts uses masses of 0.2, 1, 2, 4 and 8 kg. | Kept, followed by: The masses give 2.0 N to 78.5 N on the 50 mm arm. The 78.5 N is 97 % of the 81 N maximum force of a core cut. The 180 N motor stop is above the cut range. (Ruling 3; plan lines 113 and 107. Three sentences: one sentence ran 31 words and failed check_ste LENGTH.) |
| 27 | 101 | 259 [260] | R | But the load cell does not measure this work. | But the load cell does not measure this work, because this work does not go through the core into the core holder. |
| 28 | 103 | 265 [266] | R | Thus, the trunk baseline does not decrease between movements. | Thus, the trunk baseline does not decrease between movements, and the air close energy includes the same baseline. (Links to L42: the cut energy minus the air close energy.) |
| 29 | 103 | 265 [266] | R | The load-cell cut energy is the electrical cut energy multiplied by one constant, calculated from all samples (Table B1). | The electrical cut energy multiplied by one constant gives an estimate of the load-cell cut energy. The constant comes from a fit to all samples (Table B1). (Ruling 2; plan lines 5, 113 to 120, k_e at line 117. "fitted" failed check_ste UNLISTED and PASSIVE; "a fit to" passes.) |
| 30 | 105 | 271 [272] | N | The logger stops the motors at a force of 180 N on the 50 mm arm. | cut |
| 31 | 107 | 275 (L44) | R | The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through. | locked, no action (ruling 4) |
| 32 | 107 | 277 [278] | R | The inner face of each leaf has a radius of 67.58 mm, and the outer face has a radius of 70.75 mm (Figure B1). Thus, each leaf is 3.175 mm thick. | Radii to 67.5785 mm and 70.7535 mm; "Thus, each leaf is 3.175 mm thick." stands (70.7535 - 67.5785 = 3.175). (Ruling 1; plan lines 133 and 138.) |

## Number trace (ruling 6)

| Number | Draft line | Plan line |
|---|---|---|
| 2.0 N, 78.5 N, 97 %, 81 N | 253 | 113 |
| 180 N (motor stop) | 253 | 107 |
| 67.5785 mm, 70.7535 mm, 3.175 mm | 277 | 133, 138 |
| 2.1 A, 2.7 A | 175 | 5 (iris 2.7 A), 11 (drill 2.1 A) |
| 0.9 V, 5 V | 193 | none; `release/electrical.md` line 35 |

## Alternatives, FIX and TEXT DEFECT rows

| Source | Rows | Applied |
|---|---|---|
| `step17_manager_squawk_ruling.md` | alternatives 0 | none to apply |
| `step17_writer_keep_review.md` | file does not exist | none to apply |
| `step17_software_engineer_test_defects.md` | TEXT DEFECT 0 | none to apply |
| `step17_engineer_close_checks_run2.md` | open rows 0 | none to apply |

## Items for Quinn

None. No locked mark names a false fact. Rows 1, 5 to 11, 15, 16, 24 and 31 are R or V marks on Quinn's text (second read or spatial relation), listed here for his Step 20 read only if he wants them.

## Self-check runs

| Command | Exit | Result | Report |
|---|---|---|---|
| `compare_locked.py report_outline.md report_draft_editor.md` | 0 | spans 51 / 51; differ 0 | `step17_editor_locked_compare_coldfix.txt` |
| `check_copy_numbers.py ...` | 1 | tokens 140; FAIL 6: 2.0, 78.5 (x2), 81 at line 253; 67.5785, 70.7535 at line 277 | `step17_editor_copy_numbers_coldfix.txt` |
| `check_plain_order.py --step 17` | 0 | FLAG 0 outside locked text; locked-span flags 6 | `step17_editor_check_plain_order_coldfix.md` |
| `check_ste.py --step 17 --project ste_project.json` | 0 | FLAG 0 outside locked text; locked-span flags 27; project words 231 | `step17_editor_check_ste_coldfix.md` |

First pass flags (fixed in the second pass): plain order LEFT 1 (line 117), PASSIVE 1 (line 265); check_ste NOTAPPROVED "exact" (28), UNLISTED "peak" x2 (175), "voltage" (193), "subtraction" and "fitted" (265), LENGTH 2 and POS "arm" (253). No new STE word remains; no squawk row added.

## Squawk

check_copy_numbers FAIL 6. The six numbers are the ones Orchestrator rulings 1 and 3 order written, traced to plan lines 113, 133 and 138. The approved list `step15_engineer_support_sentences.md` does not carry them, and this step may not write that file. Fix needs the list owner (Engineer) to add support sentences for plan lines 113 and 133/138, or an Orchestrator ruling to accept the six rows. DONE condition "numbers FAIL 0" is not met until then.

## Counts

| Item | Count |
|---|---|
| Marks | 32 (R 22, N 7, V 3) |
| Fixed on EDITABLE lines | 20 (R 13, N 7) |
| Locked, no action | 12 (R 9, V 3) |
| Items for Quinn | 0 |
| Alternatives / FIX / TEXT DEFECT applied | 0 / 0 / 0 (none open) |
| STE squawks | 0 |
| Number FAIL rows | 6 (squawked above) |
