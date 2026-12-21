# Report outline validation (Step 15)

Date 2026-12-21, sub-step 15.2. Outline: `report_outline.md`, rebuilt at 15.1 from Quinn's DOCX at f9b7200: byline, 7 numbered sections (7 Bill of Materials), Appendices A and B, References (4 APA 7 entries); 41 paragraphs (P0.1, P1.1, 21 body (P2.1 to P7.3), PA.1 to PA.9, PB.1 to PB.8, PB.10), all 41 inside LOCKED spans (51 spans with 6 captions and 4 References entries). Contract: `report_test_plan.md`, 171 tests (4 retired, 4 added). Pre-15 copies: `research/quinn/cr_scratch/step15/report_test_plan_pre15.md`, `report_outline_validation_pre15.md`. Script: `research/quinn/cr_scratch/step15/validate_outline.py`, output `step15/validate_outline_out.txt`, exit 0. Tally: `step14.9/tally_report_tests.py --write`, suite checks PASS.

## Result

| Class | Tests |
|---|---|
| Covered by an outline paragraph | 112 |
| Run at Step 15 (CA-01 matrix, CS-09, CS-10, PQ-13) and Step 14.9 (PQ-15, CW-01) | 6 |
| Cold read WD-C1 | 1 |
| Post-draft only (prose, DOCX or PDF; STE-01 to STE-04 included) | 52 |

Orphan tests 0, orphan paragraphs 0, unknown IDs 0. Full matrix in the run output.

## Checks

1. Coverage matrix. 17 cut ids: covers remapped to P5.6, P5.13, P5.18, P6.2, P6.3, P7.2 and PB.8, or retired (WD-A3, CA-05, DB-03, F-44); list in `step15/step15_software_engineer_signoff.md`. Controls: full matrix 0 orphans PASS; P5.13 deleted orphans F-11 PASS; planted paragraph with no test orphaned PASS.
2. Locked spans. `lockspans.py report_outline.md` exit 0, 51 spans. Validator marker check 0 problems. Controls: paired span reads 0 and its text is the paragraph text PASS; unpaired open, differing close ID, marker with no ID and close with no open each fire PASS.
3. Numbers and citations. Four external claims (P7.3, PA.5, PB.2, PB.5) each carry the APA citation of their FACT row's References entry; four entries, each cited. PB.7 facts field set to none: Quinn's PB.7 no longer states F-56, which stays in its covers for the support sentences. Problems 0. Controls: F-54 citation removed fires PASS; own-design number reads 0 PASS; citation with no entry fires PASS.
4. Internal citations (CS-10) and retired names (CS-09) over reader text and comments: 0 each. Controls PASS.
5. Detectors. Locked text is excluded (plan, Detector patterns); every outline paragraph is locked, so open hits 0. Hits in Quinn's text, information only: P-TORQUE on P1.1, P5.13, PB.1, PB.3, PB.7. Control: planted tells in a locked paragraph read 0 open hits PASS; all Step 14.9 detector controls PASS.
6. Red run: the validator on the pre-15 plan and the 15.1 outline exits 1 (25 orphan tests, F-56 citation problem; `step15/validate_outline_red_pre15.txt`).
7. Citation explosion watch: `report_outline.md` 4 citations in 4 paragraphs, 1 per sentence, 0 flags; controls PASS.

## Architecture

Figures and tables: Figure 1 (called out in P1.1), Table 1 (no call-out, Quinn's direction 2026-12-21; FAB-01 on P7.2), Figure A1 and Table A1 (EA-06), Table B1 and Figure B1 (EB-07).
