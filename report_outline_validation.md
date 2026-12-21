# Report outline validation (Step 15)

Date 2026-12-21, Step 15.2 prune to Quinn's outline (gameplan Detail 15). Outline: `report_outline.md`, rebuilt word for word from Quinn's final DOCX at 15.1 (df77ff0): byline, 7 numbered sections, Appendices A and B, References (4 APA 7 entries); 51 LOCKED spans; 41 paragraphs (P0.1, P1.1, 21 body, PA.1 to PA.9, PB.1 to PB.8, PB.10); 17 ids cut (P5.7 to P5.12, P5.14 to P5.17, P5.19, P5.20, P6.1, P6.4, P6.5, P7.1, PB.9). Contract: `report_test_plan.md`, 134 tests (171 at Step 14.9; 38 retired at Step 15, none remapped; 47 amended to Quinn's text; 1 added, EB-08, the PB.7 verbatim test). Retire log: `research/quinn/cr_scratch/step15/step15_software_engineer_retire_log.md`. Pre-Step-15 copy: `step15/report_outline_validation_pre15.md`. Tally: `research/quinn/cr_scratch/step15/tally_report_tests.py --write`, suite checks PASS. Script: `research/quinn/cr_scratch/step15/validate_outline.py`, output `step15/validate_outline_out.txt`, exit 0.

## Result

| Class | Tests |
|---|---|
| Covered by an outline paragraph or caption comment | 78 |
| Run at Step 15 (CA-01 matrix, PQ-15, CS-09, CS-10, CW-01) | 5 |
| Cold read WD-C1 (key pruned to 7 questions; runs at Step 19) | 1 |
| Post-draft only (prose, DOCX or PDF) | 50 |

Orphan tests 0, orphan paragraphs 0, unknown IDs 0. Full matrix in the run output. FAB-01 is covered by the Table 1 caption comment; EB-08 covers PB.7 through the validator's verbatim map (the PB.7 comment reads `covers: none`, since 15.2 may only drop ids).

## Checks

1. Coverage matrix. Controls: full matrix 0 orphans PASS; P5.18 (barrel sizes) deleted orphans F-42 PASS; Table 1 caption comment deleted orphans FAB-01 PASS; plan without EB-08 leaves PB.7 orphaned PASS; EB-08 text equals the PB.7 span PASS; planted paragraph with no test orphaned PASS.
2. Numbers and citations (R5, R5a). Own-design numbers carry no source. Four external claims (P7.3, PA.5, PB.2, PB.5) each carry one APA citation that matches their FACT row's References entry; four entries, each cited. Problems 0. Controls: F-54 sentence with its citation removed fires PASS; own-design number with no source reads 0 PASS; citation with no References entry fires PASS. FACT numbers against Quinn's locked text: 31 FACT rows, 0 with a number absent from his text (`step15/step15_se_fact_numbers.txt`); the pre-Step-15 plan reads 27 on the same check.
3. Internal citations (P-INTCITE, CS-10) in sentences, captions, headings and comments: 0. Controls: planted `params.yaml:21` sentence and `release/bom.md` comment fire PASS; clean sentence and comment read 0 PASS.
4. Retired names (P-OLDNAME, CS-09) over the outline reader text and comments: 0. Controls: PSRU, Christmas tree stand, propeller speed reduction, xmas tree, "the stand" fire PASS; gearbox, collet holder and the verb "stand" read 0 PASS.
5. Detectors on the locked paragraph text (plan patterns, citations removed first; P-ABBR against the plan's allowed list; WD-A4 synonyms with plurals): 0 open hits. Kept with disposition (X-mode, SR-05, Quinn's locked text): P-TORQUE on P1.1 and P5.13 (gearbox torque, no number), PB.1 and PB.3 (core holder torque), PB.7 (9.0 N m logger stop). Controls: planted tells fire PASS; clean paraphrase 0 PASS; XL, V-wheel, V-ridge, CF-PC 0 PASS; ICD fires PASS; leadscrew and jackscrew PASS; sled names PASS.
6. Red run (Principle 10): the Step 15 validator on the pruned plan and the outline before the comment edit exits 1 (orphan EB-08; 15 unknown IDs in the comments: F-02, F-03, F-05, F-07, F-14, F-15, F-16, F-18, F-21, F-24, F-26, F-29, F-33, EB-04, F-56; P6.3 and PB.7 facts not in plan; `step15/validate_outline_red_pre15.txt`).
7. Locked text: sha256 of the 51 span texts identical before and after the comment edit (`step15/step15_se_locked_hash.txt`); `lockspans.py` exit 0, 51 spans (`step15/step15_se_lockspans_report_outline.md`). `git diff report_outline.md` changes 11 id comment lines and nothing else.
8. Citation explosion watch: `report_outline.md` 4 citations in 4 paragraphs, 1 per sentence, 0 flags.

## Architecture

Abbreviations: every all-caps token is on the WD-A1 allowed list. Figures and tables: Figure 1 (whole jig, FreeCAD schematic, body claim P1.1, called out in P1.1), Table 1 (bill of materials, no call-out in the text by Quinn's note), Figure A1 and Table A1 (PA.1 to PA.9), Table B1 (PB.1 to PB.6), Figure B1 (PB.8, PB.10). Figure A1, Table A1, Table B1 and Figure B1 carry no callout in Quinn's text; WD-A3 runs on the prose.
