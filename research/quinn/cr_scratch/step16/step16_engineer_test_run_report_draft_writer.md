# Step 16.3 The Engineer: test-group run on `report_draft_writer.md`

Date 2026-12-21. Plan `report_test_plan.md` sha256 b9e7f6f0400f475a. Build source `report_draft_writer.md` sha256 7a14f15b164c9483. Outline `report_outline.md` sha256 d879bf5983417e43. Not committed.

## 1. Run table

| Command | Exit | Counts | Output |
|---|---|---|---|
| `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py --controls` | 0 | 80 PASS, 0 FAIL, 1 NOT RUN (DOCX side of SR-07 and SR-08, Step 19) (MEASURED) | `step16/step16_engineer_runner_controls.txt` |
| `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py report_draft_writer.md --plan report_test_plan.md --report research/quinn/cr_scratch/step16/step16_engineer_run_report_draft_writer.md` | 1 (A-mode FAIL) | 49 rows: 30 PASS, 3 FAIL, 3 CANDIDATES, 13 NOT RUN; controls 80 PASS (MEASURED) | `step16/step16_engineer_run_report_draft_writer.md` |
| `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_writer.md` | 0 | controls 4 PASS; citations 9, paragraphs with citations 9, flags 0 (MEASURED) | `step16/step16_engineer_citation_watch_report_draft_writer.txt` |

A-mode FAIL: WD-A1 (10 hits), WD-A3 (4 hits), CS-10 (1 hit). X-mode CANDIDATES: SR-02 (2), SR-05 (2), SR-06 (1). NOT RUN: FB-01 to FB-10, FB-13, FB-14, PQ-14 (need the DOCX or PDF, Step 19). (MEASURED)

## 2. Failure list for the Editor

Every hit is in a support sentence outside locked text. Dispositions in the last column are the Orchestrator rulings of 2026-12-21.

### A-mode FAIL

