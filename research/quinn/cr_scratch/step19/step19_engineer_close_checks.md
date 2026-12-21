# Step 19.3a Engineer close checks: `report_draft_final.md`

Run 2026-12-21, after 19.2 (Editor revision, 12 FIX rows, Tables 1, A1, B1). Input 414 lines. All paths relative to the repo root. Report folder: `research/quinn/cr_scratch/step19/`. No `cr_scratch/` folder at the repo root after the runs (MEASURED).

## 1. Run table

| # | Command | Exit | Counts (MEASURED) | Report |
|---|---|---|---|---|
| 1 | `scripts/check_plain_order.py report_draft_final.md --step 19` | 0 | FLAG 0 outside locked text (all rules 0); locked-span flags 6 | `step19_engineer_check_plain_order_report_draft_final.md` |
| 2 | `scripts/check_ste.py report_draft_final.md --step 19 --project ste_project.json` | 0 | FLAG 0 outside locked text (all rules 0); locked-span flags 27; project words 237 | `step19_engineer_check_ste_report_draft_final.md` |
| 3 | `scripts/lockspans.py report_draft_final.md --step 19` | 0 | PASS, 51 spans | `step19_engineer_lockspans_report_draft_final.md` |
| 4a | `scripts/lockspans.py --strip report_draft_final.md` | 0 | written | `draft_final_stripped.md` |
| 4b | `scripts/check_outline_openers.py --identical step17/outline_stripped_17.md step19/draft_final_stripped.md` | 1 | FLAG 1 (PUNCT 1; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0); 51 of 51 matched | `step19_engineer_check_outline_openers_report_draft_final.md` |
| 5 | `step16/compare_locked.py report_outline.md report_draft_final.md` | 0 | spans 51 of 51; differ 0 | `step19_engineer_locked_compare.txt` |
| 6a | `step15/check_copy_numbers.py ... step19/step19_approved_numbers.md` | 0 | tokens 351; FAIL 0 | `step19_engineer_copy_numbers.txt` |
| 6b | control, same with `step17/step17_approved_numbers.md` | 1 | tokens 351; LOCKED 234, APPROVED 112, SOURCE 1, FAIL 4 | `step19_engineer_copy_numbers_control.txt` |
| 7 | `step14.9/citation_watch.py report_draft_final.md` | 0 | controls 4 PASS; citations 8; paragraphs with citations 8; flags 0 | `step19_engineer_citation_watch.txt` |
| 8 | `step16/run_report_tests.py --controls` | 0 | 82 PASS, 0 FAIL, 1 NOT RUN | `step19_engineer_runner_controls.txt` |
| 9 | `step16/run_report_tests.py report_draft_final.md --plan report_test_plan.md` | 1 | 49 rows: 33 PASS, 1 FAIL (PQ-08), 2 CANDIDATES, 13 NOT RUN | `step19_engineer_run_report_draft_final.md` |

Exit 1 on 4b: the standing PUNCT row on the Prusa References entry, `outline_stripped_17.md:123`, locked span L50. PQ-12 PASS, hits 0, kept 1 under the Step 16.2 amendment (MEASURED).

Exit 1 on 6b: the 4 FAIL rows are line 143 `230.5` (addendum item 1, D-F2), line 161 `1.3` (item 8, PTFE washer), line 203 `6000` and `26` (item 50, ball bearing 6000-2RS). All 4 are 19.1b addendum tokens (`step19_number_sources_addendum.md`); no other control FAIL row. With the Step 19 list (6a) FAIL 0. Control FAIL equals the addendum's new tokens.

Exit 1 on 9: PQ-08, section 5.

Line shift from the Step 17 draft: Table 1 (lines 151 to 229) and the line 234 sentence move later text down; PB.1 line 235 is now 330, PB.6 line 277 is now 372 (MEASURED).

## 2. FLAG rows outside locked text

| Check | Rows outside locked text (MEASURED) | Covering ruling |
|---|---|---|
| check_plain_order | 0 | none needed |
| check_ste | 0 | `ste_project.json` 237 words (19.1b squawk concurrences: V-wheel, stepstick adapter) |
| check_outline_openers | 0 (PUNCT row is in locked L50) | PQ-12 amendment |

Open FLAG rows: none.

## 3. Locked-span rows (no action)

| Check | Count (MEASURED) |
|---|---|
| check_plain_order | 6 |
| check_ste | 27 |
| check_outline_openers | 1 (PUNCT, L50) |

