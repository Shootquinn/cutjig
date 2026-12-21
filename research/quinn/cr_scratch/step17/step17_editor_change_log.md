# Step 17.1 Editor change log: report_draft_editor.md

Counts: sentences changed 10 (9 support sentences and the line 3 header comment). Cut 0. Dashes removed 0 (grep of em dash, en dash and double hyphen outside comments: 0 hits in the Writer draft). Failure rows fixed 8 (rows 8 to 15 of the 16.3 list), plus 2 X-mode rows fixed (16, 17). TEST DEFECT rows 7 (rows 1 to 7, Orchestrator ruling 2). KEEP rows 3 (18, 19, 20). Squawk rows 3 (`step17_ste_squawks.md`). Paragraphs added or deleted 0. Line numbers are the same in the Writer draft and the Editor draft.

The structure read found one topic per paragraph and no AI-writing pattern of categories 1 to 8 in the support sentences: no puffery, no copula avoidance, no -ing tails, no negative parallelism, no performative epistemics, no dashes. The other 93 support sentences stay as the Writer left them.

## Changed sentences

| Line | Id | Before | After | Rule |
|---|---|---|---|---|
| 3 | header | `<!-- Step 16 Writer draft: Quinn's outline (report_outline.md), every LOCKED span unchanged, plus the Engineer's 15.4 support sentences in STE on the line after each span. -->` | `<!-- Step 17 Editor draft -->` | TASK 1; CS-10 (row 15): the file name is gone |
| 170 | PA.1 | The drill group uses the X driver position on the RAMPS board, and the iris group uses the Y position. | ... and the iris group uses the Y position (Figure A1, Table A1). | WD-A3 rows 11 and 12; Orchestrator ruling 1 (both in PA.1) |
| 188 | PA.4 | The ULN2803A uses six of its eight channels, one for each step, direction and enable line. | ... one for each step, direction and enable line of the two groups. | Rule 21: the number six gets its nouns (2 groups x 3 lines, from L28) |
| 200 | PA.6 | ...the six drivers draw a maximum of approximately 255 W. | ...the six drivers draw a maximum of 255 W. | SR-02 row 16: soft qualifier on a design fact; "maximum" is the worst case the source states |
| 206 | PA.7 | Each lift stepstick draws approximately 1 A, less than ... | Each lift stepstick draws 1 A, less than ... | SR-02 row 17: soft qualifier on a design fact |
| 242 | PB.2 | The logger also sends the G-code to the Arduino Mega through USB. | ... through Universal Serial Bus (USB). | WD-A1 row 8; ruling 2 |
| 260 | PB.5 | The INA228 connects to the logger on I2C at address 0x40. | ... on Inter-Integrated Circuit (I2C) at address 0x40. | WD-A1 row 9; ruling 2 |
| 266 | PB.6 | The load-cell cut energy is the electrical cut energy multiplied by one constant, calculated from all samples. | ... calculated from all samples (Table B1). | WD-A3 row 13; the sentence joins the two routes Table B1 compares |
| 278 | PB.8 | The inner face of each leaf has a radius of 67.58 mm, and the outer face has a radius of 70.75 mm. | ... has a radius of 70.75 mm (Figure B1). | WD-A3 row 14 |
| 284 | PB.10 | Each sample comes with a UCS value from a laboratory. | Each sample comes with an unconfined compressive strength (UCS) value from a laboratory. | WD-A1 row 10; ruling 2; 3 words squawked |

## 16.3 failure list dispositions