| # | Test | Sev | Line | Sentence | Pattern alternative that fired | Criterion | Disposition |
|---|---|---|---|---|---|---|---|
| 1 | WD-A1 | B | 53 | On each column, a 1200 mm HIWIN HGR15 rail is above a 200 mm length of the same rail. | P-ABBR, not in allowed list, not expanded at first use in section 3: HIWIN | Every P-ABBR token outside the allowed list is expanded at first use in each section | TEST DEFECT (maker name), owner 17.4b Software Engineer: add to the plan's allowed list. Editor does not expand. (Ruling 1) |
| 2 | WD-A1 | B | 53 | M4 screws in drop-in T-nuts attach each rail to the inboard face of its column. | P-ABBR, section 3: M4 | same | TEST DEFECT (screw size), owner 17.4b. (Ruling 1) |
| 3 | WD-A1 | B | 59 | A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. | P-ABBR, section 3: M3 | same | TEST DEFECT (screw size), owner 17.4b. (Ruling 1) |
| 4 | WD-A1 | B | 156 | The drill mounting ring is 12 mm 6061-T6 aluminum plate. | P-ABBR, section 7: T6 | same | TEST DEFECT (temper), owner 17.4b. (Ruling 1) |
| 5 | WD-A1 | B | 170 | The three lift motors use the Z, E0 and E1 positions. | P-ABBR, Appendix A: E0 | same | TEST DEFECT (Marlin port), owner 17.4b. (Ruling 1) |
| 6 | WD-A1 | B | 170 | The three lift motors use the Z, E0 and E1 positions. | P-ABBR, Appendix A: E1 | same | TEST DEFECT (Marlin port), owner 17.4b. (Ruling 1) |
| 7 | WD-A1 | B | 218 | A wire connects the -V terminal of PSU1 to the -V terminal of the 12 V supply, PSU2. | P-ABBR, Appendix A: PSU2 | same | TEST DEFECT (supply label), owner 17.4b. (Ruling 1) |
| 8 | WD-A1 | B | 242 | The logger also sends the G-code to the Arduino Mega through USB. | P-ABBR, Appendix B: USB | same | Editor expands at first use: "Universal Serial Bus (USB)". (Ruling 2) |
| 9 | WD-A1 | B | 260 | The INA228 connects to the logger on I2C at address 0x40. | P-ABBR, Appendix B: I2C | same | Editor expands at first use: "Inter-Integrated Circuit (I2C)". (Ruling 2) |
| 10 | WD-A1 | B | 284 | Each sample comes with a UCS value from a laboratory. | P-ABBR, Appendix B: UCS | same | Editor expands at first use: "unconfined compressive strength (UCS)". References entry untouched. (Ruling 2) |
| 11 | WD-A3 | B | 222 | *Figure A1. Motor wiring schematic.* | figure or table never called out in the text | Every figure and table except Table 1 is called out; no call-out to Table 1 | Editor adds "(Figure A1)" inside an existing non-locked sentence of PA.1 to PA.9 (comment at L224). No new sentence. (Ruling 3) |
| 12 | WD-A3 | B | 227 | *Table A1. Electrical parts.* | same | same | Editor adds "(Table A1)" inside an existing non-locked sentence. The Table A1 comment (L229) names parts, no paragraph id: see Open item 1. (Ruling 3) |
| 13 | WD-A3 | B | 288 | *Table B1. Core holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware).* | same | same | Editor adds "(Table B1)" inside an existing non-locked sentence of PB.1 to PB.6 (comment at L290). (Ruling 3) |
| 14 | WD-A3 | B | 293 | *Figure B1. Section through the iris leaves showing the spherical-shell kerf.* | same | same | Editor adds "(Figure B1)" inside an existing non-locked sentence of PB.8 or PB.10 (comment at L295). (Ruling 3) |
| 15 | CS-10 | B | 3 | `<!-- Step 16 Writer draft: Quinn's outline (report_outline.md), ... -->` | P-INTCITE `\b[\w-]+\.(md/...)\b`: report_outline.md | P-INTCITE reads zero in topic sentences, captions, headings and outline comments | Editor deletes the L3 header comment in `report_draft_editor.md`. Not reader text. (Ruling 4) |

