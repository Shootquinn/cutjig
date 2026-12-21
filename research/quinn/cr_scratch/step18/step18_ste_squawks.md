# Step 18.3 STE squawks

Source: `research/quinn/cr_scratch/step18/step18_systems_check_ste_report_draft_editor.md`. FLAG rows outside locked text in `report_draft_editor.md`: 0. Locked-span flags: 27 (count only). Report rows: 0.

## Rows for proposed fixes (step18_systems.md SE-3)

Checked with `scripts/check_ste.py --project ste_project.json` on the fix text: "guide" NOTAPPROVED (use PUT, MOVE), "collar" UNLISTED.

| # | Word | POS | Rule hit | Line | Cause | Approved alternative that does not work | Gloss | Manager ruling |
|---|---|---|---|---|---|---|---|---|
| 1 | top guide | n | NOTAPPROVED (guide) | 59 (SE-3 fix) | Part name, STE Rule 1.5; `release/bom.md:37`, `ASSEMBLY.md:30` | SUPPORT names a load relation, not the part; BRACKET names the carriage and frame brackets already | Printed part near the top of each column, with the ball bearing of the leadscrew in it | |
| 2 | shaft collar | n | UNLISTED (collar) | 59 (SE-3 fix) | Part name, STE Rule 1.5; `release/bom.md:124` (DIN 705 A 10) | RING and WASHER name other parts; "stabilizer collar" is a different part | Steel ring clamped on the leadscrew that rests on the top-guide ball bearing | |
