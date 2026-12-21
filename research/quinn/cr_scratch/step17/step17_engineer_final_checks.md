# Step 17.8 Engineer final checks and Step 17 TDD rerun: `report_draft_editor.md`

Run 2026-12-21, after 17.7 (Editor cold fixes, 20 marks). All paths relative to the repo root. Report folder: `research/quinn/cr_scratch/step17/`. No `cr_scratch/` folder at the repo root after the runs (MEASURED).

## 1. Run table

| # | Command | Exit | Counts (MEASURED) | Report |
|---|---|---|---|---|
| 1 | `scripts/check_plain_order.py report_draft_editor.md --step 17` | 0 | FLAG 0 outside locked text (COLON 0, SEMI 0, PUNCT 0, PERSON 0, all rules 0); locked-span flags 6 | `step17_engineer_check_plain_order_report_draft_editor_run3.md` |
| 2 | `scripts/check_ste.py report_draft_editor.md --step 17 --project ste_project.json` | 0 | FLAG 0 outside locked text (all rules 0); locked-span flags 27; project words 231 | `step17_engineer_check_ste_report_draft_editor_run3.md` |
| 3 | `scripts/lockspans.py report_draft_editor.md --step 17` | 0 | PASS, 51 spans | `step17_engineer_lockspans_report_draft_editor_run3.md` |
| 4a | `scripts/lockspans.py --strip report_draft_editor.md` | 0 | written | `draft_editor_stripped_run3.md` |
| 4b | `scripts/check_outline_openers.py --identical outline_stripped_17.md draft_editor_stripped_run3.md` | 1 | FLAG 1 (PUNCT 1; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0); 51 of 51 matched | `step17_engineer_check_outline_openers_report_draft_editor_run3.md` |
| 5 | `research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_draft_editor.md` | 0 | spans 51 of 51; differ 0 | `step17_engineer_locked_compare_run3.txt` |
| 6a | `research/quinn/cr_scratch/step15/check_copy_numbers.py ... step17_approved_numbers.md` | 0 | tokens 140; LOCKED 68, APPROVED 72, SOURCE 0, FAIL 0 | `step17_engineer_copy_numbers_run3.txt` |
| 6b | same, Step 15 list only (`step15/step15_engineer_support_sentences.md`), ruling 1 | 1 | tokens 140; LOCKED 68, APPROVED 66, SOURCE 0, FAIL 6 | `step17_engineer_copy_numbers_run3_step15only.txt` |
| 7 | `research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_editor.md` | 0 | controls 4 PASS; citations 8; paragraphs with citations 8; flags 0 | `step17_engineer_citation_watch_run3.txt` |
| 8 | `research/quinn/cr_scratch/step16/run_report_tests.py --controls` | 0 | 82 PASS, 0 FAIL, 1 NOT RUN | `step17_engineer_runner_controls.txt` |
| 9 | `research/quinn/cr_scratch/step16/run_report_tests.py report_draft_editor.md --plan report_test_plan.md` | 0 | 49 rows: 34 PASS, 0 FAIL, 2 CANDIDATES, 13 NOT RUN | `step17_engineer_run_report_draft_editor.md` |

Exit 1 on 4b: the standing PUNCT row on the Prusa References entry, `outline_stripped_17.md:123`, locked span L50. The runner keeps it under the PQ-12 amendment (Step 16.2): PQ-12 PASS, hits 0, kept 1 (MEASURED).

Exit 1 on 6b: the 6 FAIL rows are line 253 (`2.0`, `78.5`, `78.5`, `81`) and line 277 (`67.5785`, `70.7535`). Run 6b output is identical to the Orchestrator control `step17_orchestrator_copy_numbers_control.txt` below its header (MEASURED, diff). The 6 numbers are in `step17_number_sources_addendum.md`; with the addendum (6a) FAIL 0.

Line shift from the Step 16 draft: lines after 162 are one lower (17.7 cut the line 162 sentence, cold-read mark 17).

## 2. FLAG rows outside locked text

| Check | Rows outside locked text (MEASURED) | Covering ruling |
|---|---|---|
| check_plain_order | 0 | none needed |
| check_ste | 0 | 17.4 Manager CONCUR 3 (unconfined, compressive, strength) in `ste_project.json` (231 words) |
| check_outline_openers | 0 (PUNCT row is in locked L50) | PQ-12 amendment |

Open rows: none.

## 3. Locked-span rows (no action)

| Check | Count (MEASURED) |
|---|---|
| check_plain_order | 6 |
| check_ste | 27 |
| check_outline_openers | 1 (PUNCT, L50) |

