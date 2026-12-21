## Squawk counts

Source: `step15_ste_squawks.md`. All counts MEASURED.

| Item | Group (15.1) | Copy (15.4) | Total |
|---|---|---|---|
| Rows | 107 | 21 | 128 |
| Concurred | 107 | 21 | 128 |
| Approved alternatives given | 0 | 0 | 0 |
| `ste_project.json` entries added | 105 | 23 | 128 |

## Squawk rows per report section

Section of each row's first line: group rows in `report_outline.md`, copy rows in `report_reporting_copy.md`. All counts MEASURED.

| Section | Group | Copy |
|---|---|---|
| 1 Thesis Statement | 26 | 0 |
| 2 Frame | 6 | 0 |
| 3 Linear Motion System | 2 | 2 |
| 4 Sled | 13 | 0 |
| 5 Drill | 15 | 6 |
| 6 Core Holder | 2 | 2 |
| 7 Bill of Materials | 4 | 1 |
| Appendix A Electronics | 19 | 4 |
| Appendix B Energy Measurement | 18 | 6 |
| Term list only, not in the outline (G8 Carlos's elbow, G9 foot saddle) | 2 | 0 |
| Total | 107 | 21 |

## check_ste.py FLAG rows per rule

Outline run: `outline_stripped.md`, no project file (`step15_engineer_check_ste_outline.md`). Copy runs: `report_reporting_copy.md --project ste_project.json` (`step15_engineer_check_ste_reporting_copy_run{1..6}.md`). Locked text is skipped in the copy runs. All counts MEASURED.

| Rule | Outline | Copy 1 | Copy 2 | Copy 3 | Copy 4 | Copy 5 | Copy 6 |
|---|---|---|---|---|---|---|---|
| NOTAPPROVED | 65 | 4 | 2 | 2 | 2 | 2 | 0 |
| UNLISTED | 406 | 51 | 37 | 37 | 37 | 37 | 0 |
| POS | 3 | 5 | 4 | 3 | 3 | 3 | 0 |
| ING | 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| CONTRACTION | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CLUSTER | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| SEMICOLON | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LENGTH | 9 | 3 | 0 | 0 | 0 | 0 | 0 |
| PARAGRAPH | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| FLAG total | 511 | 63 | 43 | 42 | 42 | 42 | 0 |
| Project words | 0 | 105 | 105 | 105 | 105 | 105 | 128 |

## Gate cycles

| Item | Count |
|---|---|
| `check_ste.py` runs on the copy, first draft to FLAG 0 | 6 (MEASURED) |
| Copy runs after the 15.5 ruling | 1 (run 6, FLAG 0, no text change; copy SHA-256 dc821912374e84ffd9b5c805aa7eed068156bb2f2ddf462bd753d02e2ce32173) (MEASURED) |
| Manager ruling passes | 2 (15.3 group, 15.5 copy) (MEASURED) |

## Manager ruling time per pass

Times from `step15_ste_squawks.md`.

| Pass | Rows | Start | End | Minutes |
|---|---|---|---|---|
| 15.3 group | 107 | 2026-12-21 01:52 | 2026-12-21 01:55 | 3 |
| 15.5 copy | 21 | 2026-12-21 02:07 | 2026-12-21 02:10 | 3 |

## Locked-span hit counts (Quinn's text, information only)

Outline: `check_ste.py report_outline.md`, no project file (`step15_engineer_check_ste_outline_locked.md`). Copy runs: as above. All counts MEASURED.

| Rule | Outline | Copy 1 to 5 | Copy 6 |
|---|---|---|---|
| NOTAPPROVED | 65 | 36 | 36 |
| UNLISTED | 406 | 107 | 99 |
| POS | 3 | 1 | 1 |
| ING | 18 | 14 | 14 |
| CONTRACTION | 0 | 0 | 0 |
| CLUSTER | 9 | 8 | 8 |
| SEMICOLON | 0 | 0 | 0 |
| LENGTH | 9 | 9 | 9 |
| PARAGRAPH | 1 | 1 | 1 |
| Total | 511 | 176 | 168 |
| Spans with at least 1 hit, of 51 | 51 | 49 | 47 |