Same counts as 17.8.

## 4. Runner controls

`step19_engineer_runner_controls.txt`: 82 PASS, 0 FAIL, 1 NOT RUN (DOCX side of SR-07 and SR-08); exit 0 (MEASURED). Same as 17.8.

## 5. Runner results per row

| Result | Rows (MEASURED) |
|---|---|
| PASS (33) | WD-A1, WD-A3, WD-A4, CA-01, CS-01, CS-02, CS-05, CS-08, CS-09, CS-10, PQ-01, PQ-02, PQ-03, PQ-05, PQ-06, PQ-07, PQ-10, PQ-11, PQ-12 (kept 1), PQ-13, PQ-15, SR-01, SR-02, SR-03, SR-04, SR-07, SR-08, SR-09, SR-10, SR-11, FB-11, FB-12, CW-01 |
| FAIL (1) | PQ-08 (10 hits) |
| CANDIDATES (2) | SR-05 (3 hits), SR-06 (1 hit) |
| NOT RUN (13) | FB-01 to FB-10, FB-13, FB-14, PQ-14: need the DOCX or PDF (Step 19 build) |

### PQ-08 FAIL: detector defect, owner Software Engineer

A-mode, B-severity. All 10 hits are the `---` alternative of P-DASH (`report_test_plan.md` line 64) matching the markdown table delimiter rows: line 154 (Table 1, 4 hits), line 309 (Table A1, 3 hits), line 387 (Table B1, 3 hits). Each line is `|---|---|...|` table syntax. `report_draft_editor.md` had no markdown tables, so the alternative never met this syntax before (MEASURED). Grep of `report_draft_final.md` for U+2014, U+2013 and a free `--`: 0 hits (MEASURED). The draft has no dash in its prose.

This is a test defect: P-DASH reads table delimiter rows as dashes. Owner: Software Engineer (`run_report_tests.py` or the P-DASH row of `report_test_plan.md`: skip delimiter rows `^\|(\s*:?-+:?\s*\|)+\s*$`, with a known-bad table-row control). No prose change. The DOCX side of PQ-08 runs at the build; a Word table has no delimiter row. Test not edited (standing ruling).

### X-mode candidates, all outside locked text

| Test | Line | Sentence | Disposition |
|---|---|---|---|
| SR-05 | 330 | The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm. | 17.3 Editor KEEP row 18 (was line 235) |
| SR-05 | 330 | The logger integrates the reaction torque between the two markers. | 17.3 Editor KEEP row 19 (was line 235) |
| SR-05 | 388 | Table B1: "The load-cell force multiplied by the 0.050 m arm gives the reaction torque of the core holder." | NEW (Table B1, 19.1b). Owner Editor: KEEP or cut. Same measurand as KEEP rows 18, 19; the 50 mm arm under the core holder goes to the Step 20 list with G4 (19.2 log section 2) |
| SR-06 | 372 | The logger calculates the kerf volume of each sample from the measured radius of its core. | 17.3 Editor KEEP row 20 (was line 277) |

Runner notes with no test row: FB-11 lists Leadshine citations in PA.4 (line 262), PA.6 (line 274) and PB.6 (line 357) with no external FACT row in the paragraph's facts list (same as 17.8). CA-01: 41 id paragraphs, 6 caption comments, 78 tests covered. WD-A3: captions Figure 1, A1, B1, Table 1, A1, B1; call-outs Figure 1, A1, B1, Table A1, B1 (Table 1 has no call-out, ruling 5).

## 6. Delta, Step 17 (17.8, `report_draft_editor.md`) to Step 19 (`report_draft_final.md`)

| Row | Step 17 | Step 19 (MEASURED) | Cause |
|---|---|---|---|
| PQ-08 | PASS, 0 | FAIL, 10 | Table delimiter rows of Tables 1, A1, B1 (19.2) match the P-DASH `---` alternative; detector defect |
| SR-05 | CANDIDATES, 2 | CANDIDATES, 3 | Same 2 sentences, line 235 to 330; new Table B1 cell, line 388 |
| SR-06 | CANDIDATES, 1 | CANDIDATES, 1 | Same sentence, line 277 to 372 |
| CS-01 | PASS, 23 locations | PASS, 26 locations | 50 mm arm 4 to 7: Table A1 line 319, Table B1 lines 388, 390 |