The captions at L222, L227, L288 and L293 are locked spans; the fix goes in a support sentence, never the caption. No Table 1 call-out (Quinn's note).

### X-mode CANDIDATES (Editor disposes)

| # | Test | Sev | Line | Sentence | Pattern alternative that fired | Criterion |
|---|---|---|---|---|---|---|
| 16 | SR-02 | B | 200 | The 36 V supply gives 9.7 A and 349 W, and the six drivers draw a maximum of approximately 255 W. | `\bapproximately\b` | A P-SOFT hit stays only for a stated capability or quoted requirement, never on a design fact |
| 17 | SR-02 | B | 206 | Each lift stepstick draws approximately 1 A, less than the 5 A limit of the motor input on the RAMPS board. | `\bapproximately\b` | same |
| 18 | SR-05 | B | 236 | The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm. | `\btorque\b` | Zero P-TORQUE hits carrying a number on the wing nut. Hit is the PB.1 core holder measurand, not the wing nut. |
| 19 | SR-05 | B | 236 | The logger integrates the reaction torque between the two markers. | `\btorque\b` | same; no number, not the wing nut |
| 20 | SR-06 | B | 278 | The logger calculates the kerf volume of each sample from the measured radius of its core. | `\bmeasured\b` | Zero P-TEST hits that claim a physical test, software check, clash result, safety factor or pass count |

### Notes from the run, no test row (rulings 5 and 6)

- FB-11 PASS with three notes: PA.4 (L188, L192), PA.6 (L200) and PB.6 (L266) support sentences cite Leadshine (2009) with no external FACT row in the paragraph's facts list. No test row is added; the Step 18 Fact-Checker checks every external citation. (Ruling 5)
- CA-01 PASS on the coverage-matrix part only (41 id paragraphs, 6 caption comments, 78 tests covered; MEASURED). The full validator runs only on a full draft (16.2 record). Accepted for Steps 16 and 17. (Ruling 6)

## 3. Locked-text hits (no action)

| Test | Span | Line | Rule or pattern | Sentence | Status |
|---|---|---|---|---|---|
| PQ-12 | References (Prusa Research) | 123 (stripped copy) | PUNCT (URL colon) | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/... | Kept by the PQ-12 amendment (Step 16.2); locked, no action |
| PQ-11 (plain order) | L14 | 91 | PASSIVE "is contained" | The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap. | locked, no action |
| PQ-11 | L15 | 97 | CHAIN "with, with" | The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down. | locked, no action |
| PQ-11 | L19 | 121 | THIS "This is" | This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. | locked, no action |
| PQ-11 | L19 | 121 | POINTER "amount of" | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. | locked, no action |
| PQ-11 | L21 | 135 | PASSIVE "be fabricated" | Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. | locked, no action |
| PQ-11 | L21 | 135 | PASSIVE "been designed" | same sentence | locked, no action |

Source of the PQ-11 rows: `step16/step16_writer_check_plain_order_report_draft_writer.md` (FLAG 0 outside locked text, 6 locked; MEASURED). CS-01: 23 locations, 0 mismatches, 19 in locked spans (MEASURED). No locked hit names a false fact.

## 4. Delta against the baseline (Step 15 copy, `step16_software_engineer_run_report_reporting_copy.md`)

| Row | Copy | Writer draft | Cause |
|---|---|---|---|
| PQ-11 | CANDIDATES, 1 (6 FLAG rows in the newest report) | PASS, 0 | Newest plain-order report is the Writer's on the draft: FLAG 0 outside locked text (MEASURED) |

Every other row has the same result and hit count (MEASURED, diff of the two Summary and Rows sections). Hit lines are unchanged; sentence text changed at L170, L200, L206 and L284 (Writer edits) and in the L3 header comment. FAIL rows: 3 on both. CANDIDATES rows: 4 on the copy, 3 on the draft.

## 5. Citation watch (CW-02 record)

citation_watch.py controls: 4 PASS. Citations 9, paragraphs with citations 9, flags 0 (MEASURED).

| Watch paragraph | Line | Sentences | Citations | Per sentence | Source |
|---|---|---|---|---|---|
| 43 | 160 | 1 | 1 | [1] | Prusa Research, n.d. |
| 44 | 162 | 1 | 1 | [1] | Prusa Research, n.d. |
| 52 | 188 | 3 | 1 | [1, 0, 0] | Leadshine, 2009 |
| 53 | 192 | 1 | 1 | [1] | Leadshine, 2009 |
| 56 | 200 | 4 | 1 | [1, 0, 0, 0] | Leadshine, 2009 |
| 65 | 240 | 1 | 1 | [1] | Avia Semiconductor, n.d. |
| 71 | 258 | 1 | 1 | [1] | Texas Instruments, 2022 |
| 72 | 260 | 5 | 1 | [0, 1, 0, 0, 0] | Texas Instruments, 2022 |
| 74 | 266 | 3 | 1 | [1, 0, 0] | Leadshine, 2009 |

Each line holds one citation. No source is cited twice in one sentence or on consecutive sentences. FB-11: 4 references, all cited (MEASURED).

## 6. Open items

1. Table A1 call-out (row 12): the Table A1 caption comment (L229) lists parts and names no paragraph id, so ruling 3 gives the Editor no target paragraph. Candidate: a PA paragraph that names the parts listed (PA.1 to PA.9 per the Figure A1 comment). Orchestrator to name the paragraph.
2. 17.4b Software Engineer: add M3, M4, T6, E0, E1, PSU2, HIWIN to the P-ABBR allowed list with a control red first (rows 1 to 7).

SIGNED, The Engineer, 2026-12-21. Controls exit 0. Runner report and failure list written. Citation watch recorded.