## 4. Runner controls

`step17_engineer_runner_controls.txt`: 82 PASS, 0 FAIL, 1 NOT RUN (DOCX side of SR-07 and SR-08, Step 19); exit 0 (MEASURED). Zero, known-bad and paraphrase controls pass on every detector that has them. New since Step 16 (80 PASS): the two P-ABBR designation controls from 17.4b (`designation_abbr.md` reads 0; `designation_abbr_bad.md` fires on USB only).

## 5. Runner results per row

| Result | Rows (MEASURED) |
|---|---|
| PASS (34) | WD-A1, WD-A3, WD-A4, CA-01, CS-01, CS-02, CS-05, CS-08, CS-09, CS-10, PQ-01, PQ-02, PQ-03, PQ-05, PQ-06, PQ-07, PQ-08, PQ-10, PQ-11, PQ-12 (kept 1), PQ-13, PQ-15, SR-01, SR-02, SR-03, SR-04, SR-07, SR-08, SR-09, SR-10, SR-11, FB-11, FB-12, CW-01 |
| FAIL (0) | none |
| CANDIDATES (2) | SR-05 (2 hits), SR-06 (1 hit) |
| NOT RUN (13) | FB-01 to FB-10, FB-13, FB-14, PQ-14: need the DOCX or PDF (Step 19 build) |

A-mode B-severity FAIL on markdown: none (MEASURED). No owner needed.

X-mode candidates, all outside locked text, each covered by a 17.3 Editor KEEP (`step17_editor_change_log.md` rows 18 to 20):

| Test | Line | Sentence | Disposition |
|---|---|---|---|
| SR-05 | 235 | The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm. | KEEP row 18: core holder reaction torque, PB.1 measurand from locked L37; not the wing nut |
| SR-05 | 235 | The logger integrates the reaction torque between the two markers. | KEEP row 19: same measurand; no number |
| SR-06 | 277 | The logger calculates the kerf volume of each sample from the measured radius of its core. | KEEP row 20: measured radius is a kerf-calculation input; no test claim |

Runner notes with no test row: FB-11 lists Leadshine citations in PA.4, PA.6 and PB.6 with no external FACT row in the paragraph's facts list; the Step 18 Fact-Checker checks every external citation (16.3 ruling 5). CA-01 runs the coverage matrix only: 41 id paragraphs, 6 caption comments, 78 tests covered (16.3 ruling 6).

## 6. Delta, Step 16 (16.3, `report_draft_writer.md`) to Step 17 (`report_draft_editor.md`), per failing row

| Row | Step 16 | Step 17 (MEASURED) | Cause |
|---|---|---|---|
| WD-A1 | FAIL, 10 | PASS, 0 | Rows 1 to 7: 17.4b allowed-list fix (M3, M4, T6, E0, E1, PSU2, HIWIN). Rows 8 to 10: Editor expanded USB, I2C, UCS at first use |
| WD-A3 | FAIL, 4 | PASS, 0 | Editor added call-outs for Figure A1, Table A1, Table B1, Figure B1 |
| CS-10 | FAIL, 1 | PASS, 0 | Editor deleted the line 3 header comment |
| SR-02 | CANDIDATES, 2 | PASS, 0 | Editor cut "approximately" at lines 200 and 206 |
| SR-05 | CANDIDATES, 2 | CANDIDATES, 2 | Same sentences, line 236 to 235; KEEP rows 18, 19 |
| SR-06 | CANDIDATES, 1 | CANDIDATES, 1 | Same sentence, line 278 to 277; KEEP row 20 |

Totals: FAIL rows 3 to 0; CANDIDATES rows 3 to 2; PASS rows 30 to 34; NOT RUN 13 to 13; controls 80 PASS to 82 PASS (MEASURED).

## 7. CS-01 value-location table (for the Designer, 18.1)

CS-01 PASS, 0 mismatches. Locations per value: collet range 2, capture stroke 1, barrel sizes 3, gearbox tooth counts 12, 16 to 1 reduction 1, 50 mm arm 4; total 23, 19 in locked spans (MEASURED).

