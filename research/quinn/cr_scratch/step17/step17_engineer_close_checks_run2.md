# Step 17.5 Engineer close checks, run 2: `report_draft_editor.md`

Run 2026-12-21, after 17.3 (PA.7 line 206), 17.4 (3 squawks concurred, `ste_project.json` 231 entries) and 17.4b. All paths relative to the repo root. Report folder: `research/quinn/cr_scratch/step17/`. No `cr_scratch/` folder at the repo root after the runs (MEASURED).

## Run table

| # | Command | Exit | Counts (MEASURED) | Report |
|---|---|---|---|---|
| 1 | `scripts/check_plain_order.py report_draft_editor.md --step 17` | 0 | FLAG 0 outside locked text (COLON 0, SEMI 0, PERSON 0, all rules 0); locked-span flags 6 | `step17_engineer_check_plain_order_report_draft_editor_run2.md` |
| 2 | `scripts/check_ste.py report_draft_editor.md --step 17 --project ste_project.json` | 0 | FLAG 0 outside locked text (UNLISTED 0, all rules 0); locked-span flags 27; project words 231 | `step17_engineer_check_ste_report_draft_editor_run2.md` |
| 3 | `scripts/lockspans.py report_draft_editor.md --step 17` | 0 | PASS, 51 spans | `step17_engineer_lockspans_report_draft_editor_run2.md` |
| 4a | `scripts/lockspans.py --strip report_draft_editor.md` | 0 | written | `draft_editor_stripped_run2.md` |
| 4b | `scripts/check_outline_openers.py --identical outline_stripped_17.md draft_editor_stripped_run2.md` | 1 | FLAG 1 (PUNCT 1; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0); 51 of 51 matched | `step17_engineer_check_outline_openers_report_draft_editor_run2.md` |
| 5 | `research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_draft_editor.md` | 0 | spans 51 of 51; differ 0 | `step17_engineer_locked_compare_run2.txt` |
| 6 | `research/quinn/cr_scratch/step15/check_copy_numbers.py` | 0 | tokens 138; FAIL 0 | `step17_engineer_copy_numbers_run2.txt` |

Exit 1 on 4b comes from the standing PUNCT row on the Prusa References entry, `outline_stripped_17.md:123`. That entry is locked span L50 in Quinn's outline; Editor disposition (17.3): no action.

Change from run 1: check_ste FLAG 3 to 0 (MEASURED), from the 17.4 CONCUR on unconfined, compressive and strength. All other counts equal run 1.

## Open rows

None (MEASURED). Plain order leaves 0 rows outside locked text, so no KEEP needs a Writer AGREE (`step17_writer_keep_review.md` does not exist; KEEP table in the dispositions is empty). check_ste leaves 0 rows. The openers PUNCT row is in locked outline text.

## Alternative rows for the Editor (17.7)

None. Manager ruling 17.4: CONCUR 3, alternative 0.

## Locked-span rows (no action)

| Check | Count (MEASURED) |
|---|---|
| check_plain_order | 6 |
| check_ste | 27 |

## Cold-read input

Source: `draft_editor_stripped_run2.md`. HTML comments removed (id, figure, table and header comments) and heading `#` marks removed. Script: scratchpad `coldread17.py`. It rebuilds the paragraphs from `report_draft_editor.md` and compares them with the stripped file: 62 of 62 paragraphs identical (MEASURED).

| Item | Value (MEASURED) |
|---|---|
| File | `cold_read_input_17.txt` |
| Lines | 123 (62 paragraph lines, 61 blank) |
| Sentences in line map | 185 (11 headings, 1 author line, 173 sentences of body, captions and references) |
| LOCKED / EDITABLE sentences | 71 / 114 |
| `<!--` | 0 |
| `LOCKED` | 0 |
| File paths | 0 |

The input holds 1 URL (MEASURED), in the Prusa References entry (locked span L50). It is reader text of the reference, not a file path.

Line map: `cold_read_line_map.md` (input line, `report_draft_editor.md` line, LOCKED span id or EDITABLE, per sentence). Headings are outside every span and show as EDITABLE.
