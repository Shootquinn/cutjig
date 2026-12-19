# Step 13 Manager close: report_test_plan.md

Date 2026-12-18. Inputs: report_test_plan.md (150 tests), research/quinn/cr_scratch/step13_fact_check.md, gameplan.md Document Structure, Detail 13, Q-R1 to Q-R9, method/tdd_method.md, operational_guide.md A.10.

## Verdict: READY for Step 14

The suite meets tdd_method.md Prompt 1 and Detail 13. The three items pending Quinn change values in nine tests and do not change the outline's structure, so Step 14 can build topic sentences against the suite. Those nine tests do not run at Step 19 until Quinn rules.

## Review

| Check | Result | Tests |
|---|---|---|
| Document Structure coverage: LDR, executive reader, clipped register, whole-jig breadth, opening equals resolution, analysis section, BOM, cold read twice, DOCX plus PDF | Covered. Superseded template items (verification result, deferred, open items) retired by Q-R4 and Q-R8 with a note | TH-01 to TH-05, AU-01 to AU-04, WD-C1, WD-C2, SUM, AN, FAB, RES, FB |
| No test asks for hedging, out-of-scope lists, limitations or core data | Holds. SR-01 and SR-03 ban them; capture stroke 500 mm (F-23) is jig travel (params.yaml:31) | SR-01 to SR-03 |
| No word or page count | Holds; tally script checks criteria | SR-11 |
| Clipped register and trick-sentence ban | Encoded, with the eight CLAUDE.md forms as known-bad controls | AU-02, PQ-01 to PQ-04, PQ-09 |
| Wing nut threaded, no torque figure | Encoded | F-08, ST-02, AN-02, SR-05 |
| Iris 101.5 for the 100 mm core | Encoded; pending Quinn on the larger collets | F-11, CS-03 |
| Input spider pins one piece; M6 planet attachments | Encoded | PS-02, F-38 |
| Nothing on Sean's gearbox investigation | Encoded | SR-04 |
| Four authors | Encoded; pending Quinn on Sean's surname | FB-13 |
| DOCX and PDF, Unleashed style (claude-docx-bundle/docx_style.md) | Encoded; values match docx_style.md lines 42 to 60 | FB-01 to FB-14 |
| TDD REQUIRED items: cited thesis, plain-order disposition test | Present | Thesis, PQ-11 |
| Principle 9 controls, Principle 10 baseline | Present | Controls table, Baseline run |
| scripts/tally_report_tests.py | PASS, 150 tests, 0 problems (rerun after the fixes below) | Tally block |

## Fixes made

1. Detector patterns: P-ABBR and P-CITE run case-sensitive. Under the blanket case-insensitive rule P-ABBR matched every word of two letters or more.
2. P-CORE: `\b(500|750|1000) mm (core|long)` narrowed to `\b(500|750|1000) mm (long )?cores?\b`. The old form fired on "1000 mm long" lead screws (Fact-Checker detector note). Rerun: bad_core fixture fires; "1000 mm long lead screws" and "500 mm long" stroke read clean.
3. F-24: drill ring mass taken from the QMOD body, 2.39 kg (2.386 kg at 2.70 g/cm3), matching the F-25 treatment under Q-R3.
4. Added section "Pending Quinn" and a PENDING QUINN tag in the Status cell of each dependent test.

Fact-Checker corrections (10 tests, 3 plan notes) accepted as made. P-STALE `Sch(edule)? 40 pipe` stays; the F-27 wording "Schedule 40 PVC pipes" passes it.

## Pending Quinn

| Item | Tests |
|---|---|
| Collets 102.5 and 105.0 against the 101.5 iris throat (QMOD pose 100.16 clear bore) | TH-01, WD-C1 (answers 3 and 8), CS-03, ST-03, AN-01, F-01, F-11; thesis statement |
| Inner barrel length, QMOD 732.41 against 12.8 saw 736.91 | F-43 |
| Sean's surname | FB-13 |

## Routing

- Step 14 (Engineer, Software Engineer): outline against the suite; paragraphs carrying the pending values cite the pending test IDs.
- Step 19 (Software Engineer): the nine pending tests run only after Quinn's rulings are written into their rows.