| # | Test | Line | Disposition |
|---|---|---|---|
| 1 | WD-A1 HIWIN | 53 | TEST DEFECT: maker name; owner 17.4b adds it to the allowed list (ruling 2). Text stays. |
| 2 | WD-A1 M4 | 53 | TEST DEFECT: screw size; owner 17.4b. |
| 3 | WD-A1 M3 | 59 | TEST DEFECT: screw size; owner 17.4b. |
| 4 | WD-A1 T6 | 156 | TEST DEFECT: temper designation; owner 17.4b. |
| 5 | WD-A1 E0 | 170 | TEST DEFECT: Marlin port; owner 17.4b. |
| 6 | WD-A1 E1 | 170 | TEST DEFECT: Marlin port; owner 17.4b. |
| 7 | WD-A1 PSU2 | 218 | TEST DEFECT: supply label; owner 17.4b. |
| 8 | WD-A1 USB | 242 | FIXED: Universal Serial Bus (USB). |
| 9 | WD-A1 I2C | 260 | FIXED: Inter-Integrated Circuit (I2C). |
| 10 | WD-A1 UCS | 284 | FIXED: unconfined compressive strength (UCS); References entry untouched. |
| 11 | WD-A3 Figure A1 | 170 | FIXED: "(Figure A1, Table A1)" in PA.1 sentence 1. |
| 12 | WD-A3 Table A1 | 170 | FIXED: same parenthetical, PA.1 (ruling 1). |
| 13 | WD-A3 Table B1 | 266 | FIXED: "(Table B1)" in PB.6 sentence 3. |
| 14 | WD-A3 Figure B1 | 278 | FIXED: "(Figure B1)" in PB.8 sentence 1. |
| 15 | CS-10 | 3 | FIXED: header comment now reads `<!-- Step 17 Editor draft -->`; no file name. TASK 1 asks for the update, ruling 4 of 16.3 asks for deletion; the update meets both. |
| 16 | SR-02 approximately | 200 | FIXED: qualifier cut. |
| 17 | SR-02 approximately | 206 | FIXED: qualifier cut. |
| 18 | SR-05 torque | 236 | KEEP: core holder reaction torque, the PB.1 measurand from locked L37; not the wing nut; no number on the wing nut. |
| 19 | SR-05 torque | 236 | KEEP: same measurand; no number. |
| 20 | SR-06 measured | 278 | KEEP: the measured core radius is an input of the kerf calculation in each run; no physical test, software check, clash result, safety factor or pass count. |

## Run table (TASK 4, final text)

| Command | Exit | Counts |
|---|---|---|
| `compare_locked.py report_outline.md report_draft_editor.md` > `step17_editor_locked_compare.txt` | 0 | spans 51 of 51; differ 0 |
| `check_copy_numbers.py report_draft_editor.md report_outline.md step15_engineer_support_sentences.md --out step17_editor_copy_numbers.txt` | 0 | tokens 138; FAIL 0 |
| `check_ste.py report_draft_editor.md --step 17 --project ste_project.json --report step17_editor_check_ste_report_draft_editor.md` | 0 | FLAG 3 outside locked text (UNLISTED: unconfined, compressive, strength), all squawked; locked-span flags 27 |
| `citation_watch.py report_draft_editor.md` > `step17_editor_citation_watch.txt` | 0 | controls 4 PASS; citations 9 in 9 paragraphs; flags 0 |

Scratch runs, not records (scratchpad report paths): `check_plain_order.py` FLAG 0 outside locked text, locked 6. `run_report_tests.py` on the Editor draft: WD-A1 FAIL 7 (rows 1 to 7, TEST DEFECT), WD-A3 PASS, CS-10 PASS, SR-02 PASS, PQ-02 PASS, SR-05 CANDIDATES 2 and SR-06 CANDIDATES 1 (rows 18 to 20, KEEP).

An earlier pass wrote "through a Universal Serial Bus (USB) cable" and "on the Inter-Integrated Circuit (I2C) bus"; check_ste flagged "cable" and "bus" (UNLISTED). Both words are cut in the final text.

## Items for Quinn (locked text)

- L14 against L2: the gearbox is "contained within the back cap" (L14) and "attached to the inner drill barrel" (L2); open since Step 14.9 (R10).
- L19: "This is achieved by using the iris motors..." opens on a pointer and a passive (plain-order THIS); "a high amount of torque" carries no number.
- L21: "Custom collets can easily be fabricated" is passive with "easily" as the only support.

## Open item

- PA.7 (L206): the source line (`release/electrical.md` Power) states the three stepsticks together stay inside the 5 A RAMPS motor input; the sentence compares one stepstick with the 5 A limit. True as written; the three-stepstick sum (3 A) is the stronger fact. Number change outside the Editor's scope; for the Step 18 Fact-Checker or the Writer.

## Step 17.3 (Orchestrator ruling 1)

| Line | Id | Before | After | Source |
|---|---|---|---|---|
| 206 | PA.7 | Each lift stepstick draws 1 A, less than the 5 A limit of the motor input on the RAMPS board. | The three lift stepsticks draw a total of 3 A, less than the 5 A limit of the motor input on the RAMPS board. | `release/electrical.md` line 14 (about 1 A each; three stay inside the 5 A input). Closes the open item above. |