Totals: PASS rows 34 to 33; FAIL rows 0 to 1; CANDIDATES rows 2 to 2; NOT RUN 13 to 13; controls 82 PASS to 82 PASS. Numbers: tokens 140 to 351. Citations 8 to 8 (MEASURED).

## 7. CS-01 value-location table

CS-01 PASS, 0 mismatches. Locations per value: collet range 2, capture stroke 1, barrel sizes 3, gearbox tooth counts 12, 16 to 1 reduction 1, 50 mm arm 7; total 26, 19 in locked spans (MEASURED).

| Value | Design | Line | Text | Key | Match | Locked |
|---|---|---|---|---|---|---|
| collet range | 90 to 105 mm | 13 | 90 to 105 mm | 90-105 | yes | yes |
| collet range | 90 to 105 mm | 135 | 90 to 105 mm | 90-105 | yes | yes |
| capture stroke | 500 mm | 65 | 500 mm capture stroke | 500 | yes | yes |
| barrel sizes | outer 6.0 in OD, inner 5.5 in OD, 1/8 in walls | 127 | 6.0” | 6 | yes | yes |
| barrel sizes | (same) | 127 | 5.5” | 5.5 | yes | yes |
| barrel sizes | (same) | 127 | 1/8” | 1/8 | yes | yes |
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
| 50 mm arm | 50 mm | 319 | 50 mm arm (Table A1) | 50 | yes |  |
| 50 mm arm | 50 mm | 328 | 50 mm arm | 50 | yes | yes |
| 50 mm arm | 50 mm | 330 | 0.050 m arm | 50 | yes |  |
| 50 mm arm | 50 mm | 346 | 50 mm arm | 50 | yes | yes |
| 50 mm arm | 50 mm | 348 | 50 mm arm | 50 | yes |  |
| 50 mm arm | 50 mm | 388 | 0.050 m arm (Table B1) | 50 | yes |  |
| 50 mm arm | 50 mm | 390 | 50 mm arm (Table B1) | 50 | yes |  |

## 8. Citation watch (CW-02 record)

Controls 4 PASS. Citations 8, paragraphs with citations 8, flags 0 (MEASURED). Watch paragraphs and per-sentence counts: 120 [1]; 128 [1, 0, 0]; 129 [1]; 132 [1, 0, 0, 0]; 157 [1]; 163 [1]; 164 [0, 1, 0, 0, 0]; 166 [1, 0, 0, 0, 0]. Paragraph 166 (FC-5, line 360) has 5 sentences, was 4: the FC-5 second sentence has no citation. FB-11: 4 references, all cited (MEASURED).

## 9. Relation verbs in the changed sentences

Grep of the 19.2 changed lines (28, 34, 59, 73, 79, 93, 137, 143, 234, 253, 336, 360) and Tables 1, A1, B1 for hold, carry, contain, support, house, take, all inflections: 4 hits (MEASURED).

| Line | Text | Class |
|---|---|---|
| 79 | "printed support box", "Each support box", "support boxes" | Part name (noun). Sentence states the load path with "goes from ... to"; no relation verb |
| 137 | "Each collet holds cores from 1.5 mm under to 1.0 mm over its size." | Clamp. Unchanged sentence on a changed line |
| 171 | Table 1 "Screw support" | Part name (noun) |
| 175 | Table 1 "Support box" | Part name (noun) |

Spatial-relation FLAGs for the Editor: 0.

## 10. DONE WHEN

| Criterion | Result (MEASURED) |
|---|---|
| Locked compare exit 0 | exit 0; 51 of 51 identical |
| lockspans PASS 51 | PASS, 51 |
| Numbers FAIL 0 | FAIL 0 with the Step 19 list; control FAIL 4, equal to the addendum's new tokens |
| check_ste and plain order FLAG 0 outside locked text | 0 and 0 |
| Openers NOTSAME, MISSING, EXTRA, DIFFERS 0; PQ-12 per amendment | 0, 0, 0, 0; PQ-12 PASS, kept 1 |
| Runner controls exit 0 | exit 0 |
| No A-mode B-severity FAIL on markdown | NOT MET: PQ-08, 10 hits, all table delimiter rows; detector defect, owner Software Engineer; no prose change |

Open items: PQ-08 detector fix (Software Engineer); SR-05 line 388 disposition (Editor).

SIGNED, The Engineer, 2026-12-21.
