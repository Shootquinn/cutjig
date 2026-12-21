# Report outline validation (Step 14.9)

Date 2026-12-20, r2 rerun (14.9.1) on Quinn's 16:51 master: sections 2 to 4 rebuilt from his rewrite (P2.1 to P2.3, P3.1 to P3.3, P4.1 to P4.3). Outline: `report_outline.md`: byline, 7 numbered sections, Appendices A and B, References (4 APA 7 entries); 58 paragraphs (P0.1, P1.1, 37 body, PA.1 to PA.9, PB.1 to PB.10). Contract: `report_test_plan.md`, 171 tests (11 retired with Quinn's cuts, LM-03 at r2; 33 added). Pre-r2 copy: `step14.9/report_outline_validation_pre_r2.md`. Tally: `research/quinn/cr_scratch/step14.9/tally_report_tests.py --write`, suite checks PASS. Script: `research/quinn/cr_scratch/step14.9/validate_outline.py`, output `step14.9/validate_outline_out.txt`, exit 0. Step 14 record: `research/quinn/cr_scratch/step14.9/report_outline_pre14.9.md` and the Step 14 version of this file in git history.

## Result

| Class | Tests |
|---|---|
| Covered by an outline paragraph | 116 |
| Run at Step 14.9 (CA-01 matrix, PQ-15, CS-09, CS-10, CW-01) | 5 |
| Cold read WD-C1 (r2 Writer phase A; key questions 4 and 7 amended at r2) | 1 |
| Post-draft only (prose, DOCX or PDF) | 49 |

Orphan tests 0, orphan paragraphs 0, unknown IDs 0. Full matrix in the run output.

## Checks

1. Coverage matrix. Controls: full matrix 0 orphans PASS; P5.14 (iris throat) deleted orphans F-11 PASS; planted paragraph with no test orphaned PASS.
2. Numbers and citations (R5, R5a). Own-design numbers carry no source. Five external claims (P7.3, PA.5, PB.2, PB.5, PB.7) each carry one APA citation that matches their FACT row's References entry; four entries, each cited. Problems 0. Controls: F-54 sentence with its citation removed fires PASS; own-design number with no source reads 0 PASS; citation with no References entry fires PASS.
3. Internal citations (P-INTCITE, CS-10) in sentences, captions, headings and comments: 0. Controls: planted `params.yaml:21` sentence and `release/bom.md` comment fire PASS; clean sentence and comment read 0 PASS.
4. Retired names (P-OLDNAME, CS-09) over the outline reader text and comments: 0. Controls: PSRU, Christmas tree stand, propeller speed reduction, xmas tree, "the stand" fire PASS; gearbox, collet holder and the verb "stand" read 0 PASS.
5. Detectors on the topic sentences (plan patterns, citations removed first; P-ABBR against the plan's allowed list; WD-A4 synonyms with plurals): 0 open hits. Kept with disposition (X-mode): P-TORQUE on P1.1 (Quinn's thesis, "transmits torque", no number), PB.1, PB.3, PB.7 (SR-05: Appendix B measurand); P-STALE "10 N m" on PB.7 (CS-02: collet hold, Quinn's DOCX). Controls: planted tells fire PASS; clean paraphrase 0 PASS; XL, V-wheel, V-ridge, CF-PC 0 PASS; ICD fires PASS; "leadscrew" once in P1.1 reads 0, in P3.3 fires, twice in P1.1 fires PASS; r2 sled names (stabilizer ring, lower support collar, drill ring fire; sled base, stabilizer collar, drill mounting ring read 0) PASS. Detectors also run on the support sentences of Quinn's multi-sentence paragraphs P3.3, P4.2, P4.3: 0 hits.
6. Red run (Principle 10): the validator on the Step 14 outline exits 1 (28 orphan tests, 10 unknown IDs, old-format facts, P-OLDNAME and P-INTCITE hits; `step14.9/validate_outline_red_pre14.9.txt`).
7. Citation explosion watch: `report_outline.md` 5 citations in 5 paragraphs, 1 per sentence, 0 flags; controls PASS.
8. Opener check against the rebuilt DOCX (phase 2, after the section 5 renumber to P5.1 to P5.20): NOTSAME 0, PUNCT 1 (Prusa URL colon). Standing ruling: the Prusa Research "https:" colon stays (APA 7 URL).

## Architecture

Abbreviations: every all-caps token is on the WD-A1 allowed list; PSRU left the list. Figures and tables: Figure 1 (whole jig, FreeCAD schematic, body claim P1.1, called out in P1.1), Table 1 (bill of materials, P7.1), Figure A1 and Table A1 (PA.1 to PA.9), Table B1 (PB.1 to PB.6), Figure B1 (PB.8, PB.10). Figure A1, Table A1, Table B1 and Figure B1 carry no callout in a topic sentence; WD-A3 runs on the prose.
