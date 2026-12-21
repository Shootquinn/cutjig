# Step 15 STE pilot table

Engineer, 15.5 (2026-12-21). Closed by the Manager at 15.7 (2026-12-21). Ruling times are the Orchestrator's cells.

## Squawks and rulings

| Measure | Step | Count | Tag |
|---|---|---|---|
| Group squawk rows (project terms, Quinn's outline) | 15.3 | 119 | MEASURED |
| Group rows CONCUR | 15.3b | 118 | MEASURED |
| Group rows with an approved alternative | 15.3b | 4 (1 whole row, 3 verb halves of concurred nouns) | MEASURED |
| `ste_project.json` entries | 15.3b | 189 | MEASURED |
| Copy squawk rows (`step15_ste_squawks.md`) | 15.5 | 37 | MEASURED |
| Copy rows ruled | 15.6 | 37: CONCUR 37, approved alternative 0 (row 18 first ruled alternative, re-ruled CONCUR by the Orchestrator); entries added 39, `ste_project.json` 189 to 228 | MEASURED (Manager 15.7) |
| Attempt 1 for comparison: group squawks, copy squawks, copy check_ste runs | attempt 1 | 107, 21, 6 | MEASURED (Manager open) |

## check_ste FLAG rows per rule, per run (outside locked text)

| Run | Input | NOTAPPROVED | UNLISTED | POS | ING | CLUSTER | LENGTH | PARAGRAPH | SEMICOLON | CONTRACTION | Total | Tag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Outline, no project file (15.3) | `outline_stripped.md` | 65 | 406 | 3 | 18 | 9 | 9 | 1 | 0 | 0 | 511 | MEASURED |
| Outline, after 15.3b ruling | `outline_stripped.md` | 0 | 0 | 3 | 16 | 2 | 9 | 1 | 0 | 0 | 31 | MEASURED |
| Support sentences, 15.4 plain list | `support_sentences_plain.md` | 9 | 117 | 3 | 7 | 4 | 0 | 0 | 0 | 0 | 140 | MEASURED |
| Copy draft a, before STE edits (scratchpad report) | `report_reporting_copy.md` | 4 | 71 | 2 | 6 | 2 | 4 | 0 | 0 | 0 | 89 | MEASURED |
| Copy draft b, after STE edits (scratchpad report) | `report_reporting_copy.md` | 4 | 64 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 74 | MEASURED |
| Copy run 1 (`step15_engineer_check_ste_reporting_copy_run1.md`) | `report_reporting_copy.md` | 4 | 64 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 74 | MEASURED |
| Copy run 2 (15.6, after the Manager ruling, `step15_manager_check_ste_reporting_copy_after_ruling.md`) | `report_reporting_copy.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | MEASURED |
| Copy run 3 (15.7 close, `step15_manager_check_ste_close.md`) | `report_reporting_copy.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | MEASURED |

The outline rows count Quinn's locked text (the stripped outline has no markers). Copy runs count text outside locked spans only; locked-span flags in the copy: 31 each run (MEASURED), the same 31 as the outline after the ruling. Copy run 1: all 74 FLAG rows fall under the 37 squawk rows (MEASURED).

## Gate cycles

| Gate | Cycles | Tag |
|---|---|---|
| Quinn 15.4 rounds | 0 (gate removed by the 2026-12-21 amendment) | DECLARED |
| check_ste copy runs to 0 open FLAG rows | 2 official runs: run 1 at 15.5 (74 open, all squawked), run 2 at 15.6 (0); run 3 at 15.7 confirms 0. Locked-span flags 31 at run 1, 27 at runs 2 and 3 (the 15.6 entries cleared 4) | MEASURED |

## Ruling times (Orchestrator)

| Ruling | Squawk file written | Ruling written | Duration |
|---|---|---|---|
| 15.3b group squawk | 2026-12-21T02:38:48-08:00 | 2026-12-21T02:41:41-08:00 | about 4 min (Manager ruling file) |
| 15.4 support-sentence list | n/a | n/a | no Quinn gate (2026-12-21 amendment) |
| 15.6 copy squawk | 2026-12-21T03:03-08:00 | 2026-12-21T03:06:23-08:00 (ruling start 03:04:57) | about 3 min; row 18 re-ruling by the Orchestrator after the ruling file |
