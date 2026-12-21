## Step 19.1b STE squawks (The Engineer)

Source file: `step19/step19_engineer_tables.md`. check_ste with `ste_project.json` (235 project words): FLAG 5, all in these two rows.

| # | Word | POS | Line | Rule hit | Cause | Approved alternative that does not work | Gloss |
|---|---|---|---|---|---|---|---|
| 1 | V-wheel | n | 54 | UNLISTED (v, wheel) | Part name, STE Rule 1.5: CR-10 S5 eccentric V-wheel (release BOM V-wheel kit). The report body uses V-wheels at line 73. | WHEEL and ROLLER are not in the dictionary (UNLISTED). No approved word names a wheel. | Plastic wheel with a V-shaped rim on 2 ball bearings, which turns in the V groove of the stabilizer collar |
| 2 | stepstick adapter | n | 70, 88, 89 | UNLISTED (adapter) | Part name, STE Rule 1.5: HiLetgo stepstick adapter (release BOM Stepstick-socket adapter). Named in the Table A1 comment of the report. | CONNECTOR is not in the dictionary (UNLISTED). BOARD (project word) alone does not tell it from the RAMPS board. | Small board in a RAMPS driver socket that brings out the STEP, DIR and EN lines on a cable |

## Ruling (Orchestrator, 2026-12-21, per 19.1 index step 2)

Rows 1 and 2 concurred: part names (STE Rule 1.5), no approved word names either part. `ste_project.json` 235 to 237, forms V-wheels and stepstick adapters. check_ste on `step19_engineer_tables.md` after the ruling: FLAG 0 (`step19_orchestrator_check_ste_tables_after_ruling.md`).

## Step 19.8c STE squawk (The Engineer)

Source file: `step19/figures/figure_labels_r2.md`. check_ste with `ste_project.json` (237 project words): FLAG 3, UNLISTED "b" only (`step19_engineer_check_ste_figure_labels_r2.md`).

| # | Word | POS | Line | Rule hit | Cause | Approved alternative that does not work | Gloss |
|---|---|---|---|---|---|---|---|
| 3 | (b) | n | 19, 27, 35 | UNLISTED (b) | Image sub-label set by Orchestrator ruling 19.8c item 2: Figure A1 is two images, sub-labels (a) and (b); the split tags name "Figure A1 (a)" and "Figure A1 (b)". "(a)" passes as the article. | A sub-label letter has no dictionary word; a number sub-label ("1", "2") is not the ruled form. | Letter that identifies the second image of Figure A1 |

## Ruling, row 3 (Orchestrator, 2026-12-21, 19.8c)

Concurred: "b" is the sub-figure identifier in "(b)" and "Figure A1 (b)" (Rule 1.5, identifiers), not a prose word. `ste_project.json` 237 to 238. check_ste on `figures/figure_labels.md` after the ruling: see `step19_orchestrator_check_ste_labels_r2.md`.
