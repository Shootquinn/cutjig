# Step 17.3 Editor FLAG dispositions: `report_draft_editor.md`

Written 2026-12-21 by the Editor. Source FLAG list: `step17_engineer_close_checks_run1.md`. Line numbers are lines of `report_draft_editor.md`; the edit below changes no line count. Pre-edit copy: `report_draft_editor_pre_flagfix.md`.

## FLAG rows

| Line | Rule | Before | Disposition |
|---|---|---|---|
| 284 | UNLISTED (unconfined) | Each sample comes with an unconfined compressive strength (UCS) value from a laboratory. | Squawk row 1, `step17_ste_squawks.md` (Manager ruling open). Text stays. |
| 284 | UNLISTED (compressive) | (same sentence) | Squawk row 2, `step17_ste_squawks.md`. Text stays. |
| 284 | UNLISTED (strength) | (same sentence) | Squawk row 3, `step17_ste_squawks.md`. Text stays. |
| 123 (outline_stripped_17.md) | PUNCT (openers) | Prusa References entry | Standing row on the References entry in the outline (locked to Quinn). No action. |

Plain order: FLAG 0 outside locked text. No COLON, SEMI or PERSON rows. Locked-span rows (plain order 6, check_ste 27): no action.

## Orchestrator ruling 1 (PA.7)

| Line | Id | Before | After | Source |
|---|---|---|---|---|
| 206 | PA.7 | Each lift stepstick draws 1 A, less than the 5 A limit of the motor input on the RAMPS board. | The three lift stepsticks draw a total of 3 A, less than the 5 A limit of the motor input on the RAMPS board. | `release/electrical.md` line 14: about 1 A each; three stay inside the RAMPS 5 A motor input. |

Rulings 2 and 3: no action.

## KEEP table (for the Writer, 17.3b)

None.

## Counts

FLAG rows 4: fixed 0, squawked 3 (existing rows 1 to 3), KEEP 0, standing locked-outline row 1. Ruling edits 1. New squawk rows 0.

## Self-check

| Command | Exit | Counts |
|---|---|---|
| `compare_locked.py report_outline.md report_draft_editor.md` > `step17_editor_locked_compare_flagfix.txt` | 0 | spans 51 of 51; differ 0 |
| `check_copy_numbers.py ... --out step17_editor_copy_numbers_flagfix.txt` | 0 | tokens 138; FAIL 0 |
| `check_ste.py --project ste_project.json` (scratchpad report) | 0 | FLAG 3 (UNLISTED, squawk rows 1 to 3); line 206 0 |
| `check_plain_order.py` (scratchpad report) | 0 | FLAG 0 outside locked text; locked 6 |
