# Step 19.3c TEST DEFECT ruling (PQ-08)

Criterion (report_test_plan.md row PQ-08): "P-DASH reads zero in the build source and in DOCX text." Its source, docx_style.md "Dashes", bans em dashes, en dashes and free `--` in prose. The 19.3a FAIL is 10 hits, every one a `---` inside a markdown table delimiter row of Tables 1, A1 and B1 (report_draft_final.md lines 154, 309, 387). A delimiter row is table syntax and does not reach the DOCX as text. The `---` alternative of P-DASH matched it. The text meets the criterion; the test was wrong. Principle 9: the suite owner fixes the test.

## Ruling

| # | Test | Lines | Text | Hits | Ruling | Change made |
|---|---|---|---|---|---|---|
| 1 | PQ-08 | 154, 309, 387 | `\|---\|...\|` delimiter rows of Tables 1, A1, B1 | 10 (`---`) | TEST FIXED | P-DASH skips a unit made only of `\|`, `-`, `:` and spaces; every other line, table cells included, is still scanned |

TEXT DEFECT rows: 0. report_draft_final.md not edited.

## Files changed

| File | Change |
|---|---|
| research/quinn/cr_scratch/step16/run_report_tests.py | `TABLE_DELIM_RE = ^(?=.*\|)(?=.*-)[\|:\- ]+$`; `pattern_hits` skips a matching unit for P-DASH only. Two PQ-08 controls added after the bad_tells.md loop |
| report_test_plan.md line 55 | Pattern-block prose: one sentence stating the P-DASH delimiter-row skip (Step 19.3c). The P-DASH regex text is unchanged |
| report_test_plan.md line 93 | Controls row for P-BANNED to P-DASH: the two new fixtures named |
| research/quinn/cr_scratch/step13_controls/dash_table_zero.md | New zero fixture: three tables with `\|---\|`, `\|:---\|---:\|` and `\| :---: \| :--- \|` delimiter rows, no dashes |
| research/quinn/cr_scratch/step13_controls/dash_table_bad.md | New known-bad fixture: one table with a delimiter row (line 6), an em dash in a cell (line 7), a prose sentence with two `--` (line 10) |

## Controls

| Control | Class | Expected | Red (before fix) | Green (after fix) |
|---|---|---|---|---|
| dash_table_zero.md | zero | 0 hits | FAIL: 7 hits on lines 8, 13, 18 | PASS: 0 hits |
| dash_table_bad.md | known-bad | hits == (7, em dash), (10, `--`), (10, `--`) | FAIL: 6 hits, 3 of them `---` on delimiter line 6 | PASS: 3 hits, exactly the expected set |

The known-bad control shows the skip does not mask an em dash in a table cell or a `--` in prose. Existing P-DASH controls zero.md (0 hits) and bad_tells.md (4 of 4 alternatives fire, `---` in prose included) stay PASS.

## Run table

| Command | Output | Exit | Result |
|---|---|---|---|
| run_report_tests.py --controls (before fix) | step19_software_engineer_pq08_runner_controls_red.txt | 1 | 82 PASS, 2 FAIL (the two new controls), 1 NOT RUN |
| run_report_tests.py --controls | step19_software_engineer_pq08_runner_controls.txt | 0 | 84 PASS, 0 FAIL, 1 NOT RUN (was 82 PASS at 17.4b) |
| tally_report_tests.py report_test_plan.md | step19_software_engineer_pq08_tally.txt | 0 | Suite checks PASS (0 problems) |
| validate_outline.py report_test_plan.md report_outline.md | step19_software_engineer_pq08_validate_outline.txt | 0 | RESULT PASS |
| run_report_tests.py report_draft_final.md --report ... | step19_software_engineer_pq08_run_report_draft_final.md; stdout step19_software_engineer_pq08_run_stdout.txt | 0 | PQ-08 PASS, 0 hits; A-mode FAIL: none; controls PASS |

## Open

PQ-08 also names DOCX text. The runner checks the build source only (SCOPE_NOTE "DOCX text at Step 19"). The DOCX check stays with the Step 19 build gate.
