# Report outline validation (Step 14.9)

Date 2026-12-20, rerun at 14.9.4 on the final outline (after the Writer's phase B and the Orchestrator's PB.7 edit). Outline: `report_outline.md`, rebuilt from Quinn's DOCX of 2026-12-20: byline, 7 numbered sections, Appendices A and B, References (4 APA 7 entries); 66 paragraphs (P0.1, P1.1, 45 body, PA.1 to PA.9, PB.1 to PB.10). Contract: `report_test_plan.md`, 172 tests (10 retired with Quinn's cuts; 33 added). Tally: `research/quinn/cr_scratch/step14.9/tally_report_tests.py --write`, suite checks PASS. Script: `research/quinn/cr_scratch/step14.9/validate_outline.py`, output `step14.9/validate_outline_out.txt`, exit 0. Step 14 record: `research/quinn/cr_scratch/step14.9/report_outline_pre14.9.md` and the Step 14 version of this file in git history.

## Result

| Class | Tests |
|---|---|
| Covered by an outline paragraph | 117 |
| Run at Step 14.9 (CA-01 matrix, PQ-15, CS-09, CS-10, CW-01) | 5 |
| Cold read WD-C1 (14.9.3b; scored 7 of 8 at 14.9.4) | 1 |
| Post-draft only (prose, DOCX or PDF) | 49 |

Orphan tests 0, orphan paragraphs 0, unknown IDs 0. Full matrix in the run output.

## Checks

1. Coverage matrix. Controls: full matrix 0 orphans PASS; P5.15 (iris throat) deleted orphans F-11 PASS; planted paragraph with no test orphaned PASS.
2. Numbers and citations (R5, R5a). Own-design numbers carry no source. Five external claims (P7.3, PA.5, PB.2, PB.5, PB.7) each carry one APA citation that matches their FACT row's References entry; four entries, each cited. Problems 0. Controls: F-54 sentence with its citation removed fires PASS; own-design number with no source reads 0 PASS; citation with no References entry fires PASS.
3. Internal citations (P-INTCITE, CS-10) in sentences, captions, headings and comments: 0. Controls: planted `params.yaml:21` sentence and `release/bom.md` comment fire PASS; clean sentence and comment read 0 PASS.
4. Retired names (P-OLDNAME, CS-09) over the outline reader text and comments: 0. Controls: PSRU, Christmas tree stand, propeller speed reduction, xmas tree, "the stand" fire PASS; gearbox, collet holder and the verb "stand" read 0 PASS.
5. Detectors on the topic sentences (plan patterns, citations removed first; P-ABBR against the plan's allowed list; WD-A4 synonyms with plurals): 0 open hits. Kept with disposition (X-mode): P-TORQUE on P1.1 (Quinn's thesis, "transmits torque", no number), PB.1, PB.3, PB.7 (SR-05: Appendix B measurand); P-STALE "10 N m" on PB.7 (CS-02: collet hold, Quinn's DOCX). Controls: planted tells fire PASS; clean paraphrase 0 PASS; XL, V-wheel, V-ridge, CF-PC 0 PASS; ICD fires PASS; "leadscrew" once in P1.1 reads 0, in P3.3 fires, twice in P1.1 fires PASS.
6. Red run (Principle 10): the validator on the Step 14 outline exits 1 (28 orphan tests, 10 unknown IDs, old-format facts, P-OLDNAME and P-INTCITE hits; `step14.9/validate_outline_red_pre14.9.txt`).
7. Citation explosion watch: `report_outline.md` and the DOCX text each 5 citations in 5 paragraphs, 1 per sentence, 0 flags; controls PASS.
8. Opener check (`scripts/check_outline_openers.py --identical`, outline against the DOCX text): 76 of 76 matched, NOTSAME 0, PUNCT 1 on the Prusa Research References entry. Orchestrator ruling 2026-12-20: the "https:" colon stays; APA 7 requires the URL, and the reference list holds no topic sentences. Row closed.

## Architecture

Abbreviations: every all-caps token is on the WD-A1 allowed list; PSRU left the list. Figures and tables: Figure 1 (whole jig, FreeCAD schematic, body claim P1.1, called out in P1.1), Table 1 (bill of materials, P7.1), Figure A1 and Table A1 (PA.1 to PA.9), Table B1 (PB.1 to PB.6), Figure B1 (PB.8, PB.10). Figure A1, Table A1, Table B1 and Figure B1 carry no callout in a topic sentence; WD-A3 runs on the prose.