| Value | Design | Line | Text | Key | Match | Locked |
|---|---|---|---|---|---|---|
| collet range | 90 to 105 mm | 13 | 90 to 105 mm | 90-105 | yes | yes |
| collet range | 90 to 105 mm | 135 | 90 to 105 mm | 90-105 | yes | yes |
| capture stroke | 500 mm | 65 | 500 mm capture stroke | 500 | yes | yes |
| barrel sizes | outer 6.0 in OD, inner 5.5 in OD, 1/8 in walls | 127 | 6.0” | 6 | yes | yes |
| barrel sizes | outer 6.0 in OD, inner 5.5 in OD, 1/8 in walls | 127 | 5.5” | 5.5 | yes | yes |
| barrel sizes | outer 6.0 in OD, inner 5.5 in OD, 1/8 in walls | 127 | 1/8” | 1/8 | yes | yes |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 13 | 96-tooth bevel | 96 bevel | yes | yes |
| gearbox tooth counts | (same) | 97 | 96-tooth ring | 96 ring | yes | yes |
| gearbox tooth counts | (same) | 103 | 16-tooth pinion | 16 pinion | yes | yes |
| gearbox tooth counts | (same) | 105 | 16-tooth pinion | 16 pinion | yes |  |
| gearbox tooth counts | (same) | 105 | 96-tooth ring | 96 ring | yes |  |
| gearbox tooth counts | (same) | 109 | 96-tooth ring | 96 ring | yes | yes |
| gearbox tooth counts | (same) | 115 | 60-tooth sun | 60 sun | yes | yes |
| gearbox tooth counts | (same) | 115 | 20-tooth planet | 20 planet | yes | yes |
| gearbox tooth counts | (same) | 115 | 100-tooth ring | 100 ring | yes | yes |
| gearbox tooth counts | (same) | 115 | 20-tooth sun | 20 sun | yes | yes |
| gearbox tooth counts | (same) | 115 | 40-tooth planet | 40 planet | yes | yes |
| gearbox tooth counts | (same) | 115 | 100-tooth ring | 100 ring | yes | yes |
| 16 to 1 reduction | 16 (in) to 1 (out) | 115 | gear reduction ratio of 16 | 16 | yes | yes |
| 50 mm arm | 50 mm | 233 | 50 mm arm | 50 | yes | yes |
| 50 mm arm | 50 mm | 235 | 0.050 m arm | 50 | yes |  |
| 50 mm arm | 50 mm | 251 | 50 mm arm | 50 | yes | yes |
| 50 mm arm | 50 mm | 253 | 50 mm arm | 50 | yes |  |

## 8. Citation watch (CW-02 record)

Controls 4 PASS. Citations 8, paragraphs with citations 8, flags 0 (MEASURED). Step 16: 9. The 17.7 cut of the line 162 sentence (cold-read mark 17) removed one Prusa Research citation; the citation in L25 (line 160) stays.

| Watch paragraph | Line | Sentences | Citations | Per sentence | Source |
|---|---|---|---|---|---|
| 43 | 160 | 1 | 1 | [1] | Prusa Research, n.d. |
| 51 | 187 | 3 | 1 | [1, 0, 0] | Leadshine, 2009 |
| 52 | 191 | 1 | 1 | [1] | Leadshine, 2009 |
| 55 | 199 | 4 | 1 | [1, 0, 0, 0] | Leadshine, 2009 |
| 64 | 239 | 1 | 1 | [1] | Avia Semiconductor, n.d. |
| 70 | 257 | 1 | 1 | [1] | Texas Instruments, 2022 |
| 71 | 259 | 5 | 1 | [0, 1, 0, 0, 0] | Texas Instruments, 2022 |
| 73 | 265 | 4 | 1 | [1, 0, 0, 0] | Leadshine, 2009 |

FB-11: 4 references (Avia Semiconductor, Leadshine, Prusa Research, Texas Instruments), all cited (MEASURED).

## 9. DONE WHEN

| Criterion | Result (MEASURED) |
|---|---|
| Locked compare exit 0 | exit 0; 51 of 51 identical |
| lockspans PASS 51 | PASS, 51 |
| Numbers FAIL 0 | FAIL 0 with the approved list; FAIL 6 on the Step 15 list alone, equal to the control |
| check_ste FLAG 0 outside locked text | 0 |
| Plain order COLON, SEMI, PUNCT, PERSON 0 outside locked text | 0; no other rows |
| Openers NOTSAME, MISSING, EXTRA, DIFFERS 0; PQ-12 per amendment | 0, 0, 0, 0; PQ-12 PASS, kept 1 |
| Runner controls exit 0 | exit 0 |
| A-mode B-severity FAIL on markdown listed with owner | none |

Extra file written for ruling 1: `step17_engineer_copy_numbers_run3_step15only.txt` (run 6b).

SIGNED, The Engineer, 2026-12-21.
