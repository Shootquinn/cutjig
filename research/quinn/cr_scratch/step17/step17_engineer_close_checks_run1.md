# Step 17.2 Engineer close checks, run 1: `report_draft_editor.md`

Run 2026-12-21. All paths relative to the repo root. Report folder: `research/quinn/cr_scratch/step17/`. No `cr_scratch/` folder at the repo root after the runs (MEASURED).

## Run table

| # | Command | Exit | Counts (MEASURED) | Report |
|---|---|---|---|---|
| 1 | `scripts/check_plain_order.py report_draft_editor.md --step 17` | 0 | FLAG 0 outside locked text; locked-span flags 6 | `step17_engineer_check_plain_order_report_draft_editor.md` |
| 2 | `scripts/check_ste.py report_draft_editor.md --step 17 --project ste_project.json` | 0 | FLAG 3 outside locked text (UNLISTED 3; all other rules 0); locked-span flags 27; project words 228 | `step17_engineer_check_ste_report_draft_editor.md` |
| 3 | `scripts/lockspans.py report_draft_editor.md --step 17` | 0 | PASS, 51 spans | `step17_engineer_lockspans_report_draft_editor.md` |
| 4a | `scripts/lockspans.py --strip report_outline.md` | 0 | written | `outline_stripped_17.md` |
| 4b | `scripts/lockspans.py --strip report_draft_editor.md` | 0 | written | `draft_editor_stripped_run1.md` |
| 4c | `scripts/check_outline_openers.py --identical` | 1 | FLAG 1 (PUNCT 1; DIFFERS 0, EXTRA 0, MISSING 0, NOTSAME 0); 51 of 51 matched | `step17_engineer_check_outline_openers_report_draft_editor.md` |
| 5 | `research/quinn/cr_scratch/step16/compare_locked.py` | 0 | spans 51 of 51; differ 0 | `step17_engineer_locked_compare_run1.txt` |
| 6 | `research/quinn/cr_scratch/step15/check_copy_numbers.py` | 0 | tokens 138; FAIL 0 | `step17_engineer_copy_numbers_run1.txt` |
| 7 | `research/quinn/cr_scratch/step14.9/citation_watch.py` | 0 | controls 4 of 4 PASS; citations 9 in 9 paragraphs; flags 0 | `step17_engineer_citation_watch_run1.txt` |

Exit 1 on 4c comes from the standing PUNCT row (below).

## FLAG list for the Editor

Plain order: 0 rows outside locked text (MEASURED). No COLON, SEMI, PUNCT or PERSON rows.

check_ste: 3 rows outside locked text (MEASURED), one sentence.

| Line | Rule | Match | Sentence | Coverage |
|---|---|---|---|---|
| 284 | UNLISTED | unconfined | Each sample comes with an unconfined compressive strength (UCS) value from a laboratory. | Squawk row 1, `step17_ste_squawks.md` (Manager ruling open) |
| 284 | UNLISTED | compressive | (same sentence) | Squawk row 2, `step17_ste_squawks.md` (Manager ruling open) |
| 284 | UNLISTED | strength | (same sentence) | Squawk row 3, `step17_ste_squawks.md` (Manager ruling open) |

No uncovered rows. `step16_ste_squawks.md` does not exist.

Relation verbs (HOLD, CARRY, CONTAIN, SUPPORT) outside locked text: 3 hits, none a mounting or spatial relation.
- Line 57: "lift motors ... hold the sled when the power is off" names a load (self-locking position hold).
- Line 79: "support box" is a part name.
- Line 137: "Each collet holds cores from 1.5 mm under to 1.0 mm over its size" names a grip range.

## Openers rows

None other than the standing PUNCT row on the Prusa References entry (`outline_stripped_17.md:123`).

## Locked-span rows (no action)

| Check | Rule | Count (MEASURED) |
|---|---|---|
| check_plain_order | PASSIVE | 3 |
| check_plain_order | CHAIN | 1 |
| check_plain_order | THIS | 1 |
| check_plain_order | POINTER | 1 |
| check_plain_order | total | 6 |
| check_ste | ING | 14 |
| check_ste | LENGTH | 9 |
| check_ste | CLUSTER | 2 |
| check_ste | PARAGRAPH | 1 |
| check_ste | POS | 1 |
| check_ste | total | 27 |
