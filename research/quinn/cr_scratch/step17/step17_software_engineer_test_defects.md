# Step 17.4b TEST DEFECT rulings (WD-A1)

Criterion (report_test_plan.md row WD-A1): "Every P-ABBR token outside the allowed list is expanded at first use in each section; zero undefined tokens." The allowed list is headed "defined or exempt" and already holds designations of the same classes (M5, M6, PSU1, product names). The 7 tokens are designations (Orchestrator ruling 2026-12-21, step16_prompt_engineer_test_run.md ruling 1). The text meets the criterion; the allowed list was incomplete. Principle 9: the suite owner fixes the test.

## Rulings

| # | Test | Line | Sentence (report_draft_editor.md) | Token | Ruling | Change made |
|---|---|---|---|---|---|---|
| 1 | WD-A1 | 53 | On each column, a 1200 mm HIWIN HGR15 rail is above a 200 mm length of the same rail. | HIWIN | TEST FIXED | HIWIN added to the P-ABBR allowed list (rail maker's name) |
| 2 | WD-A1 | 53 | M4 screws in drop-in T-nuts attach each rail to the inboard face of its column. | M4 | TEST FIXED | M4 added (metric screw size) |
| 3 | WD-A1 | 59 | A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. | M3 | TEST FIXED | M3 added (metric screw size) |
| 4 | WD-A1 | 156 | The drill mounting ring is 12 mm 6061-T6 aluminum plate. | T6 | TEST FIXED | T6 added (6061 aluminum temper) |
| 5 | WD-A1 | 170 | The three lift motors use the Z, E0 and E1 positions. | E0 | TEST FIXED | E0 added (Marlin stepper-driver position on the RAMPS board) |
| 6 | WD-A1 | 170 | The three lift motors use the Z, E0 and E1 positions. | E1 | TEST FIXED | E1 added (Marlin stepper-driver position on the RAMPS board) |
| 7 | WD-A1 | 218 | A wire connects the -V terminal of PSU1 to the -V terminal of the 12 V supply, PSU2. | PSU2 | TEST FIXED | PSU2 added (12 V supply label) |

TEXT DEFECT rows: 0. No sentence returned to the Editor. report_draft_editor.md not edited.

## Files changed

| File | Change |
|---|---|
| report_test_plan.md line 85 | P-ABBR allowed list: M3, M4, T6, E0, E1, PSU2, HIWIN appended; one reason clause per class added |
| research/quinn/cr_scratch/step16/run_report_tests.py | Two WD-A1 controls added after the existing P-ABBR controls |
| research/quinn/cr_scratch/step13_controls/designation_abbr.md | New zero fixture: the 7 tokens in the draft sentences, sections 3, 7 and Appendix A |
| research/quinn/cr_scratch/step13_controls/designation_abbr_bad.md | New known-bad fixture: E0, E1, PSU2 beside an undefined USB |

## Controls

| Control | Class | Expected | Red (plan before fix) | Green (plan after fix) |
|---|---|---|---|---|
| designation_abbr.md | zero | 0 hits | FAIL: HIWIN, M4, M3, T6, E0, E1, PSU2 | PASS: 0 hits |
| designation_abbr_bad.md | known-bad | hits == [USB] | FAIL: E0, E1, USB, PSU2 | PASS: USB |

The known-bad control shows the list addition does not mask an undefined token in the same sentence. Existing controls bad_abbr.md (ICD fires) and zero_abbr.md stay PASS.

## Run table

| Command | Output | Exit | Result |
|---|---|---|---|
| run_report_tests.py --controls | step17_software_engineer_runner_controls.txt | 0 | 82 PASS, 0 FAIL, 1 NOT RUN (was 80 PASS before the 2 new controls) |
| tally_report_tests.py report_test_plan.md | step17_software_engineer_tally.txt | 0 | Suite checks PASS (0 problems) |
| validate_outline.py report_test_plan.md report_outline.md | step17_software_engineer_validate_outline.txt | 0 | RESULT PASS |
| run_report_tests.py report_draft_editor.md (scratch run, not a record) | scratchpad | 0 | WD-A1 PASS, 0 hits; A-mode FAIL: none |
